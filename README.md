# Universal Subinterval Supremum Principle for One-Dimensional Schrödinger Eigenvalue Ratios and the Sharp Bessel Order Transition

Michaël Perreault, ORCID [0009-0003-0017-7658](https://orcid.org/0009-0003-0017-7658), Independent researcher.

Version 1.0.1, 2026-12-31.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25837521.svg)](https://doi.org/10.5281/zenodo.25837521)

Archived at [doi:10.5281/zenodo.25837521](https://doi.org/10.5281/zenodo.25837521).

For a regular one-dimensional Schrödinger potential with positive principal Dirichlet eigenvalue, adding nonnegative perturbations can push the eigenvalue ratio at most as high as the largest ratio on a subinterval of the background problem. Applied to the Friedrichs Bessel operator on `(0, 1)`, this yields a sharp order transition at `nu = 1/2` and a certified counterexample to the all-order concave hypothesis at `nu = 20`.

## Main results

- **Regular subinterval supremum principle (Theorem 1).** Let `Q in C(I)` be real-valued on a compact interval `I` with `lambda_1(I, Q) > 0`. Then `sup_{V in C(I), V >= 0} R(I, Q + V) = sup_{J subseteq I} R(J, Q) >= 4`.
- **Sharp Friedrichs Bessel order transition (Theorem 2).** For `nu >= 0`, `q = nu^2 - 1/4`, and `V in L^1_loc([0, 1))`, `V >= 0`, `sup_{V >= 0} R(nu, V) = max(4, j_{nu, 2}^2 / j_{nu, 1}^2)`, attained uniquely by `V = 0` a.e. for `0 <= nu <= 1/2`, and unattained for `nu > 1/2` (approached by inner barriers `M 1_{(0, a)}` as `a -> 1^-`, `M -> infinity`; every fixed `nu > 1/2` is beaten by a finite inner step).
- **Refutation of all-order concave hypothesis (Theorem 3).** At `nu = 20` and `V_c(r) = c(1 - r)`, `R'(0) = (m_2 - R(20, 0) m_1) / j_{20, 1}^2 > 0`, certified with exact rational and zero-libm Q128.256 outward-rounded interval arithmetic (`0.1388 < m_1 < 0.1390`, `0.2126 < m_2 < 0.2129`, `R(20, 0) <= 1.40`).

## Contents

| Path | What it is |
|:--|:--|
| `paper.md`, `subinterval-supremum-bessel-eigenvalue-ratio.pdf` | the research paper |
| `intro/intro.md`, `intro/intro.pdf` | an introduction for non-specialists |
| `lean/` | Lean 4 project on Mathlib v4.36.0 (`Challenge.lean` + full proofs) |
| `code/` | zero-libm C99 Q128.256 certifier, Python rational/spectral checks, figure scripts |
| `figures/` | the two figures, as PDF and PNG |
| `results/` | archived check outputs, C99 log, Lean build log, and file checksums |
| `PROVENANCE.md` | how the paper was made and what has not been done |

## Verification

```
pip install -r code/requirements.txt
make check      # exact rational, mpmath, NumPy, and boundary-scan checks
make c99        # zero-libm C99 Q128.256 certifier (-O0 == -O2 == UBSan, FMA=0, sabotage tests)
make figures    # redraws both figures
make pdf        # builds paper and intro PDFs via mdtexpdf
make lean       # needs elan; downloads the Mathlib cache and builds Lean
```

The Lean 4 project (`lean/`) builds cleanly (`lake build`, 6,378 jobs, exit 0) with zero `sorry`, zero `native_decide`, and standard axioms (`[propext, Classical.choice, Quot.sound]`) across all 12 public theorems, verified by `leanchecker` and `lean-challenge-check` against `lean/Challenge.lean`.

## Cite as

Michaël Perreault, *Universal Subinterval Supremum Principle for One-Dimensional Schrödinger Eigenvalue Ratios and the Sharp Bessel Order Transition*, research paper, version 1.0.1, 2026. See `CITATION.cff`.

## Licenses

The text and figures are licensed under CC BY 4.0 (`LICENSE-paper.md`). The accompanying code and Lean project are licensed under the MIT License (`LICENSE`).
