# Spatial-only branch: `A!=0`, `B=0`

## Derivation without the nonzero-B chart

Start from the complete quadratic action and set `B=0` before defining the
Ostrogradsky momentum. There is no `dot Q` or `dot alpha` term. Before
clock-gauge reduction, the added primary relations are `p_Q=0` and
`p_alpha=0`; `Q` is auxiliary. The shift and current remain auxiliary with
primary constraints `p_chi=p_v=0` (and the elementary dust-current pair as
in the full reduction). Their preservation gives the same spatial momentum
and current equations `C_chi=0`, `C_v=0` displayed in
`02_constraint_and_gauge_audit.md`. Preservation of `p_Q` gives

```math
C_Q=p_\pi-a^3[Q+\kappa(3\zeta-\alpha)]
+2g_s s(Q-\kappa\alpha)=0.
```

Preservation of `p_alpha` gives the lapse equation

```math
C_\alpha=mp_\theta+a^3\kappa Q-a^3\kappa^2\alpha
+\left(\frac32a^3\kappa^2+3a^3V_0-3M_{Pl}^2a-2M_{Pl}^2a^3s\right)\zeta
-2g_s s\kappa(Q-\kappa\alpha)=0.
```

After the scalar-clock gauge and ES background substitutions this reduces
to `2V alpha+W zeta+m p_theta=0`. Therefore the spatial-only term creates
no extra temporal canonical pair.

In the scalar-clock gauge, solve the current and shift constraints as in
the nonzero-B derivation. The remaining lapse Hamiltonian dependence is

```math
H_\alpha=V\alpha^2+(W\zeta+mp_\theta)\alpha,
```
```math
V=-\frac{a^3\kappa^2}{2}+g_s\kappa^2s
=-\frac{a^3\kappa^2}{2}(1-2\eta_s s),\qquad
\eta_s=\frac{\rho_d A\kappa^2}{D_0^2}.
```

The gauge-reduced lapse has primary constraint `p_alpha=0`; for `V!=0`,
preservation gives the secondary
`C_alpha=2V alpha+W zeta+m p_theta=0`. Since
`{p_alpha,C_alpha}=-2V`, this is a second-class pair and
`alpha=-(W zeta+m p_theta)/(2V)`. The reduced Hamiltonian is

```math
H_{sp}=K_pp_\zeta^2+bp_\zeta\theta+c\theta^2+U\zeta^2
-\frac{(mp_\theta+W\zeta)^2}{4V}.
```

It has two canonical pairs and two scalar degrees of freedom. This derives
the B=0 theory from the original quadratic action; it does not substitute
zero into the singular `p_alpha^2/g_t` expression.

At `V=0`, equivalently `1-2 eta_s s=0`, the lapse equation no longer solves
for `alpha`. The secondary becomes a constraint independent of `alpha`, so
the above elimination and generic count are singular exactly on that
harmonic surface. The isolated surface requires a separate consistency
analysis and is marked as degenerate in the CSV generator.

## Kinetic sign and spatial scale

With the metric held fixed, the scalar time-kinetic term in the complete
quadratic action contains

```math
\frac{a^3}{2}(1-2\eta_s s)Q^2.
```

For `A>0`, this coefficient changes sign at

```math
k_s=(2\eta_s)^{-1/2},\qquad s=k^2=k_s^2,
```

and the scalar-harmonic crossing is near
`l_*=-1+sqrt(1+a^2 k_s^2)`. In the lapse-eliminated Hamiltonian, the
coefficient of `p_theta^2` is `-m^2/(4V)`. It is positive for `V<0` and
negative for `V>0`; thus beyond the positive-A crossing the reduced
momentum quadratic form has a wrong-sign direction. This is a structural
high-wave-number problem if the truncated branch is treated as exact. For
`A<0`, `1-2 eta_s s>1` and `V<0`, so this particular sign crossing does not
occur.

For `A>0` and `s<<k_s^2`, the extra higher-time-derivative mode is absent
and the spatial correction is perturbative. This is only a conditional
low-wave-number regime: the Einstein-static baseline still has its own
growing pair, and no physical EFT cutoff is supplied that establishes the
regime. For `A<0`, the spatial kinetic sign remains positive at all `s` in
this quadratic coefficient, but the normal-mode scan still inherits the
baseline ES instability. Neither sign is a complete stability proof.

## Comparison with the uncoupled spectrum

The `B=0` spectrum is computed from the four-dimensional Hamiltonian matrix
of `H_sp`, for each value of `A`. It is not obtained from `H_red` at
`B=0`. At `x=y=1`:

- `A=0,l=2`: `+/-0.80645` and `+/-2.47999 i`; one baseline growing pair.
- `kappa A=-0.1,l=100`: `+/-0.71109` and `+/-6.65593 i`; the growth pair
  remains while the scalar oscillation approaches the spatial-response
  scale.
- `kappa A=+0.1,l=2`: `+/-0.80273` and `+/-2.74769 i`; below the kinetic
  crossing there is still one baseline growing pair and one oscillatory
  pair.
- `kappa A=+0.1,l=10`: `+/-0.70909` and `+/-8.46151`; after the sign
  crossing the sampled branch has a second real growing/decaying pair.

The first unstable pair in these comparisons is inherited from the ES
baseline. The high-l additional real pair for positive A coincides with the
sign change in the spatial kinetic coefficient; it is a GDEM-specific
problem of the spatial-only truncation. The branch therefore avoids the
nonzero-B temporal Ostrogradsky pair, but it does not establish a stable
theory. Its narrowest defensible status is **potentially usable only below
an independently justified spatial cutoff, with stability still
unestablished**.
