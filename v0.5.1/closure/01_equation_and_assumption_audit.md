# Equation and assumption audit

**Audit basis:** the unmodified v0.5.1 reports, v0.5 derivations, source
scripts, and the exact calculations in `canonical_audit.py` and
`mode_scan.py`. The historical directories were not edited. This file keeps
the distinct physical systems separate.

## Starting actions and dependency chain

| Result | Starting action or definition | Assumptions that enter | What follows |
|---|---|---|---|
| Prescribed-background particle law | `S_p=-m0 integral F ds`, `F>0` | Smooth prescribed `F`; metric held fixed in the worldline variation | Variable-mass force law and the conformal representation `gtilde=F^2 g`. No field equation for the environment follows from this action alone. |
| Composite environment | `rho_E=T_env,mu nu u^mu u^nu`, `q=ln(1+rho_E/rho_*)` | A specified environmental stress tensor and a specified normalized timelike flow; `rho_E>=0`, `rho_*>0` | A scalar `q` once the source and frame are defined. For a canonical scalar with `u^mu=-nabla^mu psi/sqrt(Z)`, `rho_E=Z/2+V`. The probe stress is excluded in the audited completion. |
| Gradient invariants | `F=1+A h^mu nu q_mu q_nu+B(u^mu q_mu)^2`, `h^mu nu=g^mu nu+u^mu u^nu` | `u.u=-1`; `A,B` constant in the displayed model | Independent spatial and flow-parallel derivative responses. This is an operator choice, not a stability result. |
| Finite worldline variation | Worldline action with the canonical-scalar definition of `q,u` | Point-supported source and smooth field evaluated on each trajectory | The particle obeys `U^nu nabla_nu U^mu=-(g^mu nu+U^mu U^nu)nabla_nu ln F`. The scalar source is distributional and contains derivatives through the `q,u` dependence. |
| Continuum probe action | `S_d=-m0 integral calN F + integral calJ^mu partial_mu ell` | Single-stream, irrotational dust; weak convergence/coarse graining beyond the particle spacing; no unresolved caustics; probe flow `U^mu` distinct from environmental `u^mu` | A dynamical probe density and velocity sector. It is not the finite worldline action without the stated continuum limit. |
| Closed Einstein-static completion | Einstein-Hilbert + canonical scalar + the continuum current action above | Closed FLRW with `N=1`, `a=a0`, `psi=kappa t`, constant `V0`, positive `rho_*`, `kappa>0`, and the ES equations below | A self-consistent background and the complete harmonic quadratic action in `report/complete_quadratic_scalar_action.md`. |
| Inhomogeneous constraint result | That complete quadratic action, with the v0.5 scalar spatial gauge already chosen | `l>=2`, `M_Pl>0`, `rho_d>0`, `B!=0`, and nonzero `g_t`; linear perturbations | Two first-class and two second-class pairs in the nontrivial constraint set; three reduced scalar degrees of freedom. |
| Normal-mode result | Reduced Hamiltonian in `report/reduced_hamiltonian.md` | Same generic harmonic sector; linearization about the ES solution | A sixth-order characteristic polynomial and six roots. Root type is parameter-dependent. An unbounded Hamiltonian direction alone says nothing about exponential growth. |
| Homogeneous result | Exact scalar-clock-gauge minisuperspace action in `report/unitary_gauge_homogeneous_action.md` | Homogeneous closed FLRW, fixed comoving probe number, `N>0`, `a>0`, `kappa>0` | For nonzero `B` and probe number, the lapse has an independent momentum; for `B=0`, lapse momentum and lapse equation remove that pair. The homogeneous A term vanishes. |

The v0.5 flat-FLRW environmental-dust background, the frozen Minkowski
continuum oscillator, the finite-worldline model, and the ES canonical-scalar
ADM model are different systems. Their equations or spectra cannot be
transferred between them without a derivation.

## Einstein-static relations

The independently varied homogeneous action gives

```math
V_0=\kappa^2+\frac{\rho_d}{2},\qquad
\frac{M_{Pl}^2}{a_0^2}=\frac{\kappa^2+\rho_d}{2},\qquad
\rho_d=m_0n_0.
```

The background environmental density and denominator are
`rho_E0=kappa^2/2+V0=3 kappa^2/2+rho_d/2` and
`D0=rho_*+rho_E0`. The GDEM coefficients are
`g_s=a0^3 rho_d A kappa^2/D0^2` and
`g_t=a0^3 rho_d B kappa^2/D0^2`. Neither coefficient enters the static
background equations because the background gradients of `q` vanish.

The action-level expansion gives the stated quadratic terms independently:
the ADM curvature term follows from
`R^(3)=a^-2 exp(-2 zeta)[6-4 Delta_gamma zeta-2(D_gamma zeta)^2]`;
the scalar terms follow from `a^3 exp(3 zeta)(kappa+Q)^2/(2N)-N a^3
exp(3 zeta)V0`; the current expansion gives the first-order
`delta dot(theta)` symplectic term and the quadratic `m s(v+chi)^2/2` term;
and `q_1=(kappa/D0)(Q-kappa alpha)` yields the separate A and B terms.
The expansion therefore retains the terms needed for the Hessian and
constraint analysis rather than inferring them from a principal block.

## Status labels used throughout closure

- **Established in this specified model:** exact action variation, ES
  relations, generic `l>=2` constraint rank/count, gauge matrix rank, reduced
  Hamiltonian, characteristic polynomial, and computed spectra in the
  stated dimensionless scan.
- **Conditional:** any continuum interpretation; the mode results outside
  the chosen ES background; an EFT interpretation; and predictions that
  require a specified environmental source and values of `A,B,rho_*`.
- **Unresolved:** the `l=1` count in the gauge-fixed ansatz; a physical EFT
  cutoff or UV completion; finite-size worldline regularization; and whether
  the composite source gives an empirically distinct prediction.
- **Not established:** universal ghost freedom, universal instability for
  every sign and parameter, physical validity from a numerical background
  check, or priority of the exact composite-density prescription.

## Audit trail

The algebra and gauge matrix are independently reconstructed in
`canonical_audit.py`; its exact output is `constraint_verification.json`.
The mode calculation and dimensionless scan are in `mode_scan.py`, with
results in `05_mode_spectrum.csv` and `09_baseline_comparison.csv`. No
historical derivation was edited to match these outputs.
