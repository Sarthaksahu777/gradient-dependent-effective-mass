# v0.5.1 final constraint report

## Decision

**B. The additional mode survives the gravitational reduction** for the
specified homogeneous Einstein-static completion when `B != 0`, probe
number/mass is nonzero, and the scalar-clock domain is valid. The exact
unitary-gauge homogeneous Hessian has rank two in `(dot a,dot N)`, the lapse
momentum is unconstrained, and the homogeneous reduced phase space grows
from one to two degrees of freedom relative to the B=0 scalar-clock
baseline. This conclusion is independent of the v0.5 principal-Hessian
argument.

For generic inhomogeneous scalar harmonics `l>=2`, the complete quadratic
action and Dirac algebra give three scalar degrees of freedom for B nonzero:
the canonical environmental scalar, the dust scalar, and one additional
mode. The constraints do not set the invariant mode momentum
`p_r=p_Q` to zero. The v0.5 primary relation is `p_s=0` in the canonical
coordinates `r=Q-kappa alpha`, `s=alpha`; it constrains the null/gauge
direction and does not remove the physical r pair. In unitary gauge,
`r=-kappa deltaN`, and this pair is the new lapse mode.

## Stability information established here

- Homogeneous B>0 adds a negative-sign lapse kinetic term. The two-frequency
  polynomial has one positive and one negative `omega^2`; the Einstein-static
  baseline already has a homogeneous unstable branch, while the extra branch
  is oscillatory for B>0 near the B=0 limit. Its Hamiltonian momentum term
  is unbounded below.
- For B<0 the new lapse kinetic term has positive sign. The homogeneous
  frequency roots cannot both be positive real values; the Einstein-static
  background remains unstable. The extra degree of freedom is still present.
- For l>=2 the reduced Hamiltonian is explicit. Its extra `p_alpha^2` term
  has sign `-sign(B)`. For B>0 it is an independent negative-energy
  direction after constraints. A does not change the count and enters the
  spatial Hamiltonian potential. Full mode stability depends on parameters
  and harmonic number.
- l=1 is a special residual spatial-gauge harmonic. l=0 is handled by the
  independent exact homogeneous reduction. These exceptional modes are not
  assigned the generic l>=2 count.

## Cross-check and limits

The exact unitary-gauge action derives `D(N)`, `u dot q`, and the lapse
kinetic coefficient directly from the original canonical scalar and
worldline/current actions. The static equations independently reproduce
`V0=kappa^2+rho_d/2` and `M_Pl^2/a0^2=(kappa^2+rho_d)/2`. Symbolic checks
verify the homogeneous Hessian determinant, static potential Hessian,
generic constraint-matrix rank, l=1 rank drop, and reduced l>=2 quadratic
form.

The result assumes the v0.5 scalar environment, irrotational comoving dust,
fixed comoving probe number, the Einstein-static background, and the
quadratic expansion. It does not classify generic nonlinear completions,
finite-size probes, or all environmental stress prescriptions. The
Einstein-static background is unstable, so it is a clean degree-of-freedom
test point rather than a viable cosmology. Nothing here establishes an EFT
cutoff or phenomenological viability.
