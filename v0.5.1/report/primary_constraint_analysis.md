# Primary constraint analysis

The complete quadratic Lagrangian has velocity dependence

```math
L_{vel}=-3M^2a^3\dot\zeta^2-2M^2a^3s\dot\zeta\chi
-g_t(\dot Q-\kappa\dot\alpha)^2+\mu\delta\dot\theta.
```

The Hessian in `(dotQ,dotalpha)` is

```math
-2g_t\begin{pmatrix}1&-\kappa\\-\kappa&\kappa^2\end{pmatrix},
```

with rank one for `g_t != 0`. The full momenta give
`p_alpha+kappa p_Q=0` exactly, with the scalar action, EH action and dust
current included. Those other sectors add no `dotQ` or `dotalpha` terms.
The ζ block is regular; the current is first order; shift and v have no
velocities.

After removing the two elementary second-class pairs described in
`canonical_variable_definition.md`, the nontrivial primary constraints are

```math
\Phi_t=p_\alpha+\kappa p_Q,\quad
\Phi_\chi=p_\chi,\quad \Phi_v=p_v.
```

The temporal relation is not an extra condition on the invariant coordinate
`r=Q-kappa alpha`; in `(r,s)` coordinates it is `p_s=0`, while `p_r` is
unconstrained by the Hessian.

For `B=0`, `g_t=0` and this chart is singular: `Q` and `alpha` have no
velocities from the GDEM term, so `p_Q=0` and `p_alpha=0` replace the single
rank-one relation, with further consistency equations making Q auxiliary.
The B-nonzero constraint count must not be extrapolated continuously through
this change of Hessian rank.
