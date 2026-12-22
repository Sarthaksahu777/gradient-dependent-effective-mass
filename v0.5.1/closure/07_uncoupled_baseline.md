# Uncoupled Einstein-static baseline: `A=B=0`

## Derivation from the original action

Set the GDEM factor to `F=1` in the full action before introducing the
nonzero-B canonical chart. The resulting model is Einstein-Hilbert gravity,
a canonical scalar, and the same irrotational probe dust current. Its
Einstein-static background obeys

```math
V_0=\kappa^2+\rho_d/2,\qquad
M_{Pl}^2/a^2=(\kappa^2+\rho_d)/2.
```

For `l>=2`, impose the scalar-clock gauge and solve the current and shift
constraints from the full quadratic action. The lapse is auxiliary with
`V=-a^3 kappa^2/2 !=0`. Eliminating it gives the two-pair Hamiltonian

```math
H_{A=B=0}=K_pp_\zeta^2+bp_\zeta\theta+c\theta^2+U\zeta^2
+\frac{(mp_\theta+W\zeta)^2}{2a^3\kappa^2}.
```

The coefficients `Kp,b,c,U,W` are those defined in
`04_reduced_normal_mode_analysis.md`, with `g_s=0`. There is no `p_alpha`
pair. The reduced phase-space dimension is four: one environmental-scalar
mode and one dust mode.

## Linear spectrum

The matrix generator is the `B=0` matrix in `mode_scan.py` with `A=0`.
For the illustrative ES ratios `x=y=1` (so `M_Pl^2=1`, `V0=3/2`) the
sample roots are:

| `l` | `sigma/sqrt(kappa)` | Classification |
|---:|---|---|
| 2 | `+/-0.80645`, `+/-2.47999 i` | One growing/decaying ES pair; one oscillatory pair |
| 10 | `+/-0.71305`, `+/-10.86317 i` | One growing/decaying ES pair; one oscillatory pair |
| 100 | `+/-0.70718`, `+/-100.98515 i` | One growing/decaying ES pair; one oscillatory pair |

These values are dimensionless illustrations, not measurements. The growing
pair is already present at `A=B=0`; it must not be attributed to GDEM. In
this sampled baseline it approaches a finite growth rate as `l` grows,
while the canonical scalar oscillatory frequency grows approximately with
the harmonic wave number.

For `l=0`, the fixed-probe-number homogeneous baseline has one physical
degree of freedom and the historical ES Hessian calculation gives
`omega^2=-(1/a^2+3 kappa^2/(2M_Pl^2))<0`. That independent homogeneous
instability is also baseline physics. The `l=1` count remains outside this
gauge-fixed scalar-harmonic analysis.

The baseline is a deliberately unstable ES solution. It is useful for
subtracting ordinary gravitational/dust instability from GDEM effects; it
is not evidence that an expanding cosmology with other initial data is
unstable.
