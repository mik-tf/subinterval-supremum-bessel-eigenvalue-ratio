# Provenance

Author model family: Gemini (Google)
Referee model family: ChatGPT (OpenAI), Grok (xAI), Qwen (Alibaba)
Priority auditor model family: ChatGPT (OpenAI)

## Commit log

| Date (UTC) | Commit | Milestone |
|:--|:--|:--|
| 2026-12-30 | v1.0 | Initial manuscript, Lean 4 formalization, zero-libm C99 Q128.256 certifier, Python checks, and cross-family priority & referee audits. |

## Authorship

- Idea and mathematical direction: Michaël Perreault.
- AI assistance: disclosed in the paper's `Use of AI` section using canonical product-family names (`Gemini (Google)`, `Grok (xAI)`, `ChatGPT (OpenAI)`, `Qwen (Alibaba)`), checked by an independent cross-family referee.

## Unformalized-Prose Lemma Inventory

| Lemma / Result | Status (new or cited) | Why not in Lean/C99 | Checked by independent referee family |
|:--|:--|:--|:--|
| Ashbaugh-Benguria 1D ratio bound ([AB87; AB92]) | cited | Classical Sturm-Liouville theorem outside the finite Lean kernel | ChatGPT (OpenAI), Grok (xAI) |
| Lemma 1 (Wronskian monotonicity and Hadamard endpoint variation) | new | Analytic ODE/Dirichlet variation outside Mathlib; algebraic squeeze `endpoint_squeeze` and `no_positive_wall_max` proved in Lean 4 | ChatGPT (OpenAI), Grok (xAI) |
| Lemma 2 (Diagonal continuity and Feynman-Hellmann exclusion) | new | Uniform min-max asymptotics and Feynman-Hellmann derivative outside Mathlib; logical contradiction `envelope_bound` proved in Lean 4 | ChatGPT (OpenAI), Grok (xAI) |
| Continuous wall approximation (Theorem 1 lower bound) | new | Weak `H_0^1` compactness outside Mathlib; supremum assembly `subinterval_supremum_assembly` proved in Lean 4 | ChatGPT (OpenAI), Grok (xAI) |
| Lemma 3 (Friedrichs form domain and two-sided regular exhaustion) | new | Singular quadratic-form closure, Hardy boundary vanishing, and Sobolev embedding outside Mathlib | ChatGPT (OpenAI) |
| Lemma 4 (Virial identity, `F'(a) != 0`, and `h -> 0` asymptotics) | new | Analytic ODE virial identity and Rayleigh-Schrodinger expansion outside Mathlib; `shell_no_stationary` proved in Lean 4 | ChatGPT (OpenAI) |
| Theorem 2 uniqueness (`0 <= nu <= 1/2`) and iterated inner-step limit (`nu > 1/2`) | new | Form-domain perturbation and Hardy/log cutoffs `W(0^+) = W(1^-) = 0` outside Mathlib; algebraic dichotomies `bessel_attractive_uniqueness` (`V = 0` outside `<= 2` zeros of `D`) and `bessel_repulsive_supremum_four` proved in Lean 4 | ChatGPT (OpenAI) |
| Lemma 5 / Theorem 3 (`nu = 20` Sturm spacing and `R'(0) > 0` sign) | new | Sturm comparison spacing proved in prose; outward numerical brackets certified in exact `Fraction` and zero-libm C99 Q128.256 arithmetic, and `concave_failure` proved in Lean 4 | ChatGPT (OpenAI) |

## Cross-Family Adversarial Priority Audit

- Auditor model family: ChatGPT (OpenAI)
- Adjacent works audited (theorem statements, intermediate estimates, and accessible proof bodies checked): [AB87], [AB89], [AB91], [AB92], [AB93], [BH17], [BL06], [HK06].
- Scope note: Inspected theorem statements, intermediate estimates, and accessible open proof bodies (arXiv preprints, open PDFs, and publisher records), going beyond title/abstract keyword searches; paywalled journal texts ([AB91], [AB92], [AB93]) were assessed via indirect bibliographic abstracts, reviews, and related open records rather than direct full-text inspection.
- Verdict: CLEAR within the surveyed literature and indirect records above. None of those surveyed works establishes the regular subinterval supremum identity $\sup_{V \ge 0} R(I, Q+V) = \sup_{J \subseteq I} R(J, Q)$ for attractive backgrounds with $\lambda_1(I, Q) > 0$, the sharp Friedrichs Bessel order transition at $\nu = 1/2$, or the certified $\nu = 20$ concave counterexample.

## Not done

- No human referee has examined the proof.
- The Lean 4 project verifies the structural, algebraic, and variational-assembly core (`endpoint_squeeze`, `no_positive_wall_max`, `envelope_bound`, `shell_no_stationary`, `concave_failure`, and assembly theorems); the analytic PDE and Sturm-Liouville foundations are proved in the paper prose.
