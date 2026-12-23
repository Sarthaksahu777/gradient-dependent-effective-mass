# Independent Einstein-static verification

Let `rho_d=calM/a0^3`, set `N=1`, `a=a0`, and `adot=dotN=0`. Then the
environmental scalar has

```math
\rho_\psi=\frac{\kappa^2}{2}+V_0,\qquad
p_\psi=\frac{\kappa^2}{2}-V_0.
```

The probe dust has pressure zero. The lapse Euler equation from the exact
homogeneous action is

```math
3M_{Pl}^2a_0-a_0^3\left(\frac{\kappa^2}{2}+V_0\right)-\mathcal M=0,
```

or `3M_Pl^2/a0^2=rho_psi+rho_d`. The scale-factor Euler equation at the
static point is

```math
3M_{Pl}^2+3a_0^2\left(\frac{\kappa^2}{2}-V_0\right)=0,
```

or `M_Pl^2/a0^2=V0-kappa^2/2`. Combining the two equations gives

```math
V_0=\kappa^2+\frac{\rho_d}{2},\qquad
\frac{M_{Pl}^2}{a_0^2}=\frac{\kappa^2+\rho_d}{2}.
```

These agree with the closed-FLRW Einstein equations
`H^2+a^-2=rho_tot/(3M_Pl^2)` and
`addot/a=-(rho_tot+3p_tot)/(6M_Pl^2)`. The scalar equation is
`Box psi-V'=0`; for `H=0`, `N=1`, and constant `V0`, it is satisfied.
The comoving dust current is conserved and its worldlines are geodesic
because `Fbar=1` is constant. Also `Z=kappa^2>0`,
`rho_E=3kappa^2/2+rho_d/2>=0`, `D0=rho_*+rho_E>0`, and `Fbar=1`.

The model restrictions are `M_Pl>0`, `kappa>0`, `rho_d>=0`,
`rho_*>0`, `a0>0`, and the units/domain in
`unitary_gauge_homogeneous_action.md`. The higher-derivative coefficient
does not enter these static background equations because `dotN=0`.
