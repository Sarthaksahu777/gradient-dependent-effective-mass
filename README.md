# GDEM v0.3 theoretical-structure and novelty investigation

This repository implements the prescribed-background particle model
`m_eff = m0 F`, with `F = 1 + alpha ell_s^2 |grad q|^2 + beta (c tau_t)^2 q_t^2`.
It is a numerical study of a phenomenological ansatz, not experimental evidence
or a complete theory of matter and the environment.

## Reproduce

Python 3.11 or newer is required. From this directory:

```powershell
python -m pip install -r requirements.txt
python -m pip install -e .
python -m pytest
python experiments/run_all.py
```

The supplied examples use normalized coordinates and `c=1`; each model object
also accepts an explicit `c`, with SI-compatible dimensional interpretation
documented in `report/computational_report.md`. The experiments use a fixed
random seed. CSV files, tables, and PNG figures are written under `results/`.

## Layout

- `src/gdem/fields.py`: analytic background profiles and derivatives.
- `src/gdem/coupling.py`: `F`, spatial gradient, and time derivative.
- `src/gdem/hamiltonian.py`, `lagrangian.py`: relativistic dynamics.
- `src/gdem/covariance.py`: Minkowski invariant and boost checks.
- `src/gdem/conformal.py`, `disformal.py`: conformal identity and disformal comparison.
- `src/gdem/environment.py`, `higher_derivatives.py`: composite-density chain rule and symbolic derivative-order audit.
- `experiments/run_all.py`: all seven profile studies, parameter/conservation sweeps, figures, and data.
- `tests/test_model.py`: symbolic-formula consequences, limits, covariance,
  conservation, and invalid-domain tests.
- `report/novelty_audit.md`: literature, equivalence, composite-field, and full-action audit.
- `report/research_log.md`: dated change and execution log.
- `report/`: derivation, findings, and limitations.
