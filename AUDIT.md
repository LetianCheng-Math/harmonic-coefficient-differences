# Scope, comparison and checks

## Which question is being answered?

The [original 1984 article, p. 24, §7.2](https://www.acadsci.fi/mathematica/Vol09/vol09pp003-025.pdf#page=22) lists two bounds. The first is the coefficient-difference bound. Its authors specifically discuss the second index. The paper's negative-index coefficient $a_{-n}$ has the same modulus as $b_n$ here. We keep $h'(0)=1$ and $g'(0)=0$ throughout.

[Das, arXiv:2610.07770, Theorem 1.1](https://arxiv.org/abs/2610.07770) already gives counterexamples for all sufficiently large indices for every allowed distortion greater than one. His ratio to $n$ tends to infinity. The present lower bound has a constant ratio strictly larger than one. Its point is the absence of any exceptional initial index, even with any prescribed finite string of initial coanalytic coefficients vanishing. The work makes no claim to the first disproof of the universal inequality.

[The individual coefficient bounds](https://arxiv.org/abs/1703.02371) have different constants. For example at the second index they are $5/2$ and $1/2$. Exceeding 2 with zero coanalytic coefficient leaves room for both. [MathWorld](https://mathworld.wolfram.com/Clunie-Sheil-SmallConjecture.html) also distinguishes the three inequalities. The [2026 note on generalized examples](https://arxiv.org/abs/2602.13613) discusses separate coefficient bounds and a second class permitting a nonzero initial coanalytic derivative.

## Literature and repository check, 24 December 2026

The project review checked the cited formulations and the large-index statement and screened the titles on the arXiv math.CV monthly listings for [September](https://arxiv.org/list/math.CV/2026-09?show=2000), [October](https://arxiv.org/list/math.CV/2026-10?show=2000), [November](https://arxiv.org/list/math.CV/2026-11?show=2000) and [December to date](https://arxiv.org/list/math.CV/2026-12?show=2000). Only titles were screened in this step. Some web queries timed out. GitHub searches included combinations of Clunie, Sheil-Small, harmonic, coefficient-difference, second coefficient, Koebe, coefficient body and the arXiv identifier of Das.

* [DeepMind formal-conjectures PR 11304](https://github.com/google-deepmind/formal-conjectures/pull/11304) concerns the individual bounds in its summary.
* One repository-specific GitHub search was marked incomplete. The entire path tree of [MathNotSlop at eebab323](https://github.com/alexlegeartis/MathNotSlop/tree/eebab323d795142adbaf54b4a62104e685a63d64) was then checked for relevant names. The [Ponnusamy coefficient result](https://github.com/alexlegeartis/MathNotSlop/tree/eebab323d795142adbaf54b4a62104e685a63d64/results/analysis/ponnusamy-harmonic-coefficient-threshold) addresses near-unit bounds in a different question.
* Targeted public code searches on [solved-conjectures](https://github.com/1337isnot1337/solved-conjectures) and [kiwi-math-slopdrop](https://github.com/aadrianvv/kiwi-math-slopdrop) did not return the simultaneous statement. The [Dorff example](https://github.com/Okidoki9903/unsolved-science/blob/a1af44557f998fd9707e1ed486bcfd54cdcef195/submissions/solutions/ARXM-30046/artifacts/jakeybakeypants-dorff-counterexample/SOLUTION.md) concerns harmonic convolution.

No matching all-index construction or fixed second-index counterexample was identified in this search. Indexing gaps, other language conventions, unindexed documents and unpublished arguments prevent a priority conclusion.

## Points to check in the proof

1. A positive Jacobian alone is insufficient for global injectivity. The interpolating boundary traces have a uniform real upper bound. Escape at the point 1 is uniform along the path. Count preimages first over a large positive real point, and only then move that point through the connected complement of the final graph.
2. Both perturbation derivatives must vanish at $-1$. The Fourier moment with weight $1/(1+\cos\theta)$ supplies this condition in the transverse direction. In §7 the trace has a double zero at the exceptional endpoint, which permits the same calculation by dominated convergence.
3. The seed has small size but its derivative oscillates with order-one amplitude. The correction is a finite linear combination of fixed functions with small coefficients. The derivative of the correction coefficients contributes an even trace, so it drops out of the first sine variation.
4. The lower bound is uniform over all indices. The angular interval stays clear of both endpoints, and the Taylor remainder is bounded in the uniform norm before taking Fourier coefficients. The order of choice is $K,N$, then $s$, then $m$, then $t$. Constants in the smallness requirement on $t$ may depend on $m$.
5. The real implicit equations in §5 are valid because the cosine moments force the initial $D_j$ to be real. Only the first variation of the parameter path is used. The coefficient body in §6 requires a different set of moment conditions, leaving both real and imaginary coordinates free.
6. In §7 the moment matrix is computed before perturbation. The exact script gives determinant $7/32$ and derivative $12$, hence quadratic coefficient $24$. The optional midpoint integration gives the following values of $(a_2-2)/t^2$, agreeing to the shown digits with 512, 1024 and 2048 nodes.

| $t$ | Computed ratio |
| ---: | ---: |
| 0.001 | 23.997567304 |
| 0.0003 | 23.999781278 |
| 0.0001 | 23.999975700 |
| 0.00003 | 23.999997813 |
| 0.00001 | 23.999999757 |

These are internal checks. The numerical experiment does not give a rigorous admissible value of $t$ for a specified distortion. Existence for sufficiently small $t$ is the content of the written argument.
