# Research and verification log

**PC-141 · YM-E11 · 25 December 2026**

This is a summary of the research record and of the preparation of the shorter proof. It is not a full session export or a claim of priority. Dates use Shanghai time.

## 24 December 2026 — research manuscript

The earlier research manuscript developed the flat-flux comparison using site cuts and finite-volume bounds. The sources of the proof are the common local lifts, the reflected kernels, a partition by the first nonzero plane, invariant path-space densities and the comparison of both reflected norms. The work was AI-assisted. A separate internal review checked the projection and the difference between the two intertwiners.

Two shortcuts fail. Subtracting the periodic column from the full sum can spoil the positive projection on a cut. A second shortcut would integrate an ordinary measure inequality against a reflected product that can change sign. The first problem motivates the partition. The second requires reflection positivity for the differences of invariant densities.

## 25 December 2026 — submission version

1. Checked the public [roadmap](https://github.com/OpenRSI-Foundation/openrsi-physics/blob/main/data/yangmills.json), [instructions](https://openrsi.foundation/openrsi-physics/join.txt) and [solution form](https://github.com/OpenRSI-Foundation/physics-commons/blob/main/.github/ISSUE_TEMPLATE/submit-solution.yml). Selected the optional comparison route in YM-E11. YM-E7 is related.
2. Compared the issue bodies and the pinned proof materials of [#6411](https://github.com/OpenRSI-Foundation/physics-commons/issues/6411) and [#7291](https://github.com/OpenRSI-Foundation/physics-commons/issues/7291). At the time of review #6411 carried the accepted label and #7291 was awaiting review. The [comparison](COMPARISON.md) gives the exact revisions. Detailed reading focused on the flux, phase and transfer statements. Results on unrelated defect constants are listed for scope only. No overall review verdict on either submission is implied.
3. Corrected an initial reading of #6411. Its Part 2 also derives a lower bound with nonnegative lattice approximants to phase indicators. In the positive sum the periodic term alone gives the elementary lower bound. Removed any novelty claim for that observation and for the vertex-cover reflection powers.
4. Shortened the long proof for the limiting claim. Use dyadic reflected copies along one direction, pass from variation to positivity of each character row and apply finite Fourier inversion. A complementary axis for each first nonzero plane suffices. The finite-size error estimates and the unbounded moment theorem are outside this version. Checked that the argument permits moving seams, missed transverse cuts and a limiting row of mass zero.
5. Checked the two maps on OS classes. The square-root multiplier gives a unitary. The identity gives the bound on spectral projections for a common test. For the scaling version the rounding error is controlled at finite mesh before using the limit law. No mass assumption, faithfulness of the quotient endpoint or exchange of physical limits is used.
6. The earlier research log records checks of Fröhlich (1977), Theorems 2.16 and 2.19, including the invariant-density argument, and the classical reflection literature. During preparation of this draft the direct DOI resolver for the former did not supply the full text again. The proof in Section 4 spells out the needed argument. The note and issue list the public references. Before release the citation of Goldstein and Guevara, Appendix A, was restored from the earlier research log. That log records it as a direct precedent for the invariant-function and square-root steps.

## Verification

The commands are in [README.md](README.md). An initial offline Tectonic attempt lacked the cached LaTeX format. The final PDF was built using pdfLaTeX twice with shell escape disabled, after initializing a local format from the installed TeX Live files. The result had six pages. The final build log had no overfull boxes, missing characters or unresolved references. Page renders and the embedded reference URLs were inspected.

In the first run of the binary example, a negative exponent of the integer minus one produced a floating-point sign, which Python rejected in a two-argument Fraction. Reducing the exponent modulo two before exponentiation keeps every sign integral. The corrected script passed all assertions. It counts 64 fluxes, 36 positive signs, a signed sum of 8 and six nonzero parts of sizes 32, 16, 8, 4, 2 and 1. The hard-constraint illustration gives 1/9, 8/9 and 1/2. These checks concern finite arithmetic only.

The research and checking workflows used ChatGPT and Claude. ChatGPT prepared this shorter submission version. Before release Claude read the shorter proof again, step by step, found no blocking error, reran `check.py` and rebuilt the PDF. This was an AI check. The proof has had no external human review.
