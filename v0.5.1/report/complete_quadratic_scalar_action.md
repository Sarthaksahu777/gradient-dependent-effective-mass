# Complete scalar-harmonic quadratic action

## Conventions and harmonic variables

This derivation uses the canonical scalar plus the irrotational probe-dust
current action in v0.5, on the closed Einstein-static background. Write
`M=M_Pl`, `a=a0`, `m=m0`, and normalize real scalar harmonics by
`integral d^3x sqrt(gamma) Y_l^2=1`. The physical background Laplacian obeys

```math
-D^2Y_l=s_lY_l,\qquad s_l=\frac{l(l+2)}{a^2},\qquad R^{(3)}=\frac6{a^2}.
```

For a single harmonic, the v0.5 spatially gauge-fixed fields are

```math
N=1+\alpha_lY_l,\quad N_i=D_i(\chi_lY_l),\quad
h_{ij}=a^2e^{2\zeta_lY_l}\gamma_{ij},\quad
\psi=\kappa t+\pi_lY_l.
```

Set `Q_l=dot(pi_l)`. For the probe current use the vector density and
velocity potential

```math
\mathcal J^0=a^3\sqrt\gamma n_0(1+\delta_lY_l),\quad
\mathcal J^i=a^3\sqrt\gamma n_0 v_lD^iY_l,\quad
\ell=mt+\theta_lY_l.
```

Here `n0` is proper density, `U^mu` is the probe four-velocity, and the
environmental scalar-flow velocity `u^mu` is separate. They coincide only
on the background. `delta_l` is the fractional perturbation of the coordinate
current component `calJ^0`; in the v0.5 spatial gauge the proper-density
contrast is `delta_n,l=delta_l-3 zeta_l` at linear order. Define
`mu=a^3 n0`, `rho_d=mn0`,
`D0=rho_*+V0+kappa^2/2`, and

```math
g_s=\mu mA\frac{\kappa^2}{D_0^2},\qquad
g_t=\mu mB\frac{\kappa^2}{D_0^2}.
```

All mode amplitudes are real. The common harmonic normalization and
background spatial volume are absorbed into these coefficients.

## Quadratic Lagrangian before lapse, shift, or current elimination

Dropping only background and linear terms that cancel by the Einstein-static
background equations, the full mode Lagrangian is

```math
\begin{aligned}
L_l^{(2)}={}&\frac{M^2a^3}{2}\left[
-6\dot\zeta^2-4s_l\dot\zeta\chi-\frac{2s_l}{a^2}\chi^2
+\frac6{a^2}\left(\frac12\zeta^2+\alpha\zeta\right)
+2s_l\zeta^2+4s_l\alpha\zeta\right]\\
&+a^3\left[\frac12Q^2+\kappa Q(3\zeta-\alpha)
+\frac{\kappa^2}{2}\left(\frac92\zeta^2-3\alpha\zeta+\alpha^2\right)
-\kappa s_l\chi\pi-\frac12s_l\pi^2
-V_0\left(3\alpha\zeta+\frac92\zeta^2\right)\right]\\
&+\mu\left[\delta\dot\theta+s_lv\theta-m\alpha\delta
+\frac{m s_l}{2}(v+\chi)^2\right]\\
&-g_s s_l(Q-\kappa\alpha)^2
-g_t(\dot Q-\kappa\dot\alpha)^2.
\end{aligned}
```

The first line comes from `N sqrt(h) [R^(3)+K_ijK^ij-K^2]`. The second is
the canonical scalar action. The third follows by expanding
`-m calN F+calJ^mu partial_mu ell` with the vector density held as a
canonical current. The last line follows from
`q_1=(kappa/D0)(Q-kappa alpha)`, the background projector, and the
background environmental flow. The A and B terms remain separate.

This is the complete second variation in the scalar spatial gauge already
chosen in the v0.5 ADM ansatz. It retains lapse, shift, metric curvature,
scalar, density, velocity/current potential and both GDEM terms. It does not
use the principal Hessian to infer the omitted matter or curvature terms.

The current variables `delta` and `theta` have a first-order symplectic
term. `v` and `chi` have no independent time derivatives. Their equations
must be imposed as constraints; substituting either before constructing
momenta would hide the corresponding primary constraints.

For l=0, `s_l=0` and the gradient current/shift amplitudes vanish; use the
homogeneous action in `unitary_gauge_homogeneous_action.md`. For l=1 the
scalar spatial-gauge decomposition has a residual conformal-Killing
coordinate mode. The generic l>=2 constraint count must not be copied to
l=1 without restoring that gauge variable.
