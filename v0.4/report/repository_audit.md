# v0.4 repository and version audit

## Scope and preservation

The original workspace had no `.git` directory. Before v0.4 edits, it was
snapshotted as commit `1d6ff02` on branch `v0.3`; work then moved to branch
`v0.4`. This makes the pre-v0.4 tree recoverable without rewriting its
equations or generated results. The v0.4 work lives under this directory.

## Structure found

| Area | Contents | What it actually does |
|---|---|---|
| `src/gdem/` | Coupling, analytic prescribed profiles, Hamiltonian and Lagrangian particle forms, integrators, covariance, conformal/disformal helpers, environment chain rule, static higher-derivative symbolic proxy | Test-particle and mathematical checks; no environmental field is evolved. |
| `tests/test_model.py` | 18 v0.3 tests | Checks implementation identities and numerical properties, not a complete dynamical theory. |
| `experiments/run_all.py` | Reproducible synthetic runs | Uses prescribed q profiles and fixed random seed; generates CSV, tables, JSON and plots. |
| `report/` | v0.3 computational report, limitations, novelty audit, research log | Broadly matches the modules and results, with the action/proxy distinction needing correction. |
| `results/` | 18 PNG, 16 data CSV, 10 table CSV, 2 symbolic JSON | Generated outputs; not observational data. |
| `v0.4/` | New research branch artifacts | Independent audit, action derivation, time-dependent toy, literature and validation. |

## v0.3 consistency findings

1. `Coupling.evaluate` implements `F=1+A |grad q|²+B q_t²` in the profile's
   chosen Euclidean spatial coordinates. It does not ingest `T_mu_nu` or u.
   Covariant `Tuu` helpers are a separate module, not wired into the integrator.
2. The profile integrator uses flat-space coordinate-time Hamilton equations.
   It does not solve Einstein, scalar, fluid, or four-velocity equations.
3. The conformal identity is exact for the point action when `F>0`; it does not
   prove equivalence of the full environment-plus-gravity theory.
4. `higher_derivatives.py` varies the local functional `integral dx F`. The
   report calls it a local proxy in prose, but the JSON itself does not name
   its functional. It is not the variation of a worldline action.
5. Positivity is enforced at evaluation, not guaranteed from parameter input.
   Negative A/B can make F nonpositive on some profiles.
6. Dimensional interpretation depends on the convention `x^0=ct`, `u.u=-1`.
   The code uses normalized dimensionless coordinates and c=1 in its examples.
7. Existing synthetic tests use analytical fields; agreement with these tests
   establishes numerical/mathematical consistency only.

## Corrective treatment

v0.4 keeps the old JSON and source unchanged on the v0.3 branch. It gives the
proxy a precise name and reconstructs a separate canonical-scalar plus
worldline example, including a homogeneous continuum probe limit for a
quadratic stability calculation. No previously reported numeric coefficient
is changed; its interpretation is narrowed to the functional that generated it.
