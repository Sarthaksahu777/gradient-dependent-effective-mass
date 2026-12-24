# Independent GDEM challenge

These are AI-assisted internal investigations. The word independent refers to mathematical and computational methods. No human peer review has taken place.

Read [assessment](INDEPENDENT_REPORT.md), [derivations](MATHEMATICAL_AUDIT.md), [falsification attempts](COUNTEREXAMPLES.md), [computations](NUMERICAL_AUDIT.md), [comparison](DISAGREEMENTS.md) and [remaining questions](OPEN_PROBLEMS.md).

## Reproduction

Use CPython 3.14.5 and requirements.txt in a virtual environment. Run in a copy of this directory to retain the delivered outputs. Keep assertions enabled. The following commands use Python from that environment. The final comparison reads data from this repository.

```
python -m pip install -r requirements.txt
python -B identities.py
python -B radial.py 6
python -B linear.py
python -B fast.py
python -B endpoint.py
python -B events.py
python -B compare.py ..
```

radial.py writes radial.json. linear.py writes paths.json. The remaining output goes to standard output. The supplied .txt records correspond to script names, except comparison.txt for compare.py. The matrix runs use mpmath. The polynomial projections and identities use SymPy. events.py uses SciPy. The optional comparison reads only the candidate's exact radial JSON and spectrum CSV files. All remaining inputs are in the source.

## Rejected checks

Three scripts are deliberately excluded from the passing commands. Run individually with Python and assertions enabled to reproduce the failures.

- endpoint_trial.py finds the wrong direction of threshold crossing. See endpoint_trial.txt.
- endpoint_short.py ends the search interval too early. See endpoint_short.txt.
- pairing_trial.py fails its first symplectic pairing assertion. It improperly imposed the eigenvector identity for arbitrary frequency. The exact off-shell difference is twice the inverse response divided by frequency. identities.py verifies the corrected identity symbolically. At a simple pole the extra term vanishes.

No tolerance was changed to turn a failure into a pass. The digest file SHA256SUMS covers every other delivered file. PowerShell console logs may be UTF-16. The reports and Python files are UTF-8.
