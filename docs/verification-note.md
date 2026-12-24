# Verification note

## Time constraint

Use the convention \(\{q_i,p_j\}=\delta_{ij}\). For \(B\ne0\) the velocity
block in \((Q,\alpha)\) depends on \(\dot Q-\kappa\dot\alpha\), so its null
direction gives \(\Phi=p_\alpha+\kappa p_Q\). The canonical Hamiltonian
satisfies \(\{\Phi,H_C\}=-C_t\). The primary has zero brackets with the
other five constraints, so it is first class; preservation of \(C_t\)
gives \(-C_\chi\) on the constraint surface. The two auxiliary constraints
have brackets \((d,e)\) both with \(C_t\) and with \(p_\chi\).
Consequently the first-class partner can be represented by \(p_\chi-C_t\).
The shift/current submatrix has determinant \(e(d-e)\ne0\) for \(l\ge2\).
The first-class generators have an invertible bracket with \((\pi,Q)\);
the determinant is \(\kappa^2\). This calculation is for the quadratic
theory on the regular static branch.

## Root ordering for \(B<0\)

Here \(r>0\), and \(H_0,J,\tau_a>0\). The monic cubic has signs
\((- ,+,-,+)\) at \((-\infty,0,\tau_a,+\infty)\) because
\(P(0)=r\tau_a H_0\) and \(P(\tau_a)=-rJ\tau_a\).
There is a root in each of three disjoint intervals; degree three gives
exactly one simple root in each. Under \(z=\sigma^2\) the negative root
gives two imaginary exponents; the positive roots give growing and
decaying exponents on opposite sides of the rate \(1/a\).

## Growth and Hamiltonian sign

Spectral growth comes from eigenvalues of the real Hamiltonian flow
\(\mathbb J\,\mathrm{Hess}(H)\), including polynomial factors at a
defective eigenvalue. A negative Hamiltonian direction is instead a
statement about the quadratic form on the reduced phase space. For
\(B>0\), \(p_\alpha\) alone gives a negative direction. For either sign
of \(B\), the \((\alpha,p_\theta)\) restriction has form
\(V\alpha^2+m\alpha p_\theta\) with determinant \(-m^2/4\);
it is indefinite. In one pair, \(H=-(p^2+q^2)/2\) is an explicit
negative-energy oscillator with bounded trajectories. The uncoupled
Einstein-static dust system already has a real growing pair.

## Large harmonic number

Put \(s=k_l^2\) and keep the couplings and background fixed with
\(AB\ne0\). Then \(4rV=-(A/B)s+O(1)\), and \(H_0,J=O(s)\).
For \(z=s w\), \(P(sw)/s^3\to w^2(w-A/B)\). Its nonzero simple root
persists, giving \(z=(A/B)s+O(1)\). The other two roots are governed by
the finite-\(z\) coefficient of \(s\). This is an asymptotic statement
within the quadratic continuum equations. A physical range requires
a separate derivative-expansion and dust coarse-graining analysis.

## Tuned spatial branch

For \(B=0\), the clock-gauge second variation has primary \(p_\alpha=0\).
At \(V=0\) its preservation gives \(C=W\zeta+mp_\theta\), and preserving
\(C\) gives \(T=(2KW-mb)p_\zeta+(bW-2mc)\theta\). Their bracket is
\(S=(J+H_0)/2>0\); preserving \(T\) fixes \(\alpha\) algebraically and
preserving that equation fixes its multiplier. The four-constraint
determinant is \(S^4\). The surviving canonical momentum is
\(P_\zeta=p_\zeta+W\theta/m\) on \(C=0\), and the reduced coefficient
of \(P_\zeta^2\) is \(KH_0/(J+H_0)\). The tuned quadratic branch thus
has one pair instead of two. The finite squared rate is
\(\tau_a H_0/(J+H_0)\). The other regular-branch root diverges as
\((H_0+J)/(4V)\) when \(V\to0\). This divergence is separate from the
nonlinear question of strong coupling.


The original clock momentum becomes \(p_\pi=3a^3\kappa\zeta\) at tuning. The four-constraint calculation is made after clock fixing. Eliminating the dust variable in the pulled-back Lagrangian gives the independent positive curvature kinetic coefficient \((H_0+J)/(4KH_0)\).

## Momentum and curvature limits

Use \(s=k_l^2,\tau=a^{-2},R=\kappa^2+\rho_d,f=\rho_d/R,g=1-f,\eta_s=\rho_d A\kappa^2/D_0^2,\eta_t=\rho_d B\kappa^2/D_0^2\).

From (S22)?(S23), \(D_c=-g\tau\) and \(K^{-1}=4M^2a^3(L-3)\), hence
\[
H_0=2a^3\kappa^2 f s,\qquad J=2a^3\kappa^2 g(s-3\tau),\qquad
rJ=-\frac{g(s-3\tau)}{2\eta_t}.
\]
For fixed nonzero physical momentum and fixed nonzero B this is order unity. At fixed harmonic label it would instead be of order inverse radius squared. Use the exact identity, obtained by multiplying (24) by \(2\eta_t\):
\[
{\cal F}(z)=(z-\tau)[2\eta_t z^2+(1-2\eta_s s)z+fs]+g(s-3\tau)z. \tag{A}
\]
At \(B=0\) the same expression follows independently from \(-Q/(2a^3\kappa^2)\), where Q is the spatial polynomial of the article. At tuning its degree is one, consistent with the tuned reduction above.

### Local Minkowski dispersion

Take \(M=\Lambda M_0,\ a=\Lambda M_0\sqrt{2/R}\), \(\Lambda\to\infty\), fixed \(\kappa>0,\rho_d,m,\rho_*,A,B,V_0=\kappa^2+\rho_d/2\), and integers \(l\) nearest \(\sqrt{1+a^2k^2}-1\). Then \(s=k^2+O(a^{-1})\), \(\tau=O(\Lambda^{-2})\). The limit is local at fixed proper wavelengths and times. Equation (A) tends to
\[
z[2\eta_t z^2+(1-2\eta_s k^2)z+k^2].
\]
Both extensive contributions are essential. On the frozen metric the independent clock action per mode is
\(\tfrac12(1-2\eta_s k^2)\dot\pi^2-\tfrac12k^2\pi^2-\eta_t\ddot\pi^2\).
Its Euler equation reproduces the bracket. Free pressureless dust gives the zero pair, with possible linear drift. At finite curvature the small root is \(z=f\tau+O(\tau^2)\) for fixed physical s bounded away from zero, by expanding (A). This isolates gravitational growth.

Put \(C=1-2\eta_s k^2\). For \(\eta_t\ne0\), the clock roots are \((-C\pm\sqrt{C^2-8\eta_t k^2})/(4\eta_t)\). Negative temporal coupling gives opposite signs. Positive temporal coupling gives oscillatory roots when the discriminant is positive and \(C>0\), real growth when it is positive and \(C<0\), and a quartet when negative. A double root of the fourth-order scalar equation gives polynomial prefactors. For \(B=0\) the clock root is \(-k^2/C\) away from tuning. At \(C=0,k>0\) only the dust zero pair survives in the fixed-metric limit. Uniform decoupling near collisions or over times of order a remains open.

### Formal large-s asymptotics

At fixed nonzero A and B, set \(z=sw\) in (A). The leading polynomial after division by \(s^3\) is \(2w^2(\eta_t w-\eta_s)\). The simple fast root gives \(z=(A/B)s+O(1)\). The two finite limits solve
\[
-2\eta_s z^2+(1+2\tau\eta_s)z-f\tau=0 .
\]
Their discriminant equals \((2\tau\eta_s+1-2f)^2+4fg>0\). For positive A both are positive, one on each side of \(\tau\). For negative A one is negative and the other lies in \((0,\tau)\). For \(A=0,B\ne0\), the leading fast balance is \(z^2\sim-s/(2\eta_t)\), with one slow root tending to \(f\tau\). Thus the quoted linear scaling excludes vanishing A or B. Both z and s have dimension two. The continuum and derivative expansion require independent physical bounds before extrapolation.


## Additional checks for Appendices D to G

The [completion tests](../tests/test_completion.py) differentiate the homogeneous lifting ratio symbolically. For the nonspherical directions they independently vary the local density in the original lapse gradient and use the angular Laplacian and 32 radial quadrature nodes. The normalized slopes agree with \(135/26\) times \(1,1/2,-1/2\) within \(10^{-12}\). Multiplicities give zero trace as required by the zero mean of \(U_2\). This test holds the canonical fields fixed during both lapse variations. Differentiating a solution with the lapse already eliminated would give a different object.

The [zonal coefficients](../verification/run/zonal.json) come from the exact radial Hamiltonian. The mean volume identity checks the trace momentum against the induced scale response. The code fixes the constant density coefficient, reconstructs the constant potential drift and checks the first three energy coefficients. Changing quadrature and Cauchy radii tests numerical sensitivity within this reduction. It cannot test a missing term in the underlying action.

The [transfer results](../verification/run/expansion.json) correspond to CSV and NPY indices 0 through 4 in list order. Each array contains 501 fundamental matrices in the canonical ordering of Appendix E. Multiply by any small initial vector in that basis. The CSV gives the unit third column and the background. The checks use the initial Hamilton vector, cancellation of the trace momentum square, conservation of background energy, symplecticity, and two ODE methods sharing the same Hessian. A separate scalar-time integration checks the proper-time [clock event](../verification/run/clock-event.json) within \(10^{-9}\) in both time variables.

For the flow calculation, symbolic double differentiation of the on-shell current energy checks the second term in the Schur complement, which disappears at zero spatial current. At the negative-B example in Appendix F the two terms cancel even though the unreduced velocity coefficient is nonzero. The constraint algebra and transverse reductions are analytical. No numerical evolution of singular flow or general tensor and scalar mixtures is included.
