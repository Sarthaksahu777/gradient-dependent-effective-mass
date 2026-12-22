# Constraint and gauge audit

## Canonical construction

Start from the complete scalar-harmonic quadratic action in
`../report/complete_quadratic_scalar_action.md`. For `B!=0`, set
`Q=dot(pi)` with multiplier `P(dot(pi)-Q)`. The nontrivial velocity terms are

```math
L_{vel}=-3M^2a^3\dot\zeta^2-2M^2a^3s\dot\zeta\chi
-g_t(\dot Q-\kappa\dot\alpha)^2+\mu\delta\dot\theta.
```

Direct differentiation gives

```math
p_\pi=P,\quad p_Q=-2g_t(\dot Q-\kappa\dot\alpha),\quad
p_\alpha=2\kappa g_t(\dot Q-\kappa\dot\alpha),
```
```math
p_\zeta=-6M^2a^3\dot\zeta-2M^2a^3s\chi,\quad
p_\theta=\mu\delta,
```

with `p_P=p_delta=p_chi=p_v=0`. The `(Q,alpha)` Hessian has rank one for
`g_t!=0`; it gives `Phi_t=p_alpha+kappa p_Q`. The elementary pairs are
`(phi_P=p_pi-P,p_P)` and `(p_delta,phi_d=p_theta-mu delta)`. Their brackets
have magnitudes `1` and `mu`, respectively, so both are second class when
`mu!=0`. Eliminating them leaves seven canonical pairs and phase-space
dimension 14.

Legendre transformation of every term in the complete action gives the
`H_C` printed in the historical `constraint_algebra.md`. Preservation of
`Phi_t`, `p_chi`, and `p_v` gives

```math
C_t=\kappa p_\pi-2M^2a^3s\zeta+mp_\theta,
```
```math
C_\chi=-\frac{s}{3}p_\zeta
 +2M^2a^3\left(\frac{s}{a^2}-\frac{s^2}{3}\right)\chi
 +a^3\kappa s\pi-\mu m s(v+\chi),
```
```math
C_v=-\mu s[\theta+m(v+\chi)].
```

## Independently reconstructed Poisson matrix

Use canonical brackets `{q_i,p_j}=delta_ij` for the seven pairs after
elementary-pair elimination, with constraint order
`(Phi_t,C_t,p_chi,C_chi,p_v,C_v)`. The nonzero independent brackets are

```math
\{C_t,C_\chi\}=d,\quad \{C_t,C_v\}=e,\quad
\{p_\chi,C_\chi\}=d,\quad \{p_\chi,C_v\}=e,
```
```math
\{C_\chi,p_v\}=-e,\quad \{p_v,C_v\}=e,
```

and antisymmetric partners, where

```math
d=a^3s\left(\frac{2}{3}M^2s-\kappa^2\right),\qquad
e=\mu m s=a^3\rho_d s.
```

For example, `{C_t,C_chi}` has a `zeta,p_zeta` contribution
`2 M^2 a^3 s^2/3` and a `pi,p_pi` contribution `-a^3 kappa^2 s`, giving
`d`. The `p_chi` brackets differentiate the explicit `chi` dependence of
`C_chi,C_v`; their signs follow from `{p_chi,chi}=-1`.

The reconstructed matrix is

```math
C_{ij}=\begin{pmatrix}
0&0&0&0&0&0\\
0&0&0&d&0&e\\
0&0&0&d&0&e\\
0&-d&-d&0&-e&0\\
0&0&0&e&0&e\\
0&-e&-e&0&-e&0
\end{pmatrix}.
```

An independent exact symbolic reconstruction gives generic rank four. The
null vectors are `Phi_t` and `p_chi-C_t`; an independent second-class
complement is `(C_t,C_chi,p_v,C_v)`, and

```math
\det C_{SC}=e^2(d-e)^2.
```

The background equations imply

```math
d-e=a^3s(\kappa^2+\rho_d)\left(\frac{a^2s}{3}-1\right)
=a^3s(\kappa^2+\rho_d)\left(\frac{l(l+2)}{3}-1\right).
```

For `rho_d>0`, `e>0` and `d-e>0` for `l>=2`. At `l=1`, `a^2s=3`,
`d=e`, and the displayed matrix has rank two. This is the residual scalar
conformal-Killing spatial coordinate issue of the ansatz with spatial shear
already removed; it is not a generic extra physical constraint. At `l=0`,
`s=e=d=0` and the shift/current-gradient sector is absent, so the homogeneous
system must be counted separately.

## Full preservation brackets

With `H_T=H_C+u_t Phi_t+u_chi p_chi+u_v p_v`, substituting the ES equations
gives

```math
\dot\Phi_t=\{\Phi_t,H_T\}=-C_t,\qquad
\dot C_t=\{C_t,H_T\}=-C_\chi,
```
```math
\dot p_\chi=-C_\chi,\qquad \dot p_v=-C_v,
```
```math
\dot C_\chi=-d\alpha+(e-d)\zeta-d u_\chi-eu_v,
```
```math
\dot C_v=-e\alpha-eu_\chi-eu_v.
```

Thus the nonzero multiplier block is exactly

```math
\begin{pmatrix}
\{C_\chi,p_\chi\}&\{C_\chi,p_v\}\\
\{C_v,p_\chi\}&\{C_v,p_v\}
\end{pmatrix}
=\begin{pmatrix}-d&-e\\-e&-e\end{pmatrix},
\qquad \det=e(d-e).
```

For generic `l>=2` it fixes `u_chi=-(alpha+zeta)` and `u_v=zeta`. The
remaining time-gauge multiplier is not fixed by this block. The identity
`dot(p_chi-C_t)=0` holds, and no tertiary constraint sets `p_Q` or `p_r`
to zero. These are symbolic identities; closure is not inferred from the
single rational sample in the historical results file.

## Scalar-clock gauge

Choose independent first-class generators
`Gamma_1=Phi_t` and `Gamma_2=p_chi-C_t`, and gauge conditions
`chi_1=pi`, `chi_2=Q`. Direct canonical brackets give

```math
G_{ij}=\{\Gamma_i,\chi_j\}
=\begin{pmatrix}0&-\kappa\\\kappa&0\end{pmatrix},
\qquad \det G=\kappa^2.
```

For `kappa!=0`, the conditions are independent on the extended phase space
and fix the two members of the time-reparametrization chain. In the total
Hamiltonian, `dot(pi)=Q`; preserving `pi=0` therefore gives the maintained
condition `Q=0`. Also
`dot(Q)=-p_Q/(2g_t)+kappa u_t`, so preserving `Q=0` fixes
`u_t=p_Q/(2g_t kappa)`. This is a consistent clock gauge. It removes the
time-gauge pair only; the gauge-invariant variable
`r=Q-kappa alpha` becomes `r=-kappa alpha` and is not set to zero. Its
momentum term survives as `-p_alpha^2/(4g_t kappa^2)` in the reduced
Hamiltonian. The nonzero-B chart and this gauge require `g_t!=0` and
`kappa!=0`.

The gauge matrix addresses the time gauge. It does not repair the `l=1`
spatial residual: that harmonic still requires restoring the scalar shear
coordinate and its spatial-gauge pair before making a full count.

## Reproducible exact check

`canonical_audit.py` computes the brackets directly from canonical
derivatives, checks the determinant and ES expression for `d-e`, and prints
the gauge matrix and every constraint-Hamiltonian bracket in
`constraint_verification.json`.
