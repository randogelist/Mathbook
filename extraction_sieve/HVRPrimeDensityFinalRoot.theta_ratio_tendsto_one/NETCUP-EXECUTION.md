# Netcup execution contract

The only admissible execution is one container on the authorized Netcup host.

1. Resolve an independently approved ROOT assignment for the exact branch
   head and baseline tree.
2. Resolve and verify a digest-pinned worker image containing the persistent
   Lean `v4.34.0-rc1` installation and the cached Mathlib commit
   `fd9375dc1e3b113b2ddc599f4ebb59d11d4c60d0`.
3. Start exactly one isolated container.  Record host, image digest, container
   ID, start/finish timestamps, and container count.
4. Verify the `submodule/` gitlink is
   `93df81b92d2ffcb8c03eab41bba1d8e189a6ea1d` and verify
   `HILBERT-SUPERIORITY-PNT/branch_sources.sha256` before compilation.
5. Run the pinned source driver from the submodule package using the cached
   Mathlib tree.  Then compile the Mathbook `candidate/Main.lean` adapter
   against the produced source oleans.
6. Audit the exact designated root declaration, its elaborated type, imports,
   and axioms.  A compiler exit code alone is not a final pass.
7. Persist the work receipt, independent final receipt, package manifest,
   binary/archive hash and publication readback.  Only matching evidence may
   change `request-state.json` or admit the identity into the register.

GitHub Actions may relay the authenticated request and verify receipts, but it
must not run Lean.  Local Lean, Lake, kernel audits, and fallback compilation
are forbidden.
