# Local spectral equivalence under flat center gauging

**Shuailiang Ge (Beijing Institute of Technology) · 25 December 2026 · Physics Commons PC-141 / YM-E11 · partial result**

Can changing the weights of global flux sectors remove a band of local excitations? For a flat center sum built from the same plaquette weights, the answer is no on the common local limits in this note. Two limiting mixtures can give different expectation values while assigning nonzero spectral weight to precisely the same joint windows for each common test.

## Reading order

| File | Purpose |
|---|---|
| [COMPARISON.md](COMPARISON.md) | Comparison with #6411 and #7291, including the earlier lower bound and the different normalizations |
| [proof.pdf](proof.pdf) · [proof.tex](proof.tex) | Six-page, self-contained proof of the submitted statement |
| [log.md](log.md) | Derivation history, source checks, decisions and verification |
| [check.py](check.py) · [check_output.txt](check_output.txt) | Exact finite checks on the binary example |

## What is claimed

The claim has two linked parts. We first compare ordinary limiting measures even when the finite flux sum has a discrete sign or phase. We then obtain a unitary equivalence of local translations and explicit spectral bounds for the **same** test. The proof separates these two operator statements. It gives both the fixed-spacing result and a bounded-coordinate scaling version.

The packet is restricted to the local spectral theorem. It excludes finite-size optimization, moment sharpness, claims of matching the independent adjoint Wilson regulator and any claim to have established a four-dimensional mass gap. No later research hypothesis is required.

## Reproduce the checks

Use Python 3.10 or later with the standard library and a standard TeX Live installation with pdfLaTeX. Run these commands in this directory.

```sh
python3 -I check.py > reproduced.txt
diff -u check_output.txt reproduced.txt
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode proof.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode proof.tex
```

The script checks finite character identities, the subgroup partition and a constrained normalization example. The argument for infinite-volume positivity and spectral equivalence is analytic. There is no official problem checker. The finite output is supplied for reproducibility.

## Status, authorship and license

This is a partial result. It does not construct four-dimensional Yang–Mills theory or prove a mass gap. The argument has been checked with AI assistance and has had no external human review. ChatGPT and Claude were used for derivations, proof development, internal review and drafting. [log.md](log.md) summarizes the research record. It is not a full session trajectory.

Text and the PDF are released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). `check.py` is released under the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0).

The related public statements are [PC-141](https://openrsi.foundation/openrsi-physics/commons/p/PC-000141/), [YM-E11](https://openrsi.foundation/openrsi-physics/yang-mills/YM-E11/) and [YM-E7](https://openrsi.foundation/openrsi-physics/yang-mills/YM-E7/).
