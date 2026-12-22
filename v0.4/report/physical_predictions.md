# Physical predictions

For any prescribed smooth environment with F>0, the point-particle prediction
is mathematically the same as the prediction from a variable scalar mass
`m(x)=m0 F(x)` or a conformal metric `gtilde=F^2g`. GDEM supplies a candidate
recipe for F; it does not create an additional point-particle force law
beyond this scalar-mass description.

## Static weak-gradient limit

In the rest frame of a static environment, `q_t=0`, `F=1+A|nabla q|^2`.
For a slow particle in flat space,

```math
a=-c^2nabla ln F
=-c^2\frac{A\,nabla(|nabla q|^2)}{1+A|nabla q|^2}.
```

For `A|nabla q|^2 << 1`, this is approximately
`a=-c^2 A nabla(|nabla q|^2)`. A constant q-gradient gives constant F and no
force. The scale of the mass shift is symbolically
`delta m/m0 ~= alpha (ell_s Delta q/L)^2` if q changes by Delta q over L.

## Time-dependent homogeneous limit

If q varies only in time in the selected rest frame, `F=1+B qdot^2` is
spatially uniform and there is no spatial force. The particle energy changes
as `dot H=m0 c^2 F_t/gamma`; the prescribed background supplies or absorbs
that energy. A complete system must account for the compensating exchange.
For a characteristic timescale T,
`delta m/m0 ~= beta (tau_t Delta q/T)^2`.

## Flow and observables

With `G_s=q_mu q^mu+(u.q)^2`, changing the physical environment flow changes
F by the term `(A+B)(u.q)^2`. The selected flow therefore matters unless
`A+B=0`. Coordinate transformations that transform g, q, and u consistently
do not change the scalar F; choosing a different physical u does.

The action is universal only if all test species share the same A, B, source
definition, and environmental flow. If species-dependent coefficients are
introduced, composition-dependent free fall becomes possible, but this is
extra model content and no such parameters or constraints are supplied.

No numeric force, clock shift, or equivalence-principle bound can be computed
without calibrated A/B, a specified environment and flow, and a measurement
model. These expressions are scaling laws, not estimates or observational
support.
