# Reproducing GDEM Paper 1

## Final review and CI

Use a clean checkout and a fresh environment. The final Windows review used CPython 3.14.5. Installing the root requirements in that environment produced the exact versions in [verified.txt](../environment/verified.txt). Prefer those pins for a repeat of the Windows run. The earlier audit environment below is retained for comparison.

~~~powershell
python -m venv ../GDEM-final-env
$py = "../GDEM-final-env/Scripts/python.exe"
$env:OPENBLAS_NUM_THREADS = "1"
& $py -m pip install -r requirements.txt
& $py -m pip check
& $py -B verification/check_manifest.py
& $py -B scripts/audit_grid.py
& $py -B verification/high_precision.py
& $py -B verification/reproduce.py
& $py -B verification/build.py --output build/checked
~~~

Check the exit code after each command. The [GitHub workflow](../.github/workflows/research.yml) runs on pull requests targeting main and pushes to main or the audit branch. It uses Ubuntu and Python 3.14 with the root requirements. It checks the manifest, archive, both grid audits and all four pytest trees. Skips fail CI. The isolated nonlinear reproduction and the TeX build with rendered page sheets are separate local gates. The two longer commands above perform them. Use the next section for retained figure and table outputs.

## Earlier audit

Use an activated virtual environment and run from the repository root. The top-level requirements give minimum versions. The pinned file below records the earlier release environment. For the earlier audit the installed versions were CPython 3.14.5 on Windows 10 x64, NumPy 2.4.6, SciPy 1.18.1, SymPy 1.14.0, pandas 3.0.3, Matplotlib 3.11.0, mpmath 1.3.0, Pillow 12.2.0 and pytest 9.2.0.

~~~powershell
python -m pip install -r requirements.txt
$env:OPENBLAS_NUM_THREADS = "1"
python -m pytest -q tests v0.4/tests v0.5/tests v0.5.1/tests
python scripts/audit_grid.py
python -B scripts/reproduce_results.py --output reproduced-results
python -B verification/build.py --output build/review
python -B verification/check_manifest.py
python -B verification/reproduce.py
~~~

Use fresh output paths. The build reads the retained table and figures and writes two papers, a one-page summary and contact sheets to a new directory. Without the output option it updates the distributed PDFs. The isolated reproduction also runs consistency checks against freshly generated data. It can take several minutes. The [current audit](../docs/static-audit.md) records the independent matrix, assignment criterion, numerical failures and trial results. The retained build and science logs below describe the base release.

## Base release environment

From the repository root use Python 3.14.5 and an external virtual environment. The tested platform was Windows. Use the corresponding Python executable on other platforms. Allow several minutes and keep assertions enabled.

```powershell
python -m venv ../paper-env
$py = "../paper-env/Scripts/python.exe"
& $py -m pip install -r environment/verified.txt
& $py -m pip check
& $py -B verification/check_manifest.py
& $py -B verification/reproduce.py
& $py -B verification/consistency.py
```

Run the inventory check on the distributed snapshot before editing. Hashes normalize CRLF to LF in text so platform checkouts remain comparable. Archived CSV byte hashes are separately enforced by the spectrum checker. The reproduction script copies the source to a temporary directory without verification/run or the secondary archive output. It checks the raw archival evidence in v0.5.1/closure, generates new data, compares all 945 sets and the table, checks each of the 405 positive labels rationally, runs the high-harmonic and independent calculations, and runs all regression tests. It also checks the vector format of the five regenerated figures and reports byte equality. Figure metadata can vary across environments. Assertion failures or subprocess failures stop the run. See [the recorded run](science.txt).

## Regenerating retained files

For editable output, in a disposable checkout with the same environment run these commands in order. Stop on any nonzero exit. The direct commands overwrite generated data in that checkout.

```powershell
& $py -B scripts/reproduce_results.py --archive-only --output verification/archive
& $py -B scripts/reproduce_results.py --output verification/run
& $py -B scripts/static_check.py
& $py -B scripts/exact_zonal.py
& $py -B scripts/extend.py
& $py -B scripts/crosscheck.py
& $py -B scripts/review_checks.py
& $py -B -m pytest -p no:cacheprovider -q tests v0.4/tests v0.5/tests v0.5.1/tests
Copy-Item verification/run/figures/*.pdf manuscript/figures -Force
Copy-Item verification/run/tables/counts.tex manuscript/tables/counts.tex -Force
& $py -B verification/build.py
```

For PDF production install pdflatex, BibTeX, Poppler pdftoppm, fonts and the packages declared by manuscript/layout.tex and docs/research-summary.tex. The last command alone builds from supplied figures and table. The isolated builder resolves references, checks overflows, creates local page sheets and asserts a one-page brief. See [build record](build.txt).

## Traceability

| Result | Source and output |
|---|---|
| Section 5.2 and supplement 5 | manuscript/dust-proof.tex, singular.tex, transition.tex, tests/test_final.py and independent/identities.py |
| Article figures 1 and 3, Table 1 and supplement phase diagram | scripts/referee_checks.py, spectrum.py and verify_scan.py, run/05_mode_spectrum.csv, 09_baseline_comparison.csv and positive-b-parameters.csv |
| Article Figure 2 and exact bands | scripts/harmonics.py and run/harmonics.csv |
| Singular exponents, fast response and normalized pairing | scripts/static_check.py and crosscheck.py, independent/linear.py and fast.py, run/audit/paths.json and fast.txt |
| Radial series | scripts/tuned.py, exact_zonal.py, independent/radial.py and compare.py, run/zonal.json, exact-zonal.json and audit/radial.json |
| Expanding background, transfer plot and endpoint | scripts/expanding.py and extend.py, independent/endpoint.py and events.py, run/expansion.json, transfer arrays, k24.json and audit/events.txt |

In exact-zonal.json the axes are degree 0 to 4, fields zeta, P/lambda, theta/lambda, d, alpha and even levels through eight. In audit/radial.json the arrays start at degree one with fields zeta, alpha, theta/lambda, d, shift coefficient and P/lambda. See [the numerical audit](../independent/NUMERICAL_AUDIT.md). The independent folder retains historical results, including its original environment. The main reproduction uses environment/verified.txt and its own temporary output.

## Failed trials

The initial large-step transfer violates the symplectic gate. The scalar-time step failure is reproduced as a diagnostic and interpreted using the regular clock calculation. The [fourth-degree floating contour trial](rejected-contour.txt) failed the unchanged refinement bound. Repeating it separately with `python -B scripts/extend.py --contour-trial` is expected to raise an assertion. The two clock searches and off-shell pairing experiment in [independent](../independent/README.md) also deliberately fail. They are kept separate from passing regression tests.
