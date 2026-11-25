import BridgeSilencer
import Endpoint

noncomputable section

open Filter MeasureTheory
open scoped Topology

namespace MathbookSmallPNT

/-- Designated ROOT declaration for the small-PNT endpoint extraction. -/
theorem ROOT_theta_ratio_tendsto_one :
    Tendsto (fun x : ℝ => Chebyshev.theta x / x) atTop (𝓝 1) :=
  theta_ratio_tendsto_one

end MathbookSmallPNT
