# Version change log

## v0.4 branch creation

- Recorded exact v0.3 workspace as root commit `1d6ff02` on `v0.3`.
- Created Git branch `v0.4`; all v0.4 additions are isolated under `v0.4/`.
- Kept all earlier source, reports, tests, and generated outputs unchanged.

## Corrections/additions

1. Named the old symbolic functional `I_proxy = integral dx F` and explained
   why its fourth-order equation is not the point-particle Euler equation.
2. Independently reproduced the static proxy coefficient using both a jet
   derivative implementation and SymPy's variational operator.
3. Specified a canonical scalar with `u` derived from its timelike gradient,
   so T and u are not varied as independent environmental inputs.
4. Gave the complete first-variation chain for metric and scalar, plus particle
   worldline equations and total conservation identities.
5. Added a time-dependent quadratic continuum-probe example. For nonzero B it
   has a nonzero acceleration Hessian and a fourth-time-derivative mode.
6. Added targeted prior-art entries for fluid-gradient couplings and higher-
   derivative degeneracy/matter coupling.
7. Added a symbolic experiment, CSV/PNG dispersion output, and five v0.4 tests.

No earlier numerical result has been changed. The new interpretation narrows
what the old fourth-order coefficient establishes.
