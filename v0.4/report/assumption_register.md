# Assumption register

| ID | Assumption | Where used | Consequence / unresolved issue |
|---|---|---|---|
| A1 | Signature `(-,+,+,+)`, `c=1` unless restored explicitly | Covariant formulas and toy | With `u.u=-1`, h is the spatial projector. Other conventions change signs/factors. |
| A2 | q dimensionless and coordinates have length dimension (`x^0=ct`) | Dimensional audit | A and B have length squared; α, β dimensionless if ell_s and c tau_t are lengths. |
| A3 | `rho_*>0`, `rho_E>=0`, and enough smoothness | Log prescription | Generic stress tensors and scalar potentials need not obey this domain. No clipping rule is part of the theory. |
| A4 | `F>0` along every worldline | Particle action/effective metric | Needed for positive effective mass and nondegenerate conformal metric. If A/B can be negative, this is a field-dependent restriction. |
| A5 | u is a selected unit timelike environmental flow | Original prescription | Covariant under coordinate changes, but different physical choices of flow change F. |
| A6 | v0.3 profile code uses fixed coordinate-time rest frame and abstract q | Numerical suite | It does not compute Tuu or dynamically vary u. |
| A7 | Canonical scalar has timelike gradient `Z>0` | Complete example | Defines u as normalized scalar flow. Fails when gradient becomes null/spacelike/zero. |
| A8 | Scalar potential chosen so rho remains in log domain | Example backgrounds | For the perturbation example V=0 and kappa nonzero, so rho0>0. |
| A9 | Particle self-stress excluded from T_env | Point and continuum probes | Necessary to avoid undefined products of worldline distributions. A microscopic same-species model needs finite-size/renormalized treatment. |
| A10 | Gravity decoupled (`M_Pl -> infinity`) for the Fourier stability toy | Quadratic dispersion | This isolates the scalar/probe sector; it does not establish coupled-GR stability. |
| A11 | Uniform static probe-line density is a continuum coarse-graining | Time-dependent toy | Its fluctuations decouple from scalar at quadratic order because F-1 starts at second order about the selected background. |
| A12 | The point worldline and continuum model use the original derivative factor | Action variation | Full EOM are distributional for point particles; a finite-size regulator can change the UV and constraint structure. |
| A13 | Coefficients in the displayed EFT estimate are illustrative symbols, not measured values | Phenomenology/EFT | No experimental sensitivity or bound is inferred. |
| A14 | Literature search is a targeted primary-source search, not proof of exhaustive priority | Novelty | Exact Tuu-log prescription remains unverified rather than claimed first. |

## Implicit v0.3 assumptions made explicit

The previous code's use of spatial Euclidean gradients and a separate time
derivative is equivalent to the covariant split only in the chosen inertial
rest frame. The profiles are smooth and external. Their q values are not
derived from a specified stress tensor. In the original theory request, u was
not selected for multi-component or anisotropic environments. These are
model-defining choices, not harmless numerical details.
