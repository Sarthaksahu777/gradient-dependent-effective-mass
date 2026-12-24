# Numerical audit

All inputs are in the scripts. See README.md for commands. The independent static and radial calculations completed before the candidate comparison. The endpoint study followed it. All timings and frequencies below use the normalized units of the mathematical audit. Reported errors are empirical checks except where arithmetic is exact.

## Direct first-order evolution

linear.py constructs the shift evolution matrix of mathematical audit section 7 from its action on basis vectors. No candidate tables, cubic root solver or candidate routines enter. The control uses four variables and an algebraically solved lapse. The coupled matrix uses six. mpmath works at 80 decimal digits, with a second 50-digit run at the physical sample points. Eigenpair residuals use the Euclidean norm of the residual divided by eigenvector norm times one plus the absolute eigenvalue. The 27 singular samples have maximum scaled residual 1.13e-68. This is backward evidence, not a forward condition bound.

For each sign of t, set \(h=10^{-r},r=2,4,6,\ t=\pm h^2\), use \(l=2,\tau=1,H=8,J_*=5\). The paths are fixed V=-0.4, outer V=sqrt(h), exact zero, inner V=h, and the negative-t fold \(V=\sqrt{13}h/2\). These correspond to \(B=-9t/4,\ A=9(V+1/2)/8\). The script exhausts all 720 possible matchings of signed exponents and minimizes the maximum relative discrepancy to the asymptotic predictions. The fixed case includes the first corrections. Other paths use the limiting slow root and leading fast balance with the split term at the fold.

| Path | Negative t, h=1e-6 | Positive t, h=1e-6 |
|---|---:|---:|
| Fixed | 2.514e-23 | 2.514e-23 |
| Outer | 5.959e-5 | 5.919e-5 |
| Zero | 2.667e-8 | 2.667e-8 |
| Inner | 5.918e-8 | 6.726e-8 |
| Fold | 1.067e-7 | No real fold |

Full trajectories of the errors are in linear.txt. paths.json stores sign, path, r, residual, discrepancy and all six complex exponents as real/imaginary decimal strings. Discrepancies decrease on every tested path. The two-precision physical results match within 1e-38 relative error under permutation. Post-investigation compare.py agrees with the candidate matrix data for the baseline quadrupole and coupled l=2,3,10,100 to better than 1.8e-13 worst relative error. These are selected comparisons, not a rerun of the historical survey.

## Physical example

The control growth rate is 0.8064537353028138 and the coupled rate is 0.8027581625310370. The difference is -0.003695572771776831. Times are 1.239996736606982 and 1.245705178315564. The rate decreases by 0.4582498 percent while the time increases by 0.4603594 percent. The other coupled quadrupole frequencies are 2.7780569 and 19.024374. The fast ratio is about 0.0422. With \(2\rho_d A\kappa^2 s/D_0^2=8/45\), the purely spatial kinetic factor is 37/45. This is separated from its zero. The low-frequency temporal correction \(2|\eta_t|w^2/(37/45)\) is about 0.00174. Neither dimensionless check controls other harmonics or nonlinear vertices.

At l=3 and 4 only the slow pair grows. At l=5 the quartet has real part 6.03420558 and imaginary magnitude 9.282977. At l=6 the real part reaches 8.94276838. At l=100 the fastest rate is 318.59816. The large-l argument is analytic in section 7. Exact mode preparation in the linear problem decouples different harmonics. The relative gain for an l=5 contamination over one quadrupole e-fold is roughly 677, so even a small admixture can matter. There is no empirical prediction.

## Nonlinear checks

radial.py performs exact rational projection through order six. It solves the original weak field equations with the shift retained and reconstructs curvature momentum afterwards. It reprojects each solution through one additional even harmonic, enforces fixed mean number and checks that the conserved energy coefficients vanish exactly. radial.json contains orders 1 to 6, each with rows X, lapse perturbation, potential divided by lambda, fractional density, shift coefficient divided by lambda in the derivative basis, and curvature momentum divided by lambda. Columns are even levels from 0 through twice the order. See radial.txt for maxima. The fourth, fifth and sixth maxima in these scaled coordinates are about 4.93e7, 2.25e9 and 1.52e11. At amplitude 0.01 the fourth-order scaled coefficient alone reaches 0.493 and the sixth reaches 0.152. This illustrates a poor hierarchy for some components. It is not a radius-of-convergence estimate. compare.py matches 100 entries exactly in the candidate ordering through degree four including zero padding.

fast.py expands the cubic radial action independently with unscaled velocities for the original linear mass law. It integrates the exact polynomial, takes variational derivatives at twice the forcing rate and solves the five-field system at 80 digits. For \(h=10^{-2},10^{-4},10^{-6},10^{-8}\), fast.txt gives the lapse source, scaled response and deviation from the limit. The final absolute deviation is 2.61e-8 and decreases approximately linearly in h. This is a classical particular solution with a chosen normalization.

## Homogeneous endpoint and failed trials

The regular equations in section 9 are used only for the specified homogeneous data. endpoint_trial.py used an unbracketed secant search. It found the second crossing of 0.15, with negative p, failing the direction check. endpoint_short.py bracketed the first crossing correctly but stopped searching before the terminal zero because its search ended at r=1. Their original partial outputs are retained. No precision or residual gate was loosened. endpoint.py extends the search interval, brackets on an r mesh of 0.01 and bisects. Taylor degree 42 at 40 and 60 digits uses tolerances 1e-30 and 1e-50. Energy residuals at the two events are below 6e-34 in the lower precision run. Maximum change in the recorded state across precisions is below 8e-34.

An independent DOP853 integration in events.py keeps the rational P equation, relative tolerance 1e-12, absolute tolerance 1e-14 and step cap 0.0002. It detects events in both directions. The first local minimum of inverse lapse is 0.08995762 and the subsequent maximum is 0.67297653. Threshold 0.15 is crossed at scalar times 0.251185883, 0.252946166 and 0.354112356. At the terminal zero, scalar time 0.354424413474901 and proper time 0.524061516130460 agree across methods within 2e-15. The original scalar-time step failure is consistent with this terminal boundary. The first threshold does not identify the endpoint.
