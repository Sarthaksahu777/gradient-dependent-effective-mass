# Derivative-Dependent Environmental Mass Couplings: Gravitational Constraints and Stability

**GDEM — Independent Theoretical Research Summary** · Author: **[AUTHOR NAME TO BE CONFIRMED]** · Affiliation: Independent Research Project (Unaffiliated) · Unpublished · Not peer reviewed · Not experimentally validated.

Typeset one-page summary: [`research-summary.pdf`](research-summary.pdf). Full article: [`../manuscript/main.pdf`](../manuscript/main.pdf) (`manuscript/main.tex`). Supplement: [`../manuscript/supplementary-material.pdf`](../manuscript/supplementary-material.pdf) (`manuscript/supplementary.tex`).

## Research question

What happens when a probe’s effective mass depends on spatial and temporal gradients of an environmental energy-density scalar?

In the specified gravitational completion below, the rest-energy density of a canonical scalar already depends on \(\nabla\psi\). Differentiating it inside the probe mass introduces second derivatives of \(\psi\). The study asks whether the gravitational lapse constraint removes the resulting scalar mode, and how any remaining instability compares with the pre-existing instability of a closed Einstein-static universe filled with dust.

## Model

Natural units \(c=\hbar=1\) and signature \((-+++)\). The environmental velocity \(u^\mu\) and the probe velocity \(U^\mu\) are distinct future-directed unit timelike fields; the probe is excluded from \(T^{(\mathrm{env})}_{\mu\nu}\).

\[
h^{\mu\nu}=g^{\mu\nu}+u^\mu u^\nu,
\qquad
\rho_E=T^{(\mathrm{env})}_{\mu\nu}u^\mu u^\nu,
\qquad
q=\ln\!\left(1+\frac{\rho_E}{\rho_*}\right)
\]

\[
G_s=h^{\mu\nu}\nabla_\mu q\nabla_\nu q,
\qquad
G_t=(u^\mu\nabla_\mu q)^2,
\qquad
F=1+AG_s+BG_t
\]

\[
m_{\mathrm{eff}}=m_0 F,
\qquad
S_p=-m_0\int F\,\mathrm{d}s
\]

Domain conditions: \(\rho_*>0\), \(D=\rho_*+\rho_E>0\), and \(F>0\). The couplings \(A,B\) have mass dimension \(-2\).

**Specified gravitational completion:** Einstein–Hilbert gravity plus a canonical scalar with timelike gradient \(Z=-g^{\mu\nu}\nabla_\mu\psi\nabla_\nu\psi>0\), frame \(u^\mu=-\nabla^\mu\psi/\sqrt{Z}\), and \(\rho_E=Z/2+V_0\), coupled to one positive-density irrotational dust current on a closed Einstein-static background of radius \(a\) with \(\psi=\kappa t\) (\(\kappa>0\)) and \(\rho_d=m_0 n_0>0\). This is a particular completion, not a universal prescription for arbitrary environmental matter.

## Methodology

1. Covariant variation of the point-particle action at fixed environment and flat-space Hamiltonian analysis.
2. Exact conformal metric representation \(\tilde g_{\mu\nu}=F^2 g_{\mu\nu}\) of the point-particle action for \(F>0\).
3. Continuum completion with a canonical scalar clock and a single-stream irrotational dust action.
4. Dirac Hamiltonian constraint analysis of the quadratic scalar sector (\(l\ge 2\)) at \(B\neq 0\), plus an independent \(B=0\) reduction.
5. Characteristic polynomial reduction for perturbations \(e^{\sigma t}\) with \(z=\sigma^2\) and \(\tau_a=a^{-2}\), followed by sign tests at \(z=0,\tau_a\).
6. Computational consistency checks against a 945-set dimensionless harmonic scan (4,860 spectrum rows + 540 comparison rows) and symbolic rank verification.

## Principal findings

**Point-particle dynamics and conformal form:**

\[
U^\nu\nabla_\nu U^\mu=-(g^{\mu\nu}+U^\mu U^\nu)\nabla_\nu\ln F,
\qquad
\tilde g_{\mu\nu}=F^2 g_{\mu\nu}\implies S_p=-m_0\int\mathrm{d}\tilde s.
\]

The conformal rewriting is exact for the point-particle action wherever \(F>0\). It does not establish an equivalence between complete gravitational field theories.

**Degrees of freedom (specified nonzero-\(B\) branch):** After eliminating two elementary second-class pairs, seven pairs remain. For \(\rho_d>0\), \(\kappa>0\), \(B\neq 0\), and generic scalar harmonics \(l\ge 2\), the six nontrivial constraints yield a rank-4 Poisson bracket matrix: two independent first-class constraints and four second-class constraints (two pairs). The reduced phase space has dimension \(14-2(2)-4=6\), i.e., **three scalar canonical pairs**. The uncoupled canonical-scalar plus irrotational-dust theory on the same background has two scalar pairs.

**Stability and Hamiltonian sign:** With \(\tau_a=a^{-2}\) and \(z=\sigma^2\), perturbations obey the monic cubic

\[
P(z)=(z-\tau_a)(z^2+4rVz-rH_0)-rJz,
\qquad
r=-\frac{D_0^2}{4\mu m_0 B\kappa^4}.
\]

- **\(B<0\)** (\(r>0\)): Exactly three simple roots \(z_1<0<z_2<\tau_a<z_3\) — one oscillatory pair and two real growth/decay pairs, with the second rate strictly above \(1/a\).
- **\(B>0\)** (\(r<0\)): At least one positive root lies in \((0,\tau_a)\). The remaining two roots are both negative, both positive, or complex conjugates (all three occur on the grid: 256, 64, and 85 of 405 sets). Along \(p_\alpha\), \(r p_\alpha^2\) is unbounded below; for \(B<0\), the cross term \(m_0\alpha p_\theta\) still leaves the quadratic Hamiltonian indefinite. An unbounded Hamiltonian direction is distinct from a spectral growth rate.
- **\(B=0\)** (reduced independently from the quadratic Lagrangian, not the singular \(B\to 0\) limit): Regular branch (\(V\neq 0\)) has two scalar pairs and quadratic \(Q(z)=(z-\tau_a)(4Vz-H_0)-Jz\). One root always lies in \((0,\tau_a)\). Positive \(A\) adds a second real root above \(\tau_a\) only for \(V>0\), past the singular kinetic crossing \(k_l=(2\eta_s)^{-1/2}\).

**Baseline and numerical checks:** The uncoupled Einstein-static background (\(A=B=0\)) already carries one real growth rate below \(1/a\). Across the 945 archived parameter sets (`x, y, Ahat, Bhat, l`; \(a\sqrt{\kappa}=m_0/\sqrt{\kappa}=1\)), every set has a real rate below \(1\), all 405 \(B<0\) sets have a second real rate above \(1\), 405 \(B>0\) sets split 256 / 64 / 85, and 135 \(B=0\) sets split 112 (\(V<0\)) / 23 (\(V>0\)). Comparing matrix eigenvalues with analytic polynomial roots yields max unit-floor error \(8.1104\times 10^{-11}\) and max strict relative error \(9.0677\times 10^{-11}\). A single-point 80-digit check agrees to \(1.4211\times 10^{-13}\) and does not establish global conditioning.

## Limitations

The three-pair count and stability bounds apply only to this canonical-scalar completion, closed Einstein-static background, and generic \(l\ge 2\) harmonics (\(l=0,1\), vector, and tensor modes excluded). The environmental frame requires a timelike scalar gradient (\(Z>0\)). The dust action assumes a single irrotational stream away from caustics. The background itself is already unstable below \(1/a\). The numerical checks establish internal consistency of the quadratic calculation—not nonlinear stability, a physical UV cutoff, or experimental validation. Prior-art gradient/disformal/scalar-fluid operators exist in the literature (Bekenstein 1993; Noller 2012; Ballesteros 2015; Koivisto et al. 2015; Langlois & Noui 2016; Deffayet & García-Sáenz 2020; Naruko et al. 2023; Ikeda et al. 2023; Drobczyk 2025; De Vicente 2026). Further independent academic review is required.

## Research status

Independent theoretical research prepared for academic review. Unpublished, not peer reviewed, and not experimentally validated. Author name, license, and venue remain provisional.
