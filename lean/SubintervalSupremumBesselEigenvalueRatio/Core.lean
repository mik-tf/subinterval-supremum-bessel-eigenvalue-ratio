import Mathlib.Basic.Real.Basic
import Mathlib.Tactic

/-!
# Core Structural Theorems for the Subinterval Supremum Principle

Proves the five Challenge targets (`endpoint_squeeze`, `no_positive_wall_max`,
`envelope_bound`, `shell_no_stationary`, `concave_failure`) in full detail
without `sorry` or custom axioms.
-/

namespace SubintervalSupremumBesselEigenvalueRatio

theorem endpoint_squeeze {l x r R u v : ℝ}
    (hl : l^2 ≤ R) (hr : r^2 ≤ R) (h1 : l < x) (h2 : x < r)
    (hu : 0 < u) (hv : v = x*u) : v^2 - R*u^2 < 0 := by
  have hx2 : x ^ 2 < R := by
    rcases le_total x 0 with hx0 | hx0
    · have hxl : x ^ 2 < l ^ 2 := by nlinarith
      linarith
    · have hxr : x ^ 2 < r ^ 2 := by nlinarith
      linarith
  have hu2 : 0 < u ^ 2 := sq_pos_of_pos hu
  have hfac : v ^ 2 - R * u ^ 2 = (x ^ 2 - R) * u ^ 2 := by
    rw [hv]
    ring
  rw [hfac]
  exact mul_neg_of_neg_of_pos (sub_neg.mpr hx2) hu2

theorem no_positive_wall_max {α : Type} (u v f : α → ℝ)
    (J : (α → ℝ) → ℝ) (l r R : ℝ)
    (hu : ∀ x, 0 < u x) (hv : ∀ x, v x = f x * u x)
    (hf : ∀ x, l < f x ∧ f x < r)
    (hl : l^2 ≤ R) (hr : r^2 ≤ R)
    (hJ : ∀ w : α → ℝ, w = (fun x => v x ^ 2 - R * u x ^ 2) →
      (∀ x, w x < 0) → J w < 0)
    (hmax : 0 ≤ J (fun x => v x ^ 2 - R * u x ^ 2)) : False := by
  have hw : ∀ x, v x ^ 2 - R * u x ^ 2 < 0 := by
    intro x
    exact endpoint_squeeze hl hr (hf x).1 (hf x).2 (hu x) (hv x)
  have hj : J (fun x => v x ^ 2 - R * u x ^ 2) < 0 := hJ _ rfl hw
  linarith

theorem envelope_bound {M C t L T : ℝ} (hL : 0 < L)
    (hbad : C < M → 0 < t)
    (hmax : 0 < t → 0 ≤ T)
    (hvar : C < M → ∃ I : ℝ, I < 0 ∧ L*T = I) : M ≤ C := by
  by_contra hcm
  have hlt : C < M := lt_of_not_ge hcm
  have ht : 0 < t := hbad hlt
  have hT : 0 ≤ T := hmax ht
  have hLT : 0 ≤ L * T := mul_nonneg (le_of_lt hL) hT
  rcases hvar hlt with ⟨I, hIneg, hIeq⟩
  linarith

theorem shell_no_stationary {a A B L d J : ℝ}
    (hscale : B = a*A) (hshape : A = L*d)
    (htranslation : B-A = -J)
    (hsign : A = 0 → B = 0 → J ≠ 0) : d ≠ 0 := by
  intro hd
  have hA : A = 0 := by
    rw [hshape, hd, mul_zero]
  have hB : B = 0 := by
    rw [hscale, hA, mul_zero]
  have hJ0 : J = 0 := by
    linarith
  exact hsign hA hB hJ0

theorem concave_failure {m₁ m₂ R L d : ℝ}
    (h1 : 0 ≤ m₁) (h2 : m₁ < 139/1000) (h3 : 2126/10000 < m₂)
    (h4 : R ≤ 14/10) (h5 : 0 < L)
    (h6 : L*d = m₂-R*m₁) : 0 < d := by
  have hRm : R * m₁ ≤ (14 / 10 : ℝ) * (139 / 1000) := by
    have hR : R * m₁ ≤ (14 / 10 : ℝ) * m₁ := mul_le_mul_of_nonneg_right h4 h1
    have hm : (14 / 10 : ℝ) * m₁ ≤ (14 / 10 : ℝ) * (139 / 1000) := by linarith
    linarith
  have hdiff : 0 < m₂ - R * m₁ := by linarith
  have hLd : 0 < L * d := by linarith
  exact (mul_pos_iff_of_pos_left h5).mp hLd

end SubintervalSupremumBesselEigenvalueRatio
