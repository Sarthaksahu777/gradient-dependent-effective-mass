# GDEM v0.3: novelty and theoretical-structure audit

**Audit date:** 23 December 2026. **Scope:** a focused audit of the five specified papers, their directly relevant references, and close work on derivative-dependent conformal/disformal matter metrics and stress-energy couplings. This is not an exhaustive systematic review. No claim of originality is inferred from failure to find an exact match.

## Executive result

For `F>0`, GDEM's point-particle action is **exactly** the geodesic-length action of the conformally rescaled metric `g_tilde = F^2 g`. This equivalence follows directly from the line element. It places the particle model inside the established variable-mass / conformal matter-coupling structure. The especially close prior art is Noller's derivative chameleons, whose conformal matter metric has a derivative-dependent conformal factor `A(phi,X)`; the broad derivative-coupling framework of Zumalacárregui and García-Bellido likewise classifies conformal matter metrics that depend on scalar derivatives.

GDEM's proposed `F` is a specialized choice of conformal factor. In a fluid frame it uses both the scalar-gradient norm and the derivative along an environmental four-velocity. Its potentially distinguishing step is to construct the scalar from the *composite* `rho_E=T_{mu nu}u^mu u^nu` with a logarithmic map. That composite prescription is not established as novel by this audit. It is also not a complete theory: its consequences depend on a specified environmental action, a well-defined matter velocity, the chosen stress tensor, and a consistent treatment of the resulting higher derivatives.

**Assessment:** mathematically equivalent at the test-particle action level to derivative-dependent conformal matter coupling; related ingredients have clear prior art; a composite-density implementation could be a distinct specialization, but its novelty and physical consistency remain unestablished. The prescribed-background particle model is not mathematically inconsistent when its inputs are smooth and `F>0`.

## 1. Exact theoretical equivalence

Let `ds^2=-g_{mu nu}dx^mu dx^nu > 0` along a timelike worldline, and define

```math
\widetilde g_{\mu\nu}=F^2g_{\mu\nu}.
```

Then

```math
-\widetilde g_{\mu\nu}dx^\mu dx^\nu
=-F^2g_{\mu\nu}dx^\mu dx^\nu,
\qquad
d\widetilde s=|F|ds.
```

For the positive branch `F>0`, `d s_tilde = F ds`, and hence

```math
-m_0c\int Fds
=-m_0c\int d\widetilde s
=-m_0c\int\sqrt{-\widetilde g_{\mu\nu}dx^\mu dx^\nu}.
```

This is an exact identity for the particle action, with the same worldline and parameter range. Conditions are: (i) `F` is a finite scalar evaluated along the worldline; (ii) `F>0` for the chosen positive-energy branch; (iii) the base tangent is timelike; and (iv) the conformal metric is formed from the same `g` and `F` that enter the original action. In four dimensions `det(g_tilde)=F^8 det(g)` and `g_tilde^{mu nu}=F^-2 g^{mu nu}`. Positive F preserves Lorentzian signature and null cones. The code checks equality of both line integrands in `src/gdem/conformal.py`.

This is also exactly the ordinary position-dependent mass action with `m_eff(x)=m0 F(x)`. It does **not** create a second, independent inertial mass: F multiplies the full proper-time action and thus the rest-energy and kinetic terms together.

### What the identity does not establish

The identity is at the point-particle action level. It does not by itself establish equivalence of two *complete dynamical theories*. If `g_tilde` is only an effective metric for the particle while gravity and the environment use `g`, the sectors have different coupling prescriptions. To call two complete theories equivalent, one must specify all sectors, transform their actions consistently, and show that the metric/field transformation is invertible with the same constraints and boundary conditions. Here `F` depends on the metric, stress tensor, and velocity field through derivatives; the map `g -> F^2 g` need not be an ordinary algebraic, invertible conformal field redefinition. No complete-theory equivalence or stability claim is made.

## 2. Relation to conformal and disformal metrics

The canonical derivative invariants obey

```math
G_s=g^{\mu\nu}\nabla_\mu q\nabla_\nu q+G_t,
\qquad G_t=(u^\mu\nabla_\mu q)^2.
```

Writing `X_q=-g^{mu nu}q_mu q_nu/2`, `A=alpha ell_s^2` and `B=beta(c tau_t)^2`, the GDEM factor becomes

```math
F=1-2AX_q+(A+B)(u^\mu\nabla_\mu q)^2.
```

Thus `g_tilde=F^2g` is a conformal metric with a conformal factor built from derivative invariants. If `q` is treated as an independent scalar and `u` as an independent unit timelike environment field, this is a restricted member of a multi-field derivative-dependent conformal-coupling class. The explicit `u` dependence adds a second invariant beyond the single-scalar `A(phi,X)` case.

For comparison, a usual scalar disformal metric is

```math
\bar g_{\mu\nu}=C(\phi,X)g_{\mu\nu}+D(\phi,X)\nabla_\mu\phi\nabla_\nu\phi.
```

The second term changes the line element by a term proportional to `(d phi/d lambda)^2`; the effective factor seen along a particle path is generally velocity/direction dependent. GDEM's conformal factor F is a scalar field value at the event and does not have this extra particle-tangent dependence. Disformal coupling is not the same structure as GDEM, although the general metric-coupling framework contains both. The implementation compares their line-element factors in `src/gdem/disformal.py` and Figure 17.

## 3. Literature audit

| Publication | Coupling structure and overlap | Important difference and GDEM prior-art assessment |
|---|---|---|
| **Jacob D. Bekenstein (1993)**, “The Relation between Physical and Gravitational Geometry,” *Phys. Rev. D* 48, 3641–3647. [arXiv:gr-qc/9211017](https://arxiv.org/abs/gr-qc/9211017), [DOI](https://doi.org/10.1103/PhysRevD.48.3641). | Foundational two-metric framework; the physical metric can be related to the gravitational metric by a generalized conformal/disformal transformation. Establishes prior art for interpreting matter motion geometrically through an effective metric. | Does not propose GDEM's `F`, logarithmic `Tuu` scalar, or its spatial/temporal split. **Established prior art:** effective physical metric coupling, not the composite-density choice. |
| **M. Zumalacárregui, T. S. Koivisto, D. F. Mota, P. Ruiz-Lapuente (2010)**, “Disformal Scalar Fields and the Dark Sector of the Universe,” *JCAP* 05 (2010) 038. [arXiv:1004.2684](https://arxiv.org/abs/1004.2684), [DOI](https://doi.org/10.1088/1475-7516/2010/05/038). | Scalar matter metric modified by a disformal transformation; explores a canonical scalar coupled to the transformed metric and cosmological consequences. | A dynamical scalar/cosmology and disformal metric, rather than a test particle whose conformal factor is built from environmental density gradients. **Related but distinct.** |
| **Johannes Noller (2012)**, “Derivative Chameleons,” *JCAP* 07 (2012) 013. [arXiv:1203.6639](https://arxiv.org/abs/1203.6639), [DOI](https://doi.org/10.1088/1475-7516/2012/07/013). | Explicit derivative-dependent *conformal* matter coupling with `A(phi,X)`; studies effective mass changes and discusses ghost-like instabilities. This is the closest direct prior art to the central claim that a gradient-dependent conformal factor modifies a particle's effective mass. | Uses a dynamical chameleon scalar and its kinetic invariant, not `q=log(1+Tuu/rho*)` with an independent fluid velocity. **Established prior art:** derivative-dependent conformal coupling and mass alteration. GDEM's composite source remains a different ingredient. |
| **T. S. Koivisto, D. F. Mota, M. Zumalacárregui (2012)**, “Screening Modifications of Gravity through Disformally Coupled Fields,” *Phys. Rev. Lett.* 109, 241102. [arXiv:1205.3167](https://arxiv.org/abs/1205.3167), [DOI](https://doi.org/10.1103/PhysRevLett.109.241102). | Matter couples through a scalar-gradient-dependent disformal metric; studies screening and cosmology. Its metric includes `D phi_mu phi_nu`; its conservation and matter-force behavior are explicitly tied to scalar dynamics. | Not just a scalar mass factor: the disformal term alters the relation between causal cones and produces direction-dependent worldline effects. **Established prior art:** gradient-dependent matter metric coupling, but not GDEM's conformal composite-density law. |
| **Miguel Zumalacárregui, Juan García-Bellido (2014)**, “Transforming gravity: from derivative couplings to matter to second-order scalar-tensor theories beyond the Horndeski Lagrangian,” *Phys. Rev. D* 89, 064046. [arXiv:1308.4685](https://arxiv.org/abs/1308.4685), [DOI](https://doi.org/10.1103/PhysRevD.89.064046). | Systematically classifies effective matter metrics as conformal, disformal, or extended disformal and studies derivative orders, frame transformations, and hidden constraints. It explicitly treats derivative couplings between scalar and matter degrees of freedom. | Its principal setup uses scalar-field metric transformations and analyzes complete scalar-tensor dynamics; it does not specify this logarithmic composite environmental density. **Established prior art:** the broad mathematical framework containing GDEM's conformal particle action. |
| **J. Beltrán Jiménez, J. A. R. Cembranos, J. M. Sánchez Velázquez (2018)**, “On scalar and vector fields coupled to the energy-momentum tensor,” *JHEP* 05 (2018) 100. [arXiv:1803.05832](https://arxiv.org/abs/1803.05832), [DOI](https://doi.org/10.1007/JHEP05(2018)100). | Constructs scalar/vector couplings to stress-energy, including derivative/disformal couplings; explains that the field's own stress-energy can make the coupling generate self-interactions and that action-level versus equation-level prescriptions differ. | GDEM instead uses an environment's `Tuu` to define a composite q and feeds q derivatives into a point-particle conformal factor. **Established prior art:** coupling fields to stress-energy and derivative forms; no exact match to the GDEM composite prescription was established here. |
| **Tact Ikeda, Aya Iyonaga, Tsutomu Kobayashi (2021)**, “Stars disformally coupled to a shift-symmetric scalar field,” *Phys. Rev. D* 104, 104009. [arXiv:2107.13804](https://arxiv.org/abs/2107.13804), [DOI](https://doi.org/10.1103/PhysRevD.104.104009). | Studies dynamical stellar matter coupled through derivative-dependent conformal and disformal factors `Omega(phi,X)` and `Gamma(phi,X)`, including transformation of stress-energy, fluid equations, and matter-frame metric. Directly relevant to stress-energy/frame distinctions and environmental velocity-dependent matter. | The scalar is a dynamical shift-symmetric field and the object is a self-gravitating star; this is not a point particle coupled to gradients of its own environment's `Tuu`. **Related but distinct.** |
| **Tact Ikeda, Kazufumi Takahashi, Tsutomu Kobayashi (2023)**, “Consistency of higher derivative couplings to matter fields in scalar-tensor gravity,” *Phys. Rev. D* 108, 044006. [arXiv:2302.03418](https://arxiv.org/abs/2302.03418), [DOI](https://doi.org/10.1103/PhysRevD.108.044006). | Studies whether generalized higher-derivative disformal transformations remain consistent when matter is coupled; finds extra degrees of freedom for the examined generalized transformations and restricts higher-derivative terms under its assumptions. | Its theorem is for a particular generalized-disformal Horndeski construction, not a proof that GDEM is ghostly. It is a strong warning that higher-derivative matter coupling needs a constraint/degeneracy analysis. **Related but distinct; consistency issue flagged, not decided for GDEM.** |

The 2014 paper cites both Bekenstein's two-metric framework and the 2012 disformal-coupling paper; the 2021 paper cites the 2014 transformation analysis and DHOST/degeneracy work. The 2023 consistency paper further examines matter coupling and degrees of freedom for higher-derivative transformations. These citation links reinforce that effective matter metrics, derivative-dependent conformal factors, disformal matter couplings, stress-energy couplings, and higher-derivative consistency are established research areas. They do not by themselves settle whether the exact composite `Tuu` logarithm has prior art.

## 4. Composite environmental energy density

The proposed density is not an independent fundamental scalar:

```math
\rho_E=T^{(env)}_{\mu\nu}u^\mu u^\nu,
\quad
q=\ln(1+\rho_E/\rho_*).
```

For `rho_E>=0`,

```math
\nabla_\alpha q=\frac{\nabla_\alpha\rho_E}{\rho_*+\rho_E},
\qquad
\nabla_\alpha\rho_E=u^\mu u^\nu\nabla_\alpha T_{\mu\nu}
+2T_{\mu\nu}u^\mu\nabla_\alpha u^\nu.
```

Thus F depends on derivatives of both the environment stress tensor and its four-velocity. It is covariant if T, u and their derivatives are transformed consistently. `rho_E` is the energy density measured by the selected u field; it is not a frame-independent eigenvalue of a generic stress tensor. Multiple fluids, anisotropic stress, heat flux, vacuum regions, or a non-unique flow require an explicit prescription for which T and u define the environment. If the particle's own stress tensor is included in T, a point-particle self-coupling is singular; T_env should be explicitly the external environment sector or a finite-size/renormalized construction.

The logarithm gives `grad q = grad rho/(rho*+rho)`. It is a monotonic density reparametrization that suppresses the gradient response by the local denominator at high density. This is a concrete functional choice, not by itself evidence of a new physical principle or a unique prediction. It also requires `rho* > 0`, `rho_E >= 0`, and sufficient smoothness. Many matter models can violate pointwise energy conditions, so the allowed domain must be part of a complete theory rather than silently clipped.

## 5. Derivative order and stability concerns

The order depends on what is treated as fundamental:

1. If T and u are independent smooth fields, F contains their first derivatives. Their Euler-Lagrange equations from a local smooth action can be second order in those variables (plus constraints and couplings).
2. For ordinary matter `psi` with `T=T(psi,partial psi)` and a fluid u derived from matter variables, `grad T` and `grad u` generally contain second derivatives of the primitive matter variables. The particle/environment interaction can then produce up to fourth derivatives in their Euler-Lagrange equations.
3. For a canonical scalar `chi`, `T_mn = nabla_m chi nabla_n chi - g_mn[ (nabla chi)^2/2 + V(chi)]`. In a local rest frame, `rho=chi_dot^2/2 + |grad chi|^2/2+V`, so `grad rho` contains second derivatives of chi. Consequently the derivative-dependent F contains second derivatives of chi.
4. Because the Hilbert T and covariant derivatives also depend on g and its connection, metric variation introduces additional metric/environment derivative terms. Nonminimal curvature couplings in S_env can raise the order further.

The reproducible static 1D canonical-scalar audit uses `rho=psi_x^2/2`, `q_x=psi_x psi_xx/(rho*+psi_x^2/2)` and the spatial term `F=1+lambda q_x^2`. Varying a smooth local proxy for the interaction yields a nonzero `psi_xxxx` term; its coefficient and expression are saved in `higher_derivative_order.json`. This establishes that fourth-order terms can arise in this candidate composite construction, not that the full point-particle theory necessarily has an Ostrogradsky ghost. Degenerate constraints, special matter structure, perturbative EFT treatment below a cutoff, or order reduction could change the conclusion, but none is demonstrated here. Particle-only integration cannot establish stability of the environment.

Well-defined operation at the particle level requires a smooth specified environment, a normalized timelike u, a positive density domain, `F>0`, and a timelike particle curve. A complete model further requires a specified S_env, a stress-tensor convention, environment frame/velocity prescription, well-posed constraints and initial data, and an analysis of its kinetic degeneracy and propagating degrees of freedom.

## 6. Candidate complete action, equations, and conservation

A candidate to investigate (not a completed/validated theory) is

```math
S_{tot}=\frac{c^3}{16\pi G}\int d^4x\sqrt{-g}\,R
+S_{env}[g_{\mu\nu},\psi,u,\lambda_u]
-m_0c\int d\lambda\,F[g,\psi,u]\sqrt{-g_{\mu\nu}\dot x^\mu\dot x^\nu},
```

where `lambda_u` denotes any fields enforcing normalization/flow constraints and `T_env` is defined explicitly from the environmental action, e.g. `T_env^{mu nu}=2(-g)^(-1/2) delta S_env/dg_{mu nu}` for the stated metric-variation convention. One must say whether T_env excludes the test particle. The action above makes the particle an explicit source for the environment and the metric; it is not simulated by the current background-only code.

For a worldline distribution `W(x)=integral ds delta_g^4(x-z(s))`, define `A=alpha ell_s^2`, `B=beta(c tau_t)^2`, and `a=u^mu nabla_mu q`. At fixed metric and u, the q-variation is

```math
\delta_q S_p=-m_0c\int ds\,2[A h^{\mu\nu}\nabla_\mu q
+B a u^\nu]\nabla_\nu\delta q
=m_0c\int d^4x\sqrt{-g}\,\nabla_\nu\{W,2[A h^{\mu\nu}\nabla_\mu q+B a u^\nu]\}\delta q,
```

up to boundary terms. Since `delta q = delta rho_E/(rho*+rho_E)`, this source then chains into `delta T_env` and `delta u`, as well as metric variations. The independent environment equations take the schematic form `delta S_env/dpsi^A + delta S_p/dpsi^A=0`, including the derivative terms above and all dependence of T_env on `psi^A`. Varying the worldline gives the already-derived particle equation with F evaluated on the now-dynamical environment. Metric variation gives Einstein equations with the full interaction contribution included in the total stress tensor.

If the complete action is diffeomorphism invariant and all metric, environment, constraint and particle equations hold, the total stress tensor (including interaction terms) obeys the corresponding total covariant conservation identity. The environment and particle can exchange energy-momentum; their separate stress tensors need not be conserved. In the prescribed-background simulations, the environment is an external source/sink and the particle Hamiltonian's time-dependent work is not a total-system conservation test. A full calculation must derive the interaction stress tensor and verify the Noether identity distributionally.

## 7. Feature-by-feature novelty assessment

| Feature | Assessment | Classification |
|---|---|---|
| A. `rho_E=Tuu` composite scalar | A standard covariant way to define energy density relative to a chosen flow, subsequently fed into a new-looking composite coupling. Stress-energy couplings and disformal matter metrics are prior art. Exact GDEM prescription not settled by the targeted review. | **Potentially novel extension; novelty unestablished.** |
| B. `q=log(1+rho/rho*)` | Monotonic reparametrization whose derivative is `grad rho/(rho*+rho)`. It sets a saturation-like weighting but is not a new metric-coupling category. | **Different parametrization / novelty unestablished.** |
| C. Separate `G_s` and `G_t` | Standard 1+3 split relative to u; can be recombined into the metric norm of grad q plus a comoving derivative invariant. | **Established covariant invariant construction; the chosen coefficients are a model specialization.** |
| D. Environmental u dependence | Standard local rest-frame physics when u is a matter flow. It makes F sensitive to the environment's physical motion relative to a fixed gradient while remaining covariant if u transforms. It introduces ambiguity if no unique environment flow exists. | **Related but distinct; interpretation/selection rule insufficiently specified.** |
| E. Full positive F and worldline action | Exactly a derivative-dependent conformal effective metric and variable scalar mass for the particle. Noller and the 2014 derivative-coupling framework establish this broad structure. | **Mathematically equivalent; established prior art for the coupling class.** |
| Composite T, u gradients inside F plus a full dynamical S_env | Can induce second-derivative dependence on primitive matter and fourth-order equations; may require degeneracy or an EFT prescription. | **Unresolved theoretical problem, not proven inconsistent.** |

## 8. Project extensions and audit outputs

The v0.2 equations and simulation code remain intact. Added modules are:

- `src/gdem/conformal.py`: effective metric and action-integrand identity.
- `src/gdem/disformal.py`: rank-one disformal metric, invertibility determinant ratio, and direction-dependent worldline factor.
- `src/gdem/environment.py`: `Tuu`, its derivative chain rule, and q/gradient.
- `src/gdem/higher_derivatives.py`: reproducible symbolic fourth-order toy audit.
- `src/gdem/covariance.py`: invariant-based F evaluation for velocity sensitivity.

New outputs include conformal action comparisons, disformal directional comparison, four-velocity sensitivity, and symbolic derivative-order results. Tests validate conformal equality, a disformal limit and direction dependence, the composite-density derivative, four-velocity sensitivity, and the fourth-order term. All remain mathematical checks on specified structures, not tests of a completed environment theory.

## 9. Final classification

| Question | Finding |
|---|---|
| Is the point-particle law simply a new kind of inertia? | No. Its action is exactly variable scalar mass / geodesic motion in `F^2 g` for `F>0`. |
| Is the derivative-dependent conformal metric class new? | No. It is established prior art, especially derivative chameleons and effective-metric scalar-tensor work. |
| Is GDEM identical to the named disformal models? | No. Its particle metric is conformal (`D=0`); the disformal rank-one term generally gives tangent-dependent effects. |
| Does the logarithmic composite `Tuu` implementation establish a distinct theory? | Not yet. It may define a specialized phenomenological extension, but the exact prescription is not enough to claim novelty and is dynamically incomplete. |
| Is the model mathematically inconsistent? | The prescribed-background point-particle action is consistent for smooth fields and `F>0`. The composite dynamical completion may have higher derivatives and is unresolved, not proved inconsistent. |

**Overall novelty classification:** **Established prior art** for the conformal/variable-mass derivative-coupling structure; **potentially novel extension** for the composite energy-density/flow prescription; **novelty unestablished** for that extension; **inconsistent or unsupported** is not justified for the test-particle model, while full-theory stability and conservation remain unsupported/unresolved.

## References

All references above were checked against arXiv or journal records. The papers' listed reference chains include the foundational Bekenstein metric relation, disformal scalar matter models, Horndeski/DHOST transformation and degeneracy analyses, and prior stress-energy couplings. Relevant verified records: [Bekenstein 1993](https://doi.org/10.1103/PhysRevD.48.3641); [Zumalacárregui et al. 2010](https://doi.org/10.1088/1475-7516/2010/05/038); [Noller 2012](https://doi.org/10.1088/1475-7516/2012/07/013); [Koivisto et al. 2012](https://doi.org/10.1103/PhysRevLett.109.241102); [Zumalacárregui & García-Bellido 2014](https://doi.org/10.1103/PhysRevD.89.064046); [Jiménez et al. 2018](https://doi.org/10.1007/JHEP05(2018)100); [Ikeda et al. 2021](https://doi.org/10.1103/PhysRevD.104.104009); [Ikeda et al. 2023](https://doi.org/10.1103/PhysRevD.108.044006).
