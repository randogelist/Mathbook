# Methlib.QUASI_FEFFERMAN_B_extraction

## Original repository

| Field | Exact source |
|---|---|
| Repository | [randogelist/Methlib](https://github.com/randogelist/Methlib) |
| Observed source branch | `QUASI-FEFFERMAN-B` |
| Pinned source commit | `f70d495e952c952ccc87a390194dd1621643a233` |
| Source tree | `0c9ce1a3ff6397b283a17100aecb87191b2bd20d` |
| Original QFB build profile | Lean 4.33.0; historically audited 74-module QFB closure (plus foundation dependencies) |
| Licensing | Extraction rights and source provenance require review before copying source. |
| Toolchain/dependencies | Exact package locks to be reviewed before acquisition. |
| Provider reference | [workflows-paradise @ 3220b73416daa7891a3001030b57f6c55738f13a](https://github.com/randogelist/workflows-paradise/tree/3220b73416daa7891a3001030b57f6c55738f13a) |

Dedicated theorem extraction branch descended from `observer_Methlib` at `b344e076ffd5b1e744e6e481780c16ef2d91ccdd`. The original submodule now pins the exact historically audited QFB commit. The observer and upstream remain unchanged. This is a prepared extraction target; no active Leaner reservation.

## Target endpoints to acquire

| Endpoint | Original declaration / exact statement | B-Tier chain | Status |
|---|---|---|---|
| QFB — Quasi-Fefferman B | [`QuasiFeffermanB.QUASI_FEFFERMAN_B_COMPOSED : QuasiFeffermanB.QuasiFeffermanBStatement`](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/Quasi-Fefferman-B/QuasiFeffermanB/Endpoints/Root.lean) | Initial source-derived B-Tier graph below | SELECTED / ACQUISITION_OPEN |

### QFB — original source and historical evidence

- Original branch: [QUASI-FEFFERMAN-B](https://github.com/randogelist/Methlib/tree/QUASI-FEFFERMAN-B/Quasi-Fefferman-B); observed head `96033dd69c994bec337a87369a6c27256e724980`.
- Historical audited source: [exact commit f70d495e952c952ccc87a390194dd1621643a233](https://github.com/randogelist/Methlib/commit/f70d495e952c952ccc87a390194dd1621643a233). Use this immutable revision as the initial QFB reasoning trace.
- The dedicated extraction branch uses the audited QFB revision as its exact `submodule/` gitlink. The parent observer retains its original Methlib main pin. No floating update.
- Root [declaration](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/Quasi-Fefferman-B/QuasiFeffermanB/Endpoints/Root.lean) and [statement](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/Quasi-Fefferman-B/QuasiFeffermanB/RootContract.lean) have the same Git blob identities at the audited commit and the observed branch tip; full current transitive closure equivalence has not been established.
- [Historical run 43535278019](https://github.com/randogelist/Methlib/actions/runs/43535278019) completed successfully at the audited commit. [Archived verification](https://github.com/randogelist/Methlib/blob/96033dd69c994bec337a87369a6c27256e724980/Quasi-Fefferman-B/evidence/run-43535278019-verification.json) reports 74 passing QFB modules, 409 exact declaration audits, Lean 4.33.0, Mathlib `db584cd6d46c92f209a44c0f1c829460d327499d`, foundation `09dfe94a1ef150e21d09df3013fbe09002ef139c`. [Root axiom log](https://github.com/randogelist/Methlib/blob/96033dd69c994bec337a87369a6c27256e724980/Quasi-Fefferman-B/evidence/run-43535278019-exact/qfb/QuasiFeffermanB_Endpoints_Root-axioms.log) displays the exact root and only propext, Classical.choice, Quot.sound.
- Evidence classification: observed historical source-bound proof report, not a fresh Netcup certification or Mathbook acquisition. Current migration requires compatible Mathlib-enabled foundation, independent final certification and publication. No claim of unconditional regularity before the cutoff.

### Exact endpoint and mathematical trace

Original definitions: [Semantics](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/Quasi-Fefferman-B/QuasiFeffermanB/Semantics.lean), [RootContract](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/Quasi-Fefferman-B/QuasiFeffermanB/RootContract.lean).
For viscosity nu > 0 and solenoidal mean-zero physical L2 datum a, the root asserts existence of a physical Leray–Hopf trajectory and the following for every such trajectory (including its original weak gradient): smooth tail from safeCutoff = 2 cutoff; for every delta strictly greater than cutoff, smooth velocity/pressure satisfying the periodic NSE, tail energy equality, and uniqueness of the future from the trace at delta. The cutoff is ||a||_2^4/(8 pi^2 nu^5). The zero datum includes the safe closed cutoff 0. It does not assert uniqueness of the entire initial weak history.

Initial source-derived B-Tier graph (candidate decomposition, not new Lean proof):
1. [Q01_LERAY_HOPF_EXISTENCE](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/Quasi-Fefferman-B/QuasiFeffermanB/Endpoints/LerayHopfExistence.lean): actual global physical weak solution from admissible datum; independent existence endpoint.
2. [LH_FOURTH_POWER_BUDGET](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/Quasi-Fefferman-B/QuasiFeffermanB/CriticalTimeBudget.lean): fourth-power integrated H^(1/2) bound ||a||_2^4/(2 nu) on finite positive-time intervals.
3. [LH_GOOD_SUBCRITICAL_TIME](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/Quasi-Fefferman-B/QuasiFeffermanB/GoodTime.lean): strict delta > cutoff gives a good restart time s in (0,delta), preserving the full-measure restart condition and squared H^(1/2) threshold < 2 pi nu^2.
4. Independently, [SPECTRAL_H1_CALORIC_BUDGET and EXACT_H1_ADMISSION_UNCONDITIONAL](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/Quasi-Fefferman-B/QuasiFeffermanB/CaloricNumericalAdmission.lean) discharge the exact H1 restart admission via the Galerkin caloric bound. [RegularReference](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/Quasi-Fefferman-B/QuasiFeffermanB/RegularReference.lean) supplies a positive Sobolev flow, strong L2 trace, and Serrin L^4_t L^6_x integrability.
5. [TAIL_REFERENCE_FROM_EXACT_ADMISSION and TAIL_CONCLUSIONS_FROM_EXACT_ADMISSION](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/Quasi-Fefferman-B/QuasiFeffermanB/RootAssembly.lean): apply restart, preserve mean zero, use weak–strong comparison, recover smooth tail, energy and unique future.
6. [Q09, Q11, Q12, Q13 and conditional composition](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/Quasi-Fefferman-B/QuasiFeffermanB/TailChain.lean): strict tail results and safe closed cutoff. Combine the independently established existence endpoint and admission to obtain the [root theorem](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/Quasi-Fefferman-B/QuasiFeffermanB/Endpoints/Root.lean).

Next extraction work: recover the exact transitive dependency graph and canonical endpoint interfaces, identify self-contained identities, and reconstruct the target's B-Tier chain before assigning individual bridge obligations. All project-specific dependencies must be internal to a single admitted Lean source file, relative to an explicitly authorized compatible foundation. Do not use the already-proved original QFB root as an imported premise to bypass reconstruction. No cutout is admitted without matching Netcup certification.

Target scope: the exact QFB root only. Assignments must bind exact bridge signatures and this dedicated extraction project; distinct bridge reservations and their authorized publication destinations remain subject to the existing identity-lock protocol.

## Extraction sieve

See [extraction_sieve/README.md](extraction_sieve/README.md). No theorem is acquired by ingestion. Each accepted identity is one self-contained Lean file relative to an explicitly pinned foundation; no imports from the original submodule or other extracted identities. Require matching Netcup final compilation, exact type and axiom evidence and verified publication before admission.

## Working endpoint candidate — QFB_ENDPOINT_CANDIDATE.lean

[QFB_ENDPOINT_CANDIDATE.lean](QFB_ENDPOINT_CANDIDATE.lean) is a temporary working file outside the certified extraction sieve. It extracts 41 original declaration bodies from the exact pinned source in their original namespaces, replacing all project imports with `import Mathlib`. It contains the physical cube, literal differential operators, weak momentum and H1 closure, Leray–Hopf class, exact admissibility/cutoff and complete root proposition. Every included original declaration is retained textually; elaborated equivalence and independent compilation have not yet been checked. The original QFB proof is not imported or copied as an assertion.

The new conditional composition `QuasiFeffermanB.QFB_FROM_LOCKED_ENDPOINTS` requires three explicit inputs:

| Canonical interface candidate | Original trace / obligation |
|---|---|
| `QFBLHExistence` | Q01_LERAY_HOPF_EXISTENCE |
| `QFBStrictTail` | Q04 fourth-power budget, Q07 good restart, exact H1 admission, weak–strong comparison and Q09/Q11/Q12 |
| `QFBSafeCutoffBridge` | SAFE_CUTOFF_TAIL, including zero datum |

Composition: `QFBLHExistence -> QFBStrictTail -> QFBSafeCutoffBridge -> QuasiFeffermanBStatement`. No input is silently discharged, and the exact final root theorem name is reserved for the acquired proof. Decompose each open input into canonical directed obligations where useful; all actual definitions are shared as the same source/ABI during reconstruction. Any final single-file export must inline all non-foundation dependencies and be independently certified. No certified identity has been admitted.

Source extraction inventory (Git blob SHA-1 at f70d495e952c952ccc87a390194dd1621643a233):

| Original source | Git blob | Retained declarations |
|---|---|---|
| [Contracts.lean](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/regularity-B-assembly/Singular-Axiomatic-closure/SingularClosure/Contracts.lean) | `7d64a61a47bedb2bd7a2801641c5959178837f04` | `Vec`, `Field`, `Velocity`, `Pressure`, `unitVector`, `unitCube`, `SpatialPeriodic`, `spatialMean`, `MeanZero`, `PressureMeanZero`, `coordinateDerivative`, `divergence`, `gradient`, `laplacian`, `convection`, `timeDerivative` |
| [FiniteParseval.lean](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/regularity-B-assembly/Singular-Axiomatic-closure/SingularClosure/FiniteParseval.lean) | `d519f88b4af3e354c0af670e19db69bc3ec3724f` | `physicalEnergy` |
| [SmoothSixOrthogonal.lean](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/regularity-B-assembly/Singular-Axiomatic-closure/SingularClosure/SmoothSixOrthogonal.lean) | `cd18244b4f2fd27fb4b74d3dd062dce688218fbd` | `physicalFieldInner` |
| [CriticalWeakMomentum.lean](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/regularity-B-assembly/Singular-Axiomatic-closure/SingularClosure/CriticalWeakMomentum.lean) | `3350c5e99bc291e331d42ba01d622299dae550ba` | `CriticalPositiveSolenoidalTest`, `criticalWeakTransport`, `criticalWeakMomentumIntegrand`, `CriticalIntegratedWeakMomentum` |
| [CriticalPhysicalH1.lean](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/regularity-B-assembly/Singular-Axiomatic-closure/SingularClosure/CriticalPhysicalH1.lean) | `c93ba99c044fcb16667077932a35a327d6f2a6a6` | `CriticalPhysicalH1` |
| [CriticalH1Algebra.lean](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/regularity-B-assembly/Singular-Axiomatic-closure/SingularClosure/CriticalH1Algebra.lean) | `61f5144deaa634da88c7c7d6dde6213fc2e5eecf` | `criticalGradientEnergy` |
| [CriticalLerayHopf.lean](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/regularity-B-assembly/Singular-Axiomatic-closure/SingularClosure/CriticalLerayHopf.lean) | `d64e5ae5824c771bed9f6dcad8750a0fa53408c6` | `CriticalPhysicalL2`, `criticalL2Representative`, `CriticalLerayHopf` |
| [Semantics.lean](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/Quasi-Fefferman-B/QuasiFeffermanB/Semantics.lean) | `166b85ab4a1f85273348ae599abfb219eae4381d` | `EnergySigmaZero`, `EnergyDatum`, `WeakGradientTrajectory`, `LerayHopf`, `Shift`, `SameVelocity`, `cutoff`, `safeCutoff` |
| [RootContract.lean](https://github.com/randogelist/Methlib/blob/f70d495e952c952ccc87a390194dd1621643a233/Quasi-Fefferman-B/QuasiFeffermanB/RootContract.lean) | `a5d49634bcb8466faaea307d62ff9a73056028ff` | `tailSpacetime`, `ClassicalTail`, `HasSmoothTail`, `TailEnergyEquality`, `UniqueFuture`, `QuasiFeffermanBStatement` |

Expected environment: Lean 4.33.0, Mathlib db584cd6d46c92f209a44c0f1c829460d327499d, exact dependency manifest inherited from the pinned upstream foundation. Provider Mathlib cache profile is experimental with admission disabled; branch-bound assignment manager is not implemented/verified. Runtime proof acquisition is BLOCKED until an authorized compatible Netcup lease and finalization path exist. Extraction rights/provenance require review before redistribution beyond this private workspace. No local Lean, Lake, kernel audit or GitHub CI Lean build.


## ROOT assembly preparation

See [root assembly plan](root_assembly/QFB_ROOT_PLAN.json) and [static assembler](root_assembly/README.md). The selected destination is this exact extraction branch, with final identity path `extraction_sieve/QUASI_FEFFERMAN_B/QUASI_FEFFERMAN_B.lean` reserved for authenticated Netcup ROOT_SNAP delivery. Historical evidence is retained; the new plan is not a root proof or a live assignment. The current v6 Mathlib-free profile is incompatible with the required pinned Mathlib foundation. No provider pin adoption or evidence promotion.
