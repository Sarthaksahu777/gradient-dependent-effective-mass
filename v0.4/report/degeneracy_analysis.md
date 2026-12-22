# Degeneracy and constraints

For a Fourier mode of the quadratic time-dependent toy, use a real coordinate
Q_k(t). Its Lagrangian is

```math
L_k=\frac12K(k)\dot Q_k^2-\frac12k^2Q_k^2-eta_t\ddot Q_k^2,
\qquad K(k)=1-2eta_s k^2.
```

The acceleration Hessian is
`d^2 L_k/d(ddot Q_k)^2=-2eta_t`. If `eta_t != 0`, the Hessian has rank one
per real Fourier mode and is invertible in the acceleration variable. Define
`Q_0=Q_k`, `Q_1=dot Q_k`. Then

```math
p_1=-2eta_t ddot Q_k,\qquad
p_0=K dot Q_k+2eta_t Q_k^{(3)}.
```

There is no primary constraint from the higher-derivative sector. The
Ostrogradsky Hamiltonian is

```math
H_k=p_0 Q_1-\frac12K Q_1^2+\frac12k^2Q_0^2-\frac{p_1^2}{4eta_t}.
```

It is linear in p_0 and unbounded above and below for eta_t nonzero. The
Dirac algorithm therefore has no primary constraint to generate the
secondary constraint that could remove this extra mode in this reduced toy.
The ordinary scalar has two phase-space dimensions per mode; the
nondegenerate higher-derivative oscillator has four. This is a demonstrated
Ostrogradsky pathology of the stated continuum model when B, n, and kappa
are nonzero, not a theorem about every possible finite-size or UV-completed
GDEM model.

If `eta_t=0`, the equation is second order in time. Its kinetic coefficient
is `K(k)`. For `eta_s>0`, modes with `k^2<1/(2eta_s)` have positive kinetic
coefficient; at the threshold K vanishes; above it K is negative and the
two-derivative toy has a wrong-sign kinetic term (and `omega^2<0`). If
`eta_s<=0`, this particular sign flip does not occur. A zero Hessian at a
special Fourier scale is not a proof of a healthy constraint structure for
the full covariant theory.

The static spatial proxy has higher spatial derivatives but no time variable,
so its coefficient C4 alone cannot answer a Hamiltonian stability question.
For the actual point source, distributions and the finite-size regulator
must be included before a field-theory constraint count is meaningful.
