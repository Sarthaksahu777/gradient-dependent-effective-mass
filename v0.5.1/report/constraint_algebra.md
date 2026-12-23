# Constraint algebra

## Total Hamiltonian before secondary reduction

After eliminating only the elementary `(phi_P,p_P)` and
`(p_delta,phi_d)` pairs, the canonical Hamiltonian is

```math
\begin{aligned}
H_C={}&p_\pi Q-\frac{p_Q^2}{4g_t}
-\frac{p_\zeta^2}{12M^2a^3}-\frac{s}{3}p_\zeta\chi
+M^2a^3\left(\frac{s}{a^2}-\frac{s^2}{3}\right)\chi^2\\
&-\frac{M^2a^3}{2}\left[\frac6{a^2}\left(\frac12\zeta^2+\alpha\zeta\right)
+2s\zeta^2+4s\alpha\zeta\right]\\
&-a^3\left[\frac12Q^2+\kappa Q(3\zeta-\alpha)
+\frac{\kappa^2}{2}\left(\frac92\zeta^2-3\alpha\zeta+\alpha^2\right)
-\kappa s\chi\pi-\frac12s\pi^2
-V_0\left(3\alpha\zeta+\frac92\zeta^2\right)\right]\\
&+g_s s(Q-\kappa\alpha)^2
-\mu s v\theta+m\alpha p_\theta
-\frac{\mu m s}{2}(v+\chi)^2.
\end{aligned}
```

The total Hamiltonian is
`H_T=H_C+u_t Phi_t+u_chi p_chi+u_v p_v`; the removed elementary
second-class pairs can equivalently be retained with their own multipliers.
All terms follow by Legendre transforming the complete quadratic action.

## Reduced nontrivial set

For `l>=1`, after eliminating the elementary pairs `(phi_P,p_P)` and
`(p_delta,phi_d)`, order the constraints as

```math
\boldsymbol\Phi=(\Phi_t,C_t,p_\chi,C_\chi,p_v,C_v).
```

Define

```math
d=a^3s\left(\frac23M^2s-\kappa^2\right),\qquad
e=\mu m s=a^3\rho_d s.
```

The nonzero brackets are
`{C_t,C_chi}=d`, `{C_t,C_v}=e`, `{p_chi,C_chi}=d`,
`{p_chi,C_v}=e`, `{C_chi,p_v}=-e`, and `{p_v,C_v}=e`, together with
antisymmetry. The matrix is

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

## Rank and classification

For `e != 0` and `d != e`, the matrix has rank four and nullity two.
Independent first-class combinations are `Phi_t` and `p_chi-C_t`. Since
`p_chi≈0`, preservation of `Phi_t`, which gives `C_t≈0`, generates the
same secondary surface as `p_chi-C_t≈0`. The
complementary set `(C_t,C_chi,p_v,C_v)` is second class; its bracket-matrix
determinant is `e^2(d-e)^2`. This provides two first-class constraints
(one scalar time-gauge chain) and two second-class pairs. Constraint
preservation adds no independent condition.

Using `M^2/a^2=(kappa^2+rho_d)/2` and
`s=l(l+2)/a^2`,

```math
d-e=a^3s(\kappa^2+\rho_d)\left(\frac{l(l+2)}3-1\right).
```

For positive probe density this is strictly positive for `l>=2`. At `l=1`,
`d=e`; the constraint-matrix rank falls from four to two in the already
spatially gauge-fixed ansatz. This is the residual scalar conformal-Killing
coordinate degeneracy, not evidence for a new physical constraint. At
`l=0`, `s=e=d=0` and the shift/current scalar sector is absent; use the
independent homogeneous reduction.

The algebraic rank is independent of A and of the magnitude/sign of B for
`B != 0`; A enters the Hamiltonian potential and B sets the nonzero temporal
Hessian. At `B=0` the canonical chart changes and this matrix is inapplicable.
At `rho_d=0`, the dust-current pair is absent and the GDEM coefficient
`g_t` also vanishes for this probe action.

## Constraint-preservation cross-check

The symbolic check verifies both links in the time-reparametrization chain,
`{Phi_t,H_C}=-C_t` and `{C_t,H_C}=-C_chi`, after substituting the
Einstein-static equations. A reproducible exact-rational point on the
`l=2` constraint surface is included in
`../results/symbolic_constraint_checks.json`. At that point the two
shift/current multipliers are `u_chi=-2/5` and `u_v=3/10`; all six
constraint time derivatives evaluate to zero. The sample uses
`a=kappa=m=mu=g_t=g_s=1`, `M_Pl^2=1`, `s_l=8`, and `V0=3/2`.
This is a pointwise preservation check, while the symbolic identities and
invertible multiplier block establish closure for generic `l>=2`.
