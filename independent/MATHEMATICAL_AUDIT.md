# Independent mathematical audit

## 1. Action, ensemble and expansion

Use signature (-+++), compact spatial slices without boundary and compactly supported time variations. Start from
\[
 S=\int\sqrt{-g}(M^2 R/2+Z/2-V_0)\,d^4x+
 \int[J^\mu\partial_\mu\ell-mF\sqrt{-g_{\mu\nu}J^\mu J^\nu}]\,d^4x .
\]
Here J is a future timelike vector density, \(Z=-(\partial\psi)^2>0\),
\(q=\ln[(\rho_*+V_0+Z/2)/\rho_*]\), \(u=-\nabla\psi/\sqrt Z\), \(G_s=(g^{-1}+uu)(dq,dq)\), \(G_t=(u\cdot dq)^2\). The environmental scalar stress is the bare canonical one. Redefining q with the total stress would change the variational problem. All fields transform covariantly before gauge fixing. Integrate out the spatial current only where its stationarity equations are regular.

Fix \(\psi=\kappa t\), \(\kappa>0\). This fixes the time displacement by an algebraic clock condition with derivative \(\kappa\). Diffeomorphism invariance gives the clock Euler equation from the metric and dust equations because its gradient never vanishes. Keep lapse and shift variations. The scalar trace-free spatial metric perturbation can be gauged away for \(l\ge2\) since the trace-free harmonic Hessian norm is \(2s(s-3\tau)/3>0\). Here \(s=l(l+2)/a^2=L\tau,\ \tau=a^{-2}\). Assume finite positive \(M,a,m,\rho_*,\rho_d\), real harmonics normalized on the unit sphere, smooth single potential flow, no caustics. Require positive smooth F, \(F_0=1,F_{q0}=0\). For quadratic work two continuous derivatives suffice. At constant q the two independent background Einstein equations are \(3M^2\tau=\kappa^2/2+V_0+\rho_d,\ -M^2\tau=\kappa^2/2-V_0\). Hence
\[
 2G\tau=C+R,\quad V_0=\kappa^2+\rho_d/2,\quad
 G=M^2a^3,\ C=a^3\kappa^2,\ R=a^3\rho_d,\ D_0=\rho_*+V_0+\kappa^2/2.
\]
R hereafter denotes integrated dust coefficient. In these coordinates \(q_N|_1=-\kappa^2/D_0\). Define
\[
 t=-4R q_N^2 F_{G_t},\qquad V=-C/2+R q_N^2(sF_{G_s}+F_{qq}/2).
\]
Here t denotes inverse kinetic coefficient, never the independent time in a dot. V is the shifted spatial coefficient. The invariants start at degree two, so no mixed derivative survives. This argument needs stationarity with respect to q.

## 2. A dust-coordinate reduction

Write lapse \(1+\alpha Y\), shift covector \(\chi D_iY\), conformal metric \(a^2 e^{2Z_cY}\gamma\), potential \(m(\mathrm{time}+yY)\), fractional coordinate number perturbation \(\delta Y\), and current ratio \(v D^iY\). Write \(X=Z_c\). The current square root gives \(Rs(v+\chi)^2/2+Rs v y+R\delta(\dot y-\alpha)\). Variation gives \(v=-\chi-y\). For the extrinsic terms the trace of the linear extrinsic curvature is \(3\dot X+s\chi\). The integrated Hessian square is \(s^2-2\tau s\) by commuting derivatives, leaving
\(-3G\dot X^2-2Gs\chi\dot X-Gs\tau\chi^2\).
The intrinsic density before integration by parts is \(G N e^{XY}(6\tau-4D^2(XY)-2|D(XY)|^2)/2\). Add the clock density \(a^3 e^{3XY}[\kappa^2/(2N)-NV_0]\) and the Taylor terms above. The potential becomes
\(G(s-3\tau)X^2-W\alpha X-V\alpha^2,\ W=3C-2Gs\).
The only new velocity term is \(t\dot\alpha^2/4\). The raw velocity Hessian in this gauge has entries \(-6G,t/2\) and all other entries zero. The two algebraic shift and current variations have determinant \(-2Gs^2\tau R\) before velocity inversion. Their stationary values give
\[
 \chi=-\dot X/\tau-Ry/(2G\tau).
\]
After substitution set \(p=R\delta+WX\) in the original first-order term, then integrate \(-WX\dot y\) by parts. This gives
\[
 {\cal L}=\frac{D}{2}(\dot X^2+\tau X^2)-d\dot X y
 -\frac{H}{4}y^2+p(\dot y-\alpha)-V\alpha^2+\frac{t}{4}\dot\alpha^2,
\quad D=2G(L-3),\ d=C(L-3),\ H=\frac{2sRC}{C+R}.
\]
Indeed the mixed coefficient is \(LR+W=-d\). The redefinition is triangular with determinant R. In this document H is the dust invariant alone. Set \(J_*=2d^2/D,\ K=H+J_*>0\).

Varying p sets \(\alpha=\dot y\). Substitution is exact because the lapse equation uniquely reconstructs p, even when t vanishes. No integration constant is discarded. At nonzero t the highest-derivative Hessian on \((\dot X,\ddot y)\) is \({\rm diag}(D,t/2)\), giving one ordinary and one second-derivative coordinate, three pairs. At zero t and nonzero V the two ordinary velocities have Hessian \({\rm diag}(D,-2V)\), two pairs. At both zero vary y algebraically to get \(y=-2d\dot X/H\). The surviving mass is \(D K/H>0\), giving a single pair and \(\sigma^2=\tau H/K\). A nonsingular point transformation acts by congruence on the highest velocity block. The explicit reconstruction of p and the boundary term above also preserve the solution data and symplectic form. Arbitrary derivative substitutions without reconstruction need not do so.

## 3. Separate Dirac check at exact tuning

Set t and V to zero before taking momenta. With current v still present, after gauge fixing the six coordinates are \(X,\chi,v,\delta,y,\alpha\). Primary constraints are \(P_\chi,P_v,P_\delta,P_y-R\delta,P_\alpha\); \(P_X=-6G\dot X-2Gs\chi\). The dust pair has bracket R and fixes its two multipliers. At fixed \(P_X\) the shift/current stationarity equations, divided by s, are
\[
 P_X/3+2G(s/3-\tau)\chi+R(v+\chi)=0,\qquad R(y+v+\chi)=0 .
\]
Their Jacobian determinant \(2GR(s/3-\tau)>0\) makes these and the two auxiliary primaries second class. Their time derivatives fix the remaining auxiliary velocities, also when the lapse constraints are imposed. The pullback discards their vanishing momenta. The total derivative shifts the remaining momenta to \(P=D\dot X-d y,\ p=R\delta+WX\). Thus directly at tuning
\[
 {\cal H}_T=(P+d y)^2/(2D)-D\tau X^2/2+H y^2/4+\alpha p+uP_\alpha .
\]
The preservation chain, up to signs, is
\[
 P_\alpha\longrightarrow p\longrightarrow
 T=dP/D+S y\longrightarrow U=d\tau X+S\alpha,\qquad S=K/2.
\]
Specifically the first two derivatives are \(-p,-T\), then \(\dot T=U\) and \(\dot U=d\tau(P+dy)/D+Su\). The last equation fixes u. The independent brackets \(\{P_\alpha,U\}=-S,\{p,T\}=-S,\{T,U\}=-d^2\tau/D\) give determinant \(S^4\). All ten constraints after the two gauge choices are second class, giving \(12-10=2\) phase dimensions. The primary rank by itself would miss the last two restrictions. Pullback gives canonical \(X,P\) and Hamiltonian \(HP^2/(2DK)-D\tau X^2/2\). This derivation uses no limit of the full-rank inverse.

## 4. Independent pencil and singular layers

The two-variable variational equations on an exponential with rate w and \(z=w^2\) are
\[
 D(z-\tau)X=d w y,\qquad
 (t z^2+4Vz-H)y=2d w X.
\]
Thus z cannot be zero or \(\tau\). Eliminate X and divide by y to obtain
\[
 f(z)=t z^2+4Vz-K-J_*\tau/(z-\tau)=0 .
\]
Each z supplies both signs of its square root. At fixed nonzero V the two simple zeros x at t zero give
\(z=x-t x^2/[4V+J_*\tau/(x-\tau)^2]+O(t^2)\).
Simplicity follows from the opposite signs of the cleared polynomial at zero and \(\tau\) and its quadratic degree. The third root is \(-4V/t-K/(4V)+O(t)\) by the sum. Thus a fast real pair occurs for \(Vt<0\), a fast oscillation for \(Vt>0\).

At joint zero let \(x=\tau H/K\). Expansion of the cleared equation gives
\(z_s=x+(x-\tau)(t x^2+4Vx)/K+O((|t|+|V|)^2)\)
in fixed units. At V zero the large-root balance must be \(t z^2\sim K\). The four fast rates have magnitude of order \(|t|^{-1/4}\). Positive t gives one real and one imaginary pair. Negative t gives a quartet. For \(h=\sqrt{|t|}\ll |V|\to0\) the two large squared rates approach \(K/(4V)\) and \(-4V/t\) in relative error. The crossover where these become comparable has \(V=hv\). Put \(e={\rm sign}(t)\). For simple roots of \(eY^2+4vY-K=0\),
\[
 hz=Y+\frac{hJ_*\tau}{Y(2eY+4v)}+O(h^2).
\]
At a double root \(e=-1,4v_c^2=K,Y_c=2v_c\), set \(v=v_c+h b\).
Then \((hz-Y_c)^2=h(J_*\tau/Y_c-4bY_c)/e+O(h^{3/2})\).
If this splitting vanishes one can still recover both exact roots from sum \(\tau-4V/t-z_s\) and product \(-\tau H/(t z_s)\). The leading power of w persists at collision, whereas the eigenbasis can fail.

With lapse normalized to one, \(y=1/w,\ X=d/[D(z-\tau)],\ P=DwX-d/w,\ p=-2V-t z/2,\ P_\alpha=tw/2\). Substitution into the canonical two-form on opposite exponent vectors gives \(2w I'(z)\), where
\[
 I(z)=t z/2+2V-H/(2z)-J_*/[2(z-\tau)] .
\]
This is also the inverse response to a linear lapse source. Unit symplectic magnitude requires multiplying by \(|2w I'|^{-1/2}\). At fixed V the fast factor is of order \(|t|^{-1/4}\). In the simple inner regime it is \(h^{-3/4}\). These are singular normalizations. The z-plane lapse residue is \(1/I'\), and the curvature diagonal residue is \(d^2/[D^2(z-\tau)^2 I']\) by the forced two-coordinate equations. It vanishes on the outermost fast pole at fixed V but approaches \(2d^2/[D^2(eY^2+K)]\) on a simple inner pole. At V zero this equals \(d^2/(D^2K)\). Individual simple residues have no such interpretation at a defective root. A finite z residue is not by itself finite transfer at a fixed low frequency.

## 5. Direct radial weak equations

For this section set \(a=M=m=\kappa=\rho_d=\rho_*=1,\ V_0=3/2,\ A=9/16,\ B=0\). Use unit sphere averages. In \(x=\cos r\) let \(g=1-x^2,\lambda^2=8/13,\ u=\epsilon e^{\lambda\,\mathrm{time}}\), \(\partial=u\partial_u\). Use conformal exponent X, lapse N, shift \(N^x=\lambda g b\), potential drift plus \(\lambda T\), density ratio j. The angular eigenvalue of the extrinsic curvature is \(\lambda e/N\), the radial one \(\lambda(e-gb')/N\), with \(e=\partial X+b(x-gX')\) and prime an x derivative. Eliminating only the spatial dust current yields
\[
 \begin{split}
 {\cal L}={}&\lambda^2 G_r(-3e^2+2egb')+e^X[3N+g(2N'X'+NX'^2)]\\
 &+e^{3X}(1/N-3N)/2+j[1+\lambda^2(\partial T-g bT')-NE],\\
 G_r={}&e^{3X}/N,\quad k=g e^{-2X},\quad
 F=1+(9/16)k q_N^2 N'^2,\quad q_N=-2/[N(5N^2+1)],\\
 E={}&\sqrt{F^2+\lambda^2 k T'^2}.
 \end{split}
\]
This keeps b until after variation. The smooth radial shift vanishes at the endpoints in x coordinates. Use even \(U_l(x)\), Chebyshev polynomials of the second kind, for the scalars and \(U_l'\) for b. Smooth radial spatial diffeomorphisms allow conformal spatial gauge near the round metric, with odd dipole freedom removed by reflection. A spherical traceless transverse tensor would scale as \(\sin^{-3}r\) by the divergence equation and is excluded by regularity. Averaging the Euler residual over the compact rotations shows that checking invariant test fields suffices for invariant data. No nonspherical homogeneous solution is added.

For any field f use test function Y and take the degree n coefficient of
\(\langle({\cal L}_f-n{\cal L}_{\partial f})Y+{\cal L}_{f'}Y'\rangle\).
The minus sign follows by integrating the time variation before taking coefficients. Divide T and b equations by \(\lambda^2\). For example the b row is
\(\langle[P_r(x-gX')-jgT']Y+2gG_r e Y'\rangle\),
\(P_r=G_r(-6e+2gb')\). The curvature momentum is \(\lambda P_r\).
Use \(\langle x^{2j}\rangle={\rm Catalan}_j/4^j\), odd moments zero. Polynomial closure follows inductively: scalar degree at most 2n in x, b degree at most \(2n-1\). Contractions with g compensate the two spatial derivatives. For the weak derivative terms integrate by parts with weight \(\sqrt g\): differentiating \(g^{3/2}p\) and dividing by \(\sqrt g\) gives \(gp'-3xp\). The shift row tested on \(U_l'\) uses weight \(g^{3/2}\) after integration by parts. The apparent endpoint term cancels between \(P_r x\) and differentiation of \(2gG_r e\), leaving a multiple of g. Thus higher projections vanish by orthogonality.

In order \(X,N-1,T,j-1,b\) the weak linear block at \(s=l(l+2),z=n^2\lambda^2\) is
\[
 \begin{pmatrix}
 2s-6+6z&2s-3&0&0&2sn\lambda^2\\
 2s-3&1-s/8&0&-1&0\\
 0&0&-s&-n&-s\\
 0&-1&n\lambda^2&0&0\\
 -2sn&0&-s&0&-2s
 \end{pmatrix}.
\]
For zero mode remove b and fix mean j, retain the density variation to determine the potential drift. The omitted mean potential equation is particle conservation. The remaining determinant is \(3\lambda^2 n(2z-5)\), never zero for integral n positive. Mean fields at second order are enhanced since \(32/13\) is close to \(5/2\). The nonconstant determinant is
\[
 -s(s-3)[(s-8)z^2+(20-9s)z+4s]/2 .
\]
The tangent has coefficients \((1,-10/13,-5/4,13,-3/8)\) at \(l=2\). For higher orders the only possible resonant spatial value is
\[
 s=8+\frac{52z-32}{z^2-9z+4}.
\]
At n equal to 2,3,4 this gives \(32/511,-5688/641,24448/521\), none allowed. For \(n\ge5\), \(z\ge200/13\), the fraction is positive and decreasing (derivative numerator \(-52z^2+64z-80\)), and s lies strictly between 8 and 24. Hence **there is no finite-order resonance in this pure growing even zonal recursion**. The source at order n is a finite polynomial of lower coefficients because N, F and E are regular at the origin. The block inverse therefore defines a unique formal coefficient at every order after fixing the tangent, clock and drift conventions. This argument does not bound accumulated derivative losses or prove convergence.

The exact mean energy in these coordinates is the average of
\(\lambda^2 P_r\partial X-{\cal L}+j\lambda^2\partial T\).
Time translation invariance of the reduced action conserves it. Before clock fixing the integrated Hamiltonian vanishes by the lapse equation, including spatial divergence terms on the closed sphere. Restoring the clock and potential drifts adds \(\kappa Q_\psi+m{\cal N}\) to the reduced Hamiltonian by Legendre transformation. Hence fixed mean j and vanishing positive-order energy coefficients enforce fixed scalar charge. In a single positive exponential expansion conservation forces all positive-order coefficients to vanish, independently checked through degree six. Rotational charges vanish by spherical symmetry (no invariant rotation generator). Standing waves have zero-weight cross terms and do not share this argument.

## 6. A fast self-interaction test at spatial tuning

Keep the unit parameters of section 5 but put \(B=-9h^2/4\) so \(t=h^2>0\) in section 4. Excite the real fast quadrupole normalized by lapse amplitude a small \(\epsilon\), with \(Y=4x^2-1\). The large squared rate is \(z\sim\sqrt{13}/h\). The linear shift and dust potential are \(O(1/w)\), X and fractional number \(O(1/z)\). In the lapse equation the unsuppressed cubic terms in the Lagrangian come from the clock potential and the spatial mass operator. The time vertex costs \(Bz=O(h)\). Since \(\langle Y^3\rangle=1\) and \(\langle Y|DY|^2\rangle=4\), the coefficient of the pure lapse cube is
\[
 -1/2+(13/3)(1/16)4=7/12 .
\]
Here \(-13/3\) is the logarithmic derivative of \(Nq_N^2\). At rate \(2w\) the induced density and curvature from order-one forcing in their second-order equations are suppressed by \(1/z\). More explicitly, the shift and potential-gradient sources in fast.py are \(O(1/w)\), density-variation and curvature sources \(O(1)\). The potential and shift thus adjust by \(O(1/w)\) at fixed lapse, and the continuity equation gives \(O(1/z)\) number. The lapse source consequently tends to \(7/4\). The response is governed by
\(I(4z)\sim15 t z/8\). With no added homogeneous mode, the lapse coefficient of \(\epsilon^2 e^{2w\,\mathrm{time}} Y\) satisfies
\[
 h\alpha_2\longrightarrow 14/(15\sqrt{13}) .
\]
Thus in this channel the linear amplitude must be small compared with h up to a fixed factor in these units. This is an explicit nonuniform classical expansion in a specified clock slicing. It is not an invariant quantum strong-coupling scale. Additional Taylor terms in a general mass law can change the cubic coefficient. In particular an arbitrary multiple of \((q-q_0)^3\) changes it without affecting the quadratic data. No universal interacting conclusion follows from the pencil alone.

## 7. Growth and spatial domain

For section 5 units but \(A=1/10,B=1/100\), the baseline sets both to zero at identical densities and geometry. Couplings have mass dimension minus two, \(\kappa\) dimension two, \(s,z\) dimension two, \(V,H,J_*,t\) dimensions one, three, three, minus one respectively. In units \(a\sqrt\kappa=1\) the direct shift evolution follows by differentiating its algebraic equation and using the curvature equation:
\[
 \dot X=-\chi-y/2,\quad\dot\chi=-\alpha-X,\quad\dot y=\alpha,\quad
 \dot\delta=-s(\chi+y),\quad t\ddot\alpha=-2[(3-2s)X+\delta+2V\alpha].
\]
The division by \(s-3\) restricts this system to generic modes. At t zero solve the last algebraic equation directly for nonzero V. The input is \(V=-1/2+s/90,\ t=-1/225\) or \((-1/2,0)\) for the control. The rates and inverse rates in NUMERICAL_AUDIT.md refer to proper background time. For a growing mode the rate changes by \((w_1/w_0-1)100\) percent and the e-folding time by \((w_0/w_1-1)100\) percent.

For the full coupled continuum divide f by \(s^2\) with \(z=s u\) at large s. The simple nonzero root tends to \(u=10\), hence growth is unbounded with harmonic number. In any fixed Sobolev norm, normalize unstable single-harmonic state vectors to one. The operator norm after any positive time is at least their unbounded exponential gain. Even finite derivative loss cannot absorb it. This rules out a bounded forward linear solution map in this setting. It does not rule out exact single-mode evolution, analytic data on a restricted interval or an independently regulated model. At l=5 and 6 the gains over one quadrupole e-fold are already about 1839 and 68875. Reflection symmetry removes odd modes, not l=6. A hard truncation is an extra prescription. Harmonic products do not preserve the quadrupole subspace.

## 8. Exceptions, flow and expansion

At l=1 the trace metric is removable by the conformal Killing gradient. Setting X to zero before varying the current and shift gives just \(t\ddot y^2/4-V\dot y^2-H y^2/4\). Counts are two, one, zero on the three branches. At l=0 fix total number and quotient potential translations. There is no scalar shift. The action is \(-3G\dot X^2+3G\tau X^2-3C\alpha X-V_h\alpha^2+t\dot\alpha^2/4\), where \(V_h=V|_{s=0}\). There are two pairs for nonzero t and one at zero t with regular \(V_h\). At \(t=V_h=0\) the multiplier forces X to vanish, and X variation then fixes the lapse. This last possibility exists for smooth nonzero q curvature. Retaining the global number and potential adds their canonical pair before a further fixed-clock-charge restriction. Flat, open, bounded-domain and zero-density problems require different reductions.

For flowing currents work with independent q and impose the normal velocity of the clock as \(\sqrt{Z+|D\psi|^2}\) with a first-order momentum. Write \(Y=n^\mu\partial_\mu q\), \(E=\sqrt{m^2F^2+|D\ell|^2}\). The current Lagrangian in normal velocity v is proportional to \(v\cdot D\ell-mF\sqrt{1-v^2}\). Stationarity yields \(v=-D\ell/E\) uniquely for positive F. The reduced normal curvature is proportional to minus
\(E_{YY}=m^2 F F_{YY}/E+m^2|D\ell|^2 F_Y^2/E^3\).
Metric velocities have the rank-six DeWitt block. On a regular Legendre patch with nonzero \(E_{YY}\), the matter normal Hamiltonian contains \(p_\psi\sqrt{Z+|D\psi|^2}+p_qY+jE\) and a gradient-free potential. In the antisymmetric lapse bracket the coefficient of the derivative of smearing is the sum of each velocity times its Hamiltonian gradient derivative. Under an infinitesimal change of normal, invariance of F gives \(\sqrt{Z+|D\psi|^2} F_{D_i\psi}+Y F_{D_iq}=-F_YD^iq\). The sum therefore equals \(p_\psi D^i\psi+p_qD^iq+jD^i\ell\) using \(p_q=-j E_Y\). Matter has no metric derivatives in this representation so mixed ultralocal terms cancel. Spatial covariance supplies the remaining brackets. Four deformation constraints and four primary momenta are first class on this patch, leaving five total pairs from thirteen. At a zero of the curvature this argument stops. A singular point does not alone give a propagating constraint.

On flat comoving FLRW in scalar time the homogeneous canonical energy for \(u=\ln a,\ q\) and dust momentum j follows from kinetic terms \(-3G\dot u^2/N-jmB\dot q^2/N\):
\[
 -NP^2/(12G)+a^3(NV_0-\kappa^2/(2N))+jmN-Np^2/(4jmB).
\]
At nonzero momentum eliminating the scalar traceless momentum via the momentum constraint adds \(3N(P\delta u-\delta P/3+p\delta q+j\delta\ell)^2/(4G)\), cancelling the trace momentum square. The remaining momentum Hessian is \(-N vv^T/(2jmB)\), \(v=(0,1,-p/j)\). The q and potential gradient entries per squared physical momentum are \(2Nj m A,Nj/(mF_b)\), with zero mixed entry by comoving symmetry. Thus the nonzero principal squared rate per squared momentum is \(N^2[A/B+p^2/(2j^2m^2BF_b)]\). A rank-one momentum block with invertible spatial block in equal derivative scaling gives only two zero eigenvectors for algebraic multiplicity four when this rate is nonzero. This is a warning about the scaling, not a proof in all norms. The proper-time lapse can become unbounded at a clock endpoint. Neither a finite transfer nor a failed integration decides cosmological stability.

## 9. Additional endpoint test after comparison

This calculation uses the specific initial data of candidate Appendix B. Use \(s=1/N>0\) **only in this section**, proper time T and scalar time t. Set \(G=a^3,\ D=(5+s^2)/2,\ q=\ln D,\ M=j=m=\kappa=\rho_*=1,\ V_0=3/2,\ B=0.1\). The section 8 energy is
\[
 {\cal H}=\frac{-P^2/(12G)+3G/2+1-5p^2/2}{s}-Gs/2=-1 .
\]
The initial state is \((G,P,s,p)=(1,-6,1,0)\). Since \(dq/ds=s/D\), Hamilton's equations have apparent inverse powers of s. Define a parameter r by \(dT/dr=s,\ dt/dr=s^2\). Using the energy relation in the q momentum equation gives
\[
 G'=-sP/2,\quad P'=-s[P^2/(4G)+9G/2-3Gs^2/2],\quad
 s'=-5Dp,\qquad p'=D(Gs-1).
\]
For example \(\partial_s{\cal H}=1/s-G\) on this level and \(p'=-sD\partial_s{\cal H}\). The P equation can equivalently use the polynomial bracket \(9G+3+3s-3Gs^2-15p^2/2\). These equations are regular up to zero s for positive G, irrespective of the validity of the original chart beyond it.

The measured endpoint (endpoint.txt and events.txt) has \(p_*\simeq0.22007>0,\ G_*\simeq3.77176\). Consequently \(s'\to-c=-5D_*p_*<0\). In proper time,
\[
 s^2\sim 2c(T_*-T),\qquad
 t_*-t\sim(2/3)\sqrt{2c}\,(T_*-T)^{3/2}.
\]
The proper clock slope s tends to zero with divergent derivative. Since \(d(s^2)/dT=-10Dp\) has a strictly negative one-sided limit, a differentiable continuation of this nonnegative invariant across zero with the same derivative is impossible. The clock unit vector is undefined there. On the other hand \(dG/dT=-P/2\) and \(dP/dT=-P^2/(4G)-9G/2+3Gs^2/2\) stay finite. Positive finite G then gives finite scale factor, Hubble rate and its first proper derivative, hence finite ordinary FLRW curvature invariants algebraic in the Riemann tensor. No conclusion about higher derivatives, inhomogeneous continuation or distributional extensions follows. This is conditional on the numerically reached transverse zero, not an interval-arithmetic existence certificate.
