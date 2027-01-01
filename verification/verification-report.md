# Verification record • GDEM v1.0.0

The analytical proofs in the [article](../manuscript/pdf/GDEM-Manuscript.pdf) and [supplement](../manuscript/pdf/GDEM-Supplementary.pdf) establish the claims under their stated hypotheses. The finite tests check the formulas and numerical implementation. The [reproduction guide](reproduction-guide.md) gives the commands.

## Inputs and correspondence

Radius units, C = R = ρ* = 1, D₀ = 3, γ = 2, λ = 4/9, L = l(l+2), a₀ = λA and b = −λB. The tests use those normalized parameters. The article's notation for b has the opposite sign to the physical temporal coefficient. No observations or fitted parameters enter.

| Check | Evidence and criterion |
|---|---|
| Static reduction | SymPy checks u = 4V/H, w = tᵣ/H, c², V(8) = 0 at the threshold, the stationary curvature correction, and the six- and four-coordinate characteristic identities. The variation and gauge argument remain analytical. |
| Fixed evolution | Leading determinants on both frequency scales, ranks for both signs, and 12 high-frequency diagnostics at l = 10, 100, 1000, 10000. The last scaled rates are 0.9999999800, 1.1892596614 and 0.8408741151. |
| Low-mode singularity | Eight quadrupole rows at a₀ = 1/8 and 1/4, b = 10⁻⁴ through 10⁻¹⁰ in two-decade steps. At the smallest b the scaled rates are 1.00000000065 and 1.89882942850. Separate tests check both signs at tuning. |
| Invariant graph | For l = 2, 10, 100 and a₀ = ±0.75, b has the same sign and magnitude 10⁻² through 10⁻⁶. Thirty graph rows and 30 unit pulses. Graph lift residual below 10⁻⁸ and propagated residual below 2×10⁻⁸ at t = 0.45. |
| Exact splitting | Prescribe Ω² and the fourth graph component in place of iterating. Symbolic oscillator, projector and characteristic factorization identities hold. The unscaled acceleration counterexample reaches approximately 7071 and 10000 at magnitude 10⁻⁸ for the positive and negative cases respectively. |

## Reference output and tolerances

The [80 CSV records](../data/checks.csv) were retained from the evolution investigation. For uv and low rows the final columns are the scaled real part and analytic limit. High-frequency scale is k and low-mode scale is b. The article table uses the last sample of each of these five series. The quadrupole figure recovers unscaled values by undoing the recorded powers.

For slow and pulse rows the scale is |b|. Slow rows give ω² times the projected operator error and the full propagator norm in the test coordinates. Pulse rows give ω times the absolute Y response at π/(2ω) and the limiting value one. At |b| = 10⁻⁶ the scaled graph errors range from 0.8309369 to 4.3042421 and pulse deviations are below 6×10⁻⁸. The plot uses ω² = 4/b for the positive quadrupole example. Its right panel compares different observables and sampling times.

- mpmath polyroots uses 75 decimal digits, 250 extra bits and a 300-step cap on the dimensional-coefficient cubic. The last scaled roots and pulses must approach their leading values within 0.001. CSV storage rounds to binary64.
- SciPy matrix exponentials use binary64. The graph iteration runs 40 steps and checks residuals. The last two scaled graph errors must agree to a relative 0.002. Rescaling subtraction of nearly equal exponentials can amplify roundoff.
- The wrapper requires the exact set of 80 keys and compares the two output columns using absolute error divided by max(1, absolute reference). Tolerances are 0.0002 for slow rows and 0.0000002 otherwise. It enforces table equality and reports PDF byte equality. Graphics library versions may change PDF bytes.
- The [pinned environment](../requirements.txt) includes NumPy 2.5.5, SciPy 1.18.1, SymPy 1.14.0, mpmath 1.3.0 and Matplotlib 3.11.2. MiKTeX 25.12 with BibTeX produced the 8-page article, 7-page supplement and 1-page summary. Final logs passed overflow, missing-character and reference checks. MiKTeX emitted an update reminder.

## Internal review

The final review checked the two distinct norms, the critical fourth-root sign, the projection at equal U, parity of the graph, absence of an energy inference and prior mathematical methods. The uniform estimate for unscaled acceleration fails. Claims were limited to the projected variables and the stationary extension with fixed density curvature. Neither the earlier parameter grid nor any nonlinear simulation is part of this verification. No independent human validation is implied.
