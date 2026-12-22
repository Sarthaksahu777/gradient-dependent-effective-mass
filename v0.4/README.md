# GDEM v0.4 research branch

This directory is the v0.4 research branch. The parent commit `1d6ff02`
preserves the v0.3 workspace as inspected; this branch adds its own source,
tests, reports, and generated outputs without editing v0.2/v0.3 files.

The v0.4 objective is an audit, not a defence of GDEM. The key correction is
that the saved fourth-order expression is for the spatial proxy functional
`I_proxy = integral dx F`, not for the point-particle worldline action. Both
are now stated and treated separately.

Run from the project root:

```powershell
python -m pytest v0.4/tests
python v0.4/experiments/run_v04.py
python v0.4/src/symbolic_audit.py
```

The continuum perturbation calculation is a coarse-grained, fixed-Minkowski,
test-particle bath limit. It exposes a nondegenerate higher-time-derivative
mode when the temporal coefficient is nonzero. It is not a stability proof
for a fully coupled GR theory or a finite-size microscopic matter model.

## Reports

- Repository/version and equation audits: `report/repository_audit.md`,
  `report/equation_inventory.md`, `report/assumption_register.md`,
  `report/version_change_log.md`.
- Environment/action/conservation: `report/environment_definition_audit.md`,
  `report/complete_action_and_field_equations.md`,
  `report/conservation_analysis.md`.
- Higher derivatives and perturbations: `report/higher_derivative_analysis.md`,
  `report/degeneracy_analysis.md`, `report/perturbation_stability_report.md`,
  `report/eft_assessment.md`.
- Literature and phenomenology: `report/literature_matrix.csv`,
  `report/novelty_assessment.md`, `report/prior_art_references.bib`,
  `report/physical_predictions.md`, `report/baseline_comparison.md`,
  `report/observability_assessment.md`.
- Validation and decision: `report/v04_computational_report.md`,
  `report/v04_test_report.md`, `report/final_research_decision.md`.
