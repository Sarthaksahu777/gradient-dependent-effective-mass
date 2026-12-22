# Equation inventory

## Historical v0.2/v0.3 particle model

Signature in the covariance helper is `(-,+,+,+)`, coordinates use `c=1` in
examples, and the environmental velocity is normalized `u_mu u^mu=-1`.
With `h^{mu nu}=g^{mu nu}+u^mu u^nu`,

```math
rho_E=T^{env}_{mu nu}u^mu u^nu,\quad
q=ln(1+rho_E/rho_*),\quad
G_s=h^{mu nu}q_mu q_nu,\quad G_t=(u^mu q_mu)^2,
```

```math
F=1+A G_s+B G_t,\qquad A=alpha ell_s^2,\quad B=beta(c tau_t)^2,
\qquad S_p=-m_0c\int F ds.
```

In the numerical profile implementation, `q` is supplied directly and `u` is
implicitly the rest frame of the coordinate time. `A` and `B` are the
identifiable coefficient combinations; alpha versus ell_s and beta versus
tau_t are not separately identifiable from this action. For characteristic
scales L and T and amplitude Delta q, the dimensionless strengths are
`alpha(ell_s Delta q/L)^2` and `beta(tau_t Delta q/T)^2`. In x0=ct coordinates,
both ell_s and c tau_t have length units and A/B have length squared.

Since `q_mu q^mu=G_s-G_t`,

```math
G_s=q_mu q^mu+G_t=-2X_q+G_t,
\qquad X_q=-\tfrac12 q_mu q^mu,
```

so `F=1+A q_mu q^mu+(A+B)(u.q)^2`. The dependence on the selected u cancels
only when `A+B=0`; that cancellation is generally unavailable if A and B are
both restricted nonnegative.

## Point-particle equations

For `ds^2=-g_mu_nu dx^mu dx^nu` and a unit worldline tangent U, variation gives

```math
U^nu nabla_nu U^mu=-(g^{mu nu}+U^mu U^nu)nabla_nu ln F.
```

For coordinate time t in flat space,

```math
L=-m_0c^2F\sqrt{1-v^2/c^2},\quad
p=m_0F gamma v,\quad H=\sqrt{c^2p^2+m_0^2c^4F^2}=m_0c^2F gamma,
```

```math
dot x=c^2p/H,\qquad dot p=-m_0^2c^4F nabla F/H,
\qquad dot H=m_0c^2 F_t/gamma.
```

The coordinate-time Euler-Lagrange equation is

```math
\frac{d}{dt}(F gamma v)=-\frac{c^2}{gamma}nabla F.
```

The exact effective metric is `gtilde=F^2 g`; for `F>0`, `d s_tilde=F ds`
and the point action equals `-m_0c integral d s_tilde`.

The low-speed limit is `L=-m0 c^2 F + (m0 F/2)v^2+O(v^4/c^2)` and
`H=m0 c^2F+p^2/(2m0F)+O(p^4)`. At leading order,
`a=-c^2 grad(ln F)-v partial_t(ln F)+O(v^2)`; the exact vector equation is
given by the Euler-Lagrange relation above. A constant F (including a
nonzero constant q-gradient) causes no force. A static nonconstant q has
`G_t=0`; a spatially homogeneous but time-varying q can have nonzero `G_t`.
If all q-gradients vanish, F=1. For `F>0` the conformal metric is
nondegenerate and has the same null cones as g. At `F=0` the action's
effective metric degenerates. At `rho_*+rho_E=0` the log derivative is
singular; at nonpositive log argument q is not real. If Z=0 in the scalar
example, its derived u is undefined.

## Composite-source chain rule

```math
nabla_a rho_E=u^mu u^nu nabla_a T_mu_nu
 +2T_mu_nu u^mu nabla_a u^nu,\qquad
nabla_a q=\frac{nabla_a rho_E}{rho_*+rho_E}.
```

For the v0.4 canonical scalar, define `Z=-nabla_mu psi nabla^mu psi>0`,
`u^mu=-nabla^mu psi/sqrt(Z)`, `rho_E=Z/2+V(psi)`. This choice is defined
only where the scalar gradient is timelike and time-oriented.

## v0.3 fourth-order output

The exact functional represented by the saved expression is

```math
I_proxy[psi]=\int dx\,F(psi_x,psi_xx),\qquad
F=1+lambda\frac{psi_x^2 psi_xx^2}{(rho_*+psi_x^2/2)^2}.
```

Its higher-derivative Euler operator is

```math
E=-D_x(F_{psi_x})+D_x^2(F_{psi_xx}),\qquad
\frac{partial E}{partial psi_{xxxx}}
=\frac{8lambda psi_x^2}{(psi_x^2+2rho_*)^2}.
```

It is not `S_p`; for a particle fixed at `x_p`, the actual action samples
`F(t,x_p)` along the worldline and its matter variation is distributional.

## v0.4 time-dependent toy

With a massless canonical scalar on fixed Minkowski space, `psi_0=kappa t`,
`u` along its timelike gradient, `D=rho_*+kappa^2/2`, and perturbation pi,
linear order gives `delta q=kappa pi_t/D`, `delta q_t=kappa pi_tt/D`,
`delta q_i=kappa pi_ti/D`. A homogeneous static probe-line density n yields

```math
L_2=\tfrac12 pi_t^2-\tfrac12|nabla pi|^2
- eta_s|nabla pi_t|^2-eta_t pi_{tt}^2,
```

`eta_s=m_0nA kappa^2/D^2`, `eta_t=m_0nB kappa^2/D^2`. Its equation is

```math
-pi_{tt}+nabla^2 pi-2eta_s nabla^2 pi_{tt}-2eta_t pi_{tttt}=0.
```

For a Fourier mode, `y=omega^2` obeys
`2eta_t y^2-(1-2eta_s k^2)y+k^2=0`.
