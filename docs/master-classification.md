# Scalar classification by harmonic and coupling

Counts refer to real harmonics of positive-density irrotational dust and a canonical timelike clock. Assume \(a,M,m,\kappa,D_0>0\) and the on-shell Einstein-static equations except where indicated. Use \(z=\sigma^2,\tau=a^{-2}\). Positive z gives growth and decay, negative z gives oscillations. A complex conjugate pair of z gives a quartet. Static counts are per harmonic. Flow counts include gravity. Order and status refer to the particular statement in each row.

After fixing time and (where applicable) spatial gauge, eliminate the elementary dust pair and regular auxiliaries. The lapse pair denotes the two second-class lapse constraints. Signs refer to the indicated coefficients in those canonical coordinates. A Hamiltonian sign alone does not count growing solutions.

| Sector | Constraints after gauge and auxiliary reduction | Canonical pairs | Kinetic information | Spectrum | Order and status |
|---|---|---:|---|---| --- |
| \(l\ge2,B<0\) | Dynamical lapse | 3 | \(r,K>0\), full form indefinite | One negative z and one positive z on either side of \(\tau\) | Quadratic, SOLVED |
| \(l\ge2,B>0,\Delta<0\) | Dynamical lapse | 3 | \(r<0,K>0\) | One z in \((0,\tau)\) plus a quartet in \(\sigma\) | Quadratic, SOLVED |
| Same, \(\Delta>0\) | Same | 3 | Same | Three positive z if \(u<0,v>0\), otherwise one positive and two negative | Quadratic, SOLVED |
| Same, \(\Delta=0\) | Same | 3 | Same | Double \(t\) and positive \(h/t^2\) in normalized z, or triple \(t>0\). One Jordan block per repeated exponent | Quadratic, SOLVED |
| \(l\ge2,B=0,V<0\) | Lapse pair | 2 | \(K,-m^2/(4V)>0\) | One negative and one lower positive z | Quadratic, SOLVED |
| Same, \(V>0\) | Lapse pair | 2 | Opposite momentum signs | Two positive z straddling \(\tau\) | Quadratic, SOLVED |
| Same, \(V=0\) | Four second-class constraints | 1 | \(K H_0/(H_0+J)>0\) | \(z=\tau H_0/(H_0+J)\) | Quadratic, SOLVED |
| \(l=0,B\ne0\) | No gradient auxiliaries, global number fixed and symmetry quotiented | 2 | Velocity Hessian \((-6G,-2g_t\kappa^2)\) | Roots of \((z-\tau)(z+4rV_h)-4rK_0W_0^2\) | Quadratic, SOLVED |
| \(l=0,B=0\) | Same ensemble, lapse pair | 1 | \(-6G\) | \(z=\tau+K_0W_0^2/V_h>0\) | Quadratic, SOLVED |
| \(l=1,B\ne0\) | Spatial conformal Killing gauge, dynamical lapse | 2 | Lagrangian coefficients \(-g_t\kappa^2,1/(4c_1)\) | Roots of \(z^2+4rVz-4rm^2c_1\) | Quadratic, SOLVED |
| \(l=1,B=0,V\ne0\) | Lapse pair | 1 | Momentum coefficient \(-m^2/(4V)\) | \(z=m^2c_1/V\) | Quadratic, SOLVED |
| \(l=1,B=V=0\) | Rank four | 0 | No reduced kinetic direction | Empty | Quadratic, SOLVED |
| Flat expanding, regular comoving solution, \(B\ne0,s>0,F_b>0\) | Invertible current and shift block | 3 | Lapse momentum coefficient has sign \(-B\) | Six time-dependent transfer runs, fast squared rate in Appendix E, defective slow principal block in that scaling | Quadratic count, CONDITIONALLY SOLVED |
| Flat expanding, \(B=0,s>0\), regular lapse curvature | Lapse pair | 2 | Auxiliary curvature \(-a^3\dot{\bar\psi}^2+2\mu m A\beta^2s\) in proper time | Count only, general stability unresolved | Quadratic count, CONDITIONALLY SOLVED |
| Flat expanding, vanishing spatial-branch lapse curvature | Explicit time derivatives enter preservation | Unassigned | Singular lapse inversion | Crossing requires separate evolution analysis | Linear evolution, UNRESOLVED |
| Zero density, zero clock, singular current norm or \(F_b=0\) | One or more inversions or field definitions fail | Unassigned | Requires a new reduction | Outside the theorem | Linear evolution, UNRESOLVED |
| Fixed-charge closed family near tuning | Lapse Hessian kernel lifted for displaced radius | 2 for displaced regular scalar mode | Lapse curvature changes sign | No open persistence of the tuned rank | Exact family, SOLVED |
| Growing zonal quadrupole at tuning | Fixed charges and rotational projections | 1 linear, nonlinear count unassigned | Positive surviving momentum term at linear order | Four positive and five negative lapse Hessian slopes, forced mean through degree six | All orders formal, PARTIALLY SOLVED |
| General regular flowing current, positive F, invertible joint Jacobian | Eight first class including ADM primaries after auxiliary elimination | 5 total | Reduced q velocity curvature has sign opposite to E_YY | Count only, no general speed bound | Exact local, CONDITIONALLY SOLVED |
| Flow with zero E_YY on an isolated surface | Joint inversion fails | Unassigned | Null effective curvature | Continuation unknown | Exact rank diagnostic, evolution UNRESOLVED |
| Comoving static or flat expanding tensors | TT subspace | 2 polarizations | Positive | Unit principal speed, curvature term on sphere | Quadratic, CONDITIONALLY SOLVED |
| Same backgrounds, transverse vectors | Potential current and shift fixed modulo Killing gauge | 0 | None | No transverse wave | Quadratic, CONDITIONALLY SOLVED |

The constant sector gains one conserved-charge pair if number and potential origin are retained. Use \(K_0=-1/(12G),V_h=-a^3\kappa^2/2,W_0=3a^3\kappa^2,c_1=\mu s\kappa^2/[2m(\kappa^2+\rho_d)]\). For either exceptional monic quadratic \(z^2+bz+c\), a negative discriminant gives a quartet. Otherwise \(c<0\) gives opposite signs, \(c>0\) gives common sign opposite b. Equality gives coincident roots. At nonzero B the exceptional quadratics have nonzero constant term, and the off-diagonal coupling fixes the eigenvector up to scale at a collision. The generic \(V=0\) rank change requires B exactly zero. At nonzero B the spatial tuning alone keeps all three pairs.

See the [supplement](../manuscript/supplementary-material.pdf) for the definitions of the normalized cubic and its discriminant, and [open questions](open-questions.md) for remaining work.

## Extension and validity

| Sector | Constraints and pairs | Sign and evolution | Evidence and scope |
|---|---|---|---|
| Smooth static stationary mass, generic harmonic | Same chains and 3, 2 or 1 pairs as above with invariant slopes and shifted V | Same momentum signs and spectra under replacement | Supplement 5.2, quadratic SOLVED within its hypotheses |
| Joint limit at zero V | Three until B vanishes, then one | Sign of r opposite B, four fast rates of order absolute B to power -1/4 | Supplement 5.3, simple poles SOLVED with collision formula |
| Compact fixed charges | Same linear pairs as above before global energy and six rotation tests, nonlinear count unassigned | Linear signs unchanged, pure growing zonal recursion formally compatible to all orders | Appendix D, PARTIALLY SOLVED, no general sufficiency |
| EFT light band | Underlying count unchanged, order reduction discards fast initial data | Positive light normalization for C positive and weak temporal correction, opposite pole residues for separated oscillations | Appendix C and supplement 5.3, local cubic and quartic bounds CONDITIONALLY SOLVED, cutoff UNDERDETERMINED |

For the article's unit static example with \((\kappa A,\kappa B)=(0.1,0.01)\), three pairs and negative lapse momentum coefficient persist throughout. The quadratic spectrum has two imaginary pairs at \(l=2,3,4\), one quartet at \(5\le l\le8\), and three real pairs at \(l\ge9\). The unbounded high-harmonic growth excludes a bounded forward Sobolev evolution on the unrestricted state space. See Article 6.4 and [computed spectrum](../verification/run/harmonics.csv).
