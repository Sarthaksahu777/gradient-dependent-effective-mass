# Independent Fourier Hamiltonian analysis

Starting from the independently expanded continuum action, define

```math
eta_s=\frac{m0 n0 A kappa^2}{D0^2},\qquad
eta_t=\frac{m0 n0 B kappa^2}{D0^2}.
```

For a real Fourier mode normalized so its spatial integral is Q_k^2, the
reduced Lagrangian is

```math
L_k=\frac12K(k)\dot Q_k^2-\frac12k^2Q_k^2-eta_t\ddot Q_k^2,
\qquad K(k)=1-2eta_s k^2.
```

This follows by replacing `|nabla pi_dot|^2` with `k^2 dot Q_k^2`; the factor
of 2 in K comes from writing the kinetic term with `1/2`. The temporal term
is unchanged.

For eta_t nonzero, define Q0=Q and Q1=dot Q. The acceleration Hessian is
`∂²L/∂Qddot²=-2eta_t`, rank one for this single acceleration. Momenta are

```math
p_1=-2eta_t\ddot Q,\qquad p_0=K\dot Q+2eta_t Q^{(3)}.
```

The higher-derivative Hamiltonian is

```math
H_k=p_0Q_1-\frac12KQ_1^2+\frac12k^2Q_0^2-\frac{p_1^2}{4eta_t}.
```

It is linear in p0 and unbounded for eta_t nonzero. There is no primary
constraint in this fixed-metric one-coordinate reduction. It describes two
mechanical degrees of freedom per real k mode, rather than the one canonical
scalar degree of freedom. This conclusion is specifically for the
translation-invariant continuum model with metric held fixed.

The characteristic polynomial is

```math
2eta_t omega^4-(1-2eta_s k^2)omega^2+k^2=0.
```

For eta_t nonzero, the two values of omega squared are

```math
omega^2_\pm=\frac{1-2eta_s k^2\pm
\sqrt{(1-2eta_s k^2)^2-8eta_t k^2}}{4eta_t}.
```

The full parameter limits are tabulated in `dispersion_reanalysis.md`.
