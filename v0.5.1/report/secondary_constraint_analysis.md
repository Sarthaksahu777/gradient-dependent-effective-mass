# Secondary constraints and closure

For the reduced canonical variables after eliminating `(phi_P,p_P)` and the
dust `(p_delta,phi_d)` pair, the canonical Hamiltonian is given in
`constraint_algebra.md`. Define `s=s_l`, `G=g_t`, and
`rho_d=mn0`. The preservation of the nontrivial primaries gives

```math
\dot\Phi_t\approx-C_t,\qquad
\dot p_\chi\approx-C_\chi,\qquad
\dot p_v\approx-C_v,
```

with

```math
C_t=\kappa p_\pi-2M^2a^3s\zeta+mp_\theta\approx0,
```

```math
C_\chi=-\frac{s}{3}p_\zeta
+2M^2a^3\left(\frac{s}{a^2}-\frac{s^2}{3}\right)\chi
+a^3\kappa s\pi-\mu m s(v+\chi)\approx0,
```

```math
C_v=-\mu s[\theta+m(v+\chi)]\approx0.
```

`C_v` is the spatial current equation; `C_chi` is the scalar momentum
constraint in the spatial gauge used in v0.5. The primary `Phi_t` is the
time-reparametrization degeneracy relation. Using the independently checked
Einstein-static background equations, direct Hamiltonian evolution gives

```math
\dot\Phi_t\approx-C_t,\qquad
\dot C_t\approx-C_\chi.
```

Preserving `Phi_t` yields `C_t`; preserving `p_chi` and `p_v` yields
`C_chi` and `C_v`. Since `p_chi≈0`, the generated `C_t` constraint is
weakly equivalent to the first-class combination `p_chi-C_t` identified in
the algebra. Preserving `C_t` reproduces `C_chi` and gives no tertiary
constraint. The consistency equations for `C_chi` and
`C_v` have the multiplier block

```math
\begin{pmatrix}
\{C_\chi,p_\chi\}&\{C_\chi,p_v\}\\
\{C_v,p_\chi\}&\{C_v,p_v\}
\end{pmatrix}
=\begin{pmatrix}-d&-e\\-e&-e\end{pmatrix},\qquad
\det=e(d-e).
```

For `l>=2`, `e>0` and `d-e>0`, so these equations fix both multipliers.
The algorithm then closes. No extra secondary condition sets `p_Q` or
`p_r` to zero.

The l=1 multiplier matrix is singular because that harmonic contains the
residual scalar conformal-Killing spatial coordinate mode. Its count needs
the spatial shear variable restored before gauge fixing. At l=0 all
gradient-current/shift constraints disappear; the homogeneous unitary-gauge
analysis is performed independently in
`homogeneous_hamiltonian.md` and `homogeneous_dof_count.md`.
