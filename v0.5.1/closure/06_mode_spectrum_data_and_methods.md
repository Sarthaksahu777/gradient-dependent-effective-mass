# Mode-spectrum data and methods

## Data files

- `05_mode_spectrum.csv`: one row per eigenvalue of the six-dimensional
  nonzero-B Hamiltonian matrix. There are 4,860 rows from 810 parameter
  sets.
- `09_baseline_comparison.csv`: one row per eigenvalue of the separately
  reduced `B=0` four-dimensional system, including the uncoupled baseline
  (`A=0`) and positive/negative spatial-only examples. A singular lapse
  coefficient is marked instead of numerically eliminated.
- `mode_scan.py`: executable generator for both CSV files.

## Dimensionless parameterization

Set `kappa=a=m=1`, so `rho_d=x`, `rho_*=y`,
`M_Pl^2=(1+x)/2`, `V0=1+x/2`, `mu=x`, and
`D0=y+3/2+x/2`. Thus every point satisfies both Einstein-static background
equations. The scan values of `x,y,kappa A,kappa B` are labels in this
chosen unit system, not physical measurements or fitted values.

The CSV reports `sigma/sqrt(kappa)`. For each parameter point, the code
constructs the Hamiltonian matrix directly from the six Hamilton equations,
constructs the coefficients of the analytic characteristic polynomial, and
computes both the matrix eigenvalues and polynomial roots. It finds a
one-to-one matching by minimizing the maximum relative root difference over
all six roots. The maximum recorded difference is about `8.2e-11`.

## Classification and caveats

`purely-oscillatory` means the real part is numerically zero and the
imaginary part is nonzero. `real-growing` and `real-decaying` identify the
sign of a real root. `complex-growth-oscillation` means both parts are
nonzero. `zero-frequency/marginal` is reserved for roots numerically close
to zero. Roots occur in Hamiltonian `+/-` and conjugate pairings.

The scan is a reproducible exploration of a declared dimensionless grid. It
does not assign physical parameter values, measure instability rates, or
prove behavior between sampled points. `B=0` is computed from the
algebraically reduced Hamiltonian derived from the original action, not by
substitution into the nonzero-B Hamiltonian. The numerical comparison is
supplementary to the exact symbolic determinant identity.
