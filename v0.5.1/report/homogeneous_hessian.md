# Homogeneous kinetic Hessian

Write the exact unitary-gauge Lagrangian as `L=L_a+L_0-c(N) dot(N)^2`,
where

```math
c(N)=\frac{\mathcal M B\kappa^4}{D(N)^2N^7}.
```

Its velocity Hessian in `(dot(a),dot(N))` is diagonal:

```math
W_{ij}=\begin{pmatrix}
-\dfrac{6M_{Pl}^2a}{N}&0\\[2mm]
0&-\dfrac{2\mathcal M B\kappa^4}{D(N)^2N^7}
\end{pmatrix},
```

```math
\det W=\frac{12M_{Pl}^2a\mathcal M B\kappa^4}
{D(N)^2N^8}.
```

For `M_Pl>0`, `a>0`, `mathcalM>0`, `kappa>0`, `D>0`, and `B!=0`, the
Hessian has rank two. Its kinetic signature is `(-,-)` for B>0 and `(-,+)`
for B<0, in the coordinates `(a,N)`. The negative a direction is the
usual gravitational minisuperspace conformal direction; it was constrained
in the B=0 theory. The new lapse direction has sign `-sign(B)`.

Limits:

| Limit | Rank/result |
|---|---|
| `B=0` | Rank one. `p_N=0`; N remains a multiplier and its Euler equation is a constraint. |
| `M_Pl=0` | Rank one for nonzero `mathcalM B kappa`; no Einstein-static solution with the positive-energy restrictions used here. |
| `kappa=0` | GDEM lapse kinetic term vanishes, but scalar-clock gauge and `u^mu` are undefined at Z=0. |
| `B>0` | New lapse kinetic coefficient is negative. F is automatically at least one for real dotN. |
| `B<0` | New lapse kinetic coefficient is positive; require `F>0`, which restricts dotN. |
| `mathcalM=0` | No probe coupling and no GDEM lapse kinetic term. |

The full inhomogeneous harmonic Hessian is given in
`primary_constraint_analysis.md`. The homogeneous rank-two result is
independent of the v0.5 principal-Hessian calculation.

## Quadratic perturbations about the static point

Set `x=delta a`, `y=delta N`, and
`C_N=calM B kappa^4/D0^2`. The exact unitary action gives

```math
L^{(2)}=-3M_{Pl}^2a_0\dot x^2-C_N\dot y^2
-\frac{3M_{Pl}^2}{a_0}x^2-3a_0^2\kappa^2xy
+\frac{a_0^3\kappa^2}{2}y^2.
```

Its kinetic Hessian eigenvalues are `-6M_Pl^2 a0` and `-2 C_N`. The
potential Hessian is

```math
U_{ij}=\begin{pmatrix}
-6M_{Pl}^2/a_0&-3a_0^2\kappa^2\\
-3a_0^2\kappa^2&a_0^3\kappa^2
\end{pmatrix},
```

whose determinant is negative. The mode equation is

```math
(-6M_{Pl}^2a_0\omega^2-6M_{Pl}^2/a_0)
(a_0^3\kappa^2-2C_N\omega^2)-9a_0^4\kappa^4=0.
```

For B>0 the constant term of this quadratic polynomial in `omega^2` is
negative while its leading coefficient is positive, so its two real roots
have opposite signs. For B<0 the leading and constant coefficients are
negative and the sum of roots is negative; if the roots are real they are
both negative, and if complex they give an unstable mode pair. The
Einstein-static point is already unstable at B=0: its one physical root is
`omega^2=-(1/a0^2+3 kappa^2/(2M_Pl^2))` after imposing the lapse constraint.
