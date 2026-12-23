# Canonical variables and momenta

Use the complete harmonic action in
`complete_quadratic_scalar_action.md`. For `B != 0`, introduce an independent
Ostrogradsky coordinate `Q` and multiplier `P`:

```math
L_{1st}=L_l^{(2)}(\dot\pi_l\mapsto Q_l,
\dot Q_l,\dot\alpha_l,\dot\zeta_l,\dot\theta_l)+P_l(\dot\pi_l-Q_l).
```

Variation of `P` enforces `dot(pi_l)=Q_l`. Before eliminating any
multiplier, take the canonical coordinates to be
`(pi,Q,alpha,zeta,chi,delta,theta,v,P)` with their conjugate momenta.
Write `G=g_t` and retain `s_l` for the harmonic eigenvalue.

The momenta are

```math
p_\pi=P,\quad p_Q=-2G(\dot Q-\kappa\dot\alpha),\quad
p_\alpha=2\kappa G(\dot Q-\kappa\dot\alpha),
```

```math
p_\zeta=-6M^2a^3\dot\zeta-2M^2a^3s\chi,\quad
p_\theta=\mu\delta,
```

and `p_P=p_delta=p_chi=p_v=0`. The ζ momentum is invertible for
`M_Pl a != 0`; the `(Q,alpha)` Hessian has rank one when `G != 0`.

The primary constraints are

```math
\phi_P=p_\pi-P\approx0,\quad p_P\approx0,
```

```math
\Phi_t=p_\alpha+\kappa p_Q\approx0,\quad
p_\chi\approx0,\quad p_v\approx0,
```

```math
p_\delta\approx0,\qquad
\phi_d=p_\theta-\mu\delta\approx0.
```

`(phi_P,p_P)` is a trivial second-class pair implementing the first-order
Ostrogradsky representation. `(p_delta,phi_d)` is the dust-current
second-class pair. Eliminating those pairs leaves canonical pairs
`(pi,p_pi),(Q,p_Q),(alpha,p_alpha),(zeta,p_zeta),(chi,p_chi),`
`(theta,p_theta),(v,p_v)` and retains the nontrivial constraints.

The primary relation is also transparent under the canonical change

```math
r=Q-\kappa\alpha,\quad \sigma=\alpha,\qquad
p_r=p_Q,\quad p_\sigma=p_\alpha+\kappa p_Q.
```

The symplectic one-form is
`p_Q dQ+p_alpha d alpha=p_r dr+p_sigma d sigma`, and the
primary relation is `p_sigma=0`. The GDEM temporal term is `-G dot(r)^2` and
has nonzero momentum `p_r=-2G dot(r)`. Thus the null Hessian direction
constrains the momentum conjugate to `sigma`; it does not set the invariant
mode momentum `p_r` to zero.

At linear order under a time-coordinate shift `T(t,x)` about
`psi=kappa t`, `delta pi=-kappa T`, `delta alpha=-dot T`, and
`delta Q=delta(dot pi)=-kappa dot T`. Therefore `delta r=0`. The scalar-clock
gauge `pi=0` (maintained in time, so `Q=0`) maps this invariant to
`r=-kappa alpha`. With the homogeneous mode normalized after spatial
integration, the canonical momenta obey `p_N=-kappa p_r`, and the
homogeneous coefficient `g_t kappa^2` equals the unitary-gauge
coefficient multiplying `dot(N)^2`. The reduced Hamiltonian term
`-p_r^2/(4g_t)` therefore becomes
`-p_N^2/(4 g_t kappa^2)`, exactly the unitary-gauge lapse-momentum term.
The lapse mode is the same invariant temporal mode written in clock gauge.
