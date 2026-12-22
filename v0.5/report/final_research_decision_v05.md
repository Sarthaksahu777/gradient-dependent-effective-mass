# Final research decision v0.5

## Answers to the programme questions

1. **Independent quadratic derivation:** Yes. Starting from the canonical
   scalar action and the worldline action, the benchmark gives the v0.4
   quadratic expression and the same `eta_s`, `eta_t`, kinetic coefficient,
   Hamiltonian and dispersion polynomial after coarse graining to a frozen
   homogeneous continuum.
2. **Worldlines versus continuum:** The local `F-1` quadratic operator is
   derived by expanding the original worldline coupling. A finite collection
   has a sum of worldline-supported terms and no translation-invariant bulk
   Fourier oscillator. The oscillator follows only after a stated smooth
   density limit. Its mathematical conditions and regularity limits are in
   `continuum_limit_derivation.md`.
3. **Dynamical probes:** In the fixed-metric, constant-q benchmark, allowing
   the irrotational dust current to fluctuate does not remove the scalar
   quadratic Hessian: density perturbations multiply `F2` at cubic order.
   This is a quadratic-order result for that background, not a proof of
   stability for other environments or finite-size bodies.
4. **Restored gravity:** The exact Einstein-static background and the ADM
   principal higher-derivative term are established. The fixed-metric mode
   count cannot be transferred because lapse velocity enters the principal
   term. The complete constraint-reduced dispersion relation is unresolved.
5. **Constraints/degeneracy:** The ADM principal acceleration Hessian in
   `(pi_ddot, alpha_dot)` has rank one and gives
   `p_alpha+kappa p_Q=0`. No complete secondary-constraint algebra or reduced
   phase-space count has been calculated. This establishes neither a cure
   nor persistence of the extra mode.
6. **EFT:** A perturbative light-branch window is possible if
   `|eta_s|Lambda^2 << 1` and `|eta_t|Lambda^2 << 1`, with a justified
   hierarchy above the probed scales. The model supplies no cutoff, matching,
   suppression, or strong-coupling hierarchy. **Classification: possible
   EFT regime, hierarchy unestablished.**
7. **Variational consistency:** The canonical-scalar point action has a
   well-defined formal first variation on smooth fields in the domain
   `Z>0`, `D>0`, `F>0`; the v0.5 report expands its metric dependence and
   derives the interaction tensor. Diffeomorphism invariance gives total
   on-shell conservation and opposite scalar/probe exchange. A componentwise
   Bianchi expansion, global well-posedness, and a regularized point-source
   solution are not demonstrated.
8. **Distinct predictions:** For prescribed `F`, the trajectory is exactly
   variable-mass/conformal point mechanics. The composite source may produce
   different predictions once an environment and coefficients are fixed,
   but no calibrated or quantitatively distinct observable is established.
9. **Composite-source uncertainty:** A complete prescription must fix the
   environmental stress tensor, its rest frame, self-stress exclusion,
   mixtures and multiple streams, positivity/domain conditions, and the
   scale `rho_*`. For canonical scalar environment this reduces to
   `Z/2+V`; that does not define GDEM for generic matter.
10. **Research format:** The current work is suitable as internal
    development and, after careful scope editing, possibly a mathematical
    note documenting the independent continuum derivation and its failure
    boundary. It is not yet a complete theoretical-physics model paper.

## Separate conclusions by model

| Model | Established result | Conclusion not licensed by this result |
|---|---|---|
| Prescribed-background point particle | Variable-mass/conformal trajectory equation for smooth `F>0`; time-dependent F performs external work. | No backreaction or total-system conservation claim. |
| Finite discrete worldlines | Distributional current, free displacement kinetic terms, and localized scalar quadratic interaction terms follow from the original action. | No bulk Fourier dispersion relation or universal discrete ghost count. Point-source regularity remains a concern. |
| Frozen-density continuum probe, fixed metric | Exact benchmark quadratic action; for `eta_t != 0`, a rank-one acceleration Hessian with unbounded Ostrogradsky Hamiltonian and the derived dispersion polynomial. | Not a universal theorem about every finite-size, dynamical, or gravitational completion. |
| Dynamical probe-fluid completion | On the constant-q fixed-metric background, the scalar Hessian remains in the quadratic scalar block; density coupling to `F2` starts cubic. | Does not establish coupled gravity stability or behavior on inhomogeneous backgrounds. |
| Full gravitational completion | Self-consistent examples exist; the canonical-scalar Einstein-static ADM principal term is degenerate and has a primary momentum relation. | Full constraints, secondary constraints, reduced modes, and stability are unresolved. The separate flat-FLRW dust runner is only a homogeneous background check. |
| EFT interpretation | Derivative scales and necessary smallness conditions are derived. | No physical cutoff or controlled hierarchy is demonstrated. |

## Decision

**D. A problematic completion whose proposed dynamics require substantial
reformulation.** This label is scoped to treating the current derivative
coupling as a fundamental continuum/gravitational theory: the frozen
continuum `B` term produces an unbounded higher-derivative Hamiltonian, and
the gravitational constraint analysis needed to determine whether that
pathology survives is unfinished. The label does not imply that every
possible GDEM completion is unstable. A perturbative EFT use of the light
branch remains possible only after an independent cutoff hierarchy is
specified. The particle-level kinematics remain a valid variable-mass
description, but the proposed composite environmental prescription has not
yet produced a distinct, operationally specified observable.
