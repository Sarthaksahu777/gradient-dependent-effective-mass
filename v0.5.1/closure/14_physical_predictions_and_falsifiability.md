# Physical predictions and falsifiability

Predictions below are conditional on a defined environmental stress tensor,
flow `u`, positive `F`, and coefficients `A,B`. The point action alone does
not provide their values.

## Static density profiles

In the environmental rest frame for a static profile, `u.grad q=0` and

```math
q=\ln(1+\rho_E/\rho_*),\qquad
\nabla_iq=\frac{\nabla_i\rho_E}{\rho_*+\rho_E},
```
```math
F=1+A\frac{(D_i\rho_E)(D^i\rho_E)}{(\rho_*+\rho_E)^2}.
```

The test body satisfies
`U^nu nabla_nu U^mu=-(g^{mu nu}+U^mu U^nu) partial_nu ln F`. In the
nonrelativistic static limit, its anomalous acceleration is
`a=-grad ln F`; for small `A`,
`a approximately -A grad[(grad rho_E)^2/(rho_*+rho_E)^2]`.
This trajectory is exactly reproducible by a variable-mass or conformal
metric model with the same F, so the force law alone is not distinctive.
Required inputs are the profile `rho_E(x)`, `rho_*`, and A.

## Time-varying homogeneous environment

For spatially homogeneous `q(t)` in the environmental frame,
`F=1+B(u.grad q)^2=1+B dot(q)^2`. There is no spatial force from this
homogeneous factor. In flat spacetime, the particle canonical energy is
`H=sqrt(c^2 p^2+m_0^2 F^2 c^4)`, and along a solution

```math
\dot H=\frac{m_0c^2\dot F}{\gamma}.
```

This is energy exchange with the prescribed environment. A closed
environment-plus-probe prediction requires the environmental field equation
and its interaction stress, not only the point-particle identity. The
formula is again the standard variable-mass result at the same F.

## Environmental-flow dependence

Using `h^{mu nu}=g^{mu nu}+u^mu u^nu`,

```math
F=1+A(\nabla q)^2+(A+B)(u^\mu\nabla_\mu q)^2.
```

Changing the environmental flow at fixed spacetime gradient therefore probes
`A+B` in this decomposition. In the local environmental rest frame the
spatial and temporal pieces are separately `A|grad_perp q|^2` and
`B dot(q)^2`. A matched-profile experiment would need independently
controlled flow, reconstructed `rho_E`, and values of both coefficients.
No such setup or sensitivity is supplied. The 1+3 split is mathematically
standard, so it is a model-dependent response choice rather than a new
kinematical law.

## Trajectories and energy accounting

At fixed `F`, trajectories and energy exchange are exactly those of a
variable scalar mass `m_eff=m0F` and of geodesics in `gtilde=F^2 g`. Any
claimed distinguishing observation must therefore test how `F` is computed
from the environment, not the conformal rewriting itself.

For finite probes, the scalar source is supported on worldlines. For a
single-stream continuum, the current action supplies a smooth dust response
only after the coarse-graining assumptions in the v0.5 continuum derivation.
The probe velocity U and environmental velocity u need not coincide away
from the ES background. Conservation and energy exchange must use the full
interaction stress from varying the same action; the ordinary dust stress
alone is not separately conserved.

## Spatial-only and equivalence-principle effects

At `B=0`, static density gradients still change F and produce the same
conformal variable-mass force. In the canonical-scalar continuum completion,
positive A also changes the scalar kinetic coefficient at `k_s`; this is a
theory-consistency prediction, not a direct laboratory forecast without an
environment and cutoff.

If every test species has the same `A,B` and uses the same environmental
source, the point action predicts universal free fall at fixed initial
four-velocity. Composition dependence requires species-dependent
coefficients, different source prescriptions, or additional internal
structure; none is in the stated model. Equivalence-principle violations
are therefore not a prediction of the universal action as written.

## Falsifiability status

The prescription becomes testable after fixing which stress belongs to
`T_env`, how its flow is chosen in mixtures or non-equilibrium states, and
the values or bounds on `A,B,rho_*`. Then compare the predicted force and
energy-transfer relations with the same measured environment under standard
variable-mass/conformal models. Until those inputs exist, no numerical
forecast, experimental sensitivity, or observational support can be
claimed.
