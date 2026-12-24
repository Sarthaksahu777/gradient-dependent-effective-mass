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

on synthetic profiles. The historical v0.5 syntax error was repaired before the integrated suite ran.

## Scope of the revision

The exceptional sectors are reduced in Appendix A. The expanding result is conditional on the regularity assumptions in Appendix B. The full list of [open questions](open-questions.md) includes compact-space integrability and the projected nonlinear equations. No license has been selected.

## Final scope

The stationary smooth-law result assumes unit background mass factor and zero direct q slope. The inner expansion needs separate treatment at coalescence. The growth shift assumes a prepared linear mode. The formally invertible radial recursion has no proved convergence radius. The fast lapse test is specific to one excitation. The quadrupole example admits unbounded continuum growth at large harmonic number. The refined transfer at k=24 is finite-time evidence only. The scalar clock reaches its boundary near 0.354424413475 for the specified homogeneous data. [Remaining questions](open-questions.md) include the unresolved rank surfaces, physical matching and matter assumptions.
