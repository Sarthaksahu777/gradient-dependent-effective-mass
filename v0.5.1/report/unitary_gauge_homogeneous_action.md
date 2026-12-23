# Exact homogeneous unitary-gauge action

## Reduction from the covariant action

Use the closed FLRW metric `ds^2=-N^2dt^2+a^2 dOmega_3^2` and the scalar-clock
gauge `psi=kappa t`, with `N>0`, `a>0`, and `kappa>0`. The unit three-sphere
volume is absorbed into the minisuperspace normalization used in v0.5.
The canonical environmental scalar has

```math
Z=\frac{\kappa^2}{N^2},\quad
u^0=\frac1N,\quad
\rho_E=V_0+\frac{\kappa^2}{2N^2},\quad
D(N)=\rho_*+V_0+\frac{\kappa^2}{2N^2}.
```

Because `q=ln(1+rho_E/rho_*)`,

```math
\dot q=\frac{\dot\rho_E}{D(N)}
=-\frac{\kappa^2\dot N}{N^3D(N)},\qquad
u^\mu\nabla_\mu q=\frac{\dot q}{N}
=-\frac{\kappa^2\dot N}{N^4D(N)}.
```

Homogeneity makes `h^{mu nu}q_mu q_nu=0`; therefore A contributes nothing
to this minisuperspace sector. For the comoving current,
`cal J^i=0` and `cal J^0=a^3 sqrt(gamma) n`; its spatial integral is the
fixed particle number `N_probe`. Hence `cal N=N cal J^0` and the mass term
integrates to `-m0 N_probe integral N F dt`. The current-potential term
`integral cal J^0 dot(ell) dt` is a boundary term once current conservation
fixes `N_probe`, so it does not add a homogeneous degree of freedom. With
`calM=m0 N_probe`, the resulting probe action is `-calM integral N F dt`.
Thus

```math
F=1+\frac{B\kappa^4\dot N^2}{D(N)^2N^8},\qquad
L_{probe}=-\mathcal M N-
\frac{\mathcal M B\kappa^4}{D(N)^2N^7}\dot N^2.
```

The Einstein-Hilbert term on a unit-curvature 3-sphere is
`-3M_Pl^2 a adot^2/N+3M_Pl^2Na`. The canonical scalar gives
`a^3(kappa^2/(2N)-NV0)`. Combining these terms gives exactly

```math
L_{ug}=-\frac{3M_{Pl}^2a\dot a^2}{N}+3M_{Pl}^2Na
+a^3\left(\frac{\kappa^2}{2N}-NV_0\right)-\mathcal MN
-\frac{\mathcal M B\kappa^4}{D(N)^2N^7}\dot N^2.
```

Every term follows from the original action after imposing homogeneity and
the scalar-clock gauge. The environmental density excludes the probe
stress, as in v0.5.

## Domain and units

Use `c=\hbar=1`: `[a]=mass^-1`, `[M_Pl]=[m0]=mass`,
`[psi]=mass`, `[kappa]=mass^2`, `[V0]=[rho_*]=[rho_d]=mass^4`,
`[A]=[B]=mass^-2`, and `[N]=1`. `calM` has mass dimension one. Require
`rho_*>0`, `N>0`, `kappa>0`, `D(N)>0`, `rho_E(N)>=0`, `M_Pl>0`,
`calM>=0`, and `F>0`. For `B>=0`, F is positive. For `B<0`, the allowed
velocities obey
`|B| kappa^4 dotN^2 < D(N)^2 N^8`.
