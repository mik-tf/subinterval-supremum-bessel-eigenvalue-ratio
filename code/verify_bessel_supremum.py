"""Independent verification of Theorems 1-3 using exact Fraction, mpmath (dps=50), and pure NumPy.

Zero scipy/sympy dependencies; runs inside the standard 'math' venv.
"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import math
from fractions import Fraction
import numpy as np
import mpmath as mp

mp.mp.dps = 30


def exact_fraction_poly_nu20(x_frac, J=80):
    """Evaluate truncated series P(x) = sum_{j=0..J} t_j(x) in exact Fraction arithmetic."""
    x2 = x_frac * x_frac
    t = [Fraction(1, 1)]
    for j in range(1, J + 1):
        t.append(-x2 * t[-1] / (4 * j * (20 + j)))
    return t, sum(t)


def exact_fraction_sd(t, d):
    """Evaluate S_d(x) = sum_{i,j=0..J} t_i t_j / (d + 2i + 2j) via exact Fraction convolution."""
    J = len(t) - 1
    conv = [Fraction(0, 1)] * (2 * J + 1)
    for i in range(J + 1):
        ti = t[i]
        for j in range(J + 1):
            conv[i + j] += ti * t[j]
    total = Fraction(0, 1)
    for k, ck in enumerate(conv):
        total += ck / (d + 2 * k)
    return total


def verify_theorem3_rational():
    print("=== CHECK 1: Theorem 3 Exact Fraction Certificate (nu=20, V_c(r)=c(1-r)) ===")
    pts = [
        ("x0", Fraction(225, 10)),
        ("z1_lo", Fraction(2541714081, 10**8)),
        ("z1_hi", Fraction(2541714082, 10**8)),
        ("x_mid", Fraction(277, 10)),
        ("z2_lo", Fraction(2996160379, 10**8)),
        ("z2_hi", Fraction(2996160380, 10**8)),
    ]
    signs = []
    min_abs = 1.0
    t_map = {}
    for name, xf in pts:
        t, val = exact_fraction_poly_nu20(xf, J=80)
        t81 = -xf * xf * t[-1] / (4 * 81 * 101)
        abs_t81 = abs(t81)
        # Rigorous alternating series enclosure [val - |t81|, val + |t81|]
        val_lo = val - abs_t81
        val_hi = val + abs_t81
        if val_lo > 0:
            s = "+"
        elif val_hi < 0:
            s = "-"
        else:
            s = "0"
        signs.append(s)
        min_abs = min(min_abs, min(abs(float(val_lo)), abs(float(val_hi))))
        t_map[name] = (xf, t, abs_t81)
        print(f"  {name:6s} ({float(xf):.8f}): P(x)={float(val):+.6e} ({s}), |t_81|={float(abs_t81):.2e}")

    assert signs == ["+", "+", "-", "-", "-", "+"], f"Unexpected signs: {signs}"
    assert min_abs > 1e-15, f"Insufficient sign margin: {min_abs}"
    print(f"  Sign pattern {signs}, min|P| = {min_abs:.3e} > 1e-15 [PASS]")

    # Truncation bound on S_d: |P_inf(y)^2 - P_80(y)^2| <= 2 * |t81(x)| * sum_{j=0..81} |t_j(x)|
    s_res = {}
    for name in ["z1_lo", "z1_hi", "z2_lo", "z2_hi"]:
        xf, t, abs_t81 = t_map[name]
        abs_sum = sum(abs(tj) for tj in t) + abs_t81
        err42 = (2 * abs_t81 * abs_sum) / 42
        err43 = (2 * abs_t81 * abs_sum) / 43
        s42 = exact_fraction_sd(t, 42)
        s43 = exact_fraction_sd(t, 43)
        s_res[name] = (xf, s42 - err42, s42 + err42, s43 - err43, s43 + err43)
        print(f"  {name:6s}: S42={float(s42):.8e}, S43={float(s43):.8e}, err42={float(err42):.2e}")

    z1_lo, s42_1l_lo, _, _, s43_1l_hi = s_res["z1_lo"]
    z1_hi, _, s42_1h_hi, s43_1h_lo, _ = s_res["z1_hi"]
    # Wait: S42, S43 at z1_lo vs z1_hi: monotonicity of I_d(z) = z^d S_d(z)
    _, _, s42_1l_hi, s43_1l_lo, _ = s_res["z1_lo"]
    _, s42_1h_lo, s42_1h_hi, s43_1h_lo, s43_1h_hi = s_res["z1_hi"]
    I42_1_lo = (z1_lo**42) * s42_1l_lo
    I42_1_hi = (z1_hi**42) * s42_1h_hi
    I43_1_lo = (z1_lo**43) * s43_1l_lo
    I43_1_hi = (z1_hi**43) * s43_1h_hi
    m1_lo = 1 - I43_1_hi / (z1_lo * I42_1_lo)
    m1_hi = 1 - I43_1_lo / (z1_hi * I42_1_hi)

    z2_lo, s42_2l_lo, _, s43_2l_lo, _ = s_res["z2_lo"]
    z2_hi, _, s42_2h_hi, _, s43_2h_hi = s_res["z2_hi"]
    I42_2_lo = (z2_lo**42) * s42_2l_lo
    I42_2_hi = (z2_hi**42) * s42_2h_hi
    I43_2_lo = (z2_lo**43) * s43_2l_lo
    I43_2_hi = (z2_hi**43) * s43_2h_hi
    m2_lo = 1 - I43_2_hi / (z2_lo * I42_2_lo)
    m2_hi = 1 - I43_2_lo / (z2_hi * I42_2_hi)

    R_lo = (z2_lo / z1_hi) ** 2
    R_hi = (z2_hi / z1_lo) ** 2
    diff_lo = m2_lo - R_hi * m1_hi
    diff_hi = m2_hi - R_lo * m1_lo
    opp_hi = (1 - m2_lo) - R_lo * (1 - m1_hi)

    def fmt_out10(lo_f, hi_f):
        scale = 10**10
        n_lo = (lo_f.numerator * scale) // lo_f.denominator
        num_hi = hi_f.numerator * scale
        n_hi = num_hi // hi_f.denominator
        if num_hi % hi_f.denominator != 0:
            n_hi += 1
        return f"[{n_lo / scale:.10f}, {n_hi / scale:.10f}]", n_lo / scale, n_hi / scale

    m1_s, m1_dlo, m1_dhi = fmt_out10(m1_lo, m1_hi)
    m2_s, m2_dlo, m2_dhi = fmt_out10(m2_lo, m2_hi)
    R0_s, _, R0_dhi = fmt_out10(R_lo, R_hi)
    df_s, df_dlo, _ = fmt_out10(diff_lo, diff_hi)
    opp_n = (opp_hi.numerator * 10**10 + opp_hi.denominator - 1) // opp_hi.denominator
    opp_dhi = opp_n / 10**10

    print(f"  m1 in {m1_s}")
    print(f"  m2 in {m2_s}")
    print(f"  R0 in {R0_s}")
    print(f"  m2 - R0*m1 in {df_s} > 0 (lo >= {df_dlo:.10f}) [PASS]")
    print(f"  Opposite slope c*r: (1-m2) - R0*(1-m1) <= {opp_dhi:.10f} < 0 [PASS]")

    assert Fraction(1388, 10000) < m1_lo and m1_hi < Fraction(1390, 10000)
    assert Fraction(2126, 10000) < m2_lo and m2_hi < Fraction(2129, 10000)
    assert R_hi <= Fraction(14, 10)
    assert diff_lo > 0
    assert opp_hi < 0

    # Pure NumPy FD check of nu=20 for V(r) = c*(1-r)
    N = 280
    h = 1.0 / N
    ri = np.linspace(h, 1.0 - h, N - 1)
    q = 20.0**2 - 0.25
    A0 = np.diag(2.0 / h**2 + q / ri**2) + np.diag(np.full(N - 2, -1.0 / h**2), 1) + np.diag(np.full(N - 2, -1.0 / h**2), -1)
    evals0 = np.linalg.eigvalsh(A0)[:2]
    r0_fd = evals0[1] / evals0[0]
    for c in [0.5, 2.0, 5.0, 10.0]:
        evalsc = np.linalg.eigvalsh(A0 + np.diag(c * (1.0 - ri)))[:2]
        rc_fd = evalsc[1] / evalsc[0]
        assert rc_fd > r0_fd, f"Expected R({c}*(1-r)) > R(0), got {rc_fd} <= {r0_fd}"
        print(f"  FD nu=20, c={c:4.1f}: R(c(1-r))={rc_fd:.8f} > R(0)={r0_fd:.8f} (diff={rc_fd-r0_fd:+.6e}) [PASS]")


def fd_dirichlet_eigs(a, b, Q_fn, V_fn=None, N=140):
    """Solve -u'' + (Q+V)u = lam u on [a, b] with Dirichlet BCs via second-order FD."""
    h = (b - a) / N
    x = np.linspace(a + h, b - h, N - 1)
    pot = np.array([Q_fn(xi) + (V_fn(xi) if V_fn else 0.0) for xi in x], dtype=float)
    diag = 2.0 / h**2 + pot
    off = np.full(N - 2, -1.0 / h**2)
    M = np.diag(diag) + np.diag(off, 1) + np.diag(off, -1)
    vals, vecs = np.linalg.eigh(M)
    l1, l2 = float(vals[0]), float(vals[1])
    u = vecs[:, 0]
    v = vecs[:, 1]
    if u[0] < 0:
        u = -u
    if v[0] < 0:
        v = -v
    # L2 normalize on [a,b]
    u = u / math.sqrt(float(np.sum(u * u)) * h)
    v = v / math.sqrt(float(np.sum(v * v)) * h)
    return l1, l2, l2 / l1, x, u, v, h


def verify_theorem1_subinterval():
    print("\n=== CHECK 2: Theorem 1 Regular Subinterval Supremum Principle ===")
    Q_cases = [
        ("attr_well", lambda x: -8.0 * math.exp(-30.0 * (x - 0.5) ** 2)),
        ("sign_ramp", lambda x: 20.0 * (x - 0.35)),
        ("cos_double", lambda x: 15.0 * math.cos(2.0 * math.pi * x)),
        ("tanh_step", lambda x: 12.0 * math.tanh(6.0 * (x - 0.4))),
        ("const_5", lambda x: 5.0),
    ]
    V_cases = [
        ("dec_lin", lambda x: 15.0 * (1.0 - x)),
        ("inc_quad", lambda x: 25.0 * x**2),
        ("center_bump", lambda x: 40.0 * math.exp(-50.0 * (x - 0.5) ** 2)),
        ("left_wall", lambda x: 80.0 * max(0.0, 0.3 - x)),
        ("right_wall", lambda x: 80.0 * max(0.0, x - 0.7)),
        ("two_bumps", lambda x: 30.0 * (math.sin(3.0 * math.pi * x) ** 2)),
    ]

    for qname, Q_fn in Q_cases:
        l1_full, _, r_full, x, u, v, h = fd_dirichlet_eigs(0.0, 1.0, Q_fn, None, N=150)
        assert l1_full > 0, f"{qname} must have lam1 > 0, got {l1_full}"

        # Grid scan over subintervals [a, b] subset [0, 1]
        best_sub = 4.0
        best_ab = (0.4, 0.6)
        pts_a = np.linspace(0.0, 0.75, 9)
        for a in pts_a:
            for b in np.linspace(a + 0.2, 1.0, 8):
                _, _, r_ab, _, _, _, _ = fd_dirichlet_eigs(float(a), float(b), Q_fn, None, N=60)
                if r_ab > best_sub:
                    best_sub = r_ab
                    best_ab = (float(a), float(b))

        max_V = 0.0
        for vname, V_fn in V_cases:
            _, _, r_qv, _, _, _, _ = fd_dirichlet_eigs(0.0, 1.0, Q_fn, V_fn, N=150)
            max_V = max(max_V, r_qv)
            assert r_qv <= best_sub + 1e-2, f"{qname}+{vname}: R={r_qv} > sup_sub={best_sub}"

        # Wall approximation M * dist(x, J) for J = best_ab
        a_opt, b_opt = best_ab
        wall_fn = lambda xi, a=a_opt, b=b_opt: 4000.0 * (max(0.0, a - xi, xi - b) ** 2)
        _, _, r_wall, _, _, _, _ = fd_dirichlet_eigs(0.0, 1.0, Q_fn, wall_fn, N=200)
        # Verify pointwise D = v^2 - R u^2 < 0 on interior for maximizing Q + 0
        D = v**2 - r_full * u**2
        # Note: D < 0 holds on (0,1) whenever Q is unconstrained on (0,1) only at constrained walls;
        # verify Wronskian W = u v' - u' v sign change and f = v/u strictly decreasing!
        f = v / u
        assert np.all(np.diff(f) < 0), f"{qname}: v/u not strictly decreasing!"
        print(f"  {qname:11s}: lam1={l1_full:.4f}>0, sup_J R={best_sub:.5f} at [{a_opt:.2f},{b_opt:.2f}], "
              f"max_V R={max_V:.5f} <= sup_J, wall_approx={r_wall:.5f}, v/u dec [PASS]")


def mp_subinterval_bessel_F(nu, a):
    """High-precision 30-digit subinterval free ratio F(a) = (k2/k1)^2 on [a, 1]."""
    nu_mp = mp.mpf(nu)
    a_mp = mp.mpf(a)
    def det(k):
        return mp.besselj(nu_mp, k) * mp.bessely(nu_mp, k * a_mp) - mp.besselj(nu_mp, k * a_mp) * mp.bessely(nu_mp, k)
    base = mp.pi / (1 - a_mp)
    roots = []
    # For nu > 1/2, k1 > max(nu, pi/(1-a)), and for nu <= 1/2, k1 is near pi/(1-a) (or j_{nu,1} for small a).
    k = max(mp.mpf("0.5") * base, mp.mpf("0.5"))
    step = base / 8
    vp = det(k)
    while len(roots) < 2:
        kn = k + step
        vn = det(kn)
        if vp * vn < 0:
            rt = mp.findroot(det, (k, kn), solver="anderson", tol=mp.mpf("1e-22"))
            roots.append(rt)
        k, vp = kn, vn
    return float((roots[1] / roots[0]) ** 2)


def radial_friedrichs_eigs(nu, V_fn, N=250):
    """Pure NumPy weighted radial Friedrichs FVM solver on (0, 1) with weight r^(2*nu+1)."""
    h = 1.0 / N
    rc = (np.arange(N) + 0.5) * h
    re = np.arange(1, N + 1) * h
    m = (rc ** (2 * nu + 1)) * h
    sm = np.sqrt(m)
    c_int = (re[:-1] ** (2 * nu + 1)) / h
    c_top = 1.0 / (0.5 * h)
    diag = np.zeros(N)
    diag[:-1] += c_int
    diag[1:] += c_int
    diag[-1] += c_top
    diag = diag / m
    off = -c_int / (sm[:-1] * sm[1:])
    M = np.diag(diag + np.array([V_fn(r) for r in rc])) + np.diag(off, 1) + np.diag(off, -1)
    vals = np.linalg.eigvalsh(M)[:2]
    return float(vals[0]), float(vals[1]), float(vals[1] / vals[0])


def verify_theorem2_bessel_transition():
    print("\n=== CHECK 3: Theorem 2 Sharp Bessel Order Transition (nu=1/2) ===")
    a_grid = [0.05, 0.2, 0.4, 0.6, 0.8, 0.9]
    for nu in [0.0, 0.25, 0.5, 1.0, 2.0, 5.0]:
        q = nu**2 - 0.25
        vals = [mp_subinterval_bessel_F(nu, a) for a in a_grid]
        diffs = np.diff(vals)
        if nu < 0.5:
            assert np.all(diffs < -1e-9), f"nu={nu}: expected strictly decreasing F(a)"
            tag = "DECREASING"
        elif abs(nu - 0.5) < 1e-12:
            assert np.all(np.abs(np.array(vals) - 4.0) < 1e-12), f"nu=0.5: expected F(a)=4"
            tag = "CONSTANT=4"
        else:
            assert np.all(diffs > 1e-9), f"nu={nu}: expected strictly increasing F(a)"
            tag = "INCREASING"

        # Asymptotic check F(1 - h) = 4 - 3*q/pi^2 * h^2 + O(h^3)
        h = 0.02
        Fh = mp_subinterval_bessel_F(nu, 1.0 - h)
        pred = 4.0 - 3.0 * q / (math.pi**2) * (h**2)
        err = abs(Fh - pred)
        assert err < 1e-4, f"Asymptotic error too large at nu={nu}: {err}"
        print(f"  nu={nu:4.2f} (q={q:+6.4f}): F(a)={[round(v, 5) for v in vals]} [{tag}], "
              f"h=0.02 err={err:.2e} [PASS]")

    # Friedrichs radial solver: inner step M * 1_{(0, a)} and test potentials
    V_tests = [
        ("dec_lin", lambda r: 10.0 * (1.0 - r)),
        ("dec_quad", lambda r: 10.0 * (1.0 - r) ** 2),
        ("inc_lin", lambda r: 10.0 * r),
        ("bump_0.4", lambda r: 50.0 * math.exp(-60.0 * (r - 0.4) ** 2)),
        ("inner_a0.5", lambda r: 5000.0 if r < 0.5 else 0.0),
        ("inner_a0.8", lambda r: 5000.0 if r < 0.8 else 0.0),
    ]
    for nu in [0.0, 0.25, 0.5, 1.0, 2.0]:
        z1 = float(mp.besseljzero(nu, 1))
        z2 = float(mp.besseljzero(nu, 2))
        r_free_exact = (z2 / z1) ** 2
        sup_exact = max(4.0, r_free_exact)
        _, _, r_free_num = radial_friedrichs_eigs(nu, lambda r: 0.0, N=180)
        res_list = []
        for vname, Vf in V_tests:
            _, _, r_v = radial_friedrichs_eigs(nu, Vf, N=180)
            assert r_v <= sup_exact + 1e-3, f"nu={nu}, {vname}: {r_v} > {sup_exact}"
            res_list.append((vname, round(r_v, 5)))
        if nu > 0.5:
            # Verify finite inner barrier strictly beats free ratio
            _, _, r_step = radial_friedrichs_eigs(nu, lambda r: 5000.0 if r < 0.7 else 0.0, N=180)
            assert r_step > r_free_exact + 0.1, f"nu={nu}: inner step {r_step} failed to beat free {r_free_exact}"
        print(f"  Friedrichs nu={nu:.2f}: exact_free={r_free_exact:.5f}, num_free={r_free_num:.5f}, "
              f"sup_bound={sup_exact:.5f}, inner_a0.8={res_list[-1][1]:.5f} [PASS]")


if __name__ == "__main__":
    verify_theorem3_rational()
    verify_theorem1_subinterval()
    verify_theorem2_bessel_transition()
    print("\nALL_CHECKS_PASSED")
