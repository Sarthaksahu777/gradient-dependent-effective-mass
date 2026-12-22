# GDEM v0.4.1–v0.5 independent research audit

This branch starts from committed v0.4 (`ad2af49`). It does not edit v0.2,
v0.3, or v0.4. It separates the point-worldline, discrete-particle,
continuum-probe, dynamical-dust, and gravitational questions.

Reproduce from the repository root:

```powershell
python -m pytest v0.5/tests -q
python v0.5/experiments/run_v05.py
python -m compileall -q v0.5/src v0.5/tests v0.5/experiments
```

The fixed-Minkowski calculation is explicitly a decoupling benchmark. Two
finite-gravity backgrounds are kept distinct: (i) an exact Einstein-static
solution for a canonical scalar environment and probe dust, used for the
partial ADM principal-sector audit; and (ii) a flat-FLRW minisuperspace
solution for environmental dust and probe dust, used for the numerical
background-constraint check. They are different matter completions. Neither
is presented as a completed full perturbation analysis. The full scalar ADM
constraint reduction remains open.

## Main files

- Reconstruction/dependencies: `report/repository_reconstruction.md`,
  `report/assumption_register.md`, `report/equation_dependency_map.md`.
- Point/discrete/continuum: `report/worldline_variation_audit.md`,
  `report/continuum_limit_derivation.md`, `report/probe_dynamics_analysis.md`.
- Independent stability: `report/independent_quadratic_action.md`,
  `report/independent_hamiltonian.md`, `report/dispersion_reanalysis.md`,
  `report/v04_independent_comparison.md`.
- Gravity and variation: `report/self_consistent_background.md`,
  `report/adm_quadratic_action.md`, `report/full_constraint_analysis.md`,
  `report/gravity_restoration_stability.md`, `report/explicit_metric_variation.md`,
  `report/interaction_stress_tensor.md`, `report/stress_energy_exchange.md`,
  `report/bianchi_identity_check.md`.
- EFT, observables and prior art: `report/eft_validity_report.md`,
  `report/observable_predictions.md`, `report/baseline_theory_comparison.md`,
  `report/falsifiability_assessment.md`, `report/updated_literature_matrix.csv`,
  `report/updated_references.bib`, `report/novelty_assessment_v05.md`.
- Final assessment and unfinished work: `report/final_research_decision_v05.md`,
  `report/research_readiness_assessment.md`,
  `report/next_research_priorities.md`.
