# Complete candidate action and field equations

## Specified model

Use signature `(-,+,+,+)`, `c=1`, and a canonical scalar environment:

```math
S_{tot}=\frac{M_{Pl}^2}{2}\int d^4x\sqrt{-g}R
-\int d^4x\sqrt{-g}\left[\frac12 g^{mu nu}\psi_mu\psi_nu+V(psi)\right]
-m_0\int ds\,F[g,psi;z].
```

Here `M_Pl^-2=8 pi G`. The probe particle's own stress is excluded from
`T_env`. Define

```math
Z=-g^{mu nu}psi_mu psi_nu>0,\quad
u^mu=-psi^mu/sqrt(Z),\quad
rho_E=Z/2+V(psi),\quad D=rho_*+rho_E,
```

and require `rho_E>=0`, `rho_*>0`, and `F>0`. Then

```math
q=ln(1+rho_E/rho_*),\quad
h^{mu nu}=g^{mu nu}+u^mu u^nu,
F=1+A h^{mu nu}q_mu q_nu+B(u^mu q_mu)^2.
```

This action has no independent u or multiplier: u is a composite of ψ and g.
The domain `Z>0` is an open field-space restriction. This one example does
not define GDEM for generic fluids or electromagnetic environments.

## Scalar variation, including u and T dependence

At fixed metric,

```math
delta rho_E=-psi^mu nabla_mu delta psi+V' delta psi
=sqrt(Z)u^mu nabla_mu delta psi+V' delta psi,
\quad delta q=delta rho_E/D,
```

```math
delta u^mu=-h^{mu nu}nabla_nu delta psi/sqrt(Z).
```

Writing `a=u^mu q_mu`, the full fixed-metric variation of F is

```math
delta F=J^nu nabla_nu delta q-K^nu nabla_nu delta psi,
```

```math
J^nu=2A h^{mu nu}q_mu+2B a u^nu,
\qquad K^nu=\frac{2(A+B)a}{sqrt(Z)}h^{mu nu}q_mu.
```

The matter equation is therefore

```math
Box psi-V'(psi)+E_p=0,\qquad
E_p(x)=\frac{1}{sqrt(-g)}\frac{delta S_p}{delta psi(x)},
```

where E_p is obtained without holding T or u fixed by substituting the
displayed `delta q` and `delta u` into

```math
delta_psi S_p=-m_0\int ds\,[J^nu nabla_nu delta q
-K^nu nabla_nu delta psi].
```

Equivalently, with `W(x)=integral ds delta_g^4(x,z(s))`, this is the
distributional integral `-m_0 integral d^4x sqrt(-g) W[...]`, integrated by
parts to obtain E_p. Since δq already contains one derivative of δψ, the J
term contains two derivatives of the variation and produces up to fourth
derivatives of ψ in the field equation. Boundary variations are taken to
vanish.

The integrations by parts can be written explicitly. Define
`P=nabla_nu(W J^nu)` and `Q=nabla_nu(W K^nu)`. Then

```math
E_p=m_0\left[-nabla_mu\left(\frac{P\sqrt{Z}}{D}u^mu\right)
+\frac{P V'}{D}-Q\right].
```

This distributional source is the scalar field equation's full particle
contribution for the chosen composite environment; it includes the variation
of T and u through ψ.

## Metric variation

For covariant metric variation `delta g_{alpha beta}`,

```math
delta Z=psi^alpha psi^beta delta g_{alpha beta},\quad
delta rho_E=\frac12psi^alpha psi^beta delta g_{alpha beta},
```

```math
delta u^mu=\left[-g^{mu(alpha}u^{beta)}
-\frac12u^mu u^alpha u^beta\right]delta g_{alpha beta},
\quad delta q=delta rho_E/D.
```

Use `delta g^{mu nu}=-g^{mu alpha}g^{nu beta}delta g_{alpha beta}` and

```math
delta F=A(delta g^{mu nu}+delta u^mu u^nu+u^mu delta u^nu)q_mu q_nu
+2A h^{mu nu}q_mu nabla_nu delta q
+2B a(delta u^mu q_mu+u^mu nabla_mu delta q).
```

The line element varies as
`delta ds=-ds U^mu U^nu delta g_mu_nu/2`, with `U^mu=dz^mu/ds` and `U.U=-1`.
Thus

```math
delta_g S_p=-m_0\int ds\,delta F
+\frac{m_0}{2}\int ds F U^mu U^nu delta g_{mu nu}.
```

Define `T_int^{mu nu}=2/sqrt(-g) delta S_p/delta g_{mu nu}` after all
derivatives of the metric variation are integrated by parts. The metric
equation is

```math
M_{Pl}^2 G^{mu nu}=T_psi^{mu nu}+T_{int}^{mu nu},
```

with `T_psi^{mu nu}=psi^mu psi^nu-g^{mu nu}(∇psi^2/2+V)`. The interaction
stress includes the usual worldline term and additional derivative-source
terms. Omitting those terms would not be a metric variation of this action.

## Worldline variation

At fixed g and ψ, F is a spacetime scalar and the trajectory obeys

```math
U^nu nabla_nu U^mu=-(g^{mu nu}+U^mu U^nu)nabla_nu ln F.
```

This is the particle equation already present in variable-mass/conformal
worldline mechanics. It is not an independent inertial-mass law.

## Status

The variational system is well-defined formally on the restricted smooth
domain stated above. Its metric equation is specified by an exact functional
variation rather than expanded into a lengthy distributional tensor. The
v0.4 tests verify the scalar-chain and quadratic reductions, but do not solve
this nonlinear coupled system. No well-posedness or full-GR stability claim
follows.
