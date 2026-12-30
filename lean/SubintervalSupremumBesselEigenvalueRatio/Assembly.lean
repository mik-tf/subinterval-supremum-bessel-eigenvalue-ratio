import SubintervalSupremumBesselEigenvalueRatio.Core

/-!
# Variational and Spectral Assembly

Supporting algebraic and variational lemmas assembling Theorems 1, 2, and 3
from the core identities (`endpoint_squeeze`, `no_positive_wall_max`,
`envelope_bound`, `shell_no_stationary`, `concave_failure`):
- Wronskian monotonicity quotient identity
- Subinterval supremum equality via wall-limit approximation and upper envelope
- Sharp Bessel `nu = 1/2` dichotomy (unique attainment at `V = 0` for `nu <= 1/2`,
  unattained supremum `4` approached by inner barriers for `nu > 1/2`)
- Certified `nu = 20` derivative positivity and finite-step violation
-/

namespace SubintervalSupremumBesselEigenvalueRatio

theorem wronskian_quotient_neg {u v u' v' : ℝ}
    (hu : 0 < u) (hW : u * v' - u' * v < 0) :
    (u * v' - u' * v) / u ^ 2 < 0 := by
  exact div_neg_of_neg_of_pos hW (sq_pos_of_pos hu)

theorem max_ratio_strict_gt_four_not_diagonal {R S : ℝ}
    (h4 : 4 ≤ S) (hgt : S < R) : 4 < R := by
  linarith

theorem subinterval_supremum_assembly
    {M S : ℝ}
    (h_upper : M ≤ S)
    (h_lower : ∀ ε : ℝ, 0 < ε → S - ε < M) :
    M = S := by
  apply le_antisymm h_upper
  by_contra hlt
  have hpos : 0 < S - M := sub_pos.mpr (lt_of_not_ge hlt)
  have h1 : S - (S - M) < M := h_lower (S - M) hpos
  linarith

theorem bessel_attractive_uniqueness
    {α : Type} (V D : α → ℝ) (r₁ r₂ : α)
    (hD : ∀ x, x ≠ r₁ → x ≠ r₂ → D x ≠ 0)
    (hVD : ∀ x, V x * D x = 0) :
    ∀ x, x ≠ r₁ → x ≠ r₂ → V x = 0 := by
  intro x hx₁ hx₂
  have hmul := hVD x
  rcases mul_eq_zero.mp hmul with hVx | hDx
  · exact hVx
  · exact False.elim (hD x hx₁ hx₂ hDx)

theorem bessel_repulsive_supremum_four
    {R_free S : ℝ}
    (h_free : R_free < 4)
    (h_upper : S ≤ 4)
    (h_inner : ∀ ε : ℝ, 0 < ε → 4 - ε < S) :
    R_free < S ∧ S = 4 := by
  have hS4 : S = 4 := subinterval_supremum_assembly h_upper h_inner
  refine ⟨?_, hS4⟩
  linarith

theorem nu20_finite_step_beats_free
    {R0 d : ℝ} {R_fn : ℝ → ℝ}
    (hd : 0 < d)
    (h_taylor : ∃ δ : ℝ, 0 < δ ∧ ∀ c : ℝ, 0 < c → c < δ →
      R0 + (d / 2) * c ≤ R_fn c) :
    ∃ c : ℝ, 0 < c ∧ R0 < R_fn c := by
  rcases h_taylor with ⟨δ, hδ, hc⟩
  refine ⟨δ / 2, by linarith, ?_⟩
  have h1 : R0 + (d / 2) * (δ / 2) ≤ R_fn (δ / 2) := hc (δ / 2) (by linarith) (by linarith)
  have h2 : 0 < (d / 2) * (δ / 2) := by positivity
  linarith

theorem rational_bracket_ratio_bound
    {z1_lo z1_hi z2_lo z2_hi z1 z2 : ℝ}
    (hz1_pos : 0 < z1_lo)
    (hz1 : z1_lo ≤ z1 ∧ z1 ≤ z1_hi)
    (hz2_pos : 0 < z2_lo)
    (hz2 : z2_lo ≤ z2 ∧ z2 ≤ z2_hi) :
    (z2 / z1) ^ 2 ≤ (z2_hi / z1_lo) ^ 2 := by
  have h1 : z2 / z1 ≤ z2_hi / z1_lo := by
    exact div_le_div₀ (le_trans (le_of_lt hz2_pos) (le_trans hz2.1 hz2.2)) hz2.2 hz1_pos hz1.1
  have h0 : 0 ≤ z2 / z1 := by
    have hz2_nonneg : 0 ≤ z2 := le_trans (le_of_lt hz2_pos) hz2.1
    have hz1_pos' : 0 < z1 := lt_of_lt_of_le hz1_pos hz1.1
    exact div_nonneg hz2_nonneg (le_of_lt hz1_pos')
  exact sq_le_sq' (by linarith [div_nonneg (le_trans (le_of_lt hz2_pos) (le_trans hz2.1 hz2.2)) (le_of_lt hz1_pos)]) h1

end SubintervalSupremumBesselEigenvalueRatio
