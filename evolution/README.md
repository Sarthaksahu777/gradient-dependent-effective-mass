# GDEM • Uniform scalar evolution and a singular coupling limit

**Local candidate 2 • Sarthak Sahu • Unrefereed**

[Paper](pdf/GDEM-Evolution.pdf) · [Supplement](pdf/GDEM-Evolution-Supplement.pdf) · [One-page summary](pdf/GDEM-Evolution-Summary.pdf)

This follow-up to [v1.0.0-rc.1](https://github.com/Sarthaksahu777/gradient-dependent-effective-mass/releases/tag/v1.0.0-rc.1) studies the difference between finite-time bounds at fixed parameters and bounds uniform as the temporal coupling vanishes. The earlier action, static geometry and reduction are retained. The new claims concern linear scalar harmonics l ≥ 2.

The strongest result is Theorem 2. Even if the high harmonics oscillate, the lowest harmonic can prevent a uniform limit. In the strict gap region the projected variables have sharp error estimates with different powers for general and graph-prepared data. The estimates do not imply positive energy or nonlinear stability.

- [Opportunities and selection](opportunities.md)
- [Literature and novelty](literature.md)
- [Adversarial review, limitations and verdict](review.md)
- [Verification details](verification.md)

## Reproduction

From the directory containing evolution/ and manuscript/, start a fresh Python 3.14 environment. Use the pinned requirements and leave assertions enabled. The manifest command needs only standard Python. The last command requires pdfLaTeX, BibTeX, Latin Modern, microtype and standard packages from manuscript/layout.tex.

~~~sh
python -B evolution/package.py
python -m pip install -r evolution/requirements.txt
python -m pip check
python -B evolution/verify.py build/evolution-checks
python -B evolution/adversarial.py
python -B evolution/build.py --output build/evolution-pdfs
~~~

Use an empty checks directory. The PDF builder stages TeX inputs and writes to the requested output directory. To create a fresh ZIP after verification use python -B evolution/package.py --zip build/review.zip with a new destination.

The parent root README, CI and root manifest still describe the released static project. This candidate has its own manifest and entry points under evolution/. The ZIP includes the parent passages actually used in the supplement, shared layout and bibliography, and earlier article and literature records for context. Historical folders and virtual environments are excluded.

No licence choice, new DOI, public tag or external review is implied. The manuscript credits AI assistance. Author approval is required for publication changes.
