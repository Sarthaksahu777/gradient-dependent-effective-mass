# Novelty analysis

**Literature cutoff used:** 23 December 2026. The audit inspected the
primary papers named in the assignment, relevant scalar-fluid and
variable-mass work, the 2025 density-responsive scalar paper, and the 2026
matter-scale-field paper. Full citations and construction-by-construction
comparisons are in `11_prior_art_matrix.csv` and
`12_reference_bibliography.bib`.

## Exact claim under comparison

The narrow GDEM prescription is

```math
\rho_E=T^{env}_{\mu\nu}u^\mu u^\nu,\quad
q=\ln(1+\rho_E/\rho_*),\quad
F=1+A h^{\mu\nu}\nabla_\mu q\nabla_\nu q
+B(u^\mu\nabla_\mu q)^2,
```

inserted into `S_p=-m_0 integral F ds`. Its formal point-particle
representation is `gtilde_{mu nu}=F^2 g_{mu nu}`. For the audited continuum
completion, `T_env` is the canonical scalar stress alone and `u` is the
scalar-flow velocity; the probe current is separate. This is one specified
completion, not a definition for arbitrary environments.

## Candidate contributions

| Candidate | Established and prior art | Potential difference | Missing evidence | New physical prediction? |
|---|---|---|---|---|
| Variable-mass particle action | `m_eff=m0F` and the projected force from `grad ln F` are established relativistic mechanics. Scalar-background variable-mass and conformal-geodesic representations predate GDEM. | GDEM specifies a particular environment-built `F`. | A source definition, calibrated coefficients, and a comparison at fixed measured environment. | No new trajectory law at fixed `F`; only the chosen function F can differ. |
| Conformal metric equivalence | `F>0` makes the particle action exactly the geodesic action of `F^2 g`; conformal/disformal matter metrics are established prior art. | The conformal factor is built from gradients of a composite environmental scalar. | Proof that this construction gives a distinct, well-defined full matter/gravity theory for realistic sources. | No, as a representation of the same particle action. |
| Composite rest-frame density | `T_{mu nu}u^mu u^nu` is a standard observer-energy scalar. Drobczyk (2025) uses a projected stress scalar in a density-dependent potential. | GDEM differentiates a selected source density after taking a logarithm and inserts the result in a particle mass factor. | A unique `T_env` and `u` for mixtures, a non-circular prescription, and an exhaustive priority search. | Potentially, through spatial/temporal gradients; not presently parameterized or distinguished. |
| Logarithmic mapping | `q=ln(1+rho_E/rho_*)` is mathematically well-defined for the stated domain. | It softens large density through the denominator in `grad q`. | A derivation from symmetry, microphysics, matching, or data. | No by itself; it is a parameterization until tied to an observable model. |
| Spatial/temporal split | The `1+3` projector decomposition of a scalar gradient is standard. Independent `A,B` are allowed coefficients. | It assigns different response to `h grad q grad q` and flow-parallel `u.grad q`. | A mechanism fixing or measuring A and B, and a frame-sensitive observable. | In principle through the `(A+B)(u.grad q)^2` term; no demonstrated test. |
| Canonical-scalar/gravity constraint calculation | Hamiltonian degeneracy methods are established. Deffayet-Garcia-Saenz (2020) and Naruko et al. (2023) show matter coupling can revive higher-derivative modes in other classes. | This is an explicit full harmonic reduction of the stated composite-density probe completion on a closed ES background. | Independent scholarly reproduction, broader backgrounds, and priority review of the exact action. | The verified prediction is model-specific: a third scalar pair for `B!=0`, not a universal prediction of the whole GDEM label. |
| Spatial-only branch | Spatial derivative matter interactions are established broadly. | In this completion, `B=0` removes the temporal pair but positive A flips the scalar kinetic sign above `k_s`. | A UV/EFT cutoff and proof of a healthy band after all physical constraints. | Potential low-k deviations, but no stable observable forecast is established. |

## Prior-art findings

- Bekenstein (1993), Noller (2012), and Zumalacárregui-García-Bellido
  (2014) establish the effective-metric and derivative-dependent conformal
  classes. Noller is especially close to the broad derivative-dependent
  conformal coupling structure, but uses `A(phi,X)` rather than the GDEM
  composite density gradient.
- Koivisto-Saridakis-Tamanini (2015) and Dutta-Khyllep-Tamanini (2018)
  establish action-level scalar-fluid derivative interactions and flow
  dependence, with different operators from `grad ln(T_env uu)` in a
  variable particle mass.
- Langlois-Noui (2016), Deffayet-García-Saenz (2020), and Naruko et al.
  (2023) establish the constraint tools and the warning that matter coupling
  can alter degeneracy. Their results do not settle GDEM's constraint count.
- Drobczyk (2025) is an important near neighbor because its potential
  depends on `u_alpha u_beta T_matter^{alpha beta}`. Its scalar `u` is a
  Landau-frame eigenvector of total stress (including scalar contributions
  in the paper's setup), and its coupling is a density-dependent potential,
  not a particle factor containing the spatial/temporal gradient of the
  logarithm of that density.
- De Vicente (2026) is relevant recent conformal/mass-scale work: a
  homogeneous scalar controls material mass and frequency scales. It does
  not use a stress-derived density, fluid flow, or density-gradient force.

## Search for the exact composite prescription

Targeted searches run through 23 December 2026 used combinations of
`T_{mu nu}u^mu u^nu`, `rest-frame energy density`, `density gradient`,
`logarithmic density`, `derivative-dependent conformal factor`,
`variable-mass particle`, `effective metric`, and `scalar-fluid action`,
including arXiv, journal, and bibliographic results. Related works on
curvature-matter forces and stress-energy-dependent scalar potentials were
found, but no exact match for the full GDEM sequence
`T_env uu -> log(1+rho/rho_*) -> projected gradient squares -> point-mass F`
was established in this bounded audit.

This absence is not evidence of priority. The defensible finding is only
that the exact composite construction was not located in the targeted
sources reviewed. A priority claim would need a broader subject-matter
search and expert review.

## Conclusion

The point mechanics, conformal rewriting, projector split, and general
warnings about higher-derivative matter coupling are established prior art.
The candidate specialized difference is the composite-density-gradient
prescription plus its explicit continuum/gravity constraint analysis. It is
potentially distinct at the level of the specified action, but no calibrated
or empirically distinct prediction has been demonstrated. The strongest
current contribution is therefore the model-specific mathematical result,
not a new fundamental theory claim.
