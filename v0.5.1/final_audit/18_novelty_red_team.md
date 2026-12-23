# Novelty red-team assessment

## What the literature establishes

The general building blocks are not new: observer-measured rest-frame energy,
scalar-dependent matter metrics, derivative conformal factors, scalar-fluid
derivative interactions, and Hamiltonian tests of constraint degeneracy all
have substantial prior art. Bekenstein's metric relation, Noller's
derivative-dependent conformal coupling, and the effective-metric treatment
of Zumalacárregui and García-Bellido make a broad “new conformal coupling”
claim untenable. Scalar-fluid action constructions and EMT-coupled scalar
models further narrow that claim.

Drobczyk (2025) is a close source-level neighbor: it forms a scalar X from
the matter stress tensor and a Landau-frame velocity and makes a scalar
potential depend on X. GDEM's proposed completion instead takes a scalar
gradient of log(1+X/rho_*) and separates it into spatial and flow-parallel
quadratic terms in a point-particle mass factor. That operator distinction
is real, but it does not establish priority, physical viability, or an
independent observable prediction. De Vicente (2026) treats a homogeneous
scalar control of material standards and the physical metric; it is relevant
to variable mass and conformal language but does not use local stress-derived
density gradients.

## Component-by-component classification

| Component | Classification | Red-team finding |
|---|---|---|
| `m_eff=m0 F` and force from gradients of `F` | Established prior art | Standard variable-mass point-particle mechanics. |
| `g_tilde=F^2 g` | Mathematical reformulation | Exact particle-action equality when `F>0`; says nothing by itself about equivalent gravitational field theories. |
| `rho_E=T_env uu` | Established scalar observable, specialized source prescription | Observer energy density is standard. Selecting a unique environmental tensor and velocity in mixtures remains model-dependent. |
| `q=ln(1+rho_E/rho_*)` | Specialized construction | Smooth only for `rho_E/rho_*>-1`; no symmetry, microphysical matching, or empirical selection of this map is shown. |
| `G_s` and `G_t` as separate gradient squares | Potentially distinct extension | The 1+3 split is standard; independent A and B weights define a chosen operator basis. No demonstrated measurement distinguishes it. |
| Complete canonical-scalar plus irrotational-dust ES action | Specialized construction | A precise completion and background are required for the count. It is not the original prescribed-background particle model. |
| Three scalar modes for nonzero B | Potentially distinct model-specific result | Independent symbolic and numerical audits support it on the stated generic branch. This is the strongest technical contribution, subject to the finite-background and perturbative scope. |
| Exact sequence `T_env uu -> log -> projected gradient squares -> F` | Unresolved priority | Not located in the bounded targeted search. That finding is not proof of originality. |
| A new fundamental theory, new universal force, or observational discovery | Unsupported | No source prescription for general environments, calibration, cutoff, data fit, or unique tested prediction is supplied. |

## Defensible novelty sentence

The defensible claim is that the work gives a model-specific canonical
constraint and stability analysis for one explicitly defined scalar-plus-
irrotational-dust completion whose temporal composite-density-gradient
coupling changes the generic scalar phase-space count from the uncoupled
baseline on a closed Einstein-static background. The audit independently
reproduces that result. It should be presented as a specialized theoretical
and negative-result contribution, not as priority for the broad GDEM idea or
as a new fundamental theory.

The bounded targeted source set and bibliographic corrections are recorded
in `17_literature_verification.csv`. Searches used the exact composite
sequence and near-neighbor operator families through 23 December 2026.
An exact-text nonmatch has no priority force. Broader expert literature
review may still change the novelty assessment.
