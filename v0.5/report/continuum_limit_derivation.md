# Continuum limit derivation

Let each probe worldline carry the same conserved number. Its distributional
number current is

```math
J_N^mu(x)=\sum_a\int ds_a U_a^mu(s_a)delta_g^{(4)}(x,z_a(s_a)).
```

For worldlines without endpoints in the domain,
`nabla_mu J_N^mu=0` distributionally. If the worldline ensemble converges to
a single-stream congruence `J_N^mu=n U^mu`, with `U.U=-1`, then n is the
**proper number density** and

```math
\sum_a\int ds_a F(z_a)\longrightarrow
\int d^4x\sqrt{-g}\,n(x)F(x).
```

The transition requires weak convergence of the empirical worldline measure
on scales larger than the mean interparticle spacing and smaller than the
resolved q-gradient wavelength, with a smooth F and no unresolved caustics.
For finite N, the source remains a sum of delta distributions. If multiple
streams cross, use a sum `sum_s n_s U_s^mu` or a kinetic distribution; a
single nU does not describe it.

The probe velocity U is a property of the probe current. It is not the
environmental u used in `rho_E=T_env uu`. They happen to agree on the chosen
homogeneous comoving background, but need not agree off background.

In a coordinate chart, the vector density `cal J^mu=sqrt(-g)nU^mu` obeys
`partial_mu cal J^mu=0`. Its time component is coordinate number density per
coordinate volume, while n is proper density. Confusing these introduces
scale-factor and lapse errors.

## Irrotational dust action

For an explicit dynamical continuum example, use a vector-density current
`cal J^mu` and velocity potential ell:

```math
S_{dust,GDEM}=-m0\int d^4x\,\mathcal N F
+\int d^4x\,cal J^mu partial_mu ell,
\qquad \mathcal N=\sqrt{-g_{mu nu}cal J^mu cal J^nu}=\sqrt{-g}n.
```

Variation of ell gives `partial_mu cal J^mu=0`. Variation of cal J supplies
the irrotational dust flow equation with variable mass m0F. At fixed metric
and environment, `delta calN=-U_mu delta calJ^mu`, so its current equation is
`partial_mu ell + m0 F U_mu=0`. Variation of ell gives current conservation.
This action
describes one potential-flow dust component, not arbitrary vortical or
multi-stream matter. It provides a concrete fluid action for the v0.5
background and variation calculations.
