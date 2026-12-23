# Claims and scientific language audit

## Established within the stated calculation

- The point-particle action `-m0 integral F ds` has the action-level
  conformal representation in `F^2 g` on the regular domain `F>0`.
- In the specified closed Einstein-static (ES) quadratic completion, the
  generic `B != 0`, `l >= 2`, positive-probe-density branch has six
  independent nontrivial constraints. Their Poisson matrix has rank four;
  two independent first-class generators remain and two independent clock
  conditions fix them. After the two elementary second-class pairs are
  eliminated, the reduced phase space has dimension six, or three scalar
  canonical pairs.
- The independently reconstructed reduced six-dimensional evolution matrix
  has the displayed characteristic polynomial; direct matrix roots agree
  with polynomial roots on the declared grid to the reported numerical
  tolerances.
- The `B=0` branch needs a different canonical chart and has a different
  generic count. For the specified branch, positive A crosses a kinetic-sign
  boundary, while the ES baseline already has a growing mode.

## Conditional and unresolved claims

- The phrase “the temporal coupling introduces an additional scalar degree
  of freedom” is acceptable only as shorthand for a comparison with the
  uncoupled ES scalar-plus-irrotational-dust baseline, for nonzero B and on
  the generic `l>=2`, positive-density, `kappa>0` branch where the listed
  constraint gradients and gauge matrix are nonsingular. It is not a claim
  about the original particle action alone, arbitrary environmental matter,
  the homogeneous `l=0` sector, the exceptional `l=1` harmonic, `B=0`, zero
  probe density, or singular constraint surfaces.
- The additional canonical pair is associated with the temporal derivative
  term in this completion. Calling it a universal GDEM prediction would
  exceed the action and background tested.
- Conservation is established as an on-shell diffeomorphism/Noether identity
  for the specified action, with the total stress tensor conserved. The
  reports do not show a general distributional solution for arbitrary
  worldline collections or a finite-size prescription that resolves all
  coincident-source products.
- No cutoff, strong-coupling scale, matching to microphysics, or observational
  bounds for A and B is established. The EFT condition stated in the report
  is necessary, not a derived validity window.
- No universal gradient-instability or healthy-branch statement follows
  from a finite set of closed harmonics. There is no controlled continuum
  limit or physical harmonic cutoff.
- The `8.2e-11` figure is a max error normalized with `max(1,|root|)`;
  actual relative normalization yields `9.07e-11`. Label the denominator.
- The old closure bibliography title for Drobczyk is not the published
  title. Cite the title verified in `17_literature_verification.csv`.

## Terminology corrections

| Term | Safe usage |
|---|---|
| Effective mass | Define `m_eff=m0 F` for the particle action. It is an action coefficient, not automatically a locally measured inertial mass in every frame. |
| Inertial mass | Do not equate with `m0 F` without deriving the operational response and specifying the metric/frame. |
| Variable mass | Appropriate for the point action; state the prescribed or dynamical source for F. |
| Conformal metric | `g_tilde=F^2g` is the metric rewrite of the point-particle action for F positive. Do not infer full-theory equivalence. |
| Ghost | Prefer “negative-energy canonical direction” or “ghost-like quadratic mode” for the unbounded reduced Hamiltonian. Do not claim an Ostrogradsky ghost without establishing the relevant higher-derivative nondegenerate theorem and regime. |
| Tachyonic instability | Use only for a real positive growth exponent or negative effective mass-squared in a specified normal mode; separate from energy-sign diagnosis. |
| Gradient instability | Requires a controlled high-wavenumber/continuum sign test; the finite closed-harmonic scan does not establish a universal one. |
| Ostrogradsky instability | The model has a higher-derivative coordinate in the canonical treatment, but a mode count alone does not prove a specific Ostrogradsky theorem. State the explicit unconstrained Hamiltonian direction and scope. |
| Degeneracy | Use for a singular kinetic/constraint structure with a demonstrated constraint removing a mode. Here the audit finds a different nonzero-B constraint structure; do not call it DHOST degeneracy. |
| EFT regime | Name a cutoff and control parameters if known. Here only a necessary small-coupling condition is stated; do not claim a validated EFT band. |
| New theoretical contribution | Qualify as a model-specific canonical analysis and stability result. The broad coupling family and its physical predictions are not established as novel. |

The claim wording matrix is `20_corrected_claims_matrix.csv`.
