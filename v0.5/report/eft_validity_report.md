# EFT validity report

## Coefficients and derivative scales

For the frozen homogeneous continuum benchmark, the quadratic action is

```math
L_k=\frac12(1-2\eta_s k^2)\dot Q^2-\frac12 k^2Q^2-\eta_t\ddot Q^2,
\qquad
\eta_s=m_0n_0A\frac{\kappa^2}{D_0^2},\quad
\eta_t=m_0n_0B\frac{\kappa^2}{D_0^2}.
```

Both eta coefficients have dimensions of inverse mass squared in units
`c=ħ=1`. The locations where the quadratic corrections become order one
are

```math
k_s=(2|\eta_s|)^{-1/2},\qquad
\omega_t=(2|\eta_t|)^{-1/2},
```

when the corresponding coefficient is nonzero. `k_s` is the zero of the
spatially modified kinetic coefficient for `eta_s>0`. `omega_t` is the
zero-momentum scale of the extra temporal root for `eta_t>0`; for
`eta_t<0`, the corresponding high-frequency root is tachyonic in this
truncated model. These are derived scales, not independently established
cutoffs.

For a proposed EFT cutoff `Lambda`, a necessary condition is

```math
|\eta_s|\Lambda^2\ll1,\qquad |\eta_t|\Lambda^2\ll1,
```

with the applicable spatial and temporal frequencies below `Lambda`. If
`eta_t>0`, hiding the extra root in an EFT requires an independently
justified hierarchy `Lambda << omega_t`; choosing such a cutoff solely to
exclude the root would not establish consistency. A positive `eta_s` also
requires momenta below `k_s` to keep the low-energy kinetic coefficient
positive.

## Order reduction and limits

At leading order the scalar obeys `pi_ddot=laplacian(pi)`. If the two
smallness inequalities hold, this leading equation may be inserted only in
terms already proportional to eta. The light branch then has

```math
\omega^2=k^2+2(\eta_s+\eta_t)k^4+O(k^6).
```

This perturbative order reduction removes solutions at the derivative scale
from the truncated low-energy equations. It does not prove that the
unreduced model is healthy, that omitted operators are smaller, or that the
expansion is radiatively stable. The higher-order operator basis, matching
coefficients, and UV completion are unspecified. The continuum action itself
also needs a justified coarse-graining scale between worldline spacing and
the resolved field wavelengths.

The sign and value of `A`, `B`, `n0`, `kappa`, and the relevant source
prescription are not calibrated. There is no strong-coupling estimate,
microscopic probe radius, or environmental correlation length from which to
derive a cutoff. No parameter hierarchy places `omega_t` above a model-based
cutoff. No valid EFT window is therefore demonstrated.

**Classification: possible EFT regime, hierarchy unestablished.** The
inequalities define a conditional window for perturbative use of the light
branch, but the model supplies no physical cutoff or evidence that higher
operators are suppressed there. This conclusion applies only to the
quadratic frozen-continuum benchmark; it is not an EFT assessment of a
finite worldline collection or the unreduced gravitational system.
