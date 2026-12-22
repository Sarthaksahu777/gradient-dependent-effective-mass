# Explicit metric variation

Use the canonical scalar environment, with covariant variation `delta g_ab`
and Hilbert convention `delta S_m=(1/2) integral sqrt(-g) T^{ab} delta g_ab`.
Let `Z=-g^{mu nu}psi_mu psi_nu>0`, `u^mu=-psi^mu/sqrt Z`,
`rho=Z/2+V`, `D=rho_*+rho`, and `q=log(1+rho/rho_*)`.

## Metric dependence chain

At fixed ψ,

```math
delta g^{mu nu}=-g^{mu(alpha}g^{beta)nu}delta g_{alpha beta},
\qquad delta Z=psi^alpha psi^beta delta g_{alpha beta}
=Z u^alpha u^beta delta g_{alpha beta},
```

```math
delta rho=\frac12Z u^alpha u^beta delta g_{alpha beta},
\qquad delta q=R^{alpha beta}delta g_{alpha beta},
\qquad R^{alpha beta}=\frac{Z}{2D}u^alpha u^beta.
```

The normalized composite velocity varies as

```math
delta u^mu=C^{mu|alpha beta}delta g_{alpha beta},
\quad C^{mu|alpha beta}=-g^{mu(alpha}u^{beta)}
-\frac12u^mu u^alpha u^beta.
```

This obeys the varied normalization identity
`2u_mu delta u^mu+u^alpha u^beta delta g_ab=0`. The projector variation is

```math
delta h^{mu nu}=delta g^{mu nu}+delta u^mu u^nu+u^mu delta u^nu.
```

Let `a=u^mu q_mu` and
`J_F^nu=2A h^{mu nu}q_mu+2B a u^nu`. Collecting the explicit algebraic
metric terms gives

```math
M^{alpha beta}=
A[-g^{mu(alpha}g^{beta)nu}
+C^{mu|alpha beta}u^nu+u^mu C^{nu|alpha beta}]q_mu q_nu
+2B a C^{mu|alpha beta}q_mu.
```

Then the complete first variation of the factor is

```math
delta F=M^{alpha beta}delta g_{alpha beta}
+J_F^nu nabla_nu(R^{alpha beta}delta g_{alpha beta}).
```

The second term contains both `R^{ab}nabla_nu(delta g_ab)` and
`(nabla_nu R^{ab})delta g_ab`; it must be integrated by parts, not dropped.

## Worldline measure and explicit interaction tensor

For `U^mu=dz^mu/ds`, `U.U=-1`,
`delta ds=-(1/2)ds U^alpha U^beta delta g_ab`. With W the worldline scalar
distribution and `P=nabla_nu(W J_F^nu)`, integration by parts gives

```math
T_{int}^{alpha beta}=
m0 W F U^alpha U^beta-2m0 W M^{alpha beta}
+2m0 P R^{alpha beta}.
```

This is the explicit point/discrete interaction stress tensor as a
distribution. It includes the line-element term, inverse-metric/projector
variation, composite-u variation, T/energy-density variation through Z, and
the derivative-of-q term. The full metric equation is

```math
M_{Pl}^2G^{alpha beta}=T_psi^{alpha beta}+T_{int}^{alpha beta},
```

where `T_psi^{ab}=psi^a psi^b-g^{ab}(∇psi²/2+V)`.
