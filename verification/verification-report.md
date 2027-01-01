# Verification for 1.0.0-rc.1

The [run transcript](static-run.txt) records the Windows Python 3.14.5 calculation. The [package pins](../src/upstream/environment/verified.txt) include SymPy 1.14.0, NumPy 2.5.5, SciPy 1.18.1, mpmath 1.3.0 and pytest 9.2.0. The existing environment passed pip check. A fresh install on another machine remains an external test.

## Inputs and comparisons

In clock units set radius and dust mass to one. Use each combination of dust density {0.25,1,4}, density scale {0.1,1,10}, spatial coupling {−0.1,0,0.1}, temporal coupling {0,±0.0001,±0.01,±0.1} and l in {2,3,10,100,1000}. Units are specified in the article's finite-grid section. Deterministic execution uses the Agg backend and one OpenBLAS thread. Compare exponents by absolute difference divided by max(1, absolute reference). The threshold 2×10⁻⁸ applies to matched grid rates. It is not an error guarantee at a collision.

| Newly executed | Method and product | Outcome |
|---|---|---|
| reduction_check.py | Exact auxiliary elimination, boundary derivative, velocity Hessians and 100 rational bisections per positive squared rate | Identities exact. Percent change strictly between 0.46035940 and 0.46035942 |
| audit_algebra.py | Exact determinant, signs, example and discriminant intervals | Passed. Rates 0.80645373530 and 0.80275816253. l=5 gain 1838.7498 |
| referee_checks.symbolic | SymPy second variation, shift solution, characteristic identity, spatial and exceptional constraints, triple-point rank | Passed, [expressions](symbolic-identities.json) |
| mode_scan.py via wrapper | Binary64 matrix and polynomial spectra, 05_mode_spectrum.csv and 09_baseline_comparison.csv | 810 nonzero temporal sets, 135 spatial. Maximum matrix discrepancy 8.1104124×10⁻¹¹ |
| referee_checks.compare and verify_scan.py | Archived closure CSVs against regenerated values and separate determinant, [metrics](../data/static-run/spectral-comparison.json) | Archive discrepancy zero. Alternative solver discrepancy 3.240×10⁻¹⁰ rounded |
| high_precision.py | Archived decimal inputs, 70 decimal digits, mpmath polyroots with extraprec 200 and maxsteps 250, unique match per exponent | 5,400 labels verified. Worst 3.23965816233×10⁻¹⁰ at (4,0.1,0,0,1000). Minimum second-nearest cost 0.163096 |
| verify_scan.py and harmonics.py | growth.pdf, counts.tex and harmonics.pdf, with harmonics.csv for l=2 through 100 at unit densities and couplings 0.1,0.01 | All three manuscript assets identical byte for byte. Harmonic matrix error 1.861×10⁻¹³ rounded |
| Both upstream test modules | Constraint rank, tuning, collision order, triple root, assignment, both solvers, small signed coupling and neighbors | 15 passed, zero deselected |
| build_papers.py | MiKTeX 25.12, pdfTeX 4.23, BibTeX, fresh assets | Article 8 pages, supplement 9, summary 1. MiKTeX emitted an update reminder |

All generated grid products are in [data/static-run](../data/static-run). Positive temporal cases split into 256 sets with two imaginary pairs, 85 with a quartet and 64 with three real pairs. All 405 negative temporal cases have two real pairs. Spatial cases split 112 with one real pair and 23 with two. There are 1,501 growing real, 1,501 decaying real, 2,058 oscillatory and 340 complex exponents.

Inherited material includes the input CSVs, selected solver and test source, prior static derivations and historical nonstatic work. No new nonlinear integration or physical validation was performed. The high-precision solver uses the same model assumptions as the scan. It is an alternative computation within the project.
