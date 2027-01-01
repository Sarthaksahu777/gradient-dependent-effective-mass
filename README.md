# Gradient-dependent effective mass

**Technical review candidate 1.0.0-rc.1 · Sarthak Sahu · Independent Student Researcher, India**

[Research summary](manuscript/pdf/GDEM-Research-Summary.pdf) · [Paper](manuscript/pdf/GDEM-Manuscript.pdf) · [Supplement](manuscript/pdf/GDEM-Supplementary.pdf) · [Release](https://github.com/Sarthaksahu777/gradient-dependent-effective-mass/releases/tag/v1.0.0-rc.1)

What changes when dust mass responds to gradients of a scalar clock's energy density? GDEM compares a closed Einstein-static solution of Einstein gravity, a canonical timelike clock and conserved single-stream potential dust with its uncoupled counterpart. The spatial and temporal gradient terms vanish on the uniform background.

## Findings

- For each real scalar harmonic l ≥ 2 the reduced quadratic problem has three canonical pairs with a temporal slope, two without it and one at additional lapse tuning. This counts independent initial data.
- A growing rate persists at zero coupling. Negative temporal coupling forces an additional upper growing rate. For positive temporal coupling the scaled characteristic cubic gives ordered collision thresholds and a criterion for three distinct interior roots.
- **The example fails at short wavelengths.** At positive A/B the growth rate scales as √(A/B) times physical wavenumber. A 0.46036% increase in a prepared quadrupole's e-folding time coexists with much faster growth at higher harmonics. There is no derived cutoff, observational prediction or proof of nonlinear continuation.

See the [assumptions](theory/assumptions.md), [claim map](theory/theorem-map.md), [limitations](docs/limitations.md), [literature](literature/references.md) and [novelty assessment](literature/novelty-assessment.md). This is unrefereed theoretical work. AI assistance is disclosed in the paper.

## Reproduce

From the package root with Python 3.14 in a fresh environment, run

~~~sh
python -B verification/check_package.py
python -m pip install -r src/upstream/environment/verified.txt
python -m pip check
python -B verification/reproduce_static.py --output build/static
~~~

Expected results include 945 sets, 5,400 labels and 15 passing tests. See the [guide](verification/reproduction-guide.md), [measured results](verification/verification-report.md), [quality review](verification/quality-audit.md) and [source map](docs/source-of-truth.md).

## Cite and contact

Sarthak Sahu, *Scalar constraints and spectral instability in an Einstein-static derivative mass model*, technical review manuscript, v1.0.0-rc.1 (2027). Cite the [repository](https://github.com/Sarthaksahu777/gradient-dependent-effective-mass) and tag, with [CITATION.cff](CITATION.cff) for metadata. No DOI assigned. Please direct technical feedback to the author via [GitHub Issues](https://github.com/Sarthaksahu777/gradient-dependent-effective-mass/issues). Include the equation or parameter tuple and version.

The author has yet to choose reuse terms. No project licence is offered in this candidate. See [publication decisions](docs/publication-roadmap.md).
