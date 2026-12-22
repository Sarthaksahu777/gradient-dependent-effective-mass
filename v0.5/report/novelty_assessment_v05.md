# Novelty assessment v0.5

This is a focused comparison with primary-source constructions. It is not an
exhaustive priority search. Finding no exact string match for the full
GDEM expression is not evidence of priority.

## Component-by-component classification

| GDEM component | Classification | Basis |
|---|---|---|
| `S_p=-m0 integral F ds` | Established prior art / mathematical reformulation | For `F>0`, it is a variable scalar mass and is equivalent for that particle sector to a conformal metric `g_tilde=F^2g`. |
| Derivative-dependent conformal matter factor | Established prior art | Noller studies conformal factors depending on scalar derivatives, including the kinetic invariant `X`; this establishes the broad class, not the exact GDEM construction. |
| `rho_E=T^env_{mu nu}u^mu u^nu` | Specialized source definition; unresolved | It selects an observer-dependent rest-frame energy density. Its value depends on which environmental stress tensor and flow are meant. The targeted sources reviewed do not establish this exact use in a point-particle conformal factor. |
| `q=ln(1+rho_E/rho_*)` | Specialized parameterization | A logarithm and density scale define a nonlinear map. No distinct observable follows from the map alone without calibrated parameters and a specified environment. |
| `G_s=h^{mu nu}q_mu q_nu` and `G_t=(u^mu q_mu)^2` | Established invariant decomposition / specialized coefficients | The 1+3 split of a scalar gradient relative to a timelike flow is standard. In particular `G_s=grad(q)^2+(u.grad q)^2`; separate A and B weights encode a chosen anisotropic response relative to the environment flow. |
| Independent A and B in F | Specialized parameterization | It is a model choice within derivative-dependent matter coupling; no independent measurement or symmetry principle fixing the coefficients is supplied. |
| Scalar-fluid gradient interactions | Related prior art | Scalar-fluid actions include couplings built from fluid currents and scalar gradients. Their operator is not the GDEM logarithmic rest-density gradient in a variable conformal mass. |
| Stress-energy couplings | Related prior art | Direct scalar/vector couplings to stress-energy are established, with distinct action constructions and self-interaction issues. This does not establish GDEM's exact composite. |
| Continuum temporal Hessian for B nonzero | Demonstrated pathology in one completion | The frozen-density, fixed-metric continuum model has a nonzero acceleration Hessian and unbounded Ostrogradsky Hamiltonian. The finite discrete system and full gravity completion require separate analyses. |
| Exact combination of Tuu, logarithm, gradient and split | Potentially distinct extension; unresolved | The reviewed primary works establish close ingredients and neighboring classes, but no exact match was established. The search is not exhaustive and cannot support a priority claim. |

## Primary-source construction checks

- Noller, *Derivative Chameleons* (2012), explicitly makes a conformal
  matter factor depend on the scalar and derivative invariants such as
  `partial phi partial phi`. This is direct prior art for the broad
  derivative-dependent conformal class, while its source is not the GDEM
  `Tuu` logarithm.
- Zumalacárregui and García-Bellido (2014) classify effective matter metrics
  by conformal, disformal, and extended-disformal tensor structure and
  discuss derivative order and hidden constraints. GDEM's point metric
  `F^2g` is conformal at the particle-action level.
- Koivisto, Saridakis, and Tamanini (2015) formulate scalar-fluid actions and
  derive perturbations for algebraic and derivative interactions. Dutta,
  Khyllep, and Tamanini (2018) use an interaction involving the scalar
  derivative contracted with the dark-matter four-velocity. Neither is the
  GDEM composite rest-density-gradient operator.
- Jiménez, Cembranos, and Sánchez Velázquez (2018) construct scalar/vector
  couplings to stress-energy through an iterative action prescription and
  discuss matter interactions. This is a neighboring stress-coupling family,
  not a direct derivation of GDEM.
- Deffayet and García-Saenz (2020), and Ikeda, Takahashi, and Kobayashi
  (2023), analyze how matter coupling and higher-derivative transformations
  affect degeneracy in their specified scalar-tensor models. Their results
  motivate a full constraint analysis but cannot decide the GDEM mode count.

Detailed citations and the stated construction/difference for every entry
are in `updated_literature_matrix.csv` and `updated_references.bib`.

## Assessment

The particle kinematics are not a new force class relative to variable-mass
or conformal mechanics. The exact composite density map remains a candidate
specialized extension, not a supported novelty claim. The appropriate next
step is to define its environment and derive a complete, stable, measurable
completion before making a priority or paper-level novelty claim.
