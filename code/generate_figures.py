"""Generate publication-quality figures for the subinterval supremum & Bessel transition paper.

Zero scipy/sympy dependencies; uses numpy, mpmath, and matplotlib.
Outputs both PDF and 300-DPI PNG into ../figures/.
"""
import os
import sys
from pathlib import Path
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import math
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import mpmath as mp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from verify_bessel_supremum import mp_subinterval_bessel_F, radial_friedrichs_eigs

mp.mp.dps = 50
FIG_DIR = Path(__file__).resolve().parent.parent / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)


def set_style():
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 10,
        "axes.labelsize": 10.5,
        "axes.titlesize": 11,
        "legend.fontsize": 8.8,
        "xtick.labelsize": 9.2,
        "ytick.labelsize": 9.2,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.dpi": 150,
    })


def make_fig1():
    """Figure 1: Subinterval free ratio F(a) and sharp nu=1/2 supremum phase transition."""
    set_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.3), constrained_layout=True)

    # Left panel: F(a) for nu in {0, 0.25, 0.5, 1.0, 2.0}
    a_vals = np.linspace(0.03, 0.96, 28)
    specs = [
        (0.0, r"$\nu = 0$ ($q = -1/4$)", "#1f77b4", "-"),
        (0.25, r"$\nu = 1/4$ ($q = -3/16$)", "#2ca02c", "--"),
        (0.5, r"$\nu = 1/2$ ($q = 0$, critical)", "#d62728", "-."),
        (1.0, r"$\nu = 1$ ($q = 3/4$)", "#ff7f0e", "-"),
        (2.0, r"$\nu = 2$ ($q = 15/4$)", "#9467bd", ":"),
    ]
    for nu, label, color, ls in specs:
        y = [4.0 if abs(nu - 0.5) < 1e-12 else mp_subinterval_bessel_F(nu, float(a)) for a in a_vals]
        ax1.plot(a_vals, y, color=color, linestyle=ls, linewidth=2.0, label=label)

    ax1.set_xlim(0.0, 1.0)
    ax1.set_ylim(2.55, 5.15)
    ax1.set_xlabel(r"Inner cutoff $a \in (0, 1)$")
    ax1.set_ylabel(r"Free subinterval ratio $F(a) = R([a, 1], q/r^2)$")
    ax1.set_title(r"(a) Subinterval monotonicity flips at $\nu = 1/2$")
    ax1.grid(True, alpha=0.25, linewidth=0.6)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.92)

    # Right panel: sup R(nu, V) vs R(nu, 0) and finite inner barrier across nu in [0, 3.5]
    nu_grid = np.linspace(0.0, 3.5, 36)
    r_free = []
    r_sup = []
    for nu in nu_grid:
        z1 = float(mp.besseljzero(float(nu), 1))
        z2 = float(mp.besseljzero(float(nu), 2))
        rf = (z2 / z1) ** 2
        r_free.append(rf)
        r_sup.append(max(4.0, rf))

    nu_step = np.linspace(0.0, 3.5, 19)
    r_step = [radial_friedrichs_eigs(float(nu), lambda r: 4000.0 if r < 0.7 else 0.0, N=200)[2] for nu in nu_step]

    ax2.plot(nu_grid, r_sup, color="#111111", linewidth=2.4, label=r"$\sup_{V \geq 0} R(\nu, V) = \max(4, (j_{\nu,2}/j_{\nu,1})^2)$")
    ax2.plot(nu_grid, r_free, color="#1f77b4", linestyle="--", linewidth=1.9, label=r"Free ratio $R(\nu, 0) = (j_{\nu,2}/j_{\nu,1})^2$")
    ax2.plot(nu_step, r_step, color="#ff7f0e", linestyle="-.", linewidth=1.8, marker="o", markersize=3.5,
             label=r"Inner step $V = 4000\,\mathbf{1}_{(0, 0.7)}$")
    ax2.axvline(0.5, color="#d62728", linestyle=":", linewidth=1.4)
    ax2.text(0.55, 5.10, r"$\nu = 1/2$" "\ntransition", color="#d62728", fontsize=8.8, va="top")

    ax2.set_xlim(0.0, 3.5)
    ax2.set_ylim(2.1, 5.45)
    ax2.set_xlabel(r"Bessel order $\nu$")
    ax2.set_ylabel(r"Eigenvalue ratio $R = \lambda_2 / \lambda_1$")
    ax2.set_title(r"(b) Sharp supremum phase transition at $\nu = 1/2$")
    ax2.grid(True, alpha=0.25, linewidth=0.6)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.92)

    for ext in ("pdf", "png"):
        fig.savefig(FIG_DIR / f"fig1_bessel_transition.{ext}", dpi=300 if ext == "png" else None)
    plt.close(fig)


def make_fig2():
    """Figure 2: Wronskian monotonicity / signed density D < 0 and nu=20 counterexample."""
    set_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.3), constrained_layout=True)

    # Left panel: Solve -u'' + Q u = lam u on [0, 1] for Q(x) = -6 exp(-25(x-0.5)^2)
    N = 300
    h = 1.0 / N
    x = np.linspace(h, 1.0 - h, N - 1)
    pot = -6.0 * np.exp(-25.0 * (x - 0.5) ** 2)
    M = np.diag(2.0 / h**2 + pot) + np.diag(np.full(N - 2, -1.0 / h**2), 1) + np.diag(np.full(N - 2, -1.0 / h**2), -1)
    vals, vecs = np.linalg.eigh(M)
    R = float(vals[1] / vals[0])
    u = vecs[:, 0]
    v = vecs[:, 1]
    if u[0] < 0:
        u = -u
    if v[0] < 0:
        v = -v
    u /= math.sqrt(float(np.sum(u * u)) * h)
    v /= math.sqrt(float(np.sum(v * v)) * h)
    f = v / u
    D = v**2 - R * u**2

    ax1_r = ax1.twinx()
    l1 = ax1.plot(x, f, color="#1f77b4", linewidth=2.0, label=r"$f(x) = v(x)/u(x)$ (left axis)")
    ax1.axhline(math.sqrt(R), color="#1f77b4", linestyle=":", linewidth=1.2)
    ax1.axhline(-math.sqrt(R), color="#1f77b4", linestyle=":", linewidth=1.2)
    l2 = ax1_r.plot(x, D, color="#d62728", linestyle="--", linewidth=1.9, label=r"$D(x) = v^2 - R u^2 < 0$ (right axis)")
    ax1_r.fill_between(x, D, 0.0, color="#d62728", alpha=0.18)
    ax1_r.axhline(0.0, color="#444444", linewidth=0.8)

    ax1.set_xlim(0.0, 1.0)
    ax1.set_ylim(-2.9, 2.9)
    ax1_r.set_ylim(-14.0, 2.2)
    ax1.set_xlabel(r"Coordinate $x \in [0, 1]$")
    ax1.set_ylabel(r"Ratio $f(x) = v(x)/u(x)$", color="#1f77b4")
    ax1_r.set_ylabel(r"Feynman-Hellmann density $D(x)$", color="#d62728")
    ax1.set_title(r"(a) Strictly decreasing $v/u$ forces $D < 0$")
    ax1.spines["top"].set_visible(False)
    ax1_r.spines["top"].set_visible(False)
    lines = l1 + l2
    labels = [ln.get_label() for ln in lines]
    ax1.legend(lines, labels, loc="upper right", frameon=True, framealpha=0.94, fontsize=8.3)
    ax1.text(0.10, math.sqrt(R) + 0.14, r"$+\sqrt{R}$", color="#1f77b4", fontsize=8.8)
    ax1.text(0.10, -math.sqrt(R) - 0.30, r"$-\sqrt{R}$", color="#1f77b4", fontsize=8.8)

    # Right panel: nu = 20 counterexample R(20, c(1-r)) - R(20, 0) vs R(20, cr) - R(20, 0)
    N2 = 400
    h2 = 1.0 / N2
    ri = np.linspace(h2, 1.0 - h2, N2 - 1)
    q20 = 20.0**2 - 0.25
    A20 = np.diag(2.0 / h2**2 + q20 / ri**2) + np.diag(np.full(N2 - 2, -1.0 / h2**2), 1) + np.diag(np.full(N2 - 2, -1.0 / h2**2), -1)
    e0 = np.linalg.eigvalsh(A20)[:2]
    r0 = float(e0[1] / e0[0])

    cs = np.linspace(0.0, 12.0, 25)
    cs_inc = np.linspace(0.0, 1.35, 10)
    dr_dec = []
    for c in cs:
        ed = np.linalg.eigvalsh(A20 + np.diag(c * (1.0 - ri)))[:2]
        dr_dec.append((ed[1] / ed[0] - r0) * 1e4)
    dr_inc = []
    for c in cs_inc:
        ei = np.linalg.eigvalsh(A20 + np.diag(c * ri))[:2]
        dr_inc.append((ei[1] / ei[0] - r0) * 1e4)

    # Exact linear tangent slope at c=0: R'(0) * 1e4 = 0.30570 per unit c
    tangent_dec = 0.305697 * cs
    ax2.plot(cs, dr_dec, color="#2ca02c", linewidth=2.2, label=r"$V_c(r) = c(1-r)$ (concave decreasing)")
    ax2.plot(cs, tangent_dec, color="#111111", linestyle=":", linewidth=1.4, label=r"Tangent $R'(0)\,c$ ($R'(0) \approx +3.057\times 10^{-5}$)")
    ax2.plot(cs_inc, dr_inc, color="#ff7f0e", linestyle="--", linewidth=2.0, label=r"$V_c(r) = cr$ (opposite slope)")
    ax2.axhline(0.0, color="#444444", linewidth=0.9)
    ax2.fill_between(cs, 0.0, dr_dec, color="#2ca02c", alpha=0.16)

    ax2.set_xlim(0.0, 12.0)
    ax2.set_ylim(-8.5, 4.5)
    ax2.set_xlabel(r"Potential amplitude $c$")
    ax2.set_ylabel(r"$(R(20, V_c) - R(20, 0)) \times 10^4$")
    ax2.set_title(r"(b) Certified $\nu = 20$ violation for $V_c(r) = c(1-r)$")
    ax2.grid(True, alpha=0.25, linewidth=0.6)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.94, fontsize=8.4)

    for ext in ("pdf", "png"):
        fig.savefig(FIG_DIR / f"fig2_wronskian_and_nu20.{ext}", dpi=300 if ext == "png" else None)
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print("FIGURES_GENERATED_OK")
