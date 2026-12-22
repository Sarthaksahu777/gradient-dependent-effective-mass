# EFT and validity assessment

## Scales in the frozen continuum expansion

For the homogeneous frozen-continuum benchmark,

```math
L_k=\frac12(1-2\eta_s k^2)\dot Q^2-\frac12k^2Q^2-\eta_t\ddot Q^2,
```
```math
\eta_s=\rho_dA\frac{\kappa^2}{D_0^2},\qquad
\eta_t=\rho_dB\frac{\kappa^2}{D_0^2},
```

with `a^0=1`; both coefficients have dimension mass^-2. The derivative
scales are

```math
k_s=(2|\eta_s|)^{-1/2},\qquad
\omega_t=(2|\eta_t|)^{-1/2}.
```

For a proposed EFT cutoff `Lambda`, the displayed quadratic truncation
requires `|eta_s| Lambda^2 << 1` and `|eta_t| Lambda^2 << 1`, with spatial
wave numbers and temporal frequencies below `Lambda`. These inequalities
are necessary conditions, not a derivation of `Lambda`.

For `eta_s>0`, the fixed-background kinetic factor changes sign at `k_s`;
therefore a valid low-energy treatment would need `Lambda<<k_s`. For
`eta_t>0`, the unreduced frozen action has a high-frequency oscillatory
extra root near `omega_t`; for `eta_t<0`, the corresponding root is
tachyonic in that truncated benchmark. These statements do not replace the
full ES normal-mode results in `04_reduced_normal_mode_analysis.md`.

When both corrections are perturbative, leading order reduction gives the
light branch
`omega^2=k^2+2(eta_s+eta_t)k^4+O(k^6)`. This removes the high-frequency
solution from the order-reduced equations. It does not show that the
unreduced theory is healthy or that omitted operators are smaller.

## Continuum versus finite worldlines

**Finite worldline system.** The source is a sum of worldline distributions,
not a smooth density. There is no translation-invariant continuum
dispersion relation for a finite generic arrangement. Evaluating
`pi_ddot` at a point and squaring it is not a bounded functional on the
usual finite-energy Sobolev space for a 3+1-dimensional canonical scalar.
A finite-size body profile, source regularization, or microscopic UV theory
is needed to define that coupling robustly. A body radius `R` would give a
form-factor expansion for `kR<<1`, but a spatial profile does not by itself
remove the temporal derivative dependence. Internal structure and binding
stress change the action and its constraints.

**Continuum dust system.** A mean spacing `ell_sep~n_0^-1/3` exists only
after specifying a number density. A single-stream fluid approximation
requires resolved wavelengths larger than that spacing, roughly
`k<<n_0^(1/3)`, and a coarse-graining scale below the environmental profile
scale. If a body radius is relevant, point-body behavior also requires
`kR<<1`. A usable continuum window therefore needs a nonempty interval
between the microscopic spacing/body scales and the resolved environmental
scale. The repository supplies no `n_0`, body radius, or such hierarchy.

## Cutoff, higher operators, strong coupling, and UV assumptions

The coefficients `A,B` are uncalibrated. The action does not specify a
physical cutoff, a microscopic probe spacing, finite-size response, the
complete higher-order operator basis, matching coefficients, radiative
stability, a strong-coupling scale, or a UV completion. No hierarchy places
the extra mode above a separately justified cutoff. A cutoff selected only
to exclude that mode would be circular.

In the full gravitational ES completion, the extra mode is not generally
located exactly at `omega_t`; its roots follow the coupled six-dimensional
matrix. The small-`|B|` scan shows a branch that moves to large frequency
with scale `|B|^-1/2`, but does not identify where it lies relative to any
physical EFT cutoff.

## Separate conclusions

- **Finite worldlines:** the quadratic point-source coupling needs a
  microscopic regularization; no mode spectrum or EFT cutoff is established.
- **Continuum:** a conditional order-reduced low-energy description can be
  written if the two smallness inequalities and a valid coarse-graining
  window hold. None of the needed physical scales is supplied, so no EFT
  regime is demonstrated.
- **Spatial-only branch:** `A>0` additionally needs a justified cutoff below
  `k_s`; the present theory provides none. `A<0` avoids that particular sign
  crossing but does not establish full stability.

The extra temporal mode is therefore neither proven inside nor outside an
EFT regime. The EFT assessment is **unresolved because the matching scale is
not specified**, not because numerical roots fail to converge.
