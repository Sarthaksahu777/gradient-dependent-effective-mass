# Worldline variation audit

For a finite set of trajectories, define the scalar worldline distribution

```math
W(x)=\sum_a\int ds_a\,delta_g^{(4)}(x,z_a(s_a)),
\qquad S_p=-m0\int d^4x\sqrt{-g}\,W F.
```

The latter notation is an identity at fixed metric; W itself changes when
the line element changes. Keep the line-measure variation explicit.

For the canonical-scalar definition of q and u from v0.4, write
`a=u^mu q_mu`,

```math
J_F^nu=2A h^{mu nu}q_mu+2B a u^nu,
\qquad K_F^nu=\frac{2(A+B)a}{sqrt Z}h^{mu nu}q_mu.
```

At fixed metric, the exact scalar variation is

```math
delta F=J_F^nu nabla_nu delta q-K_F^nu nabla_nu delta psi,
\qquad delta q=\frac{sqrt Z u^mu nabla_mu delta psi+V'delta psi}{D}.
```

Thus

```math
delta_psi S_p=-m0\int d^4x\sqrt{-g}W
[J_F^nu nabla_nu delta q-K_F^nu nabla_nu delta psi].
```

This source is supported on the union of worldlines. It is not a smooth
uniform source for finite particle count. The particle equation at fixed
environment is `U^nu nabla_nu U^mu=-(g^{mu nu}+U^mu U^nu)nabla_nu ln F`.

In the constant-q benchmark, `delta F` begins at quadratic order in pi, so
the first variation of the probe action vanishes on the background. Its
second variation contains two decoupled pieces: the free probe displacement
kinetic term `sum_a integral dt (m0/2)|dot xi_a|^2`, and the localized scalar
operator `-m0 kappa^2/D0^2 sum_a integral dt [A|grad pi_dot|^2+B pi_ddot^2]`
evaluated at the unperturbed worldlines. The scalar operator is the term
stated in `independent_quadratic_action.md`; it is not the entire discrete
quadratic action.

## Distributional limitation

For smooth classical pi, the expression can be interpreted distributionally.
However, a point evaluation of `pi_ddot(z_a)` and its square is not a bounded
functional on the usual finite-energy Sobolev space of a 3+1 dimensional
canonical scalar. A finite-size profile or UV completion is needed to define
the microscopic action on a robust field space and to determine the source
regularization. No delta-function product is replaced by a smooth density
without a separate limit.
