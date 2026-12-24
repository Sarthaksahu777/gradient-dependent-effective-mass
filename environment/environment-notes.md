# Reproduction environment

Use Python 3.14.5 and the [recorded dependencies](requirements.txt). From the project root run

~~~text
python -B scripts/reproduce_results.py --output reproduced-results
~~~

This runs symbolic checks, fresh matrix and polynomial calculations, comparisons, tables and figures. For generation without archive comparison run python -B scripts/referee_checks.py fresh. For stored-data verification use python -B scripts/reproduce_results.py --archive-only --output archived. Preserve the original CSV line endings for hash verification.

Run python -B -m pytest -p no:cacheprovider --import-mode=prepend tests v0.4/tests v0.5/tests v0.5.1/tests with the absolute src directory on PYTHONPATH. For PDF builds use python -B verification/build.py with pdflatex, bibtex, pdftoppm and Pillow available. Figure PDFs from the regeneration figures directory belong under manuscript/figures. The build script compiles the article, supplement and single-page summary and renders page sheets. Earlier particle experiments have separate inputs and outputs.

Use environment/verified.txt for the Paper 1 isolated run. See verification/README.md for additional commands and PDF dependencies.
