# Uniform scalar evolution and a singular coupling limit in an Einstein-static derivative mass model

**Sarthak Sahu** · Independent researcher · [sar2tech@gmail.com](mailto:sar2tech@gmail.com)

**v1.0.0 · Manuscript prepared for independent technical review**

[Read the paper](manuscript/pdf/GDEM-Manuscript.pdf) · [Technical supplement](manuscript/pdf/GDEM-Supplementary.pdf) · [One-page summary](manuscript/pdf/GDEM-Research-Summary.pdf) · [Reviewer ZIP](https://github.com/Sarthaksahu777/gradient-dependent-effective-mass/releases/download/v1.0.0/GDEM-Review-v1.0.0.zip)

Can a small temporal derivative coupling be removed when short waves oscillate? The lowest harmonic can prevent that limit. The paper derives the threshold and shows how the approximation depends on which initial data are prepared.

## Main results

In Einstein gravity a timelike canonical scalar provides a clock. Conserved, single-stream potential dust has a mass depending on spatial and temporal gradients of the clock's rescaled log density. The results concern linear scalar harmonics with l ≥ 2 on a closed Einstein-static background.

- For nonzero temporal coupling B the fixed-time evolution is bounded on the specified weighted Sobolev space exactly when A/B < 0. At A = 0 the fastest real part grows as the square root of wavenumber.
- Approach B = 0 from the opposite-sign side at fixed nonzero A. In the norm scaling the acceleration coordinate by √|b|, where b is proportional to −B, the uniform group bound holds exactly for **A < 0 or A > D₀²/(16RC)**. Here C is the squared clock slope, R the dust density and D₀ the shifted density in radius units. The threshold is for the linear gradient law.
- In that region the error in the four projected variables is O(√|B|) with one spatial derivative gained. On the invariant graph it is O(|B|) with two derivatives gained. A fast oscillator remains in the full data.

**Physical limits.** Exponential growth persists and the Hamiltonian is indefinite. No physical cutoff, nonlinear continuation, compact-slice integrability or observational validation is established. The manuscript discloses extensive AI assistance. This work has not undergone independent peer review.

## Read and reproduce

Start with [the reviewer guide](review/guide.md). The [main TeX](manuscript/main.tex) includes [the singular-limit proof](manuscript/limit.tex). The [supplement source](manuscript/supplementary.tex) includes the action variation and [projector calculation](manuscript/estimates.tex). See the [bibliography](manuscript/references.bib) and [novelty assessment](literature/novelty-assessment.md).

From the repository or extracted ZIP root with an activated fresh Python 3.14 environment, run

~~~sh
python -B verification/package.py
python -m pip install -r requirements.txt
python -m pip check
python -B verification/reproduce.py build/checks
~~~

See the [reproduction guide](verification/reproduction-guide.md) for the PDF build and [verification record](verification/verification-report.md) for tolerances and outcomes. The code uses deterministic inputs and [80 reference rows](data/checks.csv).

## Citation and history

Cite Sarthak Sahu (2027), *Uniform scalar evolution and a singular coupling limit in an Einstein-static derivative mass model*, manuscript for independent technical review, [v1.0.0](https://github.com/Sarthaksahu777/gradient-dependent-effective-mass/releases/tag/v1.0.0). [Citation metadata](CITATION.cff) · [Version history](CHANGELOG.md)

No project licence has been selected. Please contact the author about reuse or technical corrections.
