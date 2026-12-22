# v0.4 test report

This report records both new derivation checks and historical regression
results without changing the old test suite.

## v0.4 checks

- `python -m pytest v0.4/tests -q`: **8 passed**.
- The static proxy coefficient agrees with SymPy's independent
  `euler_equations` calculation.
- Coordinate-time Lagrange and Hamilton derivations agree symbolically,
  including the squared Legendre energy identity.
- The time-dependent Hessian and characteristic polynomial checks pass.
- Numeric dispersion-root substitution and canonical-scalar finite-difference
  linearization checks pass.
- Coupling/flat limits, dimensionless coefficient products, and
  nonnegative-parameter positivity checks pass.
- One deprecation warning comes from the installed AnyIO pytest plugin; no
  v0.4 test failed in the final run.

## Historical regression suite

The unchanged v0.3 tests were run from the original `tests/` directory:
**18 passed**, with one installed AnyIO plugin deprecation warning. They cover
the prescribed-background particle model and helper identities, not a full
environment or gravity solve.

## Scope of the test result

Passing symbolic/numerical checks establish implementation consistency for
the displayed equations. They cannot establish physical validity, a unique
environmental velocity, conservation of an externally sourced particle,
finite-size well-posedness, or full-theory stability.
