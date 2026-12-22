# Interaction stress tensor

The point/discrete tensor derived in
`explicit_metric_variation.md` is

```math
T_{int}^{alpha beta}=m0 W F U^alpha U^beta
-2m0 W M^{alpha beta}+2m0[nabla_nu(WJ_F^nu)]R^{alpha beta}.
```

Here W is the sum of proper-time worldline delta distributions; M contains
the algebraic metric, projector, and scalar-flow variation; R is
`Z u^alpha u^beta/(2D)`; J_F is the q-gradient flux. The final term is required
because q depends on the metric and F contains derivatives of q. It is
generally not a perfect-fluid tensor and may contain derivatives of W.

## Continuum current

For the irrotational dust current action, hold the vector density cal J fixed
in metric variation. Since
`cal N=sqrt(-g_ab calJ^a calJ^b)=sqrt(-g)n` and
`delta calN=-(calN/2)U^aU^b delta g_ab`, the tensor becomes

```math
T_{int,cont}^{alpha beta}=m0 n F U^alpha U^beta
-2m0 n M^{alpha beta}+2m0[nabla_nu(nJ_F^nu)]R^{alpha beta}.
```

The Lagrange/current term `integral calJ^mu partial_mu ell` has no explicit
metric dependence in the vector-density variables. Its metric response is
already represented through calN and U in the mass term. The environment
stress used to build rho remains the canonical scalar stress only; probe
stress is not fed back into its own q source in this construction.

The formula is specific to the selected environment definition. A generic
fluid whose T and u arise from different potentials requires its own `delta
T` and `delta u`; these cannot be inferred from the scalar result.
