# Reduced scalar-harmonic Hamiltonian

For `l>=2`, impose the constraints only after constructing the canonical
system. Use scalar-clock gauge `pi=Q=0` after the first-class chain is
identified. The current equation gives `v+chi=-theta/m`; the shift
constraint then gives

```math
\chi=\frac{p_\zeta/3-\mu\theta}
{C_0},\qquad
C_0=2M_{Pl}^2a^3\left(\frac1{a^2}-\frac{s_l}{3}\right).
```

For `l>=2`, `C0!=0`. The remaining canonical pairs can be chosen as
`(zeta,p_zeta)`, `(alpha,p_alpha)`, and `(theta,p_theta)`, with
`p_Q=-p_alpha/kappa`. The reduced Hamiltonian is

```math
\begin{aligned}
H_{red,l}={}&-\frac{p_\alpha^2}{4g_t\kappa^2}
-\frac{p_\zeta^2}{12M_{Pl}^2a^3}
+\frac{\mu s_l}{2m}\theta^2
-\frac{s_l}{2C_0}\left(\frac{p_\zeta}{3}-\mu\theta\right)^2
+m\alpha p_\theta\\
&+M_{Pl}^2a^3\left(\frac3{a^2}-s_l\right)\zeta^2
+a^3(3\kappa^2-2M_{Pl}^2s_l)\alpha\zeta
+\left(-\frac{a^3\kappa^2}{2}+g_s\kappa^2s_l\right)\alpha^2.
\end{aligned}
```

The `p_alpha` coefficient is
`-D0^2/(4 mu m B kappa^4)`. For B>0 it is a free negative quadratic
direction, so the reduced Hamiltonian is unbounded below along the extra
mode momentum even after the constraints. For B<0 this momentum direction
is positive; the Einstein-static potential and mode mixing remain and do
not establish stability.

For `l>=2`, the quadratic form

```math
-\frac{p_\zeta^2}{12M_{Pl}^2a^3}
+\frac{\mu s_l}{2m}\theta^2
-\frac{s_l}{2C_0}\left(\frac{p_\zeta}{3}-\mu\theta\right)^2
```

is positive definite in `(p_zeta,theta)`: its first diagonal coefficient
is `1/[4M_Pl^2 a^3(a^2s_l-3)]>0`, and its determinant is
`s_l mu kappa^2/[16 M_Pl^4 a m(a^2s_l-3)]>0` after using the background
equations. The dust variable is first order, so `theta` here is its
canonical coordinate; this quadratic form is not a two-momentum kinetic
matrix. The remaining `m alpha p_theta` term couples the dust density to
the lapse mode.

A is present only in the lapse-coordinate term `g_s kappa^2 s_l alpha^2`;
it does not change the mode count. The exact spatial-harmonic dependence is
shown by `s_l=l(l+2)/a^2`. The `zeta^2` coefficient is
`M_Pl^2 a^3(3/a^2-s_l)`, so it is negative for every `l>=2` at fixed
`alpha=0`. The high-harmonic terms also include
`-2M_Pl^2 a^3 s_l alpha zeta` and `g_s kappa^2 s_l alpha^2`; their coupled
coordinate block depends on A. This gives a negative gravitational
potential direction, but by itself is not a normal-mode calculation after
the lapse and dust variables mix. There is no parameter-independent
gradient-stability verdict from the reduced quadratic form. For B>0 the
independent negative `p_alpha^2` direction is a separate higher-derivative
energy pathology. For B<0 that momentum coefficient is positive, while the
potential and dust mixing still allow unstable modes.
