# Constraint-algebra verification

## Canonical chart from the quadratic action

For B!=0, introduce Q as an independent Ostrogradsky coordinate and P as
the multiplier for dot(pi)-Q. The velocity terms of the complete harmonic
action are

    L_vel=-3 M^2 a^3 dot(zeta)^2 - 2 M^2 a^3 s dot(zeta) chi
           -g_t(dot(Q)-kappa dot(alpha))^2 + mu delta dot(theta).

The momenta are p_pi=P,
p_Q=-2g_t(dot(Q)-kappa dot(alpha)),
p_alpha=2 kappa g_t(dot(Q)-kappa dot(alpha)),
p_zeta=-6M^2a^3 dot(zeta)-2M^2a^3 s chi, and p_theta=mu delta.
The zero momenta are p_P, p_delta, p_chi, p_v. The elementary pairs
(p_pi-P,p_P) and (p_delta,p_theta-mu delta) are second class and are
eliminated with their Dirac brackets. This leaves seven pairs, phase
dimension 14.

The remaining primary constraints are Phi_t=p_alpha+kappa p_Q,
p_chi=0 and p_v=0. Their preservation gives

    C_t=kappa p_pi-2M^2a^3 s zeta + m p_theta
    C_chi=-s p_zeta/3+2M^2a^3(s/a^2-s^2/3)chi
           +a^3 kappa s pi-mu m s(v+chi)
    C_v=-mu s[theta+m(v+chi)].

## Brackets and preservation

With d=a^3 s(2M^2s/3-kappa^2) and e=mu m s, the ordered set
(Phi_t,C_t,p_chi,C_chi,p_v,C_v) has the bracket matrix in
`v0.5.1/closure/02_constraint_and_gauge_audit.md`. Direct canonical
Poisson differentiation reproduces that matrix. Its rank is four when
e!=0 and d!=e. A second-class complement (C_t,C_chi,p_v,C_v) has
determinant e^2(d-e)^2. Independent first-class combinations are Phi_t and
p_chi-C_t. The preservation chain is dot(Phi_t)=-C_t,
dot(C_t)=-C_chi, dot(p_chi)=-C_chi, dot(p_v)=-C_v. The remaining two
consistency equations fix shift/current multipliers; their block determinant
is e(d-e), so no further constraint sets p_Q to zero for generic l>=2.

The ES relation M^2/a^2=(kappa^2+rho_d)/2 gives
d-e=a^3s(kappa^2+rho_d)(l(l+2)/3-1). For l>=2 this is nonzero when
rho_d>0. At l=1 it vanishes. At l=0, s=0 and the gradient-current/shift
chart is absent.

## Constraint and gauge independence

Beyond the Poisson rank, the six constraint gradients are independent for
s!=0, kappa!=0, and mu!=0. A 6x6 Jacobian minor using columns
(p_alpha,p_pi,p_chi,p_zeta,p_v,theta) is kappa*mu*s^2/3, which is
nonzero. At the exact generic l=2 sample, the full constraint Jacobian has
rank 6. Adding the clock conditions (pi,Q) raises the rank to 8, so these
conditions are independent on the extended phase space at that point.

For generators Gamma=(Phi_t,p_chi-C_t) and clock conditions (pi,Q),
the bracket matrix is [[0,-kappa],[kappa,0]], with determinant kappa^2.
This is a local gauge test around the kappa>0 scalar-clock background.
The scalar spatial gauge has already fixed the shear for l>=2; l=1 needs
that spatial variable restored.

The exact independent reconstruction and machine-readable checks are in
`audit_reproduction.py` and `audit_machine_results.json`. They report ranks
6 and 8, determinant identities, generic constraint rank 4, l=1 rank 2,
and l=0 rank 0. The gauge-invariant temporal coordinate is r=Q-kappa alpha.
