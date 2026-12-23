# Mathematical consistency of the original prescription

Audit date: 23 December 2026. Use signature (-+++), normalized
future-directed environmental flow u.u=-1, and
h^{mu nu}=g^{mu nu}+u^mu u^nu. The mixed projector
h^mu_nu=delta^mu_nu+u^mu u_nu is idempotent and h^{mu nu}u_nu=0. In a
local rest frame of u, h^{mu nu}=diag(0,1,1,1), so
G_s=h^{mu nu} q_mu q_nu >=0 and G_t=(u^mu q_mu)^2 >=0.

If T_env is a specified symmetric tensor, rho_E=T_munu u^mu u^nu and
q=ln(1+rho_E/rho_star) are scalars when rho_star is a positive scalar
constant. The exact logarithm domain is 1+rho_E/rho_star>0, or
D=rho_star+rho_E>0. The stronger condition rho_E>=0 used in some reports
is sufficient but not necessary. For the canonical-scalar completion,
rho_E=Z/2+V(psi), and u^mu=-nabla^mu psi/sqrt(Z) requires Z>0. This
identification is specific to that scalar action.

The construction is generally covariant if T_env, u, and g are defined as
fields and transformed consistently. Covariant notation does not select a
unique environmental stress tensor or flow. The root trajectory code takes
prescribed q profiles; its Tuu and logarithm helpers are not connected to
those integrations.

## Positivity and regularity

F=1+A G_s+B G_t and S_p=-m0 integral F ds. For A>=0 and B>=0, F>=1.
For negative coefficients, require F>0 pointwise throughout the worldline
domain. At F=0 the effective metric degenerates and the implemented
Legendre map fails. For F<0, sqrt(-F^2 g dx dx)=|F| ds, not F ds, and the
positive-energy Hamiltonian branch does not represent the signed action.
Thus F>0 is a domain condition.

F requires first derivatives of q; the particle equation contains grad F
and hence second derivatives of q. For a canonical scalar, q already
depends on first derivatives of psi, so grad F can contain third derivatives
of psi. The temporal square gives higher-order continuum equations. Point
evaluation requires a sufficiently smooth environment; a robust field-space
definition also needs finite-size smearing or ultraviolet input.

## Limits and assumptions

1. Constant q gives F=1 and no extra force.
2. A spatially linear q in the fixed flat examples has constant G_s, so F
   is constant and its gradient force vanishes.
3. A=B=0 gives ordinary minimally coupled particle mechanics.
4. G_s and G_t are coordinate scalars, while the selected u remains
   physically relevant because it defines the split.
5. For canonical scalar T_munu=nabla_mu psi nabla_nu psi - g_munu
   (one-half nabla psi squared + V), the scalar-flow observer measures
   rho_E=Z/2+V.

The last identity must not be generalized to arbitrary matter, whose T, u,
and variations require a separately specified action. Units are tabulated
in `04_dimensional_analysis.csv`.
