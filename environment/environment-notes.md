# Environment and reproduction

The commands below match programs that are in the working tree. They were the commands used to check this documentation pass. Outcomes are filled in after those runs; if a later edit changes a result, replace the recorded outcome rather than the command.

## Two environments

| File | Role |
|---|---|
| [`requirements.txt`](../requirements.txt) | Lower bounds for the prescribed-background package: NumPy, SciPy, SymPy, Matplotlib, pandas, pytest. |
| [`pyproject.toml`](../pyproject.toml) | Setuptools package `gdem-investigation` **0.2.0**, Python `>=3.11`, pytest path `tests`. |
| [`requirements.txt`](requirements.txt) | Versions recorded for the paper calculations on Python 3.14.5: NumPy 2.4.6, SciPy 1.18.1, SymPy 1.14.0, mpmath 1.3.0, Matplotlib 3.11.0, pandas 3.0.3, pytest 9.2.0. |

The manuscript PDFs were compiled with Tectonic 0.15.0 (see [`v0.5.1/final_audit/FINAL_REPRODUCIBILITY_MANIFEST.md`](../v0.5.1/final_audit/FINAL_REPRODUCIBILITY_MANIFEST.md) for the recorded release inputs and hashes). In the documentation environment, Tectonic 0.15.0 was invoked from a local binary not on `PATH` to typeset `docs/research-summary.tex`.

Install the paper pin into a virtual environment if you need the same versions:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r environment\requirements.txt
```

The looser root file is enough for the particle tests when those versions are already present:

```powershell
python -m pip install -r requirements.txt
python -m pip install -e .
```

Do not commit `.venv/`.

## Manuscript spectra

From the repository root, with `MPLBACKEND` left unset or set to `Agg`:

```powershell
python scripts/reproduce_results.py
```

The script hashes `v0.5.1/closure/05_mode_spectrum.csv` and `09_baseline_comparison.csv`, checks the 945 keys and the conjugate/sign pairing at tolerance `2e-8`, rebuilds `tables/counts.tex` in a temporary directory, and compares its lines with `manuscript/tables/counts.tex`. It also writes a temporary `figures/growth.pdf` and prints whether those bytes equal `manuscript/figures/growth.pdf`. A PDF byte mismatch can come from Matplotlib metadata even when the table matches. The script’s success line is `Verified 945 parameter sets and Table 1.`

Exact regeneration of the CSV bytes:

```powershell
python scripts/reproduce_results.py --regenerate
```

That runs `v0.5.1/closure/mode_scan.py` in a temporary directory and exits if either CSV differs from the archive. Keep CRLF on those two files, as in `.gitattributes`.

Inputs are the grids hard-coded in `scripts/verify_scan.py` and in the article: \(x\in\{0.25,1,4\}\), \(y\in\{0.1,1,10\}\), \(\hat A\in\{-0.1,0,0.1\}\), \(\hat B\in\{0,\pm10^{-4},\pm0.01,\pm0.1\}\), \(l\in\{2,3,10,100,1000\}\), and \(a\sqrt{\kappa}=m_0/\sqrt{\kappa}=1\). Output of a normal run is terminal text plus discarded temporary files. Pass `--output DIRECTORY` to keep the rebuilt table and figure.

## Constraint tests

```powershell
python -m pytest -q -p no:cacheprovider v0.5.1/tests/test_constraint_checks.py
```

Three tests import `v0.5.1/src/constraint_checks.py`. They check symbolic identities, generic bracket rank 4, the \(l=1\) rank, and a reduced kinetic-form identity. They do not generate the 945 spectra.

## Prescribed-background package

```powershell
python -m pytest -q -p no:cacheprovider tests
```

These tests cover `src/gdem`: closed-form values of the flat-space factor, domain failures, covariance checks, and the conformal factor on the code’s own metric. They do not test \(P(z)\).

`python experiments/run_all.py` rewrites `results/data`, `results/figures`, and `results/tables`. It was not run during the documentation pass. Leave the archived particle outputs in place unless you intend to replace them. The runner uses a fixed seed; see `report/computational_report.md` and `report/limitations.md` for what that study does and does not show.

## Known failure left unchanged

```powershell
python -m pytest -q -p no:cacheprovider v0.5/tests
```

Collection fails in `v0.5/tests/test_independent_derivations.py` at the final line, which is a literal `\n` and is not valid Python. Tolerances in that file were not edited.

## Typesetting the one-page summary

```powershell
tectonic --keep-logs docs/research-summary.tex
```

The PDF must remain a single A4 page. To rebuild the article and supplement from [`manuscript/`](../manuscript/), run `tectonic --reruns 3 main.tex` and `tectonic supplementary.tex` inside `manuscript/` (Tectonic handles BibTeX automatically). Release script hashes and verification records are in [`v0.5.1/final_audit/FINAL_REPRODUCIBILITY_MANIFEST.md`](../v0.5.1/final_audit/FINAL_REPRODUCIBILITY_MANIFEST.md).

## Recorded run

The outcomes of the documentation-pass runs are appended below this heading by the same pass that executed them.

### Recorded run log

Verified on 24 December 2026 (Windows, Python 3.14.5, NumPy 2.4.6, SciPy 1.18.1, SymPy 1.14.0, mpmath 1.3.0, Matplotlib 3.11.0, pandas 3.0.3, pytest 9.2.0, Tectonic 0.15.0):

| Command | Exit | Outcome |
|---|---:|---|
| `python scripts/reproduce_results.py` | 0 | Verified 945 parameter sets (4,860 spectrum rows + 540 comparison rows) and Table 1. `tables/counts.tex` SHA-256 `caf032dbc2151c9bc393adac4e8cc2234cd8ec83696f8b5ee7a8940ee6b173fb` (byte match). `figures/growth.pdf` SHA-256 `c845050434d69ca0250642f434e76a9968f3d6b5afa318fc28295378a6019e15` (byte match). |
| `python -m pytest -q -p no:cacheprovider v0.5.1/tests/test_constraint_checks.py` | 0 | `3 passed, 1 warning in 9.34s` (warning is `PytestRemovedIn10Warning` from `anyio`). |
| `python -m pytest -q -p no:cacheprovider tests` | 0 | `18 passed, 1 warning in 30.84s` (prescribed-background package tests). |
| `python -m pytest -q -p no:cacheprovider v0.4/tests` | 0 | `8 passed, 1 warning in 2.06s` (historical v0.4 checks). |
| `python -m pytest -q -p no:cacheprovider v0.5/tests` | 2 | Collection `SyntaxError` in `v0.5/tests/test_independent_derivations.py` line 117 (literal `\n`); 0 tests run. Historical file preserved unmodified. |
| `python experiments/run_all.py` | — | Not run (overwrites archived `results/`). |
| `tectonic --keep-logs docs/research-summary.tex` | 0 | Built 1-page A4 `docs/research-summary.pdf`; verified page count and visually inspected. |

`docs/research-summary.tex` compiled cleanly after revising the layout to a single A4 page; stale `.log` output is excluded by `.gitignore`.
