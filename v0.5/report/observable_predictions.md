# Observable predictions

## What follows directly from the point action

For a prescribed smooth environment and `F>0`,

```math
S_p=-m_0\int F\,ds
```

is ordinary relativistic mechanics with position-dependent mass
`m(x)=m0 F(x)`. The covariant trajectory equation is

```math
U^\nu\nabla_\nu U^\mu
=-(g^{\mu\nu}+U^\mu U^\nu)\nabla_\nu\ln F.
```

In the slow-particle local frame this gives
`a=-c^2 grad(ln F)`. For the selected environmental flow,

```math
F=1+A\,h^{\mu\nu}q_\mu q_\nu+B(u^\mu q_\mu)^2
 =1+A\,\nabla_\mu q\nabla^\mu q+(A+B)(u^\mu q_\mu)^2.
```

The second form shows that changing the physical environment flow can
change the coupling when `A+B` is nonzero. A coordinate change that
transforms all fields consistently does not change `F`; selecting a
different physical environment velocity is a different model input.

For a time-dependent spatially homogeneous `F(t)` in Minkowski space,
there is no spatial force. The particle Hamiltonian obeys

```math
H=\sqrt{c^2p^2+(m_0c^2F)^2},\qquad
\dot H=\frac{m_0c^2\dot F}{\gamma}.
```

In a prescribed-background calculation this is external work. A dynamical
environment must carry the opposite exchange through its field equations.

## Symbolic signatures and measurements needed

The potentially distinctive input is the prescription
`q=ln(1+T^env_{mu nu}u^mu u^nu/rho_*)`, followed by separate projected and
flow-parallel gradient terms. A discriminating programme would need to:

1. Specify the environmental stress tensor and its physical rest frame,
   including how probe self-stress is excluded and how mixtures are handled.
2. Reconstruct `q(x)` and `u(x)` independently in an environment with
   controlled spatial gradients and time dependence.
3. Compare trajectories for environments with the same scalar density
   profile but different flow, which tests the `A+B` dependence.
4. Measure work/energy transfer for time-varying `F`, with the environment
   included so total stress-energy is tested.
5. Compare species and composition if non-universal coefficients or source
   prescriptions are introduced. Such dependence is not in the universal
   action as written.

No values for `A`, `B`, `rho_*`, environmental profiles, or experimental
precision are available. Therefore no numerical acceleration, clock shift,
equivalence-principle bound, or detection forecast is justified. The
continuum dispersion polynomial is a theoretical signature of one
coarse-grained completion; it is not a forecast for finite probes.

## Redundancy and unresolved effects

For one test species in a prescribed environment, the trajectory can be
rewritten as geodesic motion in `g_tilde=F^2 g`, or as variable-mass motion.
That is a representation of the same point-particle kinematics. It does not
show that the full gravity-plus-environment theory is frame-equivalent after
all other sectors and their observables are specified.

The exact composite `T^env_{mu nu}u^mu u^nu` source, its behavior for
multi-component or non-perfect environments, and whether its flow can be
measured independently remain unresolved. The proposed gradient response
cannot be quantified until those definitions and parameter values are fixed.
