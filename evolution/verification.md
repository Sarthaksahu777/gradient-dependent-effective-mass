# Computational record

## Scope and environment

Windows x64, Python 3.14.5 with the versions in requirements.txt. No seeds, external data, integration time steps or stochastic estimates. The 80 new diagnostic rows in [checks.csv](results/checks.csv) answer three questions. Table 1 in the paper uses the final rows of the five frequency series. The parent static numerical results were not rerun.

| CSV family | Scale column | Scaled value | Last column |
|---|---|---|---|
| uv_a₀_b | k | maximum real part divided by k or √k | predicted leading coefficient |
| low_a₀ | b | maximum real part times b to power 1/2 or 1/4 | predicted leading coefficient |
| slow_a₀ | absolute b | ω² times the spectral norm of the difference between the lifted graph evolution projected onto the four variables and spatial evolution, t=0.45 | spectral norm of the full scaled propagator |
| pulse_a₀ | absolute b | ω times absolute dust response at π/(2ω) to a unit T input | limiting value one |

## Observed outcomes

- Exact coefficient identities, two characteristic polynomials, the tuned spatial root and leading polynomial balances passed.
- 12 high-frequency and 8 quadrupole rows used mpmath. At l=10000 the three scaled rates were 0.9999999800, 1.1892596614 and 0.8408741151. At b=10⁻¹⁰ the low-mode values were 1.00000000065 and 1.89882942850.
- 30 graph tests and 30 pulse tests used SciPy matrix exponentials. The scaled graph errors at absolute b=10⁻⁶ ranged from 0.8309369 to 4.3042421. All final pulse errors were below 6×10⁻⁸. Each graph is checked against the unreduced six-coordinate time generator and its exponential. Conditioning limits extrapolation to much smaller b.
- Independent inverse-frequency substitution in adversarial.py verified the oscillator, graph, slow projector and factorization as symbolic identities. Both leading matrix ranks passed. At l=2, b=10⁻⁸ and a₀=0.75, the unscaled acceleration divided by k was about 7071 at the quarter pulse. At b=−10⁻⁸ and a₀=−0.75 it reached 10000. Generalized curvature and both signs at tuning passed.
- MiKTeX 25.12 and BibTeX produced 7, 6 and 1 pages respectively. The build rejected an initially overwide coefficient display, subsequently split across lines. Final logs passed the overflow and reference checks. MiKTeX printed an update reminder. Extracted text was present on every page.

The mathematical and computational checks share the field assumptions. The reference CSV is an output for comparison, never read by the solver. Library versions and platform differences may change final digits. Numerical tolerances are enforced in the scripts. The 75-digit setting controls internal arithmetic, while stored numerical rows are rounded to binary64. Rebuilding the PDF need not reproduce timestamped bytes.
