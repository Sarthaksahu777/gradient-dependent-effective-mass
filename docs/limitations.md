# Limitations and open questions

This page collects the limits stated in the manuscript’s discussion and the limits of the repository as a citable record. It does not add exclusions beyond those sources.

## Scope of the theorems

The three scalar pairs are a quadratic, per-harmonic count for one action: Einstein gravity, one canonical scalar with \(Z>0\), and one positive-density irrotational dust current, on one closed Einstein-static background, at \(B\neq 0\) and generic \(l\ge 2\). Changing the environment, the probe, the background, or the harmonic sector requires a new constraint analysis.

The environmental velocity is \(u^\mu=-\nabla^\mu\psi/\sqrt{Z}\). At \(Z=0\) that frame is undefined. The probe velocity remains a different vector; the dust potential forces the continuum probe flow to be irrotational.

\(l=0\) and \(l=1\) are outside the generic rank count. Vector and tensor perturbations are outside the quadratic scalar calculation.

## Stability

The Einstein-static scalar-clock dust solution already has a real growing mode with \(0<\sigma<1/a\) when the coupling vanishes. Reports of instability have to say whether they mean that baseline mode, the additional real rate for \(B<0\), a negative direction of the reduced Hamiltonian, or a complex quartet.

The reduced Hamiltonian at nonzero \(B\) is indefinite for both signs of \(B\), for different algebraic reasons. Indefiniteness is not a value of \(\sigma\). The \(B=0\) branch cannot be read off by expanding the nonzero-\(B\) Hamiltonian in small \(B\), because the kinetic coefficient \(r\) diverges as \(1/B\).

No nonlinear stability statement is proved. A real rate at one harmonic is not interpreted as a tachyonic mass. The large-harmonic estimate \(z\sim(A/B)k_l^2\) has no cutoff at which the derivative expansion, the single-stream description, and the neglect of probe size are simultaneously controlled.

## Matter model

The single-stream dust action does not describe multistreaming. Point sources require a rule for self-fields and for products of distributions; the manuscript does not supply one. A canonical scalar clock does not represent an arbitrary environmental stress tensor. The quadratic spectrum on a uniform background depends on the slope of \(q(\rho_E)\), so it does not by itself establish the logarithmic shape.

## What the numerics certify

The 945-set archive and `scripts/verify_scan.py` check internal agreement of the stored eigenvalues, the sign tests, and Table 1. They do not fit observations, and they do not sample a continuum limit. The classification tolerance in the checker is \(2\times 10^{-8}\) on the stored real and imaginary parts.

The root package `src/gdem` integrates a prescribed flat-space factor

\[
F=1+\alpha\ell_s^2|\nabla q|^2+\beta (c\tau_t)^2 \dot q^2
\]

on synthetic profiles. Those runs are illustrations of that ansatz. They are not outputs of the Einstein-static quadratic theory. `experiments/run_all.py` overwrites `results/` and was not rerun for the documentation pass. `v0.5/tests/test_independent_derivations.py` does not collect, because line 117 is a stray `\n` token. The failure was left as it stands.

## Repository and attribution

The publication branch `main` is branched from `v0.5.1` (`abab16d`) while preserving all four historical branches unchanged.

The author string is `[AUTHOR NAME TO BE CONFIRMED]` (see [`manuscript/layout.tex`](../manuscript/layout.tex) and [`CITATION.cff`](../CITATION.cff)). There is no confirmed institution, supervisor, ORCID, DOI, funding statement, or publication status. Formal AI-assistance disclosure wording remains undecided. No license has been chosen, so the repository grants no right to reuse the text, figure, code, or data.

## Open research questions

Questions stated or left open by the article:

- Does a controlled short-distance completion remove, or keep, the fast root of \(P(z)\)?
- Can the positive-\(A\) kinetic threshold be placed relative to an independent coarse-graining scale?
- What constraint count replaces the generic \(l\ge 2\) count at \(l=0\), \(l=1\), and on the surface \(V=0\)?
- How should self-fields of localized probes be defined so that the exchange identity survives?
- Which parts of the quadratic spectrum persist at nonlinear order, and on backgrounds other than Einstein-static?

Questions that are administrative rather than scientific, and that block a public release: author name, adoption or replacement of the draft assistance disclosure, license, and which untracked files belong in the git history.
