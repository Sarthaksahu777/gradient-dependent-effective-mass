# Theoretical framework

This note records the definitions used in [`manuscript/main.tex`](../manuscript/main.tex). It does not extend them.

## Probe coupling

Signature \((-+++)\), \(c=\hbar=1\). A future unit environmental velocity \(u^\mu\) defines the projector \(h^{\mu\nu}=g^{\mu\nu}+u^\mu u^\nu\). Environmental rest-energy density and the logarithmic map are

\[
\rho_E=T^{(\mathrm{env})}_{\mu\nu}u^\mu u^\nu,
\qquad
q=\ln\!\left(1+\frac{\rho_E}{\rho_*}\right).
\]

The two scalar invariants and the effective-mass factor are

\[
G_s=h^{\mu\nu}\nabla_\mu q\nabla_\nu q,
\qquad
G_t=(u^\mu\nabla_\mu q)^2,
\qquad
F=1+AG_s+BG_t.
\]

Equivalently,

\[
F-1=A\nabla_\mu q\nabla^\mu q+(A+B)(u^\mu\nabla_\mu q)^2.
\]

The probe is omitted from \(T^{(\mathrm{env})}\). The conditions used near the trajectory are \(\rho_*>0\), \(D=\rho_*+\rho_E>0\), and \(F>0\). \(A\) and \(B\) have mass dimension \(-2\). A choice of energy frame is part of the definition. A null stream has no timelike rest frame, and a mixture need not share one velocity.

The point-particle action on a prescribed environment is

\[
S_p=-m_0\int F\,\mathrm{d}s,
\qquad
\mathrm{d}s^2=-g_{\mu\nu}\mathrm{d}X^\mu\mathrm{d}X^\nu,
\qquad
U^\mu=\frac{\mathrm{d}X^\mu}{\mathrm{d}s}.
\]

Its transverse equation of motion is

\[
U^\nu\nabla_\nu U^\mu=-(g^{\mu\nu}+U^\mu U^\nu)\nabla_\nu\ln F.
\]

In inertial Minkowski coordinates the Hamiltonian and the energy balance are

\[
H_p=\sqrt{\mathbf{p}^2+m_0^2 F^2},
\qquad
\frac{\mathrm{d}H_p}{\mathrm{d}t}=m_0\gamma^{-1}\partial_t F,
\]

with \(\mathbf{p}=m_0 F\gamma\mathbf{v}\). A static profile conserves \(H_p\). A spatially uniform time dependence conserves momentum and can exchange energy with the prescribed source.

## Conformal representation

Wherever \(F>0\),

\[
\tilde g_{\mu\nu}=F^2 g_{\mu\nu}
\qquad\text{implies}\qquad
\mathrm{d}\tilde s=F\,\mathrm{d}s,
\]

and \(S_p=-m_0\int\mathrm{d}\tilde s\). The manuscript treats this as an exact representation of the point-particle action. Trajectories of that particle action follow the conformal metric. The identity does not specify, and does not replace, the gravitational action.

## Scalar-clock completion

The field theory in which the constraint analysis is performed is

\[
S_{g\psi}=\int\mathrm{d}^4x\sqrt{-g}\left(\frac{M^2}{2}R+\frac{Z}{2}-V_0\right),
\qquad
Z=-\nabla_\mu\psi\nabla^\mu\psi>0,
\]

plus the irrotational dust action

\[
S_d=\int\mathrm{d}^4x\bigl[-m_0\mathcal{N} F+\mathcal{J}^\mu\partial_\mu\ell\bigr].
\]

Here \(u^\mu=-\nabla^\mu\psi/\sqrt{Z}\) and \(\rho_E=Z/2+V_0\). Thus \(\nabla q\) contains second derivatives of \(\psi\). The construction stops defining this frame at \(Z=0\).

The dust potential enforces \(\partial_\mu\ell=-m_0 F U_\mu\), so the probe flow used in the canonical analysis is potential flow. On the Einstein-static background the two velocities agree. Their perturbations are independent.

## Einstein-static background

\[
\mathrm{d}s^2=-\mathrm{d}t^2+a^2\mathrm{d}\Omega_3^2,
\qquad
\psi=\kappa t,\quad\kappa>0,
\qquad
\rho_d=m_0 n_0>0,
\]

\[
\frac{2M^2}{a^2}=\kappa^2+\rho_d,
\qquad
V_0=\kappa^2+\frac{\rho_d}{2}.
\]

\(\nabla q=0\) on this solution, so \(F\) is uncorrected in the background and in its first variation. The coupling appears in the quadratic action. The curvature radius \(a\) sets \(\tau_a=a^{-2}\) and \(k_l^2=l(l+2)/a^2\).

## What is deliberately not claimed

The operator pair \((u\cdot\nabla q)^2\) and \((\nabla q)^2\) is compared in the manuscript with the next-to-leading fluid basis of Ballesteros (JCAP 03, 001, 2015). The comparison identifies the two contractions. It does not equate the actions, and it does not import that paper’s cutoff. Metric redefinitions, derivative-dependent conformal and disformal couplings, scalar-fluid theories, and Hamiltonian treatments of higher-derivative scalars are cited as prior theory in [`manuscript/references.bib`](../manuscript/references.bib).
