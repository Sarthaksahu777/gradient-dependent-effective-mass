# Reduced phase-space count

## Inhomogeneous scalar harmonics (`l>=2`)

Assume `M_Pl>0`, `kappa>0`, `rho_d>0`, and `B!=0`. After removing the
elementary second-class pairs for the Ostrogradsky multiplier and the dust
current normalization, the nontrivial phase space has seven canonical
pairs:
`(pi,p_pi),(Q,p_Q),(alpha,p_alpha),(zeta,p_zeta),(chi,p_chi),`
`(theta,p_theta),(v,p_v)`, hence dimension 14. The six nontrivial
constraints in `constraint_algebra.md` have rank-four Poisson matrix:
two independent first-class constraints and two second-class pairs. Thus

```math
\dim\Gamma_{red}=14-2(2)-4=6,
```

or three physical scalar degrees of freedom. The uncoupled canonical scalar
GR plus irrotational dust baseline has two scalar degrees of freedom (one
environmental scalar and one dust scalar). The nonzero-B system therefore
has one additional scalar degree of freedom.

The spatial scalar gauge in the v0.5 ansatz has already removed the scalar
spatial shear. Its momentum constraint remains in the Dirac algorithm. The
remaining first-class pair is the time-reparametrization chain. If one
restores the shear variable, the spatial gauge condition and spatial
momentum constraint form the corresponding gauge pair; the physical count
is unchanged for `l>=2`.

## Exceptional harmonics and parameter limits

- `l=1`: `d=e`, and the displayed constraint matrix loses rank. The scalar
  harmonic is tied to a residual conformal-Killing coordinate transformation
  in the spatially gauge-fixed metric. Restore the shear variable before
  counting this mode; the generic `l>=2` count does not apply.
- `l=0`: `s=0`; scalar shift/current-gradient constraints vanish. Use the
  exact homogeneous unitary-gauge count, which gives two degrees for B
  nonzero and one at B=0.
- `rho_d=0` or `mathcalM=0`: the GDEM probe coefficient vanishes; the
  temporal extra mode is absent in this action.
- `B=0`: the acceleration Hessian rank changes and Q becomes auxiliary;
  the canonical-scalar plus dust baseline has two inhomogeneous scalar
  degrees of freedom.
- `A` changes the spatial Hamiltonian but not the constraint rank. `B`
  changes the rank at zero and the sign of the additional kinetic term.

The count establishes survival of an additional mode for generic l>=2 in
the specified quadratic completion. It does not by itself establish a
healthy EFT or stability of every harmonic.
