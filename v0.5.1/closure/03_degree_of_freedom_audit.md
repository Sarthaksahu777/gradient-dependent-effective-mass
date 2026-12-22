# Degree-of-freedom audit

## Generic inhomogeneous harmonics, `l>=2`

For positive probe density and `B!=0`, eliminate the two elementary
second-class pairs from the nine-pair first-order Ostrogradsky/current
system. Seven canonical pairs remain, so `dim Gamma=14`. The independent
constraint matrix has two first-class constraints and rank four, hence four
second-class constraints (two pairs):

```math
\dim\Gamma_{red}=14-2N_{FC}-N_{SC}=14-2(2)-4=6.
```

This is **three scalar degrees of freedom**. The scalar-clock gauge fixes the
time chain and leaves the canonical pairs `(zeta,p_zeta)`, `(alpha,p_alpha)`,
and `(theta,p_theta)`. The relation `p_Q=-p_alpha/kappa` leaves `p_alpha`
free. Thus the third pair is the temporal GDEM mode; the primary Hessian
relation is not a constraint setting its momentum to zero.

## Comparisons and exceptional cases

| Sector | Generic scalar count | Reason and limitation |
|---|---:|---|
| GR + canonical scalar, no probe dust | 1 | One environmental scalar; lapse and shift constraints remove scalar metric modes. |
| GR + canonical scalar + irrotational probe dust, `rho_d>0` | 2 | Environmental scalar plus one dust scalar. The homogeneous dust number is fixed in the minisuperspace reduction. |
| GDEM completion, `B!=0`, positive probe density, `l>=2` | 3 | The temporal acceleration term gives rank one in `(dot Q,dot alpha)` and the full constraint algebra leaves the `alpha,p_alpha` pair. |
| `A!=0, B=0`, positive probe density, generic `l>=2` | 2 | No lapse or `Q` velocity is present. Away from the singular harmonic `V=0`, the lapse is auxiliary and eliminates algebraically. |
| `A=B=0`, positive probe density, `l>=2` | 2 | Uncoupled scalar plus irrotational dust baseline. |
| Zero probe density | 1 | `g_s=g_t=e=0`; the probe current is absent and the GDEM action contributes no mode. The `B!=0` chart is inapplicable. |
| `l=0` | 1 at `B=0`; 2 at `B!=0` with probe number | Separate homogeneous unitary-gauge count. There is no homogeneous A term and no independent homogeneous dust perturbation in the fixed-number setup. |
| `l=1` | Not assigned here | The scalar spatial gauge retains a conformal-Killing residual. The shear variable must be restored before counting; the generic matrix rank is not applicable. |
| Critical spatial-only surface `V=0` | Not assigned by generic reduction | The lapse equation ceases to solve for `alpha`; the generic auxiliary-pair elimination is singular. |

For the homogeneous baseline, scalar-clock gauge leaves `(a,N)`. At `B=0`,
`p_N=0` and the lapse equation form a second-class pair, leaving one
homogeneous degree of freedom. For nonzero `B` and positive probe number,
the Hessian in `(dot a,dot N)` is invertible and leaves two homogeneous
degrees of freedom. This independent homogeneous calculation agrees with
the gauge-invariant temporal mode found in the inhomogeneous analysis.

The `B=0` limit is a change in Hessian rank. It is not obtained by taking a
limit of `p_alpha^2/g_t` or of the nonzero-B canonical chart. The `A` term
changes the spatially dependent lapse equation but supplies no time
derivative. At `A>0`, `V=0` can occur at one harmonic; the generic count on
that singular surface needs its own constraint treatment.

## What the count establishes

The count is a statement about the stated quadratic ES completion and
generic `l>=2`. It verifies an additional canonical pair for nonzero `B`.
It does not determine whether that pair is inside a physical EFT, whether
its linear roots grow, or whether the full nonlinear theory is well posed.
Those are separate questions addressed in `04_reduced_normal_mode_analysis.md`
and `10_eft_and_validity_assessment.md`.
