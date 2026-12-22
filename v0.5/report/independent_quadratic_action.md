# Independent quadratic-action derivation

## Benchmark and background check

Use the canonical environment action

```math
S_psi=-\int d^4x\sqrt{-g}\left[\frac12g^{mu nu}psi_mu psi_nu+V_0\right]
```

and the original point action `S_p=-m0 sum_a integral ds_a F(z_a)`. In the
benchmark, `g=eta`, `psi_bar=kappa t`, `kappa>0`, and `V=V0` is constant.
The background has `Zbar=kappa^2`, `rho_bar=kappa^2/2+V0`,
`D0=rho_*+kappa^2/2+V0`, and constant q. The canonical scalar equation
`Box psi - V'=0` is satisfied. With q constant, Fbar=1 and grad(Fbar)=0, so
each inertial probe worldline at rest satisfies its equation. Domain
requirements are `rho_* > 0`, `rho_bar >= 0`, `D0>0`, and `Fbar=1>0`.

The metric is held fixed (`M_Pl -> infinity` for this calculation). The
nonzero homogeneous scalar/probe stress would not source exact Minkowski
space at finite G; a self-consistent background is given separately.

## Expansion

Set `psi=kappa t+pi`. Directly from Z,

```math
Z=kappa^2+2kappa pi_dot+pi_dot^2-|nabla pi|^2,
```

```math
rho_E=rho_bar+kappa pi_dot+\tfrac12(pi_dot^2-|nabla pi|^2).
```

The logarithm expands as

```math
q=qbar+\frac{kappa}{D0}pi_dot
+\frac{pi_dot^2-|nabla pi|^2}{2D0}
-\frac{kappa^2 pi_dot^2}{2D0^2}+O(pi^3).
```

The first-order q gradient is
`q_t^(1)=kappa pi_ddot/D0` and
`q_i^(1)=kappa partial_i pi_dot/D0`.
The normalized scalar flow is `u^0=1+O(pi^2)` and
`u^i=-partial_i pi/kappa+O(pi^2)`. The projector has background
`hbar^{mu nu}=diag(0,1,1,1)` and `delta h^{0i}=-partial_i pi/kappa`.
Because qbar is constant, every first-order correction to h or u multiplies
at least two first-order q gradients and enters Gs or Gt only at cubic or
higher order. Therefore

```math
G_s^{(2)}=\frac{kappa^2}{D0^2}|nabla pi_dot|^2,\qquad
G_t^{(2)}=\frac{kappa^2}{D0^2}pi_ddot^2,
```

```math
F=1+\frac{kappa^2}{D0^2}
[A|nabla pi_dot|^2+B pi_ddot^2]+O(pi^3).
```

## Action expansion from worldlines

At background rest, write `z_a=x_a+xi_a(t)` and
`ds=dt sqrt(1-|dot xi_a|^2)`. The free line element contributes the usual
quadratic probe kinetic term. The scalar coupling starts at O(pi^2), while
the displacement correction to ds starts at O(xi^2); their product is fourth
order. Moving the evaluation point of F2 gives `xi^i partial_i F2`, which is
cubic. The complete discrete quadratic action, including the independent
probe displacement kinetic term, is

```math
S_{p,disc}^{(2)}=\sum_a\int dt\left\{
\frac{m_0}{2}|\dot\xi_a|^2
-m_0\frac{\kappa^2}{D_0^2}
[A|nabla pi_dot(t,x_a)|^2+B pi_ddot(t,x_a)^2]\right\}.
```

Only the scalar-dependent term is replaced by a smooth homogeneous proper
density `n0` in the frozen-probe benchmark. It becomes

```math
S_{probe}^{(2)}=-m0 n0\frac{kappa^2}{D0^2}\int dt d^3x
[A|nabla pi_dot|^2+B pi_ddot^2].
```

The canonical scalar action contributes
`S_psi^(2)=integral dt d^3x [pi_dot^2/2-|nabla pi|^2/2]`. Consequently the
benchmark expression in the prompt is reproduced exactly for the frozen
homogeneous continuum limit. It is not the quadratic action of a finite
collection with translationally invariant Fourier modes.

The independent symbolic expressions and expansion terms are saved in
`results/v05_symbolic_derivations.json` and tested by
`tests/test_independent_derivations.py`.
