import Lake
open Lake DSL

package subinterval_supremum_bessel_eigenvalue_ratio where
  leanOptions := #[⟨`autoImplicit, false⟩]

require mathlib from git "https://github.com/leanprover-community/mathlib4" @ "v4.36.0"

@[default_target] lean_lib SubintervalSupremumBesselEigenvalueRatio
