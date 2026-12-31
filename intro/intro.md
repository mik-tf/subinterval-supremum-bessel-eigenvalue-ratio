---
title: "Squeezing waves into subintervals: why Bessel order one-half splits eigenvalue ratios"
description: "A plain-language introduction to the paper: nonnegative barriers on an interval can at most achieve the free subinterval eigenvalue ratio, creating a sharp phase transition at Bessel order one-half."
author: "Michaël Perreault"
date: "2026-12-31"
format: "article"
mainfont: "Latin Modern Roman"
mainfontoptions: "SmallCapsFont=Latin Modern Roman Caps"
sansfont: "Latin Modern Sans"
monofont: "Latin Modern Mono"
greekfont: "cmunrm.otf"
greekfontoptions: "BoldFont=cmunbx.otf,ItalicFont=cmunti.otf,BoldItalicFont=cmunbi.otf"
toc: false
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header-includes:
  - \usepackage{float}
  - \floatplacement{figure}{H}
header_title: "Squeezing waves into subintervals"
---

**Abstract.** A vibrating string or one-dimensional quantum particle has a sequence of pure standing tones, and the ratio between its second energy level and its first cannot exceed $4$ when the background potential is nonnegative. What happens when the background potential is allowed to dip negative, or when the particle moves in a radial inverse-square field? This introduction explains a general subinterval principle: adding any nonnegative barrier potential can push the eigenvalue ratio at most as high as the largest ratio already present on some subinterval of the original problem. Applied to the radial Bessel problem, this principle uncovers a sharp transition at Bessel order one-half: below one-half the free particle wins uniquely, above one-half an inner barrier pushes the ratio up to $4$ without ever attaining it, and at high order even concave decreasing barriers can beat the free ratio. It accompanies a research paper that contains the complete proofs.

**Keywords.** Schrödinger operators; eigenvalue ratios; Bessel functions; subinterval principle; phase transition.

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25837521](https://doi.org/10.5281/zenodo.25837521). This text is licensed under CC BY 4.0.*

# The ratio of two tones {#sec.tones}

Clamp a uniform violin string at both ends. Its fundamental pitch has frequency proportional to $1$, and its first overtone has frequency proportional to $2$. Because quantum energies and squared frequencies scale with the square of the wave number, the ratio of the second eigenvalue to the first is $2^2 / 1^2 = 4$.

Now add a repulsive potential energy $V(x) \ge 0$ along the string. In quantum mechanics, $V(x)$ pushes both the ground-state energy $\lambda_1$ and the second energy $\lambda_2$ upward, yet a classic theorem of Mark Ashbaugh and Rafael Benguria [AB87; AB92] shows that the ratio $\lambda_2 / \lambda_1$ never climbs above $4$. In fact, $4$ is achieved only when $V$ is identically zero.

What changes if the string already sits inside a fixed background potential $Q(x)$ that has an attractive well where $Q(x) < 0$, while keeping the lowest energy positive ($\lambda_1 > 0$)? In that setting, the unperturbed ratio $\lambda_2 / \lambda_1$ can easily exceed $4$, because the attractive well lowers the ground state more strongly than the excited mode. One can then ask: *how high can adding a nonnegative wall $V(x) \ge 0$ push the ratio?*

# The subinterval supremum principle {#sec.subinterval}

The accompanying paper proves a clean answer that requires no symmetry, convexity, or sign hypothesis on $Q$: **every nonnegative perturbation yields a ratio at most the supremum of the unperturbed ratio over subintervals of the original interval, and walls can approximate any subinterval ratio arbitrarily closely**.

The intuition behind the lower bound is physical. If a subinterval $J$ carries a large unperturbed ratio, raising a steep continuous barrier $V(x) = M\,\mathrm{dist}(x, J)^2$ outside $J$ traps both low-lying modes inside $J$ and reproduces $R(J, Q)$ as $M \to \infty$. The surprise is the reverse inequality: *no clever shape of $V \ge 0$ can beat the best pure subinterval*.

The proof works by maximizing the ratio $R([a, b], Q + tV)$ jointly over all subintervals $[a, b]$ and coupling strengths $t \in [0, 1]$. At an optimal subinterval, moving either endpoint inward cannot raise the ratio, which traps the boundary values of the ratio $v/u$ of the second mode to the ground state inside $[-\sqrt{R}, \sqrt{R}]$. Because a classical Wronskian calculation shows that $v/u$ strictly decreases across the entire interval, the density $D(x) = v(x)^2 - R u(x)^2$ stays strictly negative everywhere inside $(a, b)$. By the Feynman-Hellmann derivative, increasing $t$ would therefore decrease the ratio, ruling out any maximum with $t > 0$ above the subinterval envelope.

![Left: subinterval free ratio $F(a)$ across $a \in (0, 1)$ for five Bessel orders, flipping from strictly decreasing below $\nu = 1/2$ to strictly increasing above $\nu = 1/2$. Right: sharp supremum $\max(4, j_{\nu, 2}^2 / j_{\nu, 1}^2)$ compared with the free ratio and a finite inner step.](../figures/fig1_bessel_transition.png){width=92%}

<!-- audio-description
Figure 1 has two side-by-side panels. Left panel (a): subinterval free ratio F(a) plotted against inner cutoff a in (0, 1) for five curves: nu = 0 (solid blue, decreasing), nu = 1/4 (dashed green, decreasing), nu = 1/2 (dash-dot red horizontal line at y = 4), nu = 1 (solid orange, increasing), and nu = 2 (dotted purple, increasing). Right panel (b): eigenvalue ratio R plotted against Bessel order nu from 0 to 3.5, with a vertical dotted red line at nu = 1/2. The black solid supremum curve follows the free ratio down to 4 at nu = 1/2 and stays at 4 thereafter, while an orange inner-step curve beats the free ratio for nu > 1/2.
-->

Figure 1 previews the two regimes established by the radial analysis: the subinterval ratio curves cross over at the horizontal line $4$, separating the domain-attained regime from the barrier-driven regime.

# A sharp transition at Bessel order one-half {#sec.bessel}

Applying the subinterval principle to the singular radial Bessel operator on $(0, 1)$,
$$-u''(r) + \frac{\nu^2 - 1/4}{r^2} u(r) + V(r) u(r) = \lambda u(r),$$
reveals a sharp phase transition at $\nu = 1/2$ (Figure 1). At $\nu = 1/2$, the inverse-square coefficient vanishes and every subinterval has free ratio $4$.

- **Below one-half ($0 \le \nu \le 1/2$):** The inverse-square potential is attractive (or zero), so the free ratio $R(\nu, 0) = j_{\nu, 2}^2 / j_{\nu, 1}^2 \ge 4$ exceeds the short-interval value $4$. A virial scaling identity shows that cutting off $(0, 1)$ to $(a, 1)$ strictly lowers the ratio for $\nu < 1/2$. Therefore the free problem ($V = 0$ almost everywhere) is the unique global maximizer.
- **Above one-half ($\nu > 1/2$):** The centrifugal barrier $(\nu^2 - 1/4)/r^2$ is repulsive and decreases outward, so cutting off the high-potential core $(0, a)$ strictly raises the ratio from $R(\nu, 0) < 4$ toward $4$ as $a \to 1^-$. Raising a tall inner step $M \mathbf{1}_{(0, a)}$ first pushes the ratio toward $F(a)$ as $M \to \infty$ and then toward $4$ as $a \to 1^-$, yet $4$ itself is never attained by any locally integrable potential $V \ge 0$.

These two cases match smoothly at the boundary $\nu = 1/2$, where the centrifugal term vanishes and every nonnegative wall gives a ratio at most $4$.

# Why concave barriers can still beat the free ratio {#sec.concave}

Since pushing the particle outward with an inner wall raises the ratio when $\nu > 1/2$, one might guess that a concave decreasing barrier $V_c(r) = c(1 - r)$ (which pushes from the origin inward without creating an inner wall) can never beat $R(\nu, 0)$. For small Bessel orders this guess succeeds. At $\nu = 20$, however, the centrifugal core keeps the ground state concentrated further toward $r = 1$ than the second mode's inner lobe. As a result, turning on $V_c(r) = c(1 - r)$ raises the ground-state energy less strongly relative to the second level than expected, producing a strictly positive initial slope $R'(0) > 0$. Exact rational arithmetic and a zero-libm fixed-point interval certifier confirm this refutation without relying on floating-point approximations.

# Scope {#sec.scope}

The theorems cover continuous backgrounds $Q$ with $\lambda_1(I, Q) > 0$ on compact intervals and Friedrichs realizations of the radial Bessel operator on $(0, 1)$ for $V \in L^1_{\mathrm{loc}}([0, 1))$, $V \ge 0$. Effective lower bounds on the perturbation amplitude $c$ beyond the small-$c$ regime at $\nu = 20$ and potentials outside $L^1_{\mathrm{loc}}([0, 1))$ lie outside the scope of the theorems proved in the paper.

# How the work is checked {#sec.check}

All proofs are written out in full in the accompanying research paper. The core structural lemmas and variational assembly steps are formalized in Lean 4 (`lean/`) with zero `sorry`, standard axioms only, and independent verification against the compact statement file (`lean/Challenge.lean`). In `code/`, a zero-libm C99 fixed-point interval certifier (`-O0 == -O2 == UBSan`, zero FMA instructions, four sabotage tests) and exact rational `Fraction` plus 30-digit `mpmath` and NumPy scripts independently verify the $\nu = 20$ refutation, the monotonicity reversal across $\nu = 1/2$, and all boundary hypotheses.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Mark S. Ashbaugh and Rafael D. Benguria, whose sharp one-dimensional eigenvalue ratio bound in *A sharp bound for the ratio of the first two eigenvalues of Dirichlet Laplacians and extensions*, Ann. of Math. [AB92], led us to the subinterval comparison and Bessel threshold results on which the paper is built.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), Grok (xAI), ChatGPT (OpenAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for drafting, figures and checks.

# Read the research paper {#sec.read .unnumbered}

*Universal Subinterval Supremum Principle for One-Dimensional Schrödinger Eigenvalue Ratios and the Sharp Bessel Order Transition*, Michaël Perreault. Research paper, version 1.0, 2026-12-30 (in the same archive as this text). It contains the full statements, proofs, Lean 4 formalization, C99 interval certifier, verification scripts, and figures.

# References {#sec.refs .unnumbered}

- **[AB87]** M. S. Ashbaugh, R. D. Benguria, *Best constant for the ratio of the first two eigenvalues of one-dimensional Schrödinger operators with positive potentials*, Proc. Amer. Math. Soc. **99** (1987), no. 3, 598-599, doi:10.1090/S0002-9939-1987-0875408-4.
- **[AB89]** M. S. Ashbaugh, R. D. Benguria, *Optimal lower bound for the gap between the first two eigenvalues of one-dimensional Schrödinger operators with symmetric single-well potentials*, Proc. Amer. Math. Soc. **105** (1989), no. 2, 419-424, doi:10.1090/S0002-9939-1989-0942630-X.
- **[AB92]** M. S. Ashbaugh, R. D. Benguria, *A sharp bound for the ratio of the first two eigenvalues of Dirichlet Laplacians and extensions*, Ann. of Math. (2) **135** (1992), no. 3, 601-628, doi:10.2307/2946578.
- **[BL06]** R. D. Benguria, H. Linde, *A second eigenvalue bound for the Dirichlet Schrödinger operator*, Comm. Math. Phys. **267** (2006), no. 3, 741-755, doi:10.1007/s00220-006-0041-1, arXiv:math-ph/0511032.
- **[Wat44]** G. N. Watson, *A Treatise on the Theory of Bessel Functions*, 2nd ed., Cambridge Univ. Press, 1944.
