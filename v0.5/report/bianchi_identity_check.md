# Contracted Bianchi identity check

The metric equation derived from the total diffeomorphism-invariant action is
`M_Pl² G^{mu nu}=T_psi^{mu nu}+T_int^{mu nu}`. Taking a covariant divergence
and using `nabla_mu G^{mu nu}=0` requires

```math
nabla_mu(T_psi^{mu nu}+T_int^{mu nu})=0.
```

The scalar exchange terms cancel on the coupled scalar equation. The
remaining worldline/current terms cancel on their own Euler equations. This
is the Noether identity expected from the action; it is not an additional
assumption that either matter sector is separately conserved.

The v0.5 code verifies the background lapse constraint numerically, not the
full distributional Bianchi identity with all perturbations. The identity is
derived variationally and is structurally consistent, but a component-by-
component symbolic expansion of `nabla T_int` is not supplied. Any numerical
full-GR implementation should test this identity after solving all matter
equations.
