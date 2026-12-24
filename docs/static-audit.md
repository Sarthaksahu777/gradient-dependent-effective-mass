# Paper 1 audit and reproduction record

Base revision [b10f7d1](https://github.com/Sarthaksahu777/gradient-dependent-effective-mass/tree/b10f7d106a043a26a835a98a40e36de3048443f7). The original working directory was one commit behind with three untracked files. A separate checkout preserved those files, the local branches and the published release. The published version already included the tuned Dirac chain, exceptional harmonics, Jordan proof and fast-limit analysis.

## What changed the assessment

The static scalar count and sign bounds survive the checks below. The finite scan agrees across two matrix formulations and a polynomial calculation. The strongest numerical caveat is that eliminating the lapse very close to tuning can destroy the slow pair in floating arithmetic. The strongest physical caveat is unbounded high-frequency growth in parts of the formal continuum. Neither a resolved finite grid nor the finite-time expanding examples remove that obstruction.

## Reconstruction

### Worldline and fields

In signature $(-+++)$ the action in an arbitrary parameter has integrand $-mF\sqrt{-\dot X^2}$. Its velocity derivative is $mFU_\mu$. After combining metric derivatives into the connection the Euler equation is $\nabla_U(FU_\mu)=-\partial_\mu F$. Contracting with $U$ gives an identity. Projection gives $a^\mu=-(g^{\mu\nu}+U^\mu U^\nu)\partial_\nu\ln F$. The conformal line element equals $F\,ds$ on the positive branch. A zero of $F$ makes the rescaled metric singular.

The environmental and probe velocities differ. For the scalar, $Z=-(\nabla\psi)^2>0$ permits $u=-\nabla\psi/\sqrt Z$ on the future branch. Projecting the canonical stress gives $\rho_E=V_0+Z/2$. Thus $D=\rho_*+\rho_E>0$ and $\rho_*>0$ give $dq=dZ/(2D)$. The gradient of $q$ need not be timelike. The squares in $F$ have mass dimension two, the coefficients minus two. The projector identity gives $F-1=A(\nabla q)^2+(A+B)(u\cdot\nabla q)^2$. For a smooth map only the squared slope enters the gradient terms at constant density.

For the [field variations](../manuscript/supplementary.tex), keeping the densitized current fixed is essential. Its norm contributes the term $mnF U^aU^b$ to the metric source. Varying the inverse metric inside $Z$ gives $\delta q=Zu^au^b\delta g_{ab}/(2D)$. Integrate the entire $\nabla_\mu\delta q$ term once to obtain $+2mR_q^{ab}\nabla_\mu(nI^\mu)$ in the stress, in addition to $-2mnE^{ab}$ from explicit metric dependence. In scalar variation $\delta q=(\sqrt Z/D)u\cdot\nabla\delta\psi$ requires a second integration by parts. The resulting source includes derivatives of $n$. These signs give $\nabla_\mu T_d^{\mu\nu}=E_p\nabla^\nu\psi$ on the dust equations, cancelled by the scalar divergence on shell. Compact support suffices. A finite boundary would require explicit metric boundary terms and compatible scalar boundary data.

The potential imposes number conservation, and the current gives $\partial_\mu\ell=-mFU_\mu$. At constant $q$ the correction and its first variation vanish. Adding the energy and pressure equations yields $2M^2/a^2=\rho_d+\kappa^2$, then $V_0=\kappa^2+\rho_d/2$. This is a smooth single-stream model before caustics.

### Constraints and energy

Use the [quadratic action](../manuscript/quadratic.tex). The new velocity enters only as $\dot Q-\kappa\dot\alpha$, hence $p_Q=-2g_t(\dot Q-\kappa\dot\alpha)$ and $p_\alpha=-\kappa p_Q$. Removing the multiplier and number pairs leaves 14 dimensions. Preservation of $\Phi,p_\chi,p_v$ gives $C_t,C_\chi,C_v$ in the [constraint equations](../manuscript/dirac.tex). The auxiliary minor $e(d-e)$ is positive for $L=l(l+2)>3$, since $e=\mu m k_l^2$ and $d-e=a^3 k_l^2(\kappa^2+\rho_d)(L/3-1)$. Together with the four independent momentum pivots this gives six independent constraints. The antisymmetric matrix has rank four. The null generators are $\Phi,p_\chi-C_t$. Preservation fixes two auxiliary multipliers and $\dot C_t=-C_\chi$. The clock bracket determinant is $\kappa^2$. Thus $(14-4-4)/2=3$ pairs. The new test constructs the brackets directly from constraint gradients at unit background parameters and symbolic $L$. The general factorization supplies the domain argument.

| Branch | Reduced pairs | Positive, negative energy squares |
|---|---:|---:|
| $B<0$ | 3 | 4, 2 |
| $B>0$ | 3 | 3, 3 |
| $B=0,V<0$ | 2 | 3, 1 |
| $B=0,V>0$ | 2 | 2, 2 |
| $B=V=0$ | 1 | 1, 1 |

At $B=0$ the lapse momentum is primary. Its secondary has bracket $-2V$ with it. At tuning, use $C=W\zeta+mp_\theta$ and preserve twice more. The [four-constraint chain](../manuscript/singular.tex) has determinant $[(H_0+J)/2]^4$. The surviving squared rate is $\tau_a H_0/(H_0+J)$. For the stationary smooth law use $V_*$ and the temporal slope as in [the extension](../manuscript/transition.tex). The table counts signs after reduction. Degeneracy of the unreduced Legendre map does not imply a zero eigenvalue of the reduced energy form.

For $l=0$ omit shift and current gradients. Fixing total number and quotienting the constant potential leaves two pairs for nonzero $B$ and one otherwise. Keeping that global pair increases each count by one. For $l=1$ the traceless Hessian vanishes and the generic bracket rank falls to two. Fixing the residual spatial transformation and retaining shift variation gives two, one or zero pairs for temporal, regular spatial or tuned spatial coupling respectively. See the [direct reductions](../manuscript/exceptional.tex). At zero current the norm is nondifferentiable at the origin. Removing the dust sector gives Einstein gravity and the scalar, whereas a zero-density perturbation of the current requires a new chart. At $Z=0$ the clock and the prescribed flow cease to exist. No continuity argument supplies either missing count.

### Independent spectral check

In scan units $a=m=\kappa=1$, let $s=l(l+2)$, $x=\rho_d$, $D_c=2KW-b$ and $P_d=p_\theta+b\zeta/(2K)$. Differentiating the Hamilton equations yields

$$
\ddot\zeta=\zeta-D_c\alpha,\qquad
\dot P_d=-H_0\theta/2,\qquad
\dot\theta=\alpha,\qquad
\ddot\alpha=-2r[2V\alpha+(3-s)\zeta+P_d].
$$

Here $D_c=-1/(1+x)$ and $D_c/(2K)=3-s$. At $B=0$ replace the last equation by vanishing of the bracket before any division. Eliminating the dust variables at nonzero frequency gives the determinant $(z-1)(z^2+4rVz-rH_0)-rJz$ with $z=\sigma^2$. The nonzero constant excludes a lost zero mode. For $r>0$ the alternating signs at minus infinity, zero, one and plus infinity force three simple roots in disjoint intervals. For $r<0$ one root stays between zero and one. The [new ordering argument](../manuscript/spectral.tex) locates the additional bounded interval of three sub-curvature squared rates exactly when $h^{1/3}+j^{1/3}<1$. A transverse change in $d$ splits a double or triple root on a square- or cube-root scale. At each collision reconstruction from the lapse fixes a single eigenvector per exponent.

At large $s$, the highest powers in the normalized cubic balance at $z\sim (A/B)s$ for nonzero $A,B$. At $A=0$ the fast balance changes to $z^2\sim-s/(2\eta_t)$. These statements concern the formal continuum. An EFT interpretation requires independently justified resolution and interaction scales.

## Numerical evidence

[Independent code](../scripts/audit_grid.py) uses the transformed flow above, the normalized polynomial and exhaustive one-to-one assignments including multiplicities. The cost is the largest absolute discrepancy divided mode by mode by $\max(1,|\sigma_{\rm reference}|)$. Both fresh solutions are compared with each stored label using the archive's component threshold $2\times10^{-8}$. The threshold is specific to this separated grid.

| Comparison | Worst cost | Parameters $(x,y,\hat A,\hat B,l)$ |
|---|---:|---|
| Archive to transformed flow | 3.63304e-10 | 4, 0.1, 0, 0, 1000 |
| Archive to polynomial | 3.23966e-10 | 4, 0.1, 0, 0, 1000 |
| Transformed flow to polynomial | 4.06424e-11 | 1, 10, 0, -0.0001, 1000 |

No missing sets or label disagreements. The 5,400 modes comprise 1,501 growing real, 1,501 decaying real, 2,058 purely oscillatory and 340 mixed exponents. The released solver reproduced all archived exponents with zero maximum matched difference here. Its nonzero-$B$ polynomial in $\sigma$ gave a maximum unit-floor cost of 8.11041e-11. The 405 negative-$B$ cases all have two growing rates. The 405 positive cases divide into 256 with two imaginary pairs, 64 with three real pairs and 85 with a quartet. The spatial split is 112 negative and 23 positive $V$. No archived set tests exact tuning.

### Failures and corrections

1. At $d=5/2+10^{-25},h=1/2,j=2$, the former array classifier rounded away a rational offset and returned a double root. The scalar path found two imaginary pairs and a real pair. Object arrays now retain exact values. An already rounded float cannot recover the intended decimal. Tests cover both sides, equality and the triple point.
2. Set $x=y=1,l=2,B=0$. At the two binary64 neighbours of $\hat A=9/16$, direct diagonalization of the transformed spatial matrix lost the pair near $\pm0.78446454$ while retaining a fast magnitude near $1.711\times10^8$. The discrepancy was about 0.78446. Even offsets of $\pm10^{-10}$ gave errors around $1.06\times10^{-7}$. Dividing by tiny $V$ makes this a poor numerical chart. The spatial polynomial solver constructs rational coefficients, branches on exact degree and uses the product of roots to avoid subtraction. The tests compare both neighbours to exact symbolic roots evaluated at 80 digits. The raw matrix remains available to expose conditioning failures. No uniform error bound is claimed.
3. The two small temporal tests use $\hat B=\pm10^{-12}$ at spatial tuning. Both retain six exponents. Direct tuning has two. The [historical failed trials](../verification/README.md#failed-trials) remain recorded separately. The scalar-time DOP853 and RK45 integrations again reached a step-size floor near 0.35442441 as inverse lapse approached zero. This is a chart diagnostic, not a proof of a physical singularity.

### A triple root in the physical parameterization

An exact example outside the scan uses $x=5/8$, $y=19/16$, $\hat A=(173/208)(72/5)$, $\hat B=2304/13$, $l=2$. Then $D_0=3$, $H_0=J=80/13$, $r=-13/640$ and $(d,h,j)=(-1/2,1/8,1/8)$. In the order used by the independent solver the exact matrix is

$$
M=\begin{pmatrix}
0&1&0&0&0&0\\
1&0&0&0&8/13&0\\
0&0&0&0&1&0\\
0&0&-40/13&0&0&0\\
0&0&0&0&0&1\\
-13/64&0&0&13/320&1/2&0
\end{pmatrix}.
$$

Exact SymPy evaluation gave $\det(\sigma I-M)=(2\sigma^2-1)^3/8$ and nullities $1,2,3,3$ for powers one through four of $M-\sigma I$ at each $\sigma=\pm1/\sqrt2$. Both blocks have size three. On the same inputs rounded to binary64, the direct and polynomial solvers returned spurious imaginary parts up to about $2.21\times10^{-6}$ and $3.02\times10^{-6}$ respectively. These exceed the archive component threshold. Use the exact normalized discriminant for multiplicity. This is a conditioning example without an assumed physical parameter range.

## Scope of review

The [reproduction guide](../verification/README.md) gives commands. The [literature comparison](literature.md) separates earlier techniques from this application. This was an internal AI-assisted audit, with focused derivations for the static sector. Inventory, parsing and execution checks across the tree do not certify every historical derivation. General nonlinear evolution, arbitrary matter streams, convergence of formal expansions, physical viability and priority remain unresolved.

## File disposition and checks

The base manifest enumerates 348 tracked paths. The following rules cover the complete inventory. Keep all paths unless specified below. Ten byte-identical pairs in the initial checkout link generated evidence to the two closure CSVs, five publication figures, one counts table and two independent JSON files. Both copies have consumers or evidentiary value. No tracked file was deleted, relocated or relicensed.

| Paths | Decision |
|---|---|
| Root metadata and guides | Replace README, update change history, ignore the standard reproduction output and expose verification dependencies. Retain the citation and author. |
| manuscript and docs | Keep authoritative TeX, article assets and brief. Update the main and supplementary texts, spectral proof, bibliography and both PDFs. Add this report and literature notes. |
| scripts, tests, src, environment | Retain the existing package and entry points. Extend current scripts and tests in place. The package version belongs to the earlier particle code. |
| verification and independent | Preserve prior logs, trials and numerical data. Update the runner, builder, guide and inventory. The term independent refers to methods. |
| experiments, results, report, v0.4, v0.5, v0.5.1 | Preserve as historical evidence in place. The closure CSVs and mode generator remain active dependencies. Some historical scripts overwrite outputs and belong in disposable checkouts. |

Baseline test command and final test command were identical, as listed in the [guide](../verification/README.md). Baseline 58 passed in 112.74 s. Final 67 passed in 101.93 s, zero failures or skips. Both reported one external AnyIO warning about the pytest CallSpec2 alias. The PDF build produced 15 article pages, 25 supplementary pages and a one-page brief. Contact sheets were inspected for layout. The prior figure and table sources stayed in place. The current reproduction also generated all five figures and the counts table outside the archive.

The isolated release run passed all 67 tests again in 103.13 s with the same warning. The exact radial coefficients agreed through degree six. At wavenumber 24 the transfer check rejected step 0.0005 and accepted 0.00025 with a cross-method difference of 1.60e-11. The five regenerated figure PDFs differed in bytes from the supplied copies. Rendering both sets with pdftoppm 24.04.0 at a maximum dimension of 1,100 pixels gave zero differing RGB pixels in every pair. This compares one rendering resolution. The retained vector figures were preserved.
