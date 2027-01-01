# Reproduce GDEM v1.0.0

Run commands from the directory containing [README.md](../README.md). Use a fresh extraction or checkout and a new output path for every numerical run. No external data, seeds or prior releases are needed. The package includes the sources and reference results. Installing dependencies needs package access or a wheel cache.

## Environment and commands

Use 64-bit CPython 3.14 (3.14.5 on Windows for the reference build). Start with the standard library.

~~~sh
python -B verification/package.py
python -m venv .venv
~~~

Activate with .\.venv\Scripts\Activate.ps1 in PowerShell or source .venv/bin/activate in a POSIX shell. Then run

~~~sh
python -m pip install -r requirements.txt
python -m pip check
python -B verification/reproduce.py build/checks
~~~

The [wrapper](reproduce.py) runs [coefficient and numerical checks](../src/verify.py), [adversarial identities](../tests/adversarial.py), keyed comparison against [the reference data](../data/checks.csv) and [asset generation](../src/assets.py). Keep Python assertions enabled. Expected outputs are build/checks/checks.csv, build/checks/tables/asymptotes.tex and build/checks/figures/limits.pdf. See [verification details](verification-report.md). The CI job uses the same checks, with one OpenBLAS thread and the Agg backend.

## Build the documents

Install pdfLaTeX and BibTeX with the packages in [setup.tex](../manuscript/setup.tex), including Latin Modern, microtype and booktabs. Ensure the executables are on PATH. Automatic package installation is disabled for MiKTeX. Run

~~~sh
python -B verification/build.py --output build/papers
~~~

The builder stages the current manuscript tree in a temporary directory, uses the distributed figure and table checked above, runs BibTeX for the article, checks the final logs and writes three PDFs. The article and supplement share a preamble. The summary is a separate one-page entry point. Typography and PDF metadata can vary with the TeX installation. The distributed manifest checks the downloaded bytes.

## Package

To produce a new reviewer ZIP from an unchanged distribution, run

~~~sh
python -B verification/package.py --zip build/GDEM-Review-v1.0.0.zip
~~~

The archive includes only manifest-listed paths and the manifest itself. The ZIP destination must be new. ZIP metadata may vary. Use the release asset digest when verifying the published archive. No Git credentials or network calls are used by the analysis.
