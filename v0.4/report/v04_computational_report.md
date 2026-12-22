# v0.4 computational report

## Reproducibility

From the project root:

```powershell
python -m pytest v0.4/tests
python v0.4/experiments/run_v04.py
python -m pytest
python -m compileall -q v0.4/src v0.4/tests v0.4/experiments
```

The first test command checks v0.4 derivations. The second writes
`results/v04_symbolic_checks.json`, `results/v04_dispersion.csv`, and
`results/v04_dispersion.png` within this branch. The third is the unchanged
historical regression suite. Results are not observational data.

## What is checked

- The static `integral dx F` proxy equation is computed with a jet-derivative
  method and independently with SymPy's variational operator.
- Its fourth-derivative coefficient equals
  `8 lambda psi_x^2/(psi_x^2+2 rho_*)^2`.
- The specified time-dependent continuum action is varied and its temporal
  Hessian, fourth-time derivative, mixed derivative, and characteristic
  polynomial are generated symbolically.
- Numeric roots are substituted into the dispersion polynomial in a separate
  numerical test. Zero-coupling and flat-gradient limits are checked.
- The plot/CSV use a fixed illustrative dimensionless pair
  `eta_s=0.03, eta_t=0.02`; no physical scale or fit is implied.

## Limits

The v0.3 experiments remain prescribed-background test-particle simulations.
They contain no dynamically evolved environment. The v0.4 quadratic toy
coarse-grains static probe worldlines and decouples gravity. It is a local
consistency/stability example, not full-system validation. The point-source
field equations remain distributional and have no finite-size regulator in
this branch.
