"""Static source assembly from the pinned Methlib Git submodule.
Never invokes Lean/Lake, a kernel audit, Docker, or a remote mutation.
Emits an unverified single-file candidate OUTSIDE the repository.
"""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLAN = json.loads((ROOT / "root_assembly/QFB_ROOT_PLAN.json").read_text(encoding="utf-8"))
SUB = ROOT / "submodule"
PIN = PLAN["source"]["commit"]
PREFIX = {"QuasiFeffermanB": "Quasi-Fefferman-B",
          "SingularClosure": "regularity-B-assembly/Singular-Axiomatic-closure"}
FOUNDATION_PREFIXES = frozenset(("Mathlib", "Init", "Lean", "Std", "Batteries",
                                 "Aesop", "Qq", "ProofWidgets", "Plausible",
                                 "LeanSearchClient", "ImportGraph", "Cli"))
ID = re.compile(r"[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*")
IMPORT = re.compile(r"^\s*(?:(?:public|private|meta)\s+)*import\s+(.+?)\s*$")

def require(ok, reason):
    if not ok:
        raise RuntimeError(reason)

def git(*args, cwd=SUB):
    # Read-only Git object inspection. No fetch/checkout or compiler.
    return subprocess.check_output(["git", "-C", str(cwd), *args])

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def blob(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()

def source(module):
    require(ID.fullmatch(module) and module.split(".")[0] in PREFIX,
            "UNSUPPORTED_MODULE " + module)
    path=PREFIX[module.split(".")[0]]+"/"+module.replace(".","/")+".lean"
    raw=git("show",PIN+":"+path)
    oid=git("rev-parse",PIN+":"+path).decode().strip()
    require(blob(raw)==oid,"SOURCE_BLOB_MISMATCH "+path)
    require(b"\r" not in raw and b"\0" not in raw,"NONCANONICAL_SOURCE "+path)
    return path,raw,oid

def mask_comments(text):
    """Mask nested Lean comments while preserving source offsets and newlines.
    Strings are protected; this is a conservative lexical helper, not Lean parsing."""
    out=list(text); i=0; depth=0; string=False
    while i<len(text):
        pair=text[i:i+2]
        if depth:
            if pair=="/-":
                out[i:i+2]="  ";depth+=1;i+=2
            elif pair=="-/":
                out[i:i+2]="  ";depth-=1;i+=2
            else:
                if text[i]!="\n":out[i]=" "
                i+=1
        elif string:
            if text[i]=="\\" and i+1<len(text): i+=2
            elif text[i]=='"':string=False;i+=1
            else:i+=1
        elif pair=="/-":
            out[i:i+2]="  ";depth=1;i+=2
        elif pair=="--":
            j=text.find("\n",i)
            if j<0:j=len(text)
            out[i:j]=" "*(j-i);i=j
        elif text[i]=='"':
            string=True;i+=1
        else:i+=1
    require(depth==0,"UNTERMINATED_BLOCK_COMMENT")
    return "".join(out)

def split_header(text):
    masked=mask_comments(text)
    imports=[]; remove=[]; offset=0; body_started=False
    for line in masked.splitlines(keepends=True):
        token=line.strip()
        if not token:
            offset+=len(line); continue
        m=IMPORT.fullmatch(line.rstrip("\n"))
        if not body_started and m:
            names=m.group(1).split()
            require(names and all(ID.fullmatch(n) for n in names),"UNSUPPORTED_IMPORT_HEADER")
            imports.extend(names);remove.append((offset,offset+len(line)))
        elif not body_started and token in ("module","prelude"):
            raise RuntimeError("MODULE_OR_PRELUDE_HEADER_REQUIRES_MANUAL_MIGRATION")
        else:
            body_started=True
            require(m is None,"IMPORT_AFTER_HEADER")
        offset+=len(line)
    parts=[];start=0
    for lo,hi in remove:
        parts.append(text[start:lo]);parts.append("\n");start=hi
    parts.append(text[start:])
    return imports,"".join(parts),masked

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--output",type=Path,required=True,help="Fresh directory outside Mathbook")
    args=ap.parse_args()
    output=args.output.resolve()
    require(not output.is_relative_to(ROOT) and not output.exists(),"FRESH_EXTERNAL_CANDIDATE_DIRECTORY_REQUIRED")
    require(git("rev-parse","HEAD").decode().strip()==PIN,"SUBMODULE_HEAD_MISMATCH")
    require(git("rev-parse",PIN+"^{tree}").decode().strip()==PLAN["source"]["tree"],"SOURCE_TREE_MISMATCH")
    gitlink=git("ls-tree","HEAD","submodule",cwd=ROOT).decode().strip()
    require(gitlink=="160000 commit "+PIN+"\tsubmodule","GITLINK_MISMATCH")
    lock={x["module"]:x for x in PLAN["qfb_modules"]+PLAN["direct_singularclosure_imports"]}
    visiting=set(); done=set(); ordered=[]; external=set(); flags=[]
    def visit(module):
        if module in done:return
        require(module not in visiting,"IMPORT_CYCLE "+module)
        visiting.add(module)
        path,raw,oid=source(module)
        if module in lock:
            x=lock[module]
            require((path,oid,len(raw))==(x["path"],x["git_blob_sha"],x["bytes"]),"PLAN_MISMATCH "+module)
        deps,body,masked=split_header(raw.decode("utf-8","strict"))
        for m in deps:
            if m.split(".")[0] in PREFIX:visit(m)
            else:
                require(m.split(".")[0] in FOUNDATION_PREFIXES,
                        "UNAPPROVED_EXTERNAL_IMPORT " + m)
                external.add(m)
        # Module-bound private names, environment extensions, local instances,
        # namespaces and attributes may change when flattened. Report for review.
        for feature,pattern in {
            "private_declaration":r"\bprivate\s+(?:theorem|lemma|def|abbrev|instance|opaque|inductive|structure)\b",
            "local_syntax_or_instance":r"\blocal\s+(?:instance|notation|macro|syntax|attribute)\b",
            "environment_extension":r"(?m)^\s*(?:initialize|builtin_initialize|elab|macro|syntax|export)\b",
            "unsafe_or_admission_token":r"\b(?:sorry|admit|axiom|unsafe)\b",
        }.items():
            if re.search(pattern,masked):flags.append({"module":module,"feature":feature})
        ordered.append({"module":module,"path":path,"git_blob_sha":oid,"sha256":sha(raw),
                        "bytes":len(raw),"imports":deps,"body":body})
        visiting.remove(module);done.add(module)
    visit(PLAN["original_root_module"])
    actual={r["module"] for r in ordered if r["module"].startswith("QuasiFeffermanB.")}
    require(actual=={r["module"] for r in PLAN["qfb_modules"]},
            "QFB_IMPORT_CLOSURE_DIFFERS_FROM_PINNED_PRELOAD_PLAN")
    require(all(x.split(".")[0] not in PREFIX for x in external),"PROJECT_IMPORT_REMAINS")
    # Preserve each original module's local option/open context in a section.
    # This is intentionally a candidate; only Netcup elaboration + exact audit
    # can certify preservation. Never substitute a weaker conditional theorem.
    parts=["/- UNVERIFIED QFB ROOT ASSEMBLY. Pinned Methlib "+PIN+
           ". Static candidate only; requires independent Netcup audit. -/\n"]
    parts.extend("import "+m+"\n" for m in sorted(external))
    for row in ordered:
        parts.extend(["\n/- Source "+row["path"]+"; Git blob "+row["git_blob_sha"]+" -/\n",
                      "section\n",row["body"],"\nend\n"])
    candidate="".join(parts).encode("utf-8")
    report={"schema":"mathbook-qfb-static-assembly-v1","status":"SOURCE_CANDIDATE",
            "source_commit":PIN,"source_tree":PLAN["source"]["tree"],
            "designated_declaration":PLAN["designated_root_declaration"],
            "candidate_sha256":sha(candidate),"candidate_bytes":len(candidate),
            "external_imports":sorted(external),"qfb_modules":len(actual),
            "foundation_modules":len(ordered)-len(actual),"review_flags":flags,
            "modules":[{k:v for k,v in row.items() if k!="body"} for row in ordered],
            "lean_executed":False,"proof_certified":False}
    output.mkdir(mode=0o700)
    (output/"QUASI_FEFFERMAN_B.lean").write_bytes(candidate)
    (output/"SOURCE_ASSEMBLY.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in report.items() if k not in ("modules","review_flags")},indent=2))
if __name__=="__main__":
    main()
