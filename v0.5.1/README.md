# GDEM v0.5.1 constraint audit

This branch continues from the committed v0.5 audit and leaves v0.2--v0.5
unchanged. It adds the full scalar-harmonic quadratic Lagrangian in the v0.5
ADM variables, a mode-by-mode constraint analysis, and an independent exact
homogeneous scalar-clock-gauge reduction.

The homogeneous calculation is a complete, independently derived result.
For inhomogeneous modes the scalar spatial gauge used in v0.5 is kept
explicit; l=0 and l=1 are separated because the harmonic decomposition and
gauge rank change there. Reproduce the checks with
`python -m pytest v0.5.1/tests -q` and
`python v0.5.1/experiments/run_v051_checks.py`.

Constraint-analysis outputs:

- `report/complete_quadratic_scalar_action.md`
- `report/canonical_variable_definition.md`
- `report/primary_constraint_analysis.md`
- `report/secondary_constraint_analysis.md`
- `report/constraint_algebra.md`
- `report/reduced_phase_space_count.md`
- `report/reduced_hamiltonian.md`
- `report/v051_final_constraint_report.md`

Independent homogeneous audit outputs:

- `report/unitary_gauge_homogeneous_action.md`
- `report/einstein_static_verification.md`
- `report/homogeneous_hessian.md`
- `report/homogeneous_hamiltonian.md`
- `report/homogeneous_dof_count.md`
- `report/v0511_final_report.md`
