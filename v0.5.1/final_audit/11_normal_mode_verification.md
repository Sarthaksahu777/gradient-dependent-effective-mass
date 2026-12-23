# Normal-mode verification

Write the reduced Hamiltonian as

    H=r p_alpha^2 + Kp p_zeta^2 + b p_zeta theta + c theta^2
      + m alpha p_theta + U zeta^2 + W alpha zeta + V alpha^2.

For canonical order (alpha,p_alpha,zeta,p_zeta,theta,p_theta), the six
Hamilton equations give evolution matrix

    [[0,2r,0,0,0,0],
     [-2V,0,-W,0,0,-m],
     [0,0,0,2Kp,b,0],
     [-W,0,-2U,0,0,0],
     [m,0,0,0,0,0],
     [0,0,0,-b,-2c,0]].

The symbolic determinant det(sigma I-A) is exactly

    (sigma^2+4 Kp U)
    (sigma^4+4 r V sigma^2+m^2 r(b^2/Kp-4c))
    - sigma^2(2 Kp W/m-b)(2 m r W-m^2 r b/Kp).

I independently eliminated p_alpha, p_zeta and p_theta from the six
first-order equations. The resulting 3x3 determinant is exactly the
matrix characteristic polynomial divided by 2r. The symbolic difference
from the displayed polynomial is zero. This is independent of the previous
closure assertion and retains sigma=0 roots in the 3x3 determinant.

## Numerical checks

The declared scan has 810 nonzero-B parameter sets and 4860 eigenvalue
rows. It imposes the ES background equations by setting kappa=a=m=1,
x=rho_d/kappa^2 in {0.25,1,4}, y=rho_star/kappa^2 in {0.1,1,10},
Ahat=kappa A in {-0.1,0,0.1}, Bhat=kappa B in
{-0.1,-0.01,-0.0001,0.0001,0.01,0.1}, and l in {2,3,10,100,1000}.
They are illustrations, not measured or fitted values.

Reconstructing the historical polynomial-vs-matrix check gives the stated
8.1104e-11 maximum with the closure's max(1,abs(root)) normalization.
Using a true root-relative denominator gives 9.0677e-11. Thus the old
"relative" label uses a unit floor; both numbers are small, but the
normalization should be explicit. For exact-rational x=y=1,Ahat=0,
Bhat=1e-4,l=2, the polynomial is
sigma^6+44999 sigma^4+247500 sigma^2-180000. Double matrix eigenvalues
and 80-digit polynomial roots differ by at most 1.42e-13 in absolute value
at that point. This is one conditioning check, not a precision proof for
all 810 grid points.

At that point the roots are approximately +/-0.806454,
 +/-2.480172 i and +/-212.116711 i. With Bhat=-1e-4, the high pair is real
(approximately +/-212.14735); the baseline growing pair persists. The full
scan also contains complex growth/oscillation quartets for parts of the
positive-B A=0 and A>0 samples. Classify a real positive sigma as exponential
growth, a negative-real pair as decay/growth partners of the same real
Hamiltonian system, imaginary roots as linear oscillations, and a nonreal
complex quartet as oscillatory growth/decay. These are linear results for
the finite ES harmonic model.

The baseline already has a real growing pair; it must not be attributed to
GDEM. A gradient instability is not established as a universal continuum
statement: the system is on closed spatial harmonics and no physical
cutoff or continuum limit has been provided. See `12_verified_spectrum.csv`
and `audit_machine_results.json`.
