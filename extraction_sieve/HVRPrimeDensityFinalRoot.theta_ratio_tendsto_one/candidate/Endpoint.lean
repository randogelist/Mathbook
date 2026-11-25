import HVR_PrimeDensity_FinalRoot

noncomputable section

open Filter MeasureTheory
open scoped Topology

namespace MathbookSmallPNT

/--
Source-preserving endpoint adapter for the pinned Methlib theorem.
This file introduces no premise and delegates directly to the source root.
-/
theorem theta_ratio_tendsto_one :
    Tendsto (fun x : ℝ => Chebyshev.theta x / x) atTop (𝓝 1) :=
  HVRPrimeDensityFinalRoot.theta_ratio_tendsto_one

end MathbookSmallPNT
