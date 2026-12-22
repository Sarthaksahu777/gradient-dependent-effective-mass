# GDEM computational investigation: v0.2 particle model and v0.3 audit

**Status:** reproducible numerical study of a prescribed-background particle model. No experimental data are used, and the results do not show that the ansatz describes nature.

## 1. Abstract

This project tests the original v0.2 particle action whose factor depends on spatial and temporal gradients of `q = ln(1 + rho_E/rho_*)`, and adds the v0.3 theoretical/novelty audit. The particle action is exactly equivalent to geodesic-length motion in `g_tilde=F^2 g` for `F>0`, placing its kinematics within derivative-dependent conformal/variable-mass coupling. The literature audit finds established prior art for that broad structure; the composite `Tuu` logarithmic prescription may be a specialization, but novelty is unestablished. A symbolic example shows fourth derivatives can arise when the density is built from a canonical matter field. No complete environment theory or stability claim is established. Earlier synthetic simulations remain conditional test-particle calculations.

## 2. Research question

Does the prescribed action

```math
S_p=-m_0c\int F\,ds,\qquad
F=1+\alpha\ell_s^2 h^{\mu\nu}\nabla_\mu q\nabla_\nu q
 +\beta(c\tau_t)^2(u^\mu\nabla_\mu q)^2
```

define a mathematically consistent point-particle model, and what features follow from it that could be distinguished from ordinary relativistic mechanics? The question is deliberately about internal consistency and conditional predictions. There is no proposed or measured value for the couplings.

## 3. Mathematical model and assumptions

The metric signature is `(-+++)`, `u^mu u_mu = -1`, and `h^{mu nu}=g^{mu nu}+u^mu u^nu`. The environmental scalar is

```math
q=\ln(1+\rho_E/\rho_*),\qquad \rho_E=\rho_*(e^q-1)\geq0.
```

The backgrounds are prescribed, smooth test functions. The simulations use normalized coordinates with `c=1`; the implementation retains `c` in the coupling and particle formulas. For SI coordinates, `q` is dimensionless, `G_s` has units m^-2, `G_t` has units s^-2, `ell_s` has units m and `tau_t` has units s. The coefficients `alpha` and `beta` are dimensionless. The `c` supplied in the coupling and particle objects must describe the same unit convention.

In a local environmental rest frame, the code uses

```math
F=1+\alpha\ell_s^2|\nabla q|^2+\beta(c\tau_t)^2q_t^2.
```

All standard runs have `alpha,beta >= 0`, so `F >= 1`. Synthetic q offsets were selected so q remains nonnegative; the Gaussian profile is also nonnegative. The arbitrary normalized amplitudes are controls for mathematics and numerics, not plausible physical estimates.

The same factor F multiplies the particle's rest-energy and kinetic terms in this action. It is not a model in which inertial mass can vary independently of rest mass.

## 4. Analytical derivations

With `ds=c dt sqrt(1-v^2/c^2)`, coordinate-time Lagrangian is `L=-m0 c^2 F/gamma`. Differentiating with respect to velocity gives `p=m0 F gamma v`. Its Legendre transform is `H=m0 c^2 F gamma`, or

```math
H=\sqrt{c^2|p|^2+m_0^2c^4F^2}.
```

Hamilton's equations are `xdot=c^2 p/H` and `pdot=-m0^2 c^4 F grad(F)/H`. Since H has explicit t dependence,

```math
\dot H=\frac{m_0^2c^4F}{H}F_t.
```

Thus energy conservation is not expected for a time-dependent prescribed background.

The Euler-Lagrange equation is

```math
\frac{d}{dt}(F\gamma\mathbf v)=-\frac{c^2}{\gamma}\nabla F.
```

For a nonrelativistic expansion, retain `gamma = 1 + O(v^2/c^2)` and `dF/dt=F_t+v dot grad(F)`. At leading orders this gives

```math
\mathbf a=-c^2\nabla\ln F-\mathbf v\,\partial_t\ln F+O(v^2/c^2\text{ corrections}).
```

The first omitted convective term is `-v(v dot grad ln F)`, of second order in velocity; relativistic corrections to the spatial term also begin at relative order `v^2/c^2`. This limit is checked numerically as speed decreases.

For the covariant worldline action, variation orthogonal to normalized four-velocity gives

```math
V^\nu\nabla_\nu V^\mu=-(g^{\mu\nu}+V^\mu V^\nu)\nabla_\nu\ln F.
```

Contraction with `V_mu` vanishes because `V_mu V^mu=-1`; the acceleration is orthogonal to the four-velocity, as required to preserve normalization.

The exact derivatives used in production code are

```math
\nabla F=2\alpha\ell_s^2(\nabla\nabla q)\nabla q
 +2\beta(c\tau_t)^2q_t\nabla q_t,
```

```math
F_t=2\alpha\ell_s^2\nabla q\cdot\nabla q_t
 +2\beta(c\tau_t)^2q_tq_{tt}.
```

SymPy simplifies the traveling-wave `F_x`, both Hamiltonian-equation residuals, and the Euler-Lagrange residual after solving for acceleration to exactly zero. The symbolic low-speed series is `-(F_t v + c^2 F_x)/F`, which equals the stated leading Newtonian limit. The generated expressions are saved in `results/tables/symbolic_checks.json`. Analytical derivatives of each implemented field feed the force routine; finite differences are used only as independent checks in tests.

## 5. Numerical methodology and software

The package separates field profiles, coupling derivatives, Lagrangian acceleration, Hamiltonian dynamics, Noether quantities, and Lorentz-invariant checks. Smooth trajectories use SciPy `solve_ivp` with DOP853. The output runner writes underlying trajectory CSVs before making plots. Every run uses fixed initial conditions and parameters; randomized checks use seed `20261222`.

`python experiments/run_all.py` writes 18 figures, 16 data CSVs, 10 table CSVs, and symbolic JSON audits under `results/`. The experiment runner includes all seven requested background studies, plus conformal/disformal, environment-velocity, and higher-derivative checks. A generic separable `PeriodicND` profile and the particle integrator also run in 3D; the visualization is 2D.

## 6. Experiment results

### Uniform and constant-gradient backgrounds

For constant q, `F=1` and `grad(F)=0`; momentum and velocity remain constant and the trajectory agrees with ordinary special-relativistic free motion. For `q=q0+a x`, `F=1+alpha ell_s^2 a^2` is constant. The particle therefore has no extra force even though `rho_E` has a nonzero spatial gradient. This follows from the action's force depending on `grad(F)`, not directly on `grad(q)`.

### Static sinusoidal background

For `q=q0+A cos(kx)`, the model gives `F=1+alpha ell_s^2 A^2 k^2 sin^2(kx)`. Static energy is constant to solver precision; the effective rest-energy barrier is `U(x)=m0 c^2 F(x)`. Minima of F are stable equilibrium locations for a particle placed at rest; maxima are unstable. The force points down the F profile. Turning points satisfy `H=m0 c^2 F(x)`.

### Homogeneous temporal background

For `q=q0+A cos(omega t)`, spatial canonical momentum is conserved and velocity changes as H changes. The energy change over the saved run is `0.003863116826827273` normalized energy units. Simpson integration of the Hamiltonian work term gives `0.0038631169240930935`; the difference is about `9.7e-11` in these normalized units. Canonical momentum drift is zero to saved precision. This energy exchange is with the prescribed external background; the particle-only model does not track the background's energy loss/gain.

### Traveling wave

For `q=q0+A cos(kx-omega t)`,

```math
F=1+A^2[\alpha(\ell_s k)^2+\beta(\tau_t\omega)^2]\sin^2(kx-\omega t).
```

The numerically monitored quantity `H-(omega/k)p` has maximum relative drift `3.13e-11` in the saved trajectory. This is the Noether invariant associated with translation along the wave phase.

### Gaussian environment

For `q=A exp(-x^2/(2 sigma^2))`,

```math
F=1+\alpha\ell_s^2 A^2\frac{x^2}{\sigma^4}e^{-x^2/\sigma^2},
```

```math
F_x=2\alpha\ell_s^2A^2\frac{x}{\sigma^4}e^{-x^2/\sigma^2}
 (1-x^2/\sigma^2).
```

The profile has a central minimum and two maxima at `x=+-sigma`; it approaches 1 at large |x|. The force `-m0 c^2 grad(F)` in the slow limit pushes away from high-F regions. The trajectories include reflection below the barrier and transmission above it. Changing sigma changes both the width and the derivative scales, while coupling strength changes the barrier height.

### Two and three dimensions

The 2D periodic profile produces a periodic F map and force field. The plotted trajectories respond differently to initial momentum direction and magnitude. Static equilibrium points occur where `grad(F)=0`; classification follows the local Hessian of F (minima stable, maxima unstable, saddles directionally stable/unstable). A 3D integration through `PeriodicND` is covered by the automated test, without a 3D plot.

## 7. Conservation and convergence

The measured uniform momentum and energy drifts are exactly zero in the saved CSV (the field is constant and the RHS returns constant momentum). The linear-gradient case also has zero momentum drift because F is spatially constant. The static sinusoidal run has maximum relative energy drift `4.24e-11`, shown over time in Figure 11. Temporal momentum and traveling-wave Noether conservation are checked by tests and data.

Three integration settings were compared against a tighter DOP853 reference over the same sample times. Maximum state differences were `3.70e-11` (moderate), `1.16e-13` (high), and `8.18e-14` (very high). These values are for the stated normalized sinusoidal case and interval only; they are not universal solver error guarantees. An independently coded fixed-step RK4 integration is also compared with DOP853; the observed difference is saved in `integrator_crosscheck.csv`. Hamiltonian/Lagrangian force equality and analytic Noether relations provide further cross-checks.

Separate conservation sweeps vary one control at a time. For the saved static case, relative energy drift falls from `1.56e-5` at `rtol=1e-5` to `6.28e-14` at `rtol=1e-13`; reducing maximum step from 0.5 to 0.1 reduces drift from `4.05e-11` to `5.96e-16`. Over durations 10 to 80 the drift stays between about `2.0e-16` and `1.2e-15` for the chosen high-accuracy settings. Increasing spatial alpha from 0 to 5 raises drift from zero to `2.79e-13` in this example. The RK4 and DOP853 trajectories differ by `2.20e-12` at common sample times. These machine-level outcomes are case-specific and do not imply that all profiles or strong couplings are equally well conditioned.

## 8. Parameter sensitivity and identifiability

The meaningful spatial control in the sinusoidal profile is `epsilon_s=alpha(ell_s k A)^2`; the temporal control is `epsilon_t=beta(tau_t omega A)^2`. Weak-to-strong spatial responses and multiple initial momenta are plotted in Figure 10; representative parameter products are listed in `parameter_combinations.csv`.

With arbitrary q profiles held fixed, predictions depend on `alpha ell_s^2` and `beta tau_t^2`, not on alpha and ell_s separately or beta and tau_t separately. A single traveling wave constrains only the sum of its spatial and temporal contributions. Separate spatial and temporal profiles can in principle identify the two products if profile scales are known and measured responses separate; they still do not split each product into its two factors without external information. This is structural identifiability, not a statistical fit to data.

## 9. Positivity and stability

Under baseline restrictions, each derivative term is nonnegative, so `F>=1` and the positive-energy Hamiltonian is regular. For exploratory negative signs, `F=0` is a degeneracy: at zero momentum the Hamiltonian vanishes and the Legendre map becomes singular. When `F<0`, the positive-energy Hamiltonian branch no longer matches the sign of the original worldline Lagrangian, so those parameter/background points are marked invalid. No clipping is performed.

For a static sinusoid with `A=.5`, `k=1.2`, `ell_s=.7`, and beta disabled, the positivity boundary is `alpha=-1/(ell_s k A)^2=-5.668934...`. For the traveling-wave parameter map, the boundary is `alpha(.7*1.1*.55)^2 + beta(.8*.7*.55)^2 = -1`. Figure 13 shows both valid and invalid regions; CSV rows preserve the grid. Strong positive coupling raises or modulates F and can make trajectories numerically stiffer, but it does not make F negative. The randomized run logs 100 positive-parameter cases, including 20 successful trajectory integrations; failures would be represented in the CSV rather than suppressed.

## 10. Covariance

Under a Lorentz transformation, q remains a scalar, its gradient transforms as a covector, and u transforms as a four-vector. Therefore `G_s` and `G_t` are scalars. The test explicitly boosts a Minkowski gradient and environmental four-velocity, then checks invariants to floating-point precision. Covariant notation does not remove the environmental rest frame: `u^mu` selects a physical local frame that the coupling distinguishes.

Holding the lab-frame q gradient fixed while changing the environment velocity changes F through the physical relative flow; boosting both q's gradient and u together leaves F invariant. The first effect is state dependence, the second is coordinate covariance. Numerical values are saved in `results/data/four_velocity_sensitivity.csv` and Figure 18.

## 11. Theoretical Equivalence and Existing Frameworks

For a timelike worldline and `F>0`, define `g_tilde = F^2 g`. Then `-g_tilde(dx,dx)=F^2[-g(dx,dx)]`, so `d s_tilde=F ds` and

```math
S_p=-m_0c\int Fds=-m_0c\int\sqrt{-\widetilde g_{\mu\nu}dx^\mu dx^\nu}.
```

This is exact for the same worldline, finite scalar F, and positive-energy branch. In four dimensions `det(g_tilde)=F^8 det(g)` and `g_tilde^{-1}=F^{-2}g^{-1}`; positive F preserves signature and null cones. It is also exactly a variable scalar-mass action with `m_eff=m0F`. F scales the complete rest-time action and does not let inertial mass vary independently of rest mass.

This identity concerns the point-particle action only. It does not prove equivalence of complete gravity/environment theories. Such a claim requires every sector to be transformed consistently and a valid invertible field redefinition. Here F depends on the metric, derivatives of a composite stress-energy density, and a flow field, so the map `g -> F^2g` cannot be assumed to be an algebraic/invertible conformal field redefinition. If only the particle uses `g_tilde` while gravity and environment remain defined with `g`, that sector choice is part of the theory.

Writing `X_q=-g^{mu nu}q_mu q_nu/2`, `A=alpha ell_s^2`, and `B=beta(c tau_t)^2`, the invariants satisfy `G_s=-2X_q+G_t`; hence `F=1-2A X_q+(A+B)(u^mu nabla_mu q)^2`. This is a derivative-dependent conformal coupling with an explicit environmental-flow invariant. It overlaps directly with Noller's `A(phi,X)` derivative chameleons and the broader derivative matter-metric framework of Zumalacárregui and García-Bellido. A standard disformal metric adds `D nabla_mu phi nabla_nu phi`; its particle line-element factor is generally tangent-dependent and it can alter relative null cones, unlike GDEM's pure conformal scaling.

The closest structures are derivative-dependent conformal matter coupling, scalar-tensor/disformal effective metrics, stress-energy couplings, and variable-mass particle actions. The composite `log(1+Tuu/rho*)` prescription may be a distinct specialization, but novelty is unestablished and its dynamics are incomplete. Full publication-by-publication comparisons are in [novelty_audit.md](novelty_audit.md). The 2014 and 2023 literature is especially relevant to frame transformations and derivative consistency; their results are not direct proofs of GDEM's stability or instability.

## 12. Limitations

The environment is prescribed in all simulations. A candidate `S_total` and q-variation source are derived in the novelty audit, but no environmental or gravitational equations have been solved. Conservation laws above are particle Noether quantities conditional on a fixed background; time-varying background work is external to the simulated system.

For `rho_E=T_env u u`, `nabla q=nabla(T_env u u)/(rho_*+rho_E)` includes derivatives of T and u. If T is built from matter fields containing first derivatives, F can depend on second derivatives and the environmental equations can reach fourth order. A symbolic canonical-scalar example exhibits a nonzero fourth-derivative term. This flags an order/degree-of-freedom issue but does not prove an Ostrogradsky ghost. Degeneracy, constraints, effective-theory cutoffs, or order reduction need separate analysis. The theory also needs a unique environment T/u prescription, treatment of vacuum and multiple-fluid regions, and exclusion or regularization of particle self-stress.

The particle-only project cannot establish that a complete coupled theory is well-posed, stable, causal, or free of extra degrees of freedom. It does not determine alpha/beta, experimental bounds, or physical viability. The exact composite-density prescription has not been exhaustively surveyed, so originality remains unestablished.

## 13. Conclusions and research assessment

1. **Mathematical consistency:** yes for the prescribed-particle action with smooth inputs and `F>0`; it is exactly a conformal-metric/variable-mass action.
2. **Novelty:** derivative-dependent conformal coupling is prior art. The composite density/flow prescription is a potential specialization, with novelty unestablished.
3. **Identifiability:** motion identifies coefficient products `alpha ell_s^2` and `beta tau_t^2`; a single traveling wave mixes the spatial/temporal contributions.
4. **Pathology:** negative-sign regions with `F<=0` invalidate the regular positive-energy particle interpretation. Baseline signs avoid this particle-level failure.
5. **Theory needed:** select `S_env`, define T/u, derive all equations and interaction stress, then assess degeneracy, degrees of freedom, well-posedness, stability, and conservation.
6. **Potential tests:** controlled spatial profiles and time-modulated environments could be compared with other matter-metric models only after physical parameter values and competing predictions are available. No sensitivity estimate is claimed.
7. **Manuscript value:** the current result is not a new modified-inertia discovery. A paper would need a distinct result for the composite extension and a physical/dynamical model or precise phenomenological target.

### Classification

| Claim | Classification |
|---|---|
| Hamiltonian, Euler-Lagrange, and covariant identities for this action | Verified mathematical identity |
| Derivatives, invariants, conservation limits, and reported trajectories | Numerically validated implementation |
| Force toward decreasing F and the Noether quantities | Conditional theoretical prediction |
| GDEM as a model of actual environmental inertia | Unverified physical hypothesis |
| Stability/conservation of a complete environment-particle theory | Unresolved theoretical problem |

## 14. Reproducibility

From the repository root, install dependencies and run:

```powershell
python -m pip install -r requirements.txt
python -m pip install -e .
python -m pytest
python experiments/run_all.py
```

The execution environment for this run was Python 3.14.5 with NumPy, SciPy, SymPy, Matplotlib, pandas, and pytest. The final v0.3 run passed 18 tests. Pytest emitted one deprecation warning from the preinstalled anyio plugin; it did not affect the test results. The experiment runner completed and produced 18 figures, 16 data CSVs, 10 table CSVs, plus two symbolic JSON files.
