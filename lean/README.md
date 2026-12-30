# Subinterval Supremum Principle & Sharp Bessel Transition - Lean 4 Formalization

This Lean 4 + Mathlib (`v4.36.0`) formalization verifies the core structural lemmas and variational/rational assembly steps for the subinterval supremum principle and the sharp Bessel order transition at `nu = 1/2`:

- `Challenge.lean`: Compact statement-only audit boundary (`<= 250` lines) declaring the 5 core theorem targets (`endpoint_squeeze`, `no_positive_wall_max`, `envelope_bound`, `shell_no_stationary`, `concave_failure`).
- `SubintervalSupremumBesselEigenvalueRatio/Core.lean`: Full `0 sorry` proofs of all 5 Challenge theorems.
- `SubintervalSupremumBesselEigenvalueRatio/Assembly.lean`: Supporting structural theorems (`wronskian_quotient_neg`, `max_ratio_strict_gt_four_not_diagonal`, `subinterval_supremum_assembly`, `bessel_attractive_uniqueness`, `bessel_repulsive_supremum_four`, `nu20_finite_step_beats_free`, `rational_bracket_ratio_bound`).
- `SubintervalSupremumBesselEigenvalueRatio/AxiomAudit.lean`: `#print axioms` verification across all 12 public theorems.

## Building and Auditing

```bash
lake exe cache get
lake build
lake env lean SubintervalSupremumBesselEigenvalueRatio/AxiomAudit.lean
lake env leanchecker SubintervalSupremumBesselEigenvalueRatio.Core
lake env leanchecker SubintervalSupremumBesselEigenvalueRatio.Assembly
```
