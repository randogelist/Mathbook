# Small PNT ROOT extraction candidate

## Assignment

| Field | Value |
|---|---|
| Construction mode | `ROOT` |
| Source declaration | `HVRPrimeDensityFinalRoot.theta_ratio_tendsto_one` |
| Designated Mathbook root | `MathbookSmallPNT.ROOT_theta_ratio_tendsto_one` |
| Exact source | `randogelist/Methlib@93df81b92d2ffcb8c03eab41bba1d8e189a6ea1d` |
| Source branch | `pnt/mathlib-call-reduction-rc1` |
| Toolchain | `leanprover/lean4:v4.34.0-rc1` |
| Mathlib | `fd9375dc1e3b113b2ddc599f4ebb59d11d4c60d0` |
| Provider pin | `randogelist/workflows-paradise@311d5609f3b3bc31024cc275308d38d3f58a1209` |
| Requested containers | exactly `1`, Netcup only |
| Current evidence state | `PREPARED_BLOCKED`; no compiler receipt |

The source theorem states

```lean
Tendsto (fun x : ℝ => Chebyshev.theta x / x) atTop (𝓝 1)
```

The branch pins the `submodule/` gitlink to the exact PNT source commit.  The
four files under `candidate/` form the structured ROOT assembly:
`Endpoint.lean` exposes the pinned source theorem, `BridgeSilencer.lean`
records that no bridge premise is introduced, `Root.lean` declares the
assigned root, and `Main.lean` is the audit entrypoint.

## Evidence boundary

This package is **not** a compiled proof certificate.  The pinned Methlib file
labels itself candidate-only and says that it had not yet been externally
built or audited.  A successful run must therefore verify the entire pinned
source inventory, execute only on the authorized Netcup host inside one
digest-pinned container, compile with the exact Lean/Mathlib locks, audit the
designated declaration and axioms, and return matching authenticated receipts.

The pinned provider's v6 candidate cannot presently accept this request: it is
documented as undeployed with admission disabled, and its schema is fixed to
Lean 4.33.0 with `mathlib_free_required=true`, whereas this endpoint requires
Lean 4.34.0-rc1 and Mathlib.  The request is retained in
`root-endpoint-request.intent.json` with state `PREPARED_BLOCKED`; there was no
local or GitHub-CI Lean fallback.
