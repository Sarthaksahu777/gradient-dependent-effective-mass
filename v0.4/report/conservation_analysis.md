# Conservation analysis

The specified total action is diffeomorphism invariant when ψ, g, and the
worldline are transformed together and the boundary terms vanish. Its Noether
identity implies covariant conservation of the **total** Hilbert tensor on
the metric, scalar, and worldline equations:

```math
nabla_mu(T_psi^{mu nu}+T_int^{mu nu})=0.
```

Here `T_int` is the full metric variation of S_p, including the terms caused
by the metric dependence of T_env, u, q, and F. It is not just the bare
variable-mass particle tensor.

For the uncoupled canonical scalar tensor,

```math
nabla_mu T_psi^{mu}{}_{nu}=(Box psi-V')nabla_nu psi.
```

With the coupled scalar equation, this becomes
`nabla_mu T_psi^{mu}{}_nu=-E_p nabla_nu psi`, where
`E_p=(1/sqrt(-g))delta S_p/delta psi`. The interaction sector supplies the
opposite exchange once the worldline equation is satisfied. The scalar and
particle sectors therefore need not be separately conserved.

## Prescribed-background calculations

For the v0.3 test particle in an externally imposed F(t,x),

```math
H=\sqrt{c^2p^2+m_0^2c^4F^2},\qquad
\frac{dH}{dt}=\frac{m_0c^2}{gamma}F_t.
```

The particle energy is conserved when F is stationary. If F changes in time,
the external field does work on the particle. Since no environmental degrees
of freedom receive the corresponding energy, this is not a test of total
conservation. The same point applies to canonical momentum:
`dot p=-m_0c^2 F grad(F)/gamma`.

For a fully evolved system, a time-translation Noether charge is conserved
only if the complete action and boundary conditions share that symmetry. A
general time-dependent environment has no conserved particle energy.
