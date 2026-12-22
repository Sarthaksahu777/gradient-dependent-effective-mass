# Self-consistent gravitational background

The v0.4 fixed-Minkowski background has nonzero homogeneous stress and is not
an exact finite-G Einstein solution. A self-consistent example is an
Einstein-static closed FLRW universe with canonical scalar environment and
comoving probe dust.

Use `ds^2=-dt^2+a_0^2 dOmega_3^2`, `psi_bar=kappa t`, and constant V0. The
environmental scalar stress is

```math
rho_psi=kappa^2/2+V0,\qquad p_psi=kappa^2/2-V0.
```

Let the probe proper density be `rho_p=m0 n0`, p_p=0. Since rho_psi and
the scalar flow are constant in this static solution, qbar is constant,
`Fbar=1`, and the probe is comoving/geodesic. The scalar equation is
`Box psi-V'=0`; H=0 and V'=0 satisfy it.

The closed-FLRW Einstein equations are

```math
H^2+\frac{1}{a^2}=\frac{rho_psi+rho_p}{3M_{Pl}^2},
\qquad
\frac{\ddot a}{a}=-\frac{rho_psi+rho_p+3p_psi}{6M_{Pl}^2}.
```

Choosing

```math
V0=kappa^2+rho_p/2,\qquad
a_0^2=\frac{2M_{Pl}^2}{kappa^2+rho_p}
```

gives `rho_tot=3M_Pl^2/a0^2` and `rho_tot+3p_tot=0`. Both Einstein equations
are satisfied exactly. The scalar-gradient domain is `Z=kappa²>0`; the
environment density is `rho_E=3kappa²/2+rho_p/2>=0`; D0>0; and Fbar=1>0.
Probe velocity U and scalar environmental u coincide in this background.

This is an Einstein-static solution and its ordinary long-wavelength
stability is not assumed. It supplies a consistent point at which the GDEM
quadratic kinetic terms can be examined with finite gravitational coupling.
The scalar/environment definition excludes probe stress from T_env.

The numerical output `results/flrw_background.csv` is a separate example:
there the environment is conserved pressureless dust, `rho_env=m_env N_env/a^3`,
and the probe component is also dust. The `run_v05.py` minisuperspace action
is `S_g + S_env,dust + S_probe,dust + S_Lambda`, not the canonical-scalar
action above. Its lapse constraint is checked numerically in
`results/flrw_background_check.json`. It does not supply the perturbation
action used in `adm_quadratic_action.md`.

For this second completion, let `N_env` and `N_probe` be conserved comoving
particle counts and set `D=rho_*+rho_env`. In flat FLRW,

```math
q=\ln(1+rho_{env}/rho_*),\qquad
\dot q_{proper}=-3H\frac{rho_{env}}{D},\qquad
\bar F=1+9B H^2\frac{rho_{env}^2}{D^2}.
```

The homogeneous action, after inserting this `F` but before setting the
lapse to one, is

```math
L=-\frac{C(a)\dot a^2}{N}-N V_{tot}(a),
```

```math
C(a)=3M_{Pl}^2a+
\frac{9B m_0N_{probe}\,rho_{env}^2}{a^2D^2},\qquad
V_{tot}(a)=a^3rho_\Lambda+m_{env}N_{env}+m_0N_{probe}.
```

Variation of the lapse and scale factor gives

```math
\frac{C\dot a^2}{N^2}-V_{tot}=0,
\qquad
2C\ddot a+C'(a)\dot a^2-V'_{tot}(a)=0\quad(N=1).
```

The constraint yields `H^2=V_tot/(C a^2)` and reduces at `B=0` to
`H^2=rho_Lambda/(3M_Pl^2)+(m_env N_env+m_0N_probe)/(3M_Pl^2a^3)`.
The runner integrates the scale-factor equation from data satisfying the
lapse constraint and records its maximum drift. Its illustrative values are
`M_Pl=1`, `B=0.01`, `rho_*=0.5`, `rho_Lambda=0.02`,
`m_env N_env=0.2`, `m_0 N_probe=0.05`, `a(0)=1`, and
`adot(0)=0.2999816343396863`. The maximum absolute residual over `0<=t<=1`
is `1.3452e-12`. The run verifies only the homogeneous equations in this
environmental-dust model, not scalar, vector, or tensor perturbations.
