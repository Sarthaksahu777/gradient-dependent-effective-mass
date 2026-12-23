# Conservation and Bianchi audit

If the complete action is diffeomorphism invariant, varying it under an
infinitesimal coordinate transformation gives a Noether identity. On the
metric, environment-field, constraint-field and worldline/current equations,
the total stress tensor (including derivative-dependent interaction terms)
has zero covariant divergence. The scalar and particle sectors may exchange
energy-momentum; their separate stress tensors need not be conserved.

For the point action, the interaction tensor contains
2 m0 nabla_nu(W J_F^nu) R^ab. This derivative-of-worldline-distribution
term is required by the metric dependence of q and cannot be omitted in a
Bianchi check. The v0.5 report's structural conservation statement follows
from diffeomorphism invariance and is internally consistent with the scalar
source derived in `06_variational_audit.md`.

The existing `v0.5/report/bianchi_identity_check.md` explicitly says that
the full distributional divergence was not expanded component by component
and no full-GR numerical solution tested it. Therefore the correct status is
an on-shell Noether/Bianchi identity, not a componentwise computational
verification.

The continuum replacement W -> n is only valid after a single-stream
coarse-graining limit with a smooth F on scales above interparticle spacing
and below the resolved gradient wavelength. At caustics, multiple streams,
or finite particle number, use multiple currents/kinetic theory or retain
the worldline distributions. A smooth current action is not proof that a
finite point-source theory is regularized.
