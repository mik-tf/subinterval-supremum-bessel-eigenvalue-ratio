"""Adversarial boundary-hypothesis scan (MT-425) for Theorems 1-3.

Tests hypothesis boundaries, transition sharpness at nu=1/2, singular Friedrichs
exhaustion at nu=0, sign reversals when lam1 <= 0 or V < 0, non-uniformity of
fixed inner steps across nu, and negative-control rational checks at nu=20.
"""
import os
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import math
from fractions import Fraction
import numpy as np
import mpmath as mp

from verify_bessel_supremum import (
    exact_fraction_poly_nu20,
    fd_dirichlet_eigs,
    mp_subinterval_bessel_F,
    radial_friedrichs_eigs,
)

mp.mp.dps = 30


def scan_theorem1_boundaries():
    print("=== BOUNDARY 1: Theorem 1 Positivity (lam1 > 0) and Nonnegativity (V >= 0) ===")
    # 1a. Negative lam1(I, Q) breaks the hypothesis (lam1 <= 0)
    l1_neg, l2_neg, r_neg, _, _, _, _ = fd_dirichlet_eigs(0.0, 1.0, lambda x: -25.0, None, N=120)
    print(f"  1a. Q=-25 violates lam1>0: lam1={l1_neg:.4f} < 0, lam2={l2_neg:.4f}, R={r_neg:.4f} (hypothesis excluded)")
    assert l1_neg < 0

    # 1b. Negative potential V < 0 breaks R <= 4 on Q=0
    _, _, r_negV, _, _, _, _ = fd_dirichlet_eigs(0.0, 1.0, lambda x: 0.0, lambda x: -120.0 if 0.35 < x < 0.65 else 0.0, N=150)
    print(f"  1b. V=-120*1_(0.35,0.65) violates V>=0: R={r_negV:.4f} (negative well breaks R<=4)")

    # 1c. Threshold Q(x) = -pi^2 + 0.05 (lam1 just above 0): Theorem 1 still holds!
    Q_near = lambda x: -(math.pi ** 2) + 0.05
    l1_ok, _, r_ok, _, _, _, _ = fd_dirichlet_eigs(0.0, 1.0, Q_near, None, N=150)
    _, _, r_ok_v, _, _, _, _ = fd_dirichlet_eigs(0.0, 1.0, Q_near, lambda x: 20.0 * x, N=150)
    assert l1_ok > 0 and r_ok_v < r_ok
    print(f"  1c. Near-threshold lam1={l1_ok:.5f}>0: R(Q)={r_ok:.4f}, R(Q+20x)={r_ok_v:.4f} <= sup_J [PASS]")


def scan_theorem2_transition():
    print("\n=== BOUNDARY 2: Sharp Transition Across nu = 1/2 and Singular Exhaustion at nu = 0 ===")
    # 2a. Narrow sweep across nu = 0.48, 0.49, 0.50, 0.51, 0.52
    for nu in [0.48, 0.49, 0.50, 0.51, 0.52]:
        f_02 = mp_subinterval_bessel_F(nu, 0.2)
        f_08 = mp_subinterval_bessel_F(nu, 0.8)
        diff = f_08 - f_02
        print(f"  2a. nu={nu:.2f}: F(0.2)={f_02:.8f}, F(0.8)={f_08:.8f}, F(0.8)-F(0.2)={diff:+.3e}", flush=True)
        if nu < 0.5:
            assert diff < 0
        elif nu == 0.5:
            assert abs(diff) < 1e-12
        else:
            assert diff > 0
        print(f"      -> [PASS]")

    # 2b. Singular exhaustion [eps, 1] at nu=0 (q = -1/4) converges to (j_{0,2}/j_{0,1})^2
    r0_exact = float((mp.besseljzero(0, 2) / mp.besseljzero(0, 1)) ** 2)
    eps_vals = [0.1, 0.02, 0.005, 0.001]
    exh = [mp_subinterval_bessel_F(0.0, eps) for eps in eps_vals]
    assert all(exh[i] < exh[i + 1] for i in range(len(exh) - 1)) and exh[-1] < r0_exact
    print(f"  2b. nu=0 exhaustion F(eps)={[round(v, 5) for v in exh]} -> {r0_exact:.5f} [PASS]")

    # 2c. Non-uniformity of fixed finite inner step across large nu:
    # A fixed barrier (a=0.5, M=200) achieves R > 3.5 at nu=1, but collapses to R < 1.5 at nu=15
    # (far below 4, because lam1 ~ nu^2 >> M); raising to (a=0.9, M=20000) restores R > 3.2.
    _, _, r_free_1 = radial_friedrichs_eigs(1.0, lambda r: 0.0, N=200)
    _, _, r_step_1 = radial_friedrichs_eigs(1.0, lambda r: 200.0 if r < 0.5 else 0.0, N=200)
    _, _, r_free_15 = radial_friedrichs_eigs(15.0, lambda r: 0.0, N=200)
    _, _, r_step_15 = radial_friedrichs_eigs(15.0, lambda r: 200.0 if r < 0.5 else 0.0, N=200)
    assert r_step_1 > 3.5 and r_step_1 > r_free_1
    assert r_step_15 < 1.5 and r_step_15 >= r_free_15 - 1e-9
    _, _, r_step_15_strong = radial_friedrichs_eigs(15.0, lambda r: 20000.0 if r < 0.9 else 0.0, N=250)
    assert r_step_15_strong > 3.2 and r_step_15_strong > r_free_15
    print(f"  2c. Non-uniformity check: fixed (a=0.5,M=200) gives R={r_step_1:.4f} at nu=1 (>3.5), "
          f"collapses to R={r_step_15:.4f} at nu=15 (<1.5); (a=0.9,M=20000) reaches R={r_step_15_strong:.4f} [PASS]")


def scan_theorem3_negative_controls():
    print("\n=== BOUNDARY 3: Theorem 3 Rational Endpoint Reversal & Negative Controls ===")
    # Negative test: wrong endpoint z1_bad = 25.42 flips sign of P(x)
    _, p_good = exact_fraction_poly_nu20(Fraction(2541714081, 10**8), J=80)
    _, p_bad = exact_fraction_poly_nu20(Fraction(2542000000, 10**8), J=80)
    assert p_good > 0 and p_bad < 0
    print(f"  3a. Endpoint reversal negative test: P(z1_lo)={float(p_good):+.3e} > 0, P(25.42)={float(p_bad):+.3e} < 0 [PASS]")

    # Opposite linear slope V = c*r at nu=20 gives R'(0) < 0 (FD check)
    N = 400
    h = 1.0 / N
    ri = np.linspace(h, 1.0 - h, N - 1)
    q = 20.0**2 - 0.25
    A0 = np.diag(2.0 / h**2 + q / ri**2) + np.diag(np.full(N - 2, -1.0 / h**2), 1) + np.diag(np.full(N - 2, -1.0 / h**2), -1)
    e0 = np.linalg.eigvalsh(A0)[:2]
    er = np.linalg.eigvalsh(A0 + np.diag(5.0 * ri))[:2]
    assert er[1] / er[0] < e0[1] / e0[0]
    print(f"  3b. Opposite slope V=5r at nu=20: R(5r)={er[1]/er[0]:.6f} < R(0)={e0[1]/e0[0]:.6f} [PASS]")


if __name__ == "__main__":
    scan_theorem1_boundaries()
    scan_theorem2_transition()
    scan_theorem3_negative_controls()
    print("\nALL_BOUNDARY_SCANS_PASSED")
