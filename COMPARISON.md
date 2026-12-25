# What changes relative to #6411 and #7291?

**Scope.** This is a comparison of theorem statements and proofs at two pinned versions. We use the submissions as baselines. We make no claim of priority over unpublished work and give no verdict on their independent results.

| Submission | Materials examined |
|---|---|
| [Denis Titov, #6411](https://github.com/OpenRSI-Foundation/physics-commons/issues/6411) | [Proof index at 1b0fd59](https://github.com/DTitovAI/physics-commons-research/blob/1b0fd59c4fd3e37cca006b3e61f1d23b3747a559/pc-141-ym-e11-central-flux/proof.md), especially [Part 1](https://github.com/DTitovAI/physics-commons-research/blob/1b0fd59c4fd3e37cca006b3e61f1d23b3747a559/pc-141-ym-e11-central-flux/1-flux.md), [Part 2 including its final paragraph](https://github.com/DTitovAI/physics-commons-research/blob/1b0fd59c4fd3e37cca006b3e61f1d23b3747a559/pc-141-ym-e11-central-flux/2-phases.md) and [Part 4](https://github.com/DTitovAI/physics-commons-research/blob/1b0fd59c4fd3e37cca006b3e61f1d23b3747a559/pc-141-ym-e11-central-flux/4-wilson.md) |
| [Haoyu Sun, #7291](https://github.com/OpenRSI-Foundation/physics-commons/issues/7291) | [Proof at 325fb23](https://github.com/DavetheSlayer/pc-141-yang-mills/blob/325fb230969447d77ec55abdc50e79e04d556341/ym-e11/proof.md), especially Theorem 1, parts 1–3, and Theorem 4 |
| Present note | [Theorem and proof](proof.pdf), equations (1)–(6), [source](proof.tex) |

## 1. Match the normalizations first

Write $q=\#K$. In the unsigned case the earlier equal-prior average is $N=q^{-6}\sum_b Z_b$. Our columns are $T_b=Z_b/Z_0[1]$, with $P=\sum_b T_b$, $M=P(1)$ at the given regulator or in a common limit. Thus the two normalized unsigned sums coincide. With $c$ as in #6411,

$$
\mu_f=P/M,\qquad c=q^6/M,\qquad c q^{-6}=1/M.
$$

In particular the upper constant $q^6/M$ and the unsigned periodic contribution $1/M$ are already present in this normalization. The example $C=36$ concerns a different, **signed** sum. It is no improvement of 64 for the unsigned sum. We claim no optimality for 36.

## 2. Comparison with #6411

| Earlier result | Relation to the present note |
|---|---|
| Theorem 1 and Part 1, Eq. (4). Three spatial reflections control an unsigned average and individual columns by periodic reflected products. | We use the same site cut and unitary boundary shifts. We place contractible tests in a common local lift. For a fixed magnetic row we repeat reflections along one direction to control the ordinary variation of a character-weighted functional. No claim is made for the elementary cut or the eight-copy estimate. |
| Theorem 2. Separated clustering gives equal limiting readings. | In our setting the periodic law may be mixed. Ergodicity gives equality as a corollary. The main conclusion concerns which spectral support survives when expectations differ. Our bounded-law framework does not cover every field implementation in Theorem 2. |
| Theorem 3. A dense phase family in $L^{64}$ and convergence of separated products in $L^8$ give a bounded density. | We first compare measures on the common observation space, before disintegration. No phase-space density or separated-product limit is assumed. For a scaling application we require bounded local coordinates with controlled support and periodic mean-square translation continuity for the OS conclusion. |
| End of Part 2. A nonnegative approximation to phase indicators gives $h\ge c_*q^{-6}$. | **This is an earlier lower bound.** For unsigned ordinary tests the periodic term alone suffices. For a signed or complex angle that argument fails. Section 3 partitions all nonzero fluxes and proves positivity of the limiting remainder. |
| Theorems 4 and 5. Unconstrained marks, defects and a sharp $SU(3)$ estimate. | Outside the claim. We impose flatness from the start and do not estimate the probability of enforcing it. |
| Theorem 6. An integrated covariance condition passes a given gap to a faithful Wilson endpoint. | Different endpoints. Our comparison is exact on a common flat-sum limit. We do not verify this condition or construct the faithful endpoint. |

## 3. Comparison with #7291

| Earlier result | Relation to the present note |
|---|---|
| Theorem 1.1. A vertex cover of the chosen flux planes gives powers $2,4,8$. | We claim no novelty for this counting or the projection argument. Our repeated reflections enlarge one interval as the torus grows. Their purpose is to deduce ordinary measure positivity in the limit. |
| Theorem 1.2. Electric character projections, magnetic averaging and a Parseval estimate over all six-coordinate characters. | Section 2 uses that projection. Our example has weight $(-1)^{e\cdot m}$, whose electric character **depends on the magnetic row**. It is not one global character of $K^6$. Summing positive reflected forms over rows is immediate. The extra step proves an ordinary lower bound even after subtracting the periodic term. |
| Theorem 1.3. Subset-dependent $L^{4^\tau}$ density and $L^{2^\tau}$ clustering assumptions yield phase domination. | We address all six coordinates with an admissible angle. We use limits of bounded cylinder laws. Our argument gives bounds in both directions on those laws and hence on their ergodic mixtures. We claim no reduction of a moment exponent in that phase-space theorem. |
| Theorems 2 and 3. Single-face optimization, short closed chains and defect estimates. | Outside the claim. There is no assertion about the weights of nonflat configurations or any cluster expansion. |
| Theorem 4. Signed rate integrals, a finite-time upper enclosure on low-energy weight and reverse Wilson transfer. | Equation (2) compares **both** sides of every joint Borel spectral window for a common local test, including momentum. Its input is invariant measure order at the flat endpoint. It supplies no signed rate budget between Wilson actions. |

## 4. The proposed contribution

1. **Ordinary measure order for a full discrete angle.** Restrict to fluxes with a specified first nonzero coordinate. An axis outside that plane makes the nonzero condition magnetic. Earlier zero coordinates leave an electric subgroup. Each restricted character sum is reflection positive along this axis, and the one-direction estimate (5) makes its limit an ordinary positive measure. Summing gives the lower bound in (1). For the upper bound, ordinary positive character rows give column domination by Fourier inversion.
2. **The same test in both spectral measures.** An invariant density bounded above and below gives a unitary by multiplication by its square root. That unitary changes the test. To retain the test, apply reflection positivity separately with the two nonnegative weights $r-1/M$ and $C/M-r$. The identity on test classes then intertwines the joint spectral projections with explicit norm bounds. This yields (2). The invariant-density technique itself has earlier precedents: [Fröhlich (1977)](https://doi.org/10.1016/0001-8708(77)90119-0), Theorems 2.16 and 2.19, and [Goldstein and Guevara, scalar QED₃](https://hexagonmath.org/pdf/2611.00321v2), Appendix A, Lemma A.16, Theorem A.18 and Corollary A.29.
3. **A scaling statement with its assumptions exposed.** Estimate the mesh rounding error before taking limits, using only a periodic continuity input on the bounded measurements. Every common subsequential limit obtained this way has the comparison on its generated OS space. Neither totality in the target Yang–Mills theory nor the required iterated limits are inferred.

The closest overlap is the unsigned case on a mixture with enough nonnegative approximants. There the earlier density bounds already suggest an OS consequence once one has an invariant density on a common path space. We therefore emphasize the proof of that input for the full angle and the explicit same-test conclusion. The current claim does not include optimal moment orders or a construction of the Yang–Mills mass gap.
