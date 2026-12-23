# Numerical reproducibility report

## Direct test runs

Environment: Python 3.14.5; NumPy 2.4.6; SciPy 1.18.1; SymPy 1.14.0;
Matplotlib 3.11.0; pandas 3.0.3; pytest 9.2.0.

| Test set | Result | Interpretation |
|---|---|---|
| Root v0.2/v0.3 tests | 18 passed | Prescribed-profile particle implementation only. |
| v0.4 tests | 8 passed | Toy variational, higher-derivative and dispersion checks. |
| v0.5 tests | Collection fails at line 117 | A literal backslash-n token produces SyntaxError; no tests run. No historical file was edited. |
| v0.5.1 tests | 3 passed | These working-tree files are untracked, so their provenance is incomplete. |

The successful pytest sets emit one AnyIO plugin deprecation warning. The
test outcomes do not verify the full distributional Bianchi identity or a
physical EFT cutoff.

## Symbolic and spectrum checks

`audit_reproduction.py` independently rebuilds the canonical bracket matrix
and obtains generic rank 4, l=1 rank 2 and l=0 rank 0. The six-constraint
Jacobian is rank 6 at the generic l=2 point; adding pi=Q=0 gives rank 8.
The complementary determinant is e^2(d-e)^2 and the clock matrix has
determinant kappa^2. The reduced matrix determinant and the independent
momentum-elimination determinant agree exactly.

The fresh audit scan writes 4860 six-mode rows from 810 nonzero-B parameter
sets and 540 B=0 comparison rows. The old reported 8.1104e-11 discrepancy
is reproduced with its unit-floor normalization. The maximum true-relative
root error is 9.0677e-11. At one exact-rational sample, double-precision
matrix eigenvalues agree with 80-digit polynomial roots to 1.42e-13
absolute error. That precision check is not an exhaustive conditioning
analysis of the full grid.

## Clean-output runner check

An isolated temporary working copy was prepared with a fresh virtual
environment using system site packages. No old result files were copied;
the generators write to blank temporary result folders. The initial root
run failed before its first plot because the installed Python lacks Tcl/Tk
for Matplotlib's default Tk backend. Set `MPLBACKEND=Agg` for the headless
rerun. This preserves the source scripts and allows PNG output without a
GUI. The rerun created the root runner's twelve data CSVs in a new temporary
directory but did not finish the figure/table stage or advance to the other
version runners. After an extended period with no further output or file
changes, the command was interrupted. This is a partial clean-output
reproduction, not a successful end-to-end runner check. The CSVs were kept
outside the repository and are not treated as audited final outputs.

No internet installation was attempted. This is an isolated output run,
not a fully dependency-frozen rebuild: the virtual environment exposes the
current installed numerical libraries through `--system-site-packages`.
The repository has no lockfile, platform pin, or Tcl/Tk dependency record.
