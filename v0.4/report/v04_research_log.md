# v0.4 research log

## Branch setup

- Initial project had no Git metadata. Created root snapshot commit `1d6ff02`
  on `v0.3`, then created Git branch `v0.4` before adding this directory.
- Kept v0.2/v0.3 code, tests, reports, and generated artifacts unchanged.

## Derivation and audit work

- Audited the v0.3 sources, equations, reports, tests, and generated outputs.
- Reconstructed the exact functional behind the static fourth-order JSON and
  confirmed its coefficient with two symbolic variational methods.
- Derived coordinate-time Lagrange/Hamilton equations independently and
  checked their Legendre and acceleration identities.
- Specified a canonical-scalar environment with u derived from the scalar's
  timelike gradient, then derived the metric/scalar/worldline first variation.
- Built a time-dependent homogeneous continuum-probe model. Its Fourier
  dispersion relation has a nondegenerate acceleration Hessian for B>0.
- Added targeted prior art and a conservative novelty/prediction assessment.

## Final verification

- `python -m pytest v0.4/tests -q`: 8 passed, 1 third-party AnyIO deprecation
  warning.
- `python -m pytest -q`: 18 passed, 1 third-party AnyIO deprecation warning.
- `python -m compileall -q v0.4/src v0.4/tests v0.4/experiments`: passed.
- `python v0.4/experiments/run_v04.py`: wrote the symbolic JSON, dispersion
  CSV, and dispersion PNG. Its eta values are illustrative.
- Initial test-harness issues (SymPy parsing of the reserved word `lambda`
  and one missing test import) were corrected. Final derivation tests pass.
