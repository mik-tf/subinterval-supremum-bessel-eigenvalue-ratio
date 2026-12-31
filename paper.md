---
title: "Universal Subinterval Supremum Principle for One-Dimensional Schrödinger Eigenvalue Ratios and the Sharp Bessel Order Transition"
description: "Every regular one-dimensional Schrodinger potential with positive principal eigenvalue has nonnegative-perturbation eigenvalue-ratio supremum equal to the free subinterval supremum, yielding a sharp Friedrichs Bessel transition at nu = 1/2 and a certified counterexample at nu = 20."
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
header_title: "Subinterval supremum and Bessel transition"
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** Let $Q \in C(I)$ be a real-valued potential on a compact interval $I \subset \mathbb R$ with positive first Dirichlet eigenvalue $\lambda_1(I, Q) > 0$, and write $R(J, W) := \lambda_2(J, W) / \lambda_1(J, W)$ for the ratio of the first two Dirichlet eigenvalues on a nondegenerate compact subinterval $J \subseteq I$. Without sign or convexity assumptions on $Q$, we prove the universal subinterval supremum principle $\sup_{V \in C(I),\, V \ge 0} R(I, Q + V) = \sup_{J \subseteq I} R(J, Q) \ge 4$. The upper bound follows by maximizing $R([a, b], Q + tV)$ over subintervals $[a, b] \subseteq I$ and couplings $t \in [0, 1]$: endpoint variation coupled with strict monotonicity of the eigenfunction ratio $v/u$ forces the Feynman-Hellmann density $D = v^2 - R u^2$ to be strictly negative throughout $(a, b)$, excluding any interior $t > 0$ maximum above the free subinterval envelope. Applying this principle via two-sided regular exhaustion and a virial scaling identity to the Friedrichs closure of $-u'' + (\nu^2 - 1/4) r^{-2} u + V(r) u = \lambda u$ on $(0, 1)$ for $\nu \ge 0$ and $V \in L^1_{\mathrm{loc}}([0, 1))$, $V \ge 0$, we establish the sharp order transition $\sup_{V \ge 0} R(\nu, V) = \max(4, j_{\nu, 2}^2 / j_{\nu, 1}^2)$: for $0 \le \nu \le 1/2$ the supremum is uniquely attained by $V = 0$ a.e., whereas for $\nu > 1/2$ it equals $4$, is unattained, and is reached by inner barriers $M \mathbf{1}_{(0, a)}$ via the iterated limit $\lim_{a \to 1^-} \lim_{M \to \infty}$. Finally, we refute the conjecture that concave radially decreasing nonnegative perturbations stay below $R(\nu, 0)$ for all $\nu$: at $\nu = 20$, $V_c(r) = c(1 - r)$ yields $R'(0) > 0$, certified in exact rational and fixed-point interval arithmetic.

**Keywords.** Schrödinger operators, eigenvalue ratios, Ashbaugh-Benguria inequality, Bessel potentials, Friedrichs extension, subinterval supremum.

**MSC 2020.** 34L15 (primary); 34B24, 47E05, 81Q10 (secondary).

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25837521](https://doi.org/10.5281/zenodo.25837521). Research paper. The text is licensed under CC BY 4.0; the accompanying code is MIT-licensed.*

```{=latex}
\newtheorem{proposition}[theorem]{Proposition}
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Remark}
```

# Introduction {#sec.intro}

## The question {#sec.question}

Consider the one-dimensional Dirichlet Schrödinger eigenvalue problem
$$-u''(x) + W(x) u(x) = \lambda u(x), \qquad x \in (a, b), \qquad u(a) = u(b) = 0, \tag{1}$$
on a nondegenerate compact interval $J = [a, b] \subset \mathbb R$ with real continuous potential $W \in C(J)$. Let $\lambda_1(J, W) < \lambda_2(J, W) < \dots$ denote its simple discrete Dirichlet eigenvalues. Whenever $\lambda_1(J, W) > 0$, the first eigenvalue ratio is
$$R(J, W) := \frac{\lambda_2(J, W)}{\lambda_1(J, W)} > 1.$$
Ashbaugh and Benguria [AB87; AB92] proved that if $W \ge 0$ everywhere on $I$, then $R(I, W) \le 4$, with equality if and only if $W \equiv 0$. A complementary literature asks how adding a nonnegative perturbation $V \ge 0$ to a fixed background $Q \in C(I)$ can raise or lower $R(I, Q + V)$ when $Q$ itself is allowed to take negative values (provided only that the principal eigenvalue remains positive, $\lambda_1(I, Q) > 0$). In that attractive-background regime, $R(I, Q)$ can already exceed $4$, and a nonnegative potential $V$ concentrated outside a subinterval $J \subseteq I$ effectively compresses the low-lying eigenfunctions onto $J$, replacing $R(I, Q)$ by $R(J, Q)$.

Our first aim is to show that this subinterval wall-compression mechanism characterizes the exact sharp upper bound over all continuous nonnegative perturbations, with no convexity, monotonicity, or sign assumption on the background $Q$.

Our second aim is to resolve the singular radial Bessel problem on $(0, 1)$,
$$-u''(r) + \frac{q}{r^2} u(r) + V(r) u(r) = \lambda u(r), \qquad q := \nu^2 - \frac{1}{4}, \quad \nu \ge 0, \tag{2}$$
equipped with its Friedrichs self-adjoint realization on $L^2((0, 1))$ obtained by closing the quadratic form on $C_c^\infty((0, 1))$ for $V \in L^1_{\mathrm{loc}}([0, 1))$, $V \ge 0$. Up to the unitary transformation $\psi(r) = r^{-(\nu + 1/2)} u(r)$, (2) is the $s$-wave radial Schrödinger operator in effective dimension $2\nu + 2$ on the unit ball, and its free eigenvalues ($V \equiv 0$) are the squared positive zeros $j_{\nu, k}^2$ of the Bessel function $J_\nu$ [Wat44; OLBC10]. At $\nu = 1/2$, $q = 0$ and the free ratio equals $4$. For $0 \le \nu < 1/2$, the core potential $q/r^2$ is attractive ($q < 0$) and $R(\nu, 0) = j_{\nu, 2}^2 / j_{\nu, 1}^2 > 4$, so the nonnegativity hypothesis of Ashbaugh and Benguria fails on $(0, 1)$. For $\nu > 1/2$, $q > 0$ and $R(\nu, 0) < 4$, yet $Q(r) = q/r^2$ is decreasing toward $r = 1$, where subintervals $(a, 1)$ carry ratios strictly larger than $R(\nu, 0)$ and approaching $4$ as $a \to 1^-$. We prove that $\nu = 1/2$ is a sharp phase transition governing both the value of $\sup_{V \ge 0} R(\nu, V)$ and its attainability.

Finally, we settle an attractive candidate conjecture for radial perturbations. Because inner barriers raise $R(\nu, V)$ toward $4$ when $\nu > 1/2$, one might conjecture that every nonnegative, concave, radially decreasing potential $V$ (which puts its mass near the origin without creating an inner wall) satisfies $R(\nu, V) \le R(\nu, 0)$ for all $\nu \ge 0$, just as Ashbaugh-Benguria [AB92] and Benguria-Linde [BL06] established in related comparison settings. We prove that this all-order concave hypothesis is false: at $\nu = 20$ and $V_c(r) = c(1 - r)$, $R'(0) > 0$, certified rigorously in exact rational and zero-libm fixed-point interval arithmetic.

## Main results {#sec.results}

```{=latex}
\begin{theorem}[Regular subinterval supremum principle]\label{thm:subinterval}
```

Let $I = [a_0, b_0] \subset \mathbb R$ be a compact interval and let $Q \in C(I)$ be real-valued with $\lambda_1(I, Q) > 0$. Then
$$\sup_{V \in C(I),\, V \ge 0} R(I, Q + V) = \sup_{J \subseteq I} R(J, Q) \ge 4,$$
where the supremum on the right runs over all nondegenerate compact subintervals $J \subseteq I$.

```{=latex}
\end{theorem}
```

<!-- statement
id: thm.subinterval
label: PROVED
-->

In Theorem \ref{thm:subinterval}, the lower bound $\sup_{J \subseteq I} R(J, Q) \ge 4$ follows from the short-interval limit $R([x - h, x + h], Q) = 4 + O(h^2)$ as $h \to 0^+$. When $Q \ge 0$ everywhere on $I$, $R(J, Q) \le 4$ on every subinterval $J \subseteq I$ by [AB87; AB92], so Theorem \ref{thm:subinterval} specializes to the classical bound $4$ while extending it seamlessly to backgrounds with negative regions as long as $\lambda_1(I, Q) > 0$.

For $\nu \ge 0$, $q = \nu^2 - 1/4$, and $V \in L^1_{\mathrm{loc}}([0, 1))$ with $V \ge 0$, let $H_{\nu, V}$ denote the Friedrichs extension of $-d^2/dr^2 + q/r^2 + V(r)$ defined by the closure of the quadratic form
$$q_{\nu, V}[u] := \int_0^1 \left( |u'(r)|^2 + \frac{q}{r^2} |u(r)|^2 + V(r) |u(r)|^2 \right) dr \tag{3}$$
from $C_c^\infty((0, 1))$, with discrete eigenvalues $0 < \lambda_1(\nu, V) < \lambda_2(\nu, V) < \dots$ and ratio $R(\nu, V) := \lambda_2(\nu, V) / \lambda_1(\nu, V)$.

```{=latex}
\begin{theorem}[Sharp Friedrichs Bessel order transition]\label{thm:bessel}
```

For every $\nu \ge 0$,
$$\sup_{\substack{V \in L^1_{\mathrm{loc}}([0, 1)) \\ V \ge 0}} R(\nu, V) = \sup_{\substack{V \in C([0, 1]) \\ V \ge 0}} R(\nu, V) = \max\!\left(4,\; \frac{j_{\nu, 2}^2}{j_{\nu, 1}^2}\right).$$
Specifically:
1. If $0 \le \nu \le 1/2$, then $R(\nu, 0) = j_{\nu, 2}^2 / j_{\nu, 1}^2 \ge 4$, and equality $R(\nu, V) = R(\nu, 0)$ holds if and only if $V = 0$ almost everywhere on $(0, 1)$.
2. If $\nu > 1/2$, then $R(\nu, 0) = j_{\nu, 2}^2 / j_{\nu, 1}^2 < 4$, the supremum $4$ is unattained by any $V \in L^1_{\mathrm{loc}}([0, 1))$ with $V \ge 0$, and the iterated limit satisfies $\lim_{a \to 1^-} \lim_{M \to \infty} R(\nu, M \mathbf{1}_{(0, a)}) = 4$ (and similarly along any joint scaling with $(1 - a)^2 M(a) \to \infty$ for the step $M(a) \mathbf{1}_{(0, a)}$, or for continuous ramps $V_{a, M, \delta}$ either with $\delta \to 0^+$ at fixed $a$ and $M \to \infty$ or jointly with $(1 - a)^2 M(a) \to \infty$ and $\delta = o(1 - a)$). Moreover, for every fixed $\nu > 1/2$, a sufficiently tall finite inner step $M \mathbf{1}_{(0, a)}$ strictly exceeds $R(\nu, 0)$.

```{=latex}
\end{theorem}
```

<!-- statement
id: thm.bessel
label: PROVED
-->

No single finite barrier $(a, M)$ works uniformly across all $\nu > 1/2$: as $\nu \to \infty$, $\lambda_1(\nu, 0) = j_{\nu, 1}^2 \sim \nu^2$, so any fixed finite $M$ is eventually dominated by the centrifugal barrier and leaves $R(\nu, M \mathbf{1}_{(0, a)})$ near $R(\nu, 0) \to 1$. Moreover, for any fixed $\nu \ge 0$, if $M(a) \to \infty$ strictly slower than $(1 - a)^{-2}$ as $a \to 1^-$ (that is, $M(a) = o((1 - a)^{-2})$, for instance $M(a) = (1 - a)^{-1}$), the modes cannot localize in $(a, 1)$ and instead see an asymptotic constant shift $M(a)$, driving $R(\nu, M(a) \mathbf{1}_{(0, a)}) \to 1$.

```{=latex}
\begin{theorem}[Certified refutation of the all-order concave hypothesis]\label{thm:concave}
```

At Bessel order $\nu = 20$ with the nonnegative, concave, radially decreasing potential $V_c(r) = c(1 - r)$ on $[0, 1]$, let $m_k := \int_0^1 (1 - r) u_k(r)^2 \, dr$ ($k = 1, 2$) for the $L^2$-normalized free Friedrichs eigenfunctions $u_k$ of (2) at $V = 0$. Then
$$\left.\frac{d}{dc} R(20, V_c)\right|_{c = 0} = \frac{m_2 - R(20, 0) m_1}{j_{20, 1}^2} > 0.$$
Exact rational evaluation and zero-libm Q128.256 outward-rounded interval arithmetic certify
$$0.1388 < m_1 < 0.1390, \qquad 0.2126 < m_2 < 0.2129, \qquad R(20, 0) \le 1.40,$$
and $m_2 - R(20, 0) m_1 \ge 0.01974899 > 0$. Consequently, $R(20, V_c) > R(20, 0)$ for all sufficiently small $c > 0$.

```{=latex}
\end{theorem}
```

<!-- statement
id: thm.concave
label: PROVED
-->

The mathematical mechanism behind Theorem \ref{thm:concave} is visible from the turning point of $-u'' + (399.75/r^2) u = j_{20, k}^2 u$: at $\nu = 20$, $j_{20, 1} \approx 25.417 < j_{20, 2} \approx 29.962$, so the second eigenfunction penetrates deeper toward $r = 0$ than the ground state and carries a substantially larger weight $m_2$ on $(1 - r)$, overcoming the modest free ratio $R(20, 0) \approx 1.3896$.

## Prior work {#sec.prior}

Ashbaugh and Benguria first proved the sharp one-dimensional bound $R(I, W) \le 4$ for nonnegative potentials $W \ge 0$ in [AB87] (see also [AB89] for symmetric single-well gap bounds, [AB91; AB92] for the $n$-dimensional Payne-Pólya-Weinberger proof using spherical rearrangement and radial Bessel comparison, and [AB93] for regular Sturm-Liouville operators $-(p u')' + q u = \lambda w u$ with nonnegative potential $q \ge 0$ and pinched coefficients $0 < k \le p w \le K$, proving $\lambda_n / \lambda_1 \le (K/k) n^2$ via modified Prüfer variables). Horváth and Kiss [HK06] obtained sharp ratio bounds for single-well potentials, Benguria and Linde [BL06] established monotonicity of $\lambda_2(B_R, V)/\lambda_1(B_R, V)$ in ball radius $R$ under convexity assumptions on radial potentials, and Ben Amara and Hedhly [BH17] treated nonnegative single-barrier potentials. Comparison of the theorem hypotheses and main estimates in [AB87; AB89; AB91; AB92; AB93; BH17; BL06; HK06] shows that none of these works establishes the subinterval supremum identity of Theorem \ref{thm:subinterval} for indefinite backgrounds $Q$ with $\lambda_1(I, Q) > 0$, the sharp Friedrichs Bessel transition at $\nu = 1/2$ of Theorem \ref{thm:bessel}, or the $\nu = 20$ counterexample of Theorem \ref{thm:concave}. In particular, Ashbaugh-Benguria [AB92] compare the $l = 0$ radial ground state to the $l = 1$ angular mode on Euclidean balls in $\mathbb R^d$, whereas Theorem \ref{thm:bessel} governs consecutive radial ($l = 0$) eigenvalues on $(0, 1)$ across all real orders $\nu \ge 0$.

# Regular subinterval supremum principle {#sec.regular}

## Endpoint variation and Wronskian monotonicity {#sec.wronskian}

Let $J = [a, b] \subseteq I$ be any nondegenerate subinterval and let $W \in C(I)$ satisfy $\lambda_1(I, W) > 0$. By domain monotonicity of Dirichlet eigenvalues, $\lambda_1(J, W) \ge \lambda_1(I, W) > 0$, so $R(J, W) = \lambda_2(J, W)/\lambda_1(J, W)$ is well defined and smooth with respect to $(a, b)$ and $W$. Let $u, v \in C^2(J) \cap H_0^1(J)$ be real $L^2(J)$-normalized eigenfunctions for $\lambda_1 = \lambda_1(J, W)$ and $\lambda_2 = \lambda_2(J, W)$, chosen with $u > 0$ on $(a, b)$ (hence $u'(a) > 0$ and $u'(b) < 0$), and $v > 0$ near $a^+$ with a unique interior node $x_0 \in (a, b)$ (so $v'(a) > 0$ and $v'(b) > 0$ since $v < 0$ on $(x_0, b)$). Define the Wronskian $W_{u,v} := u v' - u' v$ and the Feynman-Hellmann density
$$D(x) := v(x)^2 - R(J, W)\, u(x)^2, \qquad x \in J.$$

```{=latex}
\begin{lemma}[Wronskian monotonicity and endpoint squeeze]\label{lem:endpoint}
```

On any nondegenerate $J = [a, b] \subseteq I$ with $\lambda_1(J, W) > 0$:
1. The ratio $f(x) := v(x)/u(x)$ is strictly decreasing on $(a, b)$, with finite boundary limits $f(a^+) = v'(a)/u'(a) > 0$ and $f(b^-) = v'(b)/u'(b) < 0$.
2. The inward endpoint derivatives of $R([a, b], W)$ are
   $$\partial_a R([a, b], W) = \frac{v'(a)^2 - R u'(a)^2}{\lambda_1}, \qquad -\partial_b R([a, b], W) = \frac{v'(b)^2 - R u'(b)^2}{\lambda_1}. \tag{4}$$
3. Whenever $\partial_a R \le 0$ and $-\partial_b R \le 0$, one has $f(a^+)^2 \le R$, $f(b^-)^2 \le R$, and therefore $D(x) < 0$ for every $x \in (a, b)$.

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.endpoint
label: PROVED
-->

*Proof.* Differentiating $W_{u,v} = u v' - u' v$ using (1) yields
$$W_{u,v}'(x) = u(x) v''(x) - u''(x) v(x) = -(\lambda_2 - \lambda_1)\, u(x) v(x).$$
Since $u > 0$ on $(a, b)$, $v > 0$ on $(a, x_0)$, and $v < 0$ on $(x_0, b)$, the derivative $W_{u,v}'$ is strictly negative on $(a, x_0)$ and strictly positive on $(x_0, b)$. Because $u(a) = v(a) = u(b) = v(b) = 0$, we have $W_{u,v}(a) = W_{u,v}(b) = 0$. Integrating from $a$ to $x \in (a, x_0]$ and from $x \in [x_0, b)$ to $b$ forces $W_{u,v}(x) < 0$ for all $x \in (a, b)$. Consequently,
$$f'(x) = \left(\frac{v}{u}\right)'(x) = \frac{W_{u,v}(x)}{u(x)^2} < 0 \qquad \text{for all } x \in (a, b),$$
so $f$ is strictly decreasing on $(a, b)$. By L'Hôpital's rule and $u'(a) > 0$, $u'(b) < 0$, $f(a^+) = v'(a)/u'(a) > 0$ and $f(b^-) = v'(b)/u'(b) < 0$.

For (4), recall the Hadamard endpoint variation formula for a simple normalized Dirichlet eigenfunction $\varphi$ with eigenvalue $\lambda$ on $[a, b]$: differentiating $- \varphi_a'' + W \varphi_a = \lambda(a) \varphi_a$ and $\varphi_a(a) = 0$ with respect to $a$ gives $(\partial_a \varphi)(a) + \varphi'(a) = 0$; testing Green's identity on $[a, b]$ against $\varphi$ yields $\partial_a \lambda([a, b], W) = \varphi'(a)^2$ and symmetrically $-\partial_b \lambda([a, b], W) = \varphi'(b)^2$. Applying the quotient rule $\partial R = (\partial \lambda_2 - R \partial \lambda_1)/\lambda_1$ gives (4).

Finally, if $\partial_a R \le 0$ and $-\partial_b R \le 0$, then (4) implies $v'(a)^2 \le R u'(a)^2$ and $v'(b)^2 \le R u'(b)^2$, i.e., $f(a^+)^2 \le R$ and $f(b^-)^2 \le R$, so $-\sqrt{R} \le f(b^-) < f(x) < f(a^+) \le \sqrt{R}$ for every $x \in (a, b)$. Hence $f(x)^2 < R$ and $D(x) = (f(x)^2 - R) u(x)^2 < 0$ on $(a, b)$ (`endpoint_squeeze` and `no_positive_wall_max` in Lean 4). $\square$

## Upper envelope and continuous wall approximation {#sec.envelope}

To handle shrinking subintervals $b - a \to 0^+$, define the closed triangle $\Delta(I) := \{(a, b) \in I \times I : a \le b\}$ and the continuous extension $\widetilde{R} : \Delta(I) \times [0, 1] \to \mathbb R$ by $\widetilde{R}(a, b, t) := R([a, b], Q + tV)$ for $a < b$ and $\widetilde{R}(a, a, t) := 4$.

```{=latex}
\begin{lemma}[Diagonal continuity and exclusion of interior $t > 0$ maxima]\label{lem:envelope}
```

Let $Q, V \in C(I)$ with $\lambda_1(I, Q) > 0$ and $V \ge 0$. Then:
1. $\widetilde{R}$ is continuous on the compact set $\Delta(I) \times [0, 1]$, with $\lambda_k([a, b], Q + tV) = \frac{k^2 \pi^2}{(b - a)^2} + O(1)$ uniformly in $(a, b, t)$ as $b - a \to 0^+$.
2. If $M := \max_{\Delta(I) \times [0, 1]} \widetilde{R} > C := \sup_{J \subseteq I} R(J, Q) \ge 4$, then $M$ cannot be attained at any $(a, b, t)$, a contradiction (`envelope_bound`).

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.envelope
label: PROVED
-->

*Proof.* Set $m_\infty := \|Q\|_\infty + \|V\|_\infty$. For any $a < b$ and $t \in [0, 1]$, the Courant min-max principle compares $Q + tV$ with the constant potentials $\pm m_\infty$:
$$\frac{k^2 \pi^2}{(b - a)^2} - m_\infty \le \lambda_k([a, b], Q + tV) \le \frac{k^2 \pi^2}{(b - a)^2} + m_\infty, \qquad k = 1, 2.$$
Hence $\widetilde{R}(a, b, t) = 4 + O((b - a)^2)$ uniformly in $t \in [0, 1]$ as $b - a \to 0^+$, proving continuity on $\Delta(I) \times [0, 1]$ (including along the diagonal $a = b$, which also yields $\sup_{J \subseteq I} R(J, Q) \ge 4$).

Assume for contradiction that $M > C$. Let $(a, b, t)$ maximize $\widetilde{R}$ on the compact set $\Delta(I) \times [0, 1]$. Because $M > C \ge 4$, we must have $a < b$ (off the diagonal) and $t > 0$ (since $t = 0$ gives $R([a, b], Q) \le C$). Because $a$ can only increase and $b$ can only decrease inside $I$ (and when $a = a_0$ or $b = b_0$, moving the endpoint inward remains feasible in $\Delta(I)$), first-order optimality at $(a, b)$ gives $\partial_a R([a, b], Q + tV) \le 0$ and $-\partial_b R([a, b], Q + tV) \le 0$. By Lemma \ref{lem:endpoint}, $D(x) = v(x)^2 - M u(x)^2 < 0$ everywhere on $(a, b)$. On the other hand, since $R([a, b], Q + tV) = M > R([a, b], Q)$, the potential $V$ cannot vanish identically on $(a, b)$; since $V \in C(I)$ and $V \ge 0$, there exists a subinterval of $(a, b)$ on which $V > 0$. Feynman-Hellmann differentiation in $t$ gives
$$\lambda_1([a, b], Q + tV)\, \partial_t R([a, b], Q + tV) = \int_a^b V(x) D(x)\, dx < 0.$$
Yet $(a, b, t)$ maximizes $\widetilde{R}$ with $t \in (0, 1]$, forcing $\partial_t R \ge 0$, a contradiction (matching the Lean 4 theorem `envelope_bound`). $\square$

*Proof of Theorem \ref{thm:subinterval}.* By Lemma \ref{lem:envelope} applied at $(a_0, b_0, 1)$, every $V \in C(I)$ with $V \ge 0$ satisfies $R(I, Q + V) \le \sup_{J \subseteq I} R(J, Q)$. Conversely, fix any nondegenerate subinterval $J = [\alpha, \beta] \subseteq I$ and define the continuous nonnegative wall potential $V_M(x) := M\,\mathrm{dist}(x, J)^2 \in C(I)$ for $M > 0$. Because $V_M|_J \equiv 0$, test functions supported in $J$ show $\lambda_k(I, Q + V_M) \le \lambda_k(J, Q)$ for $k = 1, 2$ by min-max, and $M \mapsto \lambda_k(I, Q + V_M)$ is nondecreasing. Let $u_{k, M} \in H_0^1(I)$ be orthonormal eigenfunctions for $\lambda_k(I, Q + V_M)$. Since $\lambda_k(I, Q + V_M) \le \lambda_k(J, Q)$, their $H_0^1(I)$ norms are bounded uniformly in $M$, and $\int_I \mathrm{dist}(x, J)^2 u_{k, M}^2\, dx \le C'/M \to 0$. Along a subsequence $M_n \to \infty$, $u_{k, M_n}$ converges weakly in $H_0^1(I)$ and strongly in $L^2(I)$ to orthonormal functions $u_k \in H_0^1(I)$ vanishing a.e. outside $J$. Since $H_0^1(I) \cap \{w = 0 \text{ a.e. on } I \setminus J\} = H_0^1(J)$ (extending by zero), weak lower semicontinuity of the Dirichlet form gives $\lambda_k(J, Q) \le \liminf_{n \to \infty} \lambda_k(I, Q + V_{M_n})$, whence $\lambda_k(I, Q + V_M) \to \lambda_k(J, Q)$ for $k = 1, 2$ and $R(I, Q + V_M) \to R(J, Q)$. $\square$

# Sharp Friedrichs Bessel order transition {#sec.bessel}

## Friedrichs form domain and regular exhaustion {#sec.exhaustion}

For $\nu \ge 0$, $q = \nu^2 - 1/4$, and $V \in L^1_{\mathrm{loc}}([0, 1))$ with $V \ge 0$, let $\mathcal{H}_\nu$ denote the closure of $C_c^\infty((0, 1))$ under the norm $\|w\|_{\mathcal{H}_\nu}^2 := q_{\nu, 0}[w] + \|w\|_{L^2((0, 1))}^2$, where $q_{\nu, V}$ is defined in (3). By Hardy's inequality $\int_0^1 |w'|^2 dr \ge \frac{1}{4} \int_0^1 r^{-2} |w|^2 dr$ on $C_c^\infty((0, 1))$, $q_{\nu, 0}[w] \ge 0$. Under the change of variable $w(r) = r^{1/2} \psi(r)$, an integration by parts on $C_c^\infty((0, 1))$ yields
$$\begin{aligned}
q_{\nu, V}[w] &= \int_0^1 \left( r |\psi'(r)|^2 + \frac{\nu^2}{r} |\psi(r)|^2 + r V(r) |\psi(r)|^2 \right) dr, \\
\|w\|_{L^2((0, 1))}^2 &= \int_0^1 r |\psi(r)|^2\, dr.
\end{aligned} \tag{5}$$
In particular, since $q_{\nu, V} \ge q_{\nu, 0}$ on $C_c^\infty((0, 1))$ and $\mathcal{H}_\nu$ embeds compactly into $L^2((0, 1))$ (via the discrete Bessel eigenbasis of $H_{\nu, 0}$, whose eigenvalues $j_{\nu, k}^2 \to \infty$ satisfy the minimax principle on $\mathcal{H}_\nu$), the Friedrichs form domain $\mathcal{H}_{\nu, V} := \overline{C_c^\infty((0, 1))}^{\|\cdot\|_{q_{\nu, V}} + \|\cdot\|_{L^2}}$ embeds compactly into $L^2((0, 1))$ whenever $V \in L^1_{\mathrm{loc}}([0, 1))$, $V \ge 0$, even if $V$ is singular near $r = 1^-$. At $\nu = 0$, the logarithmic singularity $r^{1/2} \ln(1/r)$ has $\int_0^1 r |\psi'|^2 dr = \infty$ and is excluded from $\mathcal{H}_0$, so $H_{0, 0}$ has the classical Bessel spectrum $\{j_{0, k}^2\}_{k \ge 1}$.

```{=latex}
\begin{lemma}[Two-sided regular $L^1_{\mathrm{loc}}$ exhaustion]\label{lem:exhaustion}
```

Let $\nu \ge 0$ and $V \in L^1_{\mathrm{loc}}([0, 1))$ with $V \ge 0$. For every $0 < \varepsilon < 1/4$:
1. The regular Friedrichs cutoff eigenvalues $\lambda_k([\varepsilon, 1 - \varepsilon], q/r^2 + V)$ (defined via the form closure of $C_c^\infty((\varepsilon, 1 - \varepsilon))$) decrease monotonically to $\lambda_k(\nu, V)$ as $\varepsilon \to 0^+$ for $k = 1, 2$.
2. On any fixed $[\varepsilon, 1 - \varepsilon]$, there exist continuous $V_n \in C([\varepsilon, 1 - \varepsilon])$ with $V_n \ge 0$ such that $\lambda_k([\varepsilon, 1 - \varepsilon], q/r^2 + V_n) \to \lambda_k([\varepsilon, 1 - \varepsilon], q/r^2 + V)$ for $k = 1, 2$.

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.exhaustion
label: PROVED
-->

*Proof.* For (1), $\mathcal{H}_{\nu, V}((\varepsilon, 1 - \varepsilon))$ embeds isometrically into $\mathcal{H}_{\nu, V}((0, 1))$ by zero extension, so $\lambda_k([\varepsilon, 1 - \varepsilon], q/r^2 + V) \ge \lambda_k(\nu, V)$ is nonincreasing as $\varepsilon \downarrow 0$. Since $C_c^\infty((0, 1)) = \bigcup_{0 < \varepsilon < 1/4} C_c^\infty((\varepsilon, 1 - \varepsilon))$ is a form core for $q_{\nu, V}$ by definition of the Friedrichs closure, picking $C_c^\infty((0, 1))$ approximations to the first two orthonormal eigenfunctions of $H_{\nu, V}$ supported in $(\varepsilon_0, 1 - \varepsilon_0)$ drives the upper min-max bound to $\lambda_k(\nu, V)$ as $\varepsilon \to 0^+$.

For (2), fix $\varepsilon \in (0, 1/4)$. Because $V \in L^1_{\mathrm{loc}}([0, 1))$ and $[\varepsilon, 1 - \varepsilon] \subset [0, 1)$ is compact, we have $V|_{[\varepsilon, 1 - \varepsilon]} \in L^1([\varepsilon, 1 - \varepsilon])$ even when $V$ is non-integrable near $r = 1^-$. Choose $V_n \in C([\varepsilon, 1 - \varepsilon])$, $V_n \ge 0$, converging to $V|_{[\varepsilon, 1 - \varepsilon]}$ in $L^1([\varepsilon, 1 - \varepsilon])$. On $[\varepsilon, 1 - \varepsilon]$, $|q|/r^2 \le |q|/\varepsilon^2$, so every $w \in H_0^1([\varepsilon, 1 - \varepsilon])$ satisfies $\|w\|_{L^\infty([\varepsilon, 1 - \varepsilon])}^2 \le (1 - 2\varepsilon) \|w'\|_{L^2([\varepsilon, 1 - \varepsilon])}^2 \le C_\varepsilon (q_{\nu, 0}[w] + \|w\|_{L^2}^2)$. Thus
$$\left| \int_\varepsilon^{1 - \varepsilon} (V_n - V) |w|^2\, dr \right| \le \|V_n - V\|_{L^1([\varepsilon, 1 - \varepsilon])}\, \|w\|_{L^\infty([\varepsilon, 1 - \varepsilon])}^2 \le C_\varepsilon \|V_n - V\|_{L^1([\varepsilon, 1 - \varepsilon])} (q_{\nu, 0}[w] + \|w\|_{L^2}^2),$$
which implies convergence of the first two eigenvalues by min-max comparison. $\square$

## Virial identity and strict monotonicity of $F(a)$ {#sec.virial}

On any regular subinterval $(a, b) \subseteq (0, 1)$ with $a > 0$, scaling $r = b \tilde{r}$ transforms $-u'' + \frac{q}{r^2} u = \lambda u$ into $-\tilde{u}'' + \frac{q}{\tilde{r}^2} \tilde{u} = (b^2 \lambda) \tilde{u}$ on $(a/b, 1)$, so $R([a, b], q/r^2) = F(a/b)$ where
$$F(a) := R([a, 1], q/r^2), \qquad 0 < a < 1, \qquad F(0) := R(\nu, 0) = \frac{j_{\nu, 2}^2}{j_{\nu, 1}^2}. \tag{6}$$

```{=latex}
\begin{lemma}[Virial identity and strict monotonicity of $F(a)$]\label{lem:virial}
```

For $0 < a < 1$, let $u, v$ be $L^2$-normalized Dirichlet eigenfunctions of $q/r^2$ on $[a, 1]$, and define $D_s(r) := v'(r)^2 - F(a) u'(r)^2$ at $r \in \{a, 1\}$ with $A := D_s(a)$ and $B := D_s(1)$. Then:
1. $F'(a) = A / \lambda_1([a, 1], q/r^2)$ and $B = a A$.
2. $B - A = -\int_a^1 Q'(r) D(r)\, dr = 2q \int_a^1 r^{-3} D(r)\, dr$.
3. If $q \neq 0$, then $F'(a) \neq 0$ for every $a \in (0, 1)$ (`shell_no_stationary`).
4. As $h := 1 - a \to 0^+$, $F(1 - h) = 4 - \frac{3q}{\pi^2} h^2 + O(h^3)$. Hence $F$ is strictly decreasing on $[0, 1)$ when $0 \le \nu < 1/2$ ($q < 0$), constant $4$ when $\nu = 1/2$ ($q = 0$), and strictly increasing on $[0, 1)$ when $\nu > 1/2$ ($q > 0$).

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.virial
label: PROVED
-->

*Proof of Lemma \ref{lem:virial}.* The derivative $F'(a) = A / \lambda_1$ is (4) from Lemma \ref{lem:endpoint}. By scaling $[a, 1]$ to $[c a, c]$ via $r \mapsto c r$, the eigenratio $R([c a, c], q/r^2) = F(a)$ is independent of $c$; differentiating with respect to $c$ at $c = 1$ via (4) gives $a \partial_a R + \partial_b R = (a A - B)/\lambda_1 = 0$, hence $B = a A$.

For (2), any solution $w$ of $-w'' + Q(r) w = \lambda w$ satisfies the Pohozaev/virial identity
$$\frac{d}{dr}\big(w'(r)^2 + (\lambda - Q(r)) w(r)^2\big) = 2 w'(r) w''(r) + 2 (\lambda - Q(r)) w(r) w'(r) - Q'(r) w(r)^2 = -Q'(r) w(r)^2.$$
Integrating over $[a, 1]$ (where $u(a) = u(1) = v(a) = v(1) = 0$) gives $w'(1)^2 - w'(a)^2 = -\int_a^1 Q'(r) w(r)^2 dr$. Subtracting $F(a)$ times this identity for $u$ from that for $v$ yields $B - A = -\int_a^1 Q'(r) D(r)\, dr = 2q \int_a^1 r^{-3} D(r)\, dr$.

For (3), suppose $F'(a) = 0$ for some $a \in (0, 1)$ with $q \neq 0$. Then $A = 0$ and $B = a A = 0$, so both inward endpoint derivatives in Lemma \ref{lem:endpoint} vanish, forcing $D(r) < 0$ everywhere on $(a, 1)$. Since $q \neq 0$, $2q \int_a^1 r^{-3} D(r)\, dr \neq 0$, contradicting $B - A = 0$ (`shell_no_stationary` in Lean 4).

For (4), set $a = 1 - h$ and rescale $r = 1 - h + h s$ for $s \in [0, 1]$. The eigenvalue equation on $[a, 1]$ becomes
$$-\widetilde{w}''(s) + q h^2 (1 - h + h s)^{-2} \widetilde{w}(s) = (h^2 \lambda_k)\, \widetilde{w}(s), \qquad \widetilde{w}(0) = \widetilde{w}(1) = 0.$$
Uniformly on $s \in [0, 1]$, $q h^2 (1 - h + h s)^{-2} = q h^2 + O(h^3)$. Since the unperturbed Dirichlet levels on $(0, 1)$ are $\mu_1 = \pi^2$ and $\mu_2 = 4\pi^2$, adding a constant $q h^2$ shifts both by $q h^2$, giving $h^2 \lambda_1 = \pi^2 + q h^2 + O(h^3)$ and $h^2 \lambda_2 = 4\pi^2 + q h^2 + O(h^3)$. Dividing yields
$$F(1 - h) = \frac{4\pi^2 + q h^2 + O(h^3)}{\pi^2 + q h^2 + O(h^3)} = 4 \cdot \frac{1 + \frac{q}{4\pi^2} h^2 + O(h^3)}{1 + \frac{q}{\pi^2} h^2 + O(h^3)} = 4 - \frac{3q}{\pi^2} h^2 + O(h^3).$$
For $q < 0$ ($0 \le \nu < 1/2$), $F(1 - h) > 4$ for small $h > 0$ and $F'(a) \neq 0$ on $(0, 1)$, so $F$ is strictly decreasing on $(0, 1)$ and $F(0) = \lim_{\varepsilon \to 0^+} F(\varepsilon) > F(a) > 4$ for all $a \in (0, 1)$. For $q > 0$ ($\nu > 1/2$), $F(1 - h) < 4$ for small $h > 0$, so $F$ is strictly increasing on $(0, 1)$ and $F(0) < F(a) < 4$ for all $a \in (0, 1)$. At $q = 0$ ($\nu = 1/2$), $F(a) \equiv 4$. $\square$

Figure \ref{fig:bessel} illustrates the monotonicity reversal of $F(a)$ across $\nu = 1/2$ and the resulting sharp supremum curve $\max(4, j_{\nu, 2}^2 / j_{\nu, 1}^2)$.

![Left: subinterval free ratio $F(a) = R([a, 1], q/r^2)$ across $a \in (0, 1)$ for five Bessel orders, showing strict decrease for $\nu < 1/2$, the flat critical line $F(a) \equiv 4$ at $\nu = 1/2$, and strict increase toward $4$ for $\nu > 1/2$. Right: sharp supremum $\sup_{V \ge 0} R(\nu, V) = \max(4, j_{\nu, 2}^2 / j_{\nu, 1}^2)$ compared with the free ratio $R(\nu, 0)$ and the finite inner barrier $V = 4000\,\mathbf{1}_{(0, 0.7)}$.\label{fig:bessel}](figures/fig1_bessel_transition.png){width=94%}

<!-- audio-description
Figure 1 has two side-by-side panels. Left panel (a): subinterval free ratio F(a) = R([a, 1], q/r^2) plotted against inner cutoff a in (0, 1) for five curves: nu = 0 (solid blue, decreasing from ~4.5 to 4), nu = 1/4 (dashed green, decreasing from ~4.35 to 4), nu = 1/2 (dash-dot red horizontal line at y = 4), nu = 1 (solid orange, increasing from ~3.35 to 4), and nu = 2 (dotted purple, increasing from ~2.69 to 4). Right panel (b): eigenvalue ratio R plotted against Bessel order nu from 0 to 3.5, with a vertical dotted red line marking the nu = 1/2 transition. The black solid supremum curve follows the decreasing blue dashed free ratio R(nu, 0) from ~5.27 at nu = 0 down to 4 at nu = 1/2 and remains flat at 4 for nu >= 1/2, while the orange dash-dot inner-step curve V = 4000 1_{(0, 0.7)} lies below R(nu, 0) for nu < 1/2 and rises above R(nu, 0) toward 4 for nu > 1/2.
-->

## Uniqueness for $0 \le \nu \le 1/2$ and inner steps for $\nu > 1/2$ {#sec.transition}

*Proof of Theorem \ref{thm:bessel}.* First, for any $\nu \ge 0$ and $V \in L^1_{\mathrm{loc}}([0, 1))$ with $V \ge 0$, Lemma \ref{lem:exhaustion} gives $R(\nu, V) = \lim_{\varepsilon \to 0^+} R([\varepsilon, 1 - \varepsilon], q/r^2 + V)$ and approximates $V|_{[\varepsilon, 1 - \varepsilon]}$ by continuous $V_n \ge 0$ on $[\varepsilon, 1 - \varepsilon]$. By Theorem \ref{thm:subinterval} and scaling (6),
$$R([\varepsilon, 1 - \varepsilon], q/r^2 + V_n) \le \sup_{J \subseteq [\varepsilon, 1 - \varepsilon]} R(J, q/r^2) = \sup_{\varepsilon \le a < b \le 1 - \varepsilon} F(a/b) \le \max(4, F(0)) = \max\!\left(4, \frac{j_{\nu, 2}^2}{j_{\nu, 1}^2}\right),$$
where the final bound comes from Lemma \ref{lem:virial}(4). Passing to the limit $n \to \infty$ and $\varepsilon \to 0^+$ establishes the universal upper bound $R(\nu, V) \le \max(4, j_{\nu, 2}^2 / j_{\nu, 1}^2)$.

To prove equality in the supremum and analyze attainment, treat the two regimes separately:

**Case 1: $0 \le \nu \le 1/2$.** Here $q \le 0$, so $R(\nu, 0) = j_{\nu, 2}^2 / j_{\nu, 1}^2 \ge 4$ is attained at $V = 0$. Suppose $V \in L^1_{\mathrm{loc}}([0, 1))$, $V \ge 0$, also attains $R(\nu, V) = R(\nu, 0)$. Let $u, v \in D(H_{\nu, V}) \subset \mathcal{H}_{\nu, V}$ be real $L^2((0, 1))$-normalized eigenfunctions for $\lambda_1 < \lambda_2$ with $u > 0$ on $(0, 1)$ and $v > 0$ before its unique interior node $r_0 \in (0, 1)$ (by regular exhaustion on $[\varepsilon, 1 - \varepsilon]$ and Sturm oscillation). For any bounded measurable test function $\phi$ compactly supported in $(0, 1)$ and $|t| < 1/(2\|\phi\|_\infty)$, the perturbation $V_t := (1 + t\phi) V \ge 0$ belongs to $L^1_{\mathrm{loc}}([0, 1))$ with the exact same form domain $\mathcal{H}_{\nu, V_t} = \mathcal{H}_{\nu, V}$. Because $H_{\nu, V}$ has simple discrete eigenvalues, analytic perturbation theory for self-adjoint quadratic forms gives
$$0 \ge \left.\frac{d}{dt}\right|_{t=0} R(\nu, V_t) = \frac{1}{\lambda_1} \int_0^1 \phi(r) V(r) D(r)\, dr \qquad \text{for both } \pm \phi,$$
so $\int_0^1 \phi V D\, dr = 0$ for all $\phi \in C_c^\infty((0, 1))$, forcing $V(r) D(r) = 0$ for a.e. $r \in (0, 1)$.

Next we show $W_{u,v}(0^+) = W_{u,v}(1^-) = 0$. Since $V \in L^1_{\mathrm{loc}}([0, 1))$, $u, v \in H^1_{\mathrm{loc}}((0, 1))$ solve (2) weakly on $(0, 1)$, so $u', v', W_{u,v} \in AC_{\mathrm{loc}}((0, 1))$ with $W_{u,v}' = -(\lambda_2 - \lambda_1) u v$ a.e. (hence continuously on $(0, 1)$); since $u v \in L^1((0, 1))$, both endpoint limits $W_{u,v}(0^+) := \lim_{r \to 0^+} W_{u,v}(r)$ and $W_{u,v}(1^-) := \lim_{r \to 1^-} W_{u,v}(r)$ exist and are finite. Near $r = 1^-$, choose a smooth cutoff $\eta \in C^\infty([0, 1])$ with $\eta \equiv 0$ on $[0, 1/2]$ and $\eta \equiv 1$ on $[3/4, 1]$. Because $u, v \in \mathcal{H}_\nu$ are limits in $H^1((1/2, 1))$ of functions in $C_c^\infty((0, 1))$, we have $\eta u, \eta v \in H_0^1((1/2, 1))$, and Hardy's inequality on $(1/2, 1)$ yields $\int_{3/4}^1 (1 - r)^{-2} (|u(r)|^2 + |v(r)|^2)\, dr < \infty$. By Cauchy-Schwarz, $\int_{3/4}^1 (1 - r)^{-1} |W_{u,v}(r)|\, dr \le \|u/(1-r)\|_{L^2((3/4, 1))} \|v'\|_{L^2((3/4, 1))} + \|v/(1-r)\|_{L^2((3/4, 1))} \|u'\|_{L^2((3/4, 1))} < \infty$; since $(1 - r)^{-1}$ is non-integrable near $1$, this forces $W_{u,v}(1^-) = 0$. Near $r = 0^+$, write $u = r^{1/2} \psi_u$ and $v = r^{1/2} \psi_v$ as in (5), so $W_{u,v}(r) = r(\psi_u \psi_v' - \psi_u' \psi_v)$ a.e. and $\int_0^1 r (|\psi_u'|^2 + |\psi_v'|^2) dr < \infty$. Fix $\varepsilon \in (0, 1/4)$ and define the piecewise smooth cutoff $\chi_\varepsilon \in C([0, 1])$ equal to $0$ on $[0, \varepsilon^2]$, $\frac{\ln(r/\varepsilon^2)}{\ln(1/\varepsilon)}$ on $[\varepsilon^2, \varepsilon]$, and $1$ on $[\varepsilon, 1]$. For $\nu = 0$, Cauchy-Schwarz on $\int r |\psi'|^2 dr < \infty$ gives $|\psi(r)| = o(\sqrt{\ln(1/r)})$ as $r \to 0^+$, whence
$$\int_{\varepsilon^2}^\varepsilon r |\chi_\varepsilon'(r)|^2 |\psi(r)|^2\, dr = \frac{1}{(\ln(1/\varepsilon))^2} \int_{\varepsilon^2}^\varepsilon \frac{|\psi(r)|^2}{r}\, dr = o(1) \qquad (\varepsilon \to 0^+),$$
and the same limit holds trivially when $\nu > 0$ since $\int_0^1 r^{-1} |\psi|^2 dr < \infty$ by (5). Applying Cauchy-Schwarz on $(\varepsilon^2, \varepsilon)$ yields
$$\left|\int_{\varepsilon^2}^\varepsilon \chi_\varepsilon'(r) W_{u,v}(r)\, dr\right| \le \sum_{\{a,b\}=\{u,v\}} \left(\int_{\varepsilon^2}^\varepsilon r |\psi_a'|^2 dr\right)^{1/2} \left(\int_{\varepsilon^2}^\varepsilon r |\chi_\varepsilon'|^2 |\psi_b|^2 dr\right)^{1/2} \to 0.$$
Since $\int_{\varepsilon^2}^\varepsilon \chi_\varepsilon'(r)\, dr = 1$ with $\chi_\varepsilon' \ge 0$ on $(\varepsilon^2, \varepsilon)$ and $W_{u,v}$ is continuous on $(0, 1)$, the mean value theorem gives $W_{u,v}(0^+) = 0$. Just as in Lemma \ref{lem:endpoint}, $W_{u,v}(0^+) = W_{u,v}(1^-) = 0$ and the single sign change of $W_{u,v}'$ from $-$ to $+$ force $W_{u,v}(r) < 0$ for all $r \in (0, 1)$. Thus $f = v/u$ is strictly decreasing on $(0, 1)$, so $f(r) = \pm \sqrt{R}$ can each occur at most once, meaning $D(r) = u(r)^2 (f(r)^2 - R)$ vanishes at most at two points $r_1, r_2 \in (0, 1)$. Together with $V D = 0$ a.e., this forces $V(r) = 0$ for a.e. $r \in (0, 1) \setminus \{r_1, r_2\}$ and hence $V = 0$ almost everywhere on $(0, 1)$ (`bessel_attractive_uniqueness` in Lean 4).

**Case 2: $\nu > 1/2$.** Here $q > 0$, so $F(0) = R(\nu, 0) < 4$ by Lemma \ref{lem:virial}(4). For any fixed $a \in (0, 1)$, $M > 0$, and continuous ramp width $\delta \in (0, a/2)$, consider the inner step $V_{a, M} := M \mathbf{1}_{(0, a)}$ and its continuous piecewise-linear smoothing $V_{a, M, \delta}(r) := M \min(1, \max(0, (a - r)/\delta))$ supported in $[0, a]$ (so $M \mathbf{1}_{(0, a - \delta)} \le V_{a, M, \delta} \le M \mathbf{1}_{(0, a)}$). Because $q_{\nu, V_{a, M}}[w] \ge q_{\nu, 0}[w] + M \int_0^a |w|^2 dr$ on $\mathcal{H}_\nu$, the same compact-embedding argument as in Theorem \ref{thm:subinterval} shows that as $M \to \infty$ with $a$ fixed, $\lambda_k(\nu, V_{a, M}) \to \lambda_k([a, 1], q/r^2)$ for $k = 1, 2$, hence $\lim_{M \to \infty} R(\nu, V_{a, M}) = F(a) > F(0)$ by Lemma \ref{lem:virial}(4); similarly, for $V_{a, M, \delta}$ with fixed $a$ and $\delta = \delta_M \to 0^+$ (or $M \to \infty$ first and then $\delta \to 0^+$), comparison between $(a - \delta, 1)$ and $(a, 1)$ gives $R(\nu, V_{a, M, \delta}) \to F(a)$. Thus for every fixed $\nu > 1/2$, a sufficiently large finite inner step strictly beats $R(\nu, 0)$, and sending $a \to 1^-$ in the iterated limit drives $F(a) \to 4$ (`bessel_repulsive_supremum_four` in Lean 4).

Under the joint scaling $(1 - a)^2 M(a) \to \infty$ as $a \to 1^-$ for the step $V_{a, M(a)}$, change variables $r = a + (1 - a) s$ for $s \in (-a/(1 - a), 1)$ and set $\widetilde{w}_k(s) := \sqrt{1 - a}\, u_k(a + (1 - a) s)$ and $\widetilde{\lambda}_k := (1 - a)^2 \lambda_k(\nu, V_{a, M(a)})$. Testing on $H_0^1((0, 1))$ gives $\widetilde{\lambda}_k \le k^2 \pi^2 + (1 - a)^2 q a^{-2} = k^2 \pi^2 + o(1)$, whence $(1 - a)^2 M(a) \int_{-a/(1-a)}^0 |\widetilde{w}_k|^2 ds \le \widetilde{\lambda}_k$ forces $\|\widetilde{w}_k\|_{L^2((-\infty, 0))} \to 0$ and $\|\widetilde{w}_k'\|_{L^2} \le \sqrt{\widetilde{\lambda}_k}$ forces weak $H^1$ convergence along subsequences to Dirichlet eigenfunctions on $(0, 1)$, so $\widetilde{\lambda}_k \to k^2 \pi^2$ and $R(\nu, V_{a, M(a)}) \to 4$. The same rescaling applies to continuous ramps $V_{a, M(a), \delta(a)}$ whenever $\delta(a) = o(1 - a)$ and $(1 - a)^2 M(a) \to \infty$: since $V_{a, M(a), \delta(a)} \equiv 0$ on $(a, 1)$ while $V_{a, M(a), \delta(a)} \ge \frac{M(a)}{2} \mathbf{1}_{(0, a - \delta(a)/2)}$, one still has $\widetilde{\lambda}_k \le k^2 \pi^2 + o(1)$ and $\int_{-a/(1-a)}^{-\delta(a)/(2(1-a))} |\widetilde{w}_k|^2\, ds \to 0$ with $\delta(a)/(1 - a) \to 0$, forcing $\widetilde{\lambda}_k \to k^2 \pi^2$ and $R \to 4$.

By contrast, for any fixed $\nu \ge 0$ and any barrier height $M(a) \to \infty$ satisfying $(1 - a)^2 M(a) \to 0$ as $a \to 1^-$ (such as $M(a) = (1 - a)^{-1}$), take $a \in [1/2, 1)$ and write any $L^2((0, 1))$-normalized $w \in C_c^\infty((0, 1))$ as $w(r) = r^{1/2} \psi(r)$ with $\psi(1) = 0$. For $r \in [a, 1]$, Cauchy-Schwarz and (5) give
$$|\psi(r)|^2 = \left|\int_r^1 \psi'(s)\, ds\right|^2 \le (1 - r) \int_a^1 |\psi'(s)|^2\, ds \le \frac{1 - r}{a} \int_a^1 s |\psi'(s)|^2\, ds \le 2(1 - r)\, q_{\nu, 0}[w],$$
since every term in (5) is nonnegative for all $\nu \ge 0$. Integrating $r |\psi(r)|^2 \le |\psi(r)|^2$ over $(a, 1)$ yields $\int_a^1 |w(r)|^2\, dr \le (1 - a)^2 q_{\nu, 0}[w]$, which extends by density to all $L^2$-normalized $w \in \mathcal{H}_\nu$. Hence, once $(1 - a)^2 M(a) \le 1$,
$$q_{\nu, V_{a, M(a)}}[w] = q_{\nu, 0}[w] + M(a)\!\left(1 - \int_a^1 |w|^2\, dr\right) \ge M(a) + \big(1 - (1 - a)^2 M(a)\big)\, q_{\nu, 0}[w] \ge M(a),$$
so $\lambda_1(\nu, V_{a, M(a)}) \ge M(a)$ by min-max, while testing on $C_c^\infty((0, 1/2))$ yields $\lambda_2(\nu, V_{a, M(a)}) \le M(a) + \lambda_2([0, 1/2], q/r^2) = M(a) + O(1)$, forcing $1 < R(\nu, V_{a, M(a)}) \le 1 + O(1/M(a)) \to 1$.

Finally, could any $V \in L^1_{\mathrm{loc}}([0, 1))$ with $V \ge 0$ attain $R(\nu, V) = 4$? Suppose $R(\nu, V) = 4$. The same variation $(1 + t\phi) V$ yields $V D = 0$ a.e. and $W_{u,v}(0^+) = W_{u,v}(1^-) = 0$, so $D \neq 0$ outside at most two points on $(0, 1)$, forcing $V = 0$ a.e., which contradicts $R(\nu, 0) < 4$ (`bessel_attractive_uniqueness` applied to the hypothetical $V$). Hence $4$ is unattained. $\square$

# Certified refutation of the all-order concave hypothesis {#sec.concave}

## First variation at $\nu = 20$ {#sec.nu20var}

Take $\nu = 20$ and $V_c(r) = c(1 - r)$ on $[0, 1]$. For $V = 0$, the first two normalized Friedrichs eigenfunctions of (2) are
$$u_k(r) = \frac{\sqrt{r}\, J_{20}(z_k r)}{\| \sqrt{r}\, J_{20}(z_k r) \|_{L^2((0, 1))}}, \qquad z_k := j_{20, k}, \quad k = 1, 2,$$
with free eigenvalues $\lambda_k(20, 0) = z_k^2$ and $R(20, 0) = (z_2 / z_1)^2$. By Feynman-Hellmann differentiation at $c = 0$,
$$\begin{aligned}
\left.\frac{d}{dc} R(20, V_c)\right|_{c = 0} &= \frac{1}{\lambda_1(20, 0)} \int_0^1 (1 - r) \big(u_2(r)^2 - R(20, 0) u_1(r)^2\big)\, dr \\
&= \frac{m_2 - R(20, 0) m_1}{z_1^2},
\end{aligned} \tag{7}$$
where $m_k := \int_0^1 (1 - r) u_k(r)^2\, dr$.

## Exact rational and Q128.256 interval certification {#sec.rational}

Let $P_\infty(x) := \sum_{j=0}^\infty t_j(x)$ be the normalized Bessel series $x^{-20} 2^{20} (20!) J_{20}(x)$, defined recursively by
$$t_0(x) = 1, \qquad t_j(x) = -\frac{x^2}{4 j (20 + j)} t_{j-1}(x) \quad (j \ge 1), \tag{8}$$
and denote its degree-$80$ truncation by $P_{80}(x) := \sum_{j=0}^{80} t_j(x)$. For all $0 \le x \le 30$ and $j \ge 80$, $|t_{j+1}(x)/t_j(x)| \le \frac{900}{4 \cdot 81 \cdot 101} < 0.0276 < 1$, and the signs of $t_j(x)$ alternate, so $|P_\infty(x) - P_{80}(x)| \le |t_{81}(x)|$.

```{=latex}
\begin{lemma}[Rigorous root bracketing and moment enclosure at $\nu = 20$]\label{lem:nu20}
```

Evaluating $P_{80}(x)$ with remainder bound $|t_{81}(x)|$ at the six rational points in Table \ref{tab:nu20cert} certifies:
1. $J_{20}(x)$ has no positive zeros in $(0, \sqrt{399.75}]$, and any two distinct positive zeros in $(\sqrt{399.75}, \infty)$ are separated by more than $\pi$.
2. Since $22.5^2 = 506.25 > 399.75$ and every consecutive gap between the listed points is strictly less than $3.14159 < \pi$, the sign pattern $(+, +, -, -, -, +)$ uniquely brackets $z_1 \in (25.41714081, 25.41714082)$ and $z_2 \in (29.96160379, 29.96160380)$.
3. Defining $I_d(x) := \int_0^x y^{d-1} P_\infty(y)^2\, dy = x^d S_d^{(\infty)}(x)$ and $S_d^{(80)}(x) := \sum_{i,j=0}^{80} \frac{t_i(x) t_j(x)}{d + 2i + 2j}$ for $d \in \{42, 43\}$, with truncation bound $|S_d^{(\infty)}(x) - S_d^{(80)}(x)| \le \frac{2}{d} |t_{81}(x)| \sum_{j=0}^{81} |t_j(x)| \le 4.69 \times 10^{-70}$, monotonicity of $I_d$ on $[z_{k,\mathrm{lo}}, z_{k,\mathrm{hi}}]$ yields the outward enclosures
   $$m_1 \in [0.1388894124, 0.1388894129], \qquad m_2 \in [0.2127439061, 0.2127439064], \qquad R(20, 0) \in [1.3895581415, 1.3895581436],$$
   and direct exact-rational and Q128.256 interval evaluation before decimal rounding certifies $m_2 - R(20, 0) m_1 \ge 0.0197489915 > 0$ (while the printed 10-digit outward enclosures alone already yield $m_2 - R(20, 0) m_1 \ge 0.0197489913 > 0$, and the coarse bounds $0.1388 < m_1 < 0.1390$, $0.2126 < m_2 < 0.2129$, $R(20, 0) \le 1.40$ supply `concave_failure` in Lean 4).

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.nu20
label: PROVED
-->

Table \ref{tab:nu20cert} records the exact degree-$80$ series values and truncation bounds at the six bracketing nodes used in the proof.

| Pt | $x$ | $P_\infty(x)$ | $|t_{81}(x)|$ | $S_{42}^{(80)}(x)$ | $S_{43}^{(80)}(x)$ |
|:------|:------------|:---------------------|:----------------|:-------------------|:-------------------|
| $x_0$ | $22.5$ | $+5.57005 \cdot 10^{-4}$ | $8.62 \cdot 10^{-93}$ |  |  |
| $z_{1,\mathrm{lo}}$ | $25.41714081$ | $+1.02521 \cdot 10^{-13}$ | $3.25 \cdot 10^{-84}$ | $3.16862 \cdot 10^{-10}$ | $2.72853 \cdot 10^{-10}$ |
| $z_{1,\mathrm{hi}}$ | $25.41714082$ | $-1.49217 \cdot 10^{-13}$ | $3.25 \cdot 10^{-84}$ | $3.16862 \cdot 10^{-10}$ | $2.72853 \cdot 10^{-10}$ |
| $x_{\mathrm{mid}}$ | $27.7$ | $-6.54756 \cdot 10^{-6}$ | $3.66 \cdot 10^{-78}$ |  |  |
| $z_{2,\mathrm{lo}}$ | $29.96160379$ | $-1.53605 \cdot 10^{-15}$ | $1.22 \cdot 10^{-72}$ | $4.46676 \cdot 10^{-13}$ | $3.51648 \cdot 10^{-13}$ |
| $z_{2,\mathrm{hi}}$ | $29.96160380$ | $+7.91568 \cdot 10^{-15}$ | $1.22 \cdot 10^{-72}$ | $4.46676 \cdot 10^{-13}$ | $3.51648 \cdot 10^{-13}$ |

: Certified rational and Q128.256 interval evaluation of $P_{80}(x)$, $S_{42}^{(80)}$, and $S_{43}^{(80)}$ at $\nu = 20$ (displayed to six significant digits; signs of $P_\infty(x)$ are certified in exact rational and outward Q128.256 arithmetic with remainders $|t_{81}(x)| \le 1.22 \cdot 10^{-72}$, and blank entries are intermediate sign-check points).\label{tab:nu20cert}

*Proof of Lemma \ref{lem:nu20} and Theorem \ref{thm:concave}.* Set $w(x) := \sqrt{x}\, J_{20}(x)$. Then $w''(x) + (1 - 399.75 / x^2) w(x) = 0$. On $(0, \sqrt{399.75}]$, $1 - 399.75/x^2 \le 0$, while $w(x) > 0$ and $w'(x) > 0$ near $0^+$, so $w''(x) > 0$ and $w$ cannot vanish on $(0, \sqrt{399.75}]$. On $(\sqrt{399.75}, \infty)$, $1 - 399.75/x^2 < 1$, so Sturm comparison with $y'' + y = 0$ shows that any two distinct positive zeros of $J_{20}$ differ by strictly more than $\pi$. All zeros of $J_{20}$ on $(0, \infty)$ are simple by uniqueness for the linear second-order equation.

Evaluating $P_{80}$ in exact `Fraction` arithmetic and independently in zero-libm C99 Q128.256 outward-rounded fixed-point arithmetic (`code/cert_nu20_interval.c`) gives the six signs in Table \ref{tab:nu20cert} with $\min |P_\infty| \ge 1.536 \times 10^{-15}$ and truncation remainders $\le 1.22 \times 10^{-72}$. Because $z_{1,\mathrm{lo}} - x_0 < 2.92 < \pi$, $x_{\mathrm{mid}} - z_{1,\mathrm{hi}} < 2.29 < \pi$, and $z_{2,\mathrm{lo}} - x_{\mathrm{mid}} < 2.27 < \pi$, no root pair can hide in any gap, uniquely isolating $z_1 \in (z_{1,\mathrm{lo}}, z_{1,\mathrm{hi}})$ and $z_2 \in (z_{2,\mathrm{lo}}, z_{2,\mathrm{hi}})$.

Since $u_k(r)^2 = r^{41} P_\infty(z_k r)^2 / \int_0^1 s^{41} P_\infty(z_k s)^2 ds$, substituting $y = z_k r$ gives
$$m_k = 1 - \frac{\int_0^1 r^{42} P_\infty(z_k r)^2\, dr}{\int_0^1 r^{41} P_\infty(z_k r)^2\, dr} = 1 - \frac{I_{43}(z_k)}{z_k I_{42}(z_k)}.$$
Because $y^{d-1} P_\infty(y)^2 \ge 0$, $I_d(x)$ is strictly increasing in $x > 0$, so $I_d(z_{k,\mathrm{lo}}) \le I_d(z_k) \le I_d(z_{k,\mathrm{hi}})$. Bounding $|P_\infty(y)^2 - P_{80}(y)^2| \le 2 |t_{81}(x)| \sum_{j=0}^{81} |t_j(x)|$ on $[0, x]$ gives error at most $4.69 \times 10^{-70}$ in $S_{42}, S_{43}$, yielding the exact outward-rounded enclosures
$$\begin{aligned}
m_1 &\in [0.1388894124, 0.1388894129], \qquad
m_2 \in [0.2127439061, 0.2127439064], \\
R(20, 0) &\in [1.3895581415, 1.3895581436],
\end{aligned}$$
and $m_2 - R(20, 0) m_1 \in [0.0197489915, 0.0197489926]$, so $m_2 - R(20, 0) m_1 \ge 0.0197489915 > 0$. By (7) and Lemma \ref{lem:nu20} (`concave_failure` and `nu20_finite_step_beats_free` in Lean 4), $R'(0) > 0$ and $R(20, c(1 - r)) > R(20, 0)$ for all small $c > 0$. By contrast, the opposite linear slope $V_c(r) = cr$ replaces $m_k$ by $1 - m_k$, giving $(1 - m_2) - R(20, 0)(1 - m_1) \le -0.4093071333 < 0$ and $R'(0) < 0$. $\square$

Figure \ref{fig:wronskian} illustrates both the interior Wronskian mechanism ($D < 0$) driving Theorem \ref{thm:subinterval} and the $\nu = 20$ counterexample of Theorem \ref{thm:concave}.

![Left: strictly decreasing eigenfunction ratio $f(x) = v(x)/u(x)$ bounded by $\pm\sqrt{R}$ and strictly negative Feynman-Hellmann density $D(x) = v(x)^2 - R u(x)^2 < 0$ for $Q(x) = -6 \exp(-25(x - 0.5)^2)$ on $[0, 1]$. Right: certified $\nu = 20$ counterexample showing $R(20, c(1 - r)) - R(20, 0) > 0$ with positive initial tangent $R'(0) \approx 3.057 \times 10^{-5}$, contrasted against the decreasing opposite-slope perturbation $c r$.\label{fig:wronskian}](figures/fig2_wronskian_and_nu20.png){width=94%}

<!-- audio-description
Figure 2 has two side-by-side panels. Left panel (a): on x in [0, 1], the eigenfunction ratio f(x) = v(x)/u(x) (solid blue curve, left vertical axis) decreases strictly from +sqrt(R) to -sqrt(R) between two dotted blue horizontal lines, while the Feynman-Hellmann density D(x) = v^2 - R u^2 (dashed red curve with translucent pink fill up to y = 0, right vertical axis) remains strictly below zero across (0, 1). Right panel (b): perturbation amplitude c from 0 to 12 on the horizontal axis versus (R(20, V_c) - R(20, 0)) x 10^4 on the vertical axis; the solid green curve for concave decreasing V_c(r) = c(1-r) rises strictly above zero along the dotted black tangent line R'(0) c, whereas the dashed orange curve for V_c(r) = cr falls strictly below zero.
-->

# Formalization and numerical checks {#sec.checks}

## Lean 4 structural kernel {#sec.lean}

The Lean 4 formalization (`lean/`, Lean v4.36.0 on Mathlib) compiles cleanly (6,378 jobs, exit 0) with zero `sorry`, zero `native_decide`, and only the three standard axioms `[propext, Classical.choice, Quot.sound]`, independently verified by `leanchecker` across all 12 public theorems in the `Core` and `Assembly` modules, and audited by `lean-challenge-check` against the compact statement file `lean/Challenge.lean`. In `Core.lean`, it proves all five Challenge targets (`endpoint_squeeze`, `no_positive_wall_max`, `envelope_bound`, `shell_no_stationary`, and `concave_failure`). In `Assembly.lean`, it proves the variational and rational assembly lemmas (`subinterval_supremum_assembly`, `bessel_attractive_uniqueness`, `bessel_repulsive_supremum_four`, `nu20_finite_step_beats_free`, and `rational_bracket_ratio_bound`). Analytic PDE foundations (Friedrichs form closure, simple eigenvalue perturbation, and Sturm-Liouville oscillation) are proved in the prose of Sections \ref{sec.regular} to \ref{sec.concave} and packaged as hypotheses in the Lean assembly lemmas.

## Zero-libm C99 certifier and Python verification {#sec.c99}

Table \ref{tab:checks} summarizes the independent computational checks in `code/`. All C99 checks compile without `-lm`, `-ffp-contract=off -mno-fma -fno-builtin`, verify zero FMA instructions via `objdump -d`, produce byte-identical SHA-256 outputs across `-O0`, `-O2`, and `-fsanitize=undefined,address`, and pass paired sabotage controls (unsabotaged control passes; all four sabotaged mutants fail).

| Check | Target and range tested | Result |
|:-------------------|:------------------------------------|:------------------------------------|
| C99 Q128.256 certifier | $\nu = 20$ brackets, $S_{42}, S_{43}$, 4 mutants | `-O0 == -O2 == UBSan` (`FMA=0`); `m2 - R0 m1 >= 0.0197489915` |
| Python exact `Fraction` | $\nu = 20$ degree-80 series + FD ($c \le 10$) | `m1 in (0.1388,0.1390)`, `m2 in (0.2126,0.2129)`, `R'(0) > 0` |
| Theorem 1 FD scan | 5 backgrounds $Q \times 6$ walls $V \ge 0$ | all $R(I, Q+V) \le \sup_J R(J, Q)$; $v/u$ strictly dec. |
| Theorem 2 `mpmath` & FVM | $\nu \in \{0, 0.25, 0.5, 1, 2, 5\}$, $a \in [0.05, 0.9]$ | $F$ flips at $\nu = 1/2$; $h=0.02$ err $< 6\cdot 10^{-5}$ |
| Boundary scan | $\lambda_1 \le 0$, $V < 0$, $\nu \in [0.48, 0.52]$, $\varepsilon \to 0^+$ | all hypothesis boundaries and negative controls pass |

: Summary of C99 interval certification, exact rational verification, and boundary-hypothesis scans.\label{tab:checks}

All five verification suites in Table \ref{tab:checks} pass after the final parameter and bracket checks without relaxation or skipping.

# Concluding remarks {#sec.concluding}

We have established the universal subinterval supremum principle $\sup_{V \ge 0} R(I, Q + V) = \sup_{J \subseteq I} R(J, Q)$ for every real continuous potential $Q$ with $\lambda_1(I, Q) > 0$, proved the sharp Friedrichs Bessel order transition $\sup_{V \ge 0} R(\nu, V) = \max(4, j_{\nu, 2}^2 / j_{\nu, 1}^2)$ separating unique attainment at $V = 0$ for $0 \le \nu \le 1/2$ from unattained supremum $4$ for $\nu > 1/2$, and refuted the naive all-order concave hypothesis via a certified rational and Q128.256 interval counterexample at $\nu = 20$. The variational upper bound applies whenever the background potential satisfies $\lambda_1(I, Q) > 0$; singular backgrounds outside $L^1_{\mathrm{loc}}([0, 1))$ and effective bounds on the perturbation amplitude $c$ in higher-order concave families lie outside the scope of the theorems proved here.

# Code and data {#sec.code}

This archive holds the Lean 4 project (`lean/`), the zero-libm C99 interval certifier (`code/cert_nu20_interval.c` and `code/run_c99_cert.sh`), Python verification, boundary-scan, and figure scripts (`code/verify_bessel_supremum.py`, `code/verify_boundary_scan.py`, `code/generate_figures.py`), archived verification logs (`results/`), figures (`figures/`), and a non-specialist introduction (`intro/`). Scripts use Python 3 with NumPy, mpmath, and Matplotlib (`make check` runs all checks, `make figures` redraws both figures, `make pdf` compiles the PDFs, and `make lean` builds the Lean 4 project). The code and data are archived at https://github.com/mik-tf/subinterval-supremum-bessel-eigenvalue-ratio (DOI: 10.5281/zenodo.25837521).

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Mark S. Ashbaugh and Rafael D. Benguria, whose sharp one-dimensional eigenvalue ratio bound in *A sharp bound for the ratio of the first two eigenvalues of Dirichlet Laplacians and extensions*, Ann. of Math. [AB92], is the starting point of the subinterval comparison and Bessel threshold results developed in this paper.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), Grok (xAI), ChatGPT (OpenAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for exploratory computation, derivations, code, checks, literature search and drafting.

# References {#sec.refs .unnumbered}

- **[AB87]** M. S. Ashbaugh, R. D. Benguria, *Best constant for the ratio of the first two eigenvalues of one-dimensional Schrödinger operators with positive potentials*, Proc. Amer. Math. Soc. **99** (1987), no. 3, 598-599, doi:10.1090/S0002-9939-1987-0875408-4.
- **[AB89]** M. S. Ashbaugh, R. D. Benguria, *Optimal lower bound for the gap between the first two eigenvalues of one-dimensional Schrödinger operators with symmetric single-well potentials*, Proc. Amer. Math. Soc. **105** (1989), no. 2, 419-424, doi:10.1090/S0002-9939-1989-0942630-X.
- **[AB91]** M. S. Ashbaugh, R. D. Benguria, *Proof of the Payne-Pólya-Weinberger conjecture*, Bull. Amer. Math. Soc. (N.S.) **25** (1991), no. 1, 19-29, doi:10.1090/S0273-0979-1991-16016-7.
- **[AB92]** M. S. Ashbaugh, R. D. Benguria, *A sharp bound for the ratio of the first two eigenvalues of Dirichlet Laplacians and extensions*, Ann. of Math. (2) **135** (1992), no. 3, 601-628, doi:10.2307/2946578.
- **[AB93]** M. S. Ashbaugh, R. D. Benguria, *Eigenvalue ratios for Sturm-Liouville operators*, J. Differential Equations **103** (1993), no. 1, 205-219, doi:10.1006/jdeq.1993.1047.
- **[BH17]** J. Ben Amara, J. Hedhly, *Upper bound for the ratios of eigenvalues of Schrödinger operators with nonnegative single-barrier potentials*, arXiv:1703.02373 (2017).
- **[BL06]** R. D. Benguria, H. Linde, *A second eigenvalue bound for the Dirichlet Schrödinger operator*, Comm. Math. Phys. **267** (2006), no. 3, 741-755, doi:10.1007/s00220-006-0041-1, arXiv:math-ph/0511032.
- **[HK06]** M. Horváth, M. Kiss, *A bound for ratios of eigenvalues of Schrödinger operators with single-well potentials*, Proc. Amer. Math. Soc. **134** (2006), no. 5, 1425-1434, doi:10.1090/S0002-9939-05-08100-1.
- **[OLBC10]** F. W. J. Olver, D. W. Lozier, R. F. Boisvert, C. W. Clark (eds.), *NIST Handbook of Mathematical Functions*, Cambridge Univ. Press, 2010.
- **[Wat44]** G. N. Watson, *A Treatise on the Theory of Bessel Functions*, 2nd ed., Cambridge Univ. Press, 1944.
