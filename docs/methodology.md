# Methodology

The steps below are those carried out in [`manuscript/main.tex`](../manuscript/main.tex) and [`manuscript/supplementary.tex`](../manuscript/supplementary.tex). Section numbers refer to the article.

## 1. Point-particle variation

The environment and the endpoints are held fixed. Varying \(S_p=-m_0\int F\,\mathrm{d}s\) produces \(\nabla_U(F U_\mu)=-\nabla_\mu F\). Projection with \(g^{\mu\nu}+U^\mu U^\nu\) removes the component along \(U^\mu\) and gives the equation quoted in the article, Section “Particle mechanics and the conformal representation.”

The same section records the flat-space Legendre transform \(H_p=\sqrt{\mathbf{p}^2+m_0^2 F^2}\). Static profiles conserve this energy. Homogeneous time dependence conserves canonical momentum.

## 2. Conformal rewriting

If \(F>0\), proper time on \(\tilde g_{\mu\nu}=F^2 g_{\mu\nu}\) differs from \(s\) by the factor \(F\). Substituting that factor shows that the particle action equals \(-m_0\) times conformal proper time. The article uses this identity only for the probe action.

## 3. Matter completion

A sum of worldlines would source the scalar with distributions. The continuum calculation instead uses one smooth irrotational current \(\mathcal{J}^\mu\), with potential \(\ell\), away from caustics. The total action is the Einstein–Hilbert term with reduced Planck mass \(M\), a canonical scalar of constant potential \(V_0\), and this dust action. The environmental frame is built from \(\nabla\psi\) and requires \(Z>0\).

Diffeomorphism invariance is used on shell to obtain the exchange identity between the scalar equation and the dust stress. The supplement fixes the signs.

## 4. Background and quadratic scalar sector

The closed Einstein-static ansatz \(\psi=\kappa t\), constant \(n_0\), and constant curvature radius \(a\) solves the background constraints for every \(A,B\), because \(\nabla q=0\). Scalar harmonics on the unit three-sphere are normalized by \(\int\sqrt{\gamma}\,Y^2\,\mathrm{d}^3x=1\). The quadratic calculation keeps the lapse, shift, and scalar-sector matter variables for \(l\ge 2\). Appendices A and G treat exceptional and transverse sectors separately.

## 5. Nonzero temporal coupling

For \(B\neq 0\), the article and [`manuscript/dirac.tex`](../manuscript/dirac.tex) eliminate two elementary second-class pairs and retain seven pairs \((\pi,Q,\alpha,\zeta,\theta,\chi,v)\). The remaining bracket matrix has rank four when \(l\ge 2\), \(\kappa>0\), and \(\rho_d>0\), with the stated nonzero determinant \(e(d-e)\). Two combinations are first class. The clock conditions \(\pi=Q=0\) are available locally because their bracket with the first-class constraints has determinant \(\kappa^2\).

The arithmetic

\[
14-2\cdot 2-4=6
\]

is the reduced phase-space dimension per real harmonic, hence three canonical pairs. At \(l=1\) the displayed matrix has rank two. At \(l=0\) the gradient shift and current amplitudes used in that count are absent. Neither case is included in the three-pair statement.

Pulling back the canonical one-form leaves \(p_\alpha\mathrm{d}\alpha+p_\zeta\mathrm{d}\zeta+p_\theta\mathrm{d}\theta\). The coefficient \(r\) of \(p_\alpha^2\) is proportional to \(1/B\). The characteristic polynomial of the resulting linear system is the monic cubic \(P(z)\) in the article. Its derivation by eliminating momenta is repeated in the supplement.

## 6. Spatial-only branch

\(B=0\) is imposed in the quadratic Lagrangian, not by sending \(B\to 0\) in the reduced nonzero-\(B\) Hamiltonian. In scalar-clock gauge the lapse then has no velocity. Its primary constraint \(p_\alpha=0\) becomes second class with the lapse equation when the coefficient \(V\neq 0\). Two pairs remain. Their characteristic polynomial is the quadratic \(Q(z)\) in the article. At \(V=0\) the lapse equation no longer determines the lapse, and preservation produces a four-constraint chain that fixes the lapse and leaves one pair for \(l\ge2\). See the [classification table](master-classification.md).

## 7. Numerical check

The scan is a Cartesian product of the dimensionless ratios and harmonics listed in the article, 945 sets in total, with \(a\sqrt{\kappa}=m_0/\sqrt{\kappa}=1\). Exponents are archived in

- [`v0.5.1/closure/05_mode_spectrum.csv`](../v0.5.1/closure/05_mode_spectrum.csv)
- [`v0.5.1/closure/09_baseline_comparison.csv`](../v0.5.1/closure/09_baseline_comparison.csv)

[`scripts/verify_scan.py`](../scripts/verify_scan.py) recomputes the classification from those files at absolute tolerance \(2\times 10^{-8}\) on the stored components. It checks the root intervals and the sign of \(V\) from the parameters, rather than from a stored label. Commands and version pins are in [`environment/environment-notes.md`](../environment/environment-notes.md).

The prescribed-background integrator in `src/gdem` is a separate, earlier calculation. It is not a step in the Einstein-static constraint analysis.

## Final checks

[Reproduction](../verification/README.md) includes rational discriminants for all positive temporal couplings, 80-digit factored cubic roots, exact radial projections to degree four, a directional Hessian comparison and a separate refined transfer at wave number 24. Supplement 5.2 and 5.3 give the stationary Taylor expansion, inner scaling, residue and eigenbasis conventions. See [acceptance](../COMPLETION.md) for failures and scope.

The review additionally applies exact root isolation to the harmonic discriminant, solves a separate variational radial system to degree six and evolves a regular polynomial clock system. [Independent run](../verification/science.txt) and [method details](../independent/MATHEMATICAL_AUDIT.md) identify their scope.
