# Manuscript claim sheet

## Proposed central research claim

For one explicitly specified canonical-scalar plus irrotational-dust
Einstein-static completion of the GDEM particle prescription, the temporal
composite-density-gradient coupling changes the generic reduced scalar
phase-space count: for `B != 0` and `l >= 2`, the audited quadratic system
has three scalar canonical pairs, compared with two in the uncoupled
scalar-plus-dust baseline. Its reduced Hamiltonian and finite-harmonic normal
modes are parameter dependent and include negative-energy and growing-mode
regions. The count and spectrum are properties of this completion and
background.

## Mathematical assumptions

- Metric signature `(-,+,+,+)` and `u^mu u_mu=-1`.
- `h^{mu nu}=g^{mu nu}+u^mu u^nu`.
- `rho_E=T_env(mu nu)u^mu u^nu`,
  `q=ln(1+rho_E/rho_*)`,
  `G_s=h^{mu nu} nabla_mu q nabla_nu q`,
  `G_t=(u^mu nabla_mu q)^2`, and `F=1+A G_s+B G_t`.
- The logarithm domain is `1+rho_E/rho_*>0`; the point-particle conformal
  rewrite also needs `F>0`.
- The continuum calculation uses the specified canonical scalar
  environment, a positive-density irrotational probe dust current, the
  closed ES background relations and the quadratic scalar-harmonic action.
- The generic DOF result additionally assumes `B != 0`, `kappa>0`, `l>=2`,
  nonzero spatial-harmonic factor, and nonzero constraint determinants. The
  gauge choice is local in phase space.

## Exact model scope

This is not a general result for arbitrary environmental stress tensors,
mixtures, finite bodies or the original prescribed-q particle integrator.
The root point-particle dynamics and v0.4/v0.5 demonstrations are separate
from the v0.5.1 ES continuum completion. The formal `g_tilde=F^2 g` map
establishes equality of point-particle actions and corresponding trajectories
for `F>0`; it does not establish complete gravity-theory equivalence.

## Main results to report

1. Independently reconstructed constraint algebra has rank four on the
   generic nonzero-B branch, with all six nontrivial constraints independent
   and two independent clock conditions.
2. The reduced phase-space dimension is six, hence three scalar pairs,
   versus four dimensions/two scalar pairs for the uncoupled comparison.
3. The B=0 branch has its own canonical structure, generic two-pair count,
   and positive-A kinetic-sign crossing.
4. The reduced six-dimensional evolution matrix yields a characteristic
   polynomial independently recovered by eliminating canonical momenta.
5. The finite illustrative grid includes parameter-dependent growing,
   oscillatory and complex modes; the ES baseline already has a growing mode.
6. Maximum matrix/polynomial root mismatch is `8.11e-11` under the
   unit-floor denominator and `9.07e-11` under a true-relative denominator.

## Limitations to state

- The test suites are not all clean: v0.5 tests fail collection because of
  a literal `\\n`; v0.5.1 tests are working-tree files without commit-linked
  provenance.
- The clean headless output run is incomplete after root CSV generation.
- The 80-digit comparison covers one rational sample, not the whole grid.
- The scan is finite and dimensionless; it is not observationally fitted and
  has no physical high-harmonic cutoff or continuum-limit proof.
- No strong-coupling scale, source regularization prescription, microphysical
  matching or parameter constraints are established.
- Total conservation was checked as an on-shell identity for the specified
  action, not solved numerically for arbitrary distributional sources.
- Exact novelty priority is unresolved.

## Prior-art boundary

Metric redefinitions, derivative-dependent matter metrics, scalar-fluid
derivative interactions, stress-energy-coupled scalar actions and constraint
methods are established prior art. The potentially distinct element is the
selected gradient of a logarithm of rest-frame environmental energy, split
into spatial and flow-parallel terms, together with the explicit ES
constraint/stability calculation. No exact match was found in the bounded
targeted review, which is not proof of originality. Correct the Drobczyk
version-of-record title and cite the primary sources in `17`.

## Claims that must not appear

- “GDEM is a new fundamental theory” or “the exact coupling is proven novel.”
- “The conformal rewrite proves equivalence of the full gravitational
  theories.”
- “The temporal term universally adds a scalar” without the ES completion,
  branch and harmonic assumptions above.
- “The negative Hamiltonian term by itself proves exponential instability.”
- “The finite scan proves a universal gradient instability” or an EFT-safe
  high-k band.
- “The model has an Ostrogradsky ghost” as a universal claim without a
  regime-specific theorem.
- “The point-particle environment source is fully regularized/conserved for
  all matter configurations.”
- Any statement that synthetic root, v0.4 or v0.5 outputs are data or
  predictions of the v0.5.1 ES completion.
