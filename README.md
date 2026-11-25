# Mathbook

Private collection of independently reconstructed mathematical identities.

One dedicated `observer_<original-repository-name>` branch per eligible source repository. Each branch contains:
- `submodule/`: exact Git submodule of the selected original revision (no floating tracking).
- `README.md`: source pin, provenance, selected top-level acquisition targets and their B-Tier reconstruction status.
- `extraction_sieve/README.md`: register of independently certified unconditional identities.
- `extraction_sieve/<identity>/<identity>.lean`: one self-contained Lean source file per accepted identity, relative only to its explicitly locked foundation.

Source ingestion is not certification. No extracted theorem or proof is presumed acquired. Original repositories are unmodified. Observers index/reason; separately authorized theorem/bridge branches and Netcup leases perform formal proof acquisition. No local Lean/Lake/kernel execution and no GitHub CI Lean compilation.

Workflow reference: [workflows-paradise @ 3220b73416daa7891a3001030b57f6c55738f13a](https://github.com/randogelist/workflows-paradise/tree/3220b73416daa7891a3001030b57f6c55738f13a), observed exact main snapshot. This bootstrap records the reference without changing any upstream provider pins.

## Observer catalog

Initialization in progress. Observer branches are counted as registered only after verifying the actual Git ref, 160000-mode gitlink, exact source commit, and branch README/register.
