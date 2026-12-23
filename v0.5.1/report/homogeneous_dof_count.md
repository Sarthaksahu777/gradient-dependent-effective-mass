# Homogeneous phase-space count

## Baseline: B=0

After scalar-clock gauge fixing, the homogeneous variables are `(a,N)`.
For B=0, N has no velocity. There are four nominal phase-space dimensions,
the primary constraint `p_N=0`, and the secondary lapse equation
`C_N=partial H/partial N=0`. Their Poisson bracket is nonzero on the
Einstein-static background for `kappa>0`, so they form one second-class
pair. The reduced phase space has dimension two: one physical homogeneous
degree of freedom, the scale-factor/scalar-clock combination. The fixed
comoving dust number is a background parameter, not a homogeneous dust
perturbation.

## B nonzero

For `B mathcalM kappa !=0`, the Hessian in `(dot a,dot N)` is invertible.
There are four phase-space dimensions and no constraints after scalar-clock
gauge fixing. The reduced dimension is four, or two homogeneous degrees of
freedom. One is continuously connected to the B=0 scale-factor mode; the
second is the independent lapse mode with momentum `p_N`.

The background is Einstein-static but is dynamically unstable even in the
B=0 homogeneous sector. That ordinary instability does not remove the
additional canonical pair for B nonzero. The inhomogeneous scalar sector
has the separate count in `reduced_phase_space_count.md`.

## Gauge interpretation

The covariant time-reparametrization constraint and the clock condition
`psi-kappa t=0` are paired before gauge reduction. In unitary gauge the clock
condition has been used to select time and must not be added again as a
physical constraint. The exact gauge-fixed Hessian and Hamiltonian then
show that `p_N` is unconstrained. In scalar-retaining variables the
corresponding gauge-invariant coordinate is `r=dot(pi)-kappa alpha`; in
unitary gauge it becomes `r=-kappa deltaN`.
