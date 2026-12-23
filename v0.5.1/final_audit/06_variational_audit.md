# Scalar and metric variation audit

This check uses only the canonical-scalar completion specified in the v0.5
reports, signature (-+++), Z=-g^munu psi_mu psi_nu>0,
u^mu=-psi^mu/sqrt(Z), rho=Z/2+V(psi), D=rho_star+rho, and
q=ln(1+rho/rho_star). It does not assert a general fluid completion.

## Scalar variation

At fixed metric, direct differentiation gives

    delta Z = 2 sqrt(Z) u^mu nabla_mu(delta psi)
    delta rho = sqrt(Z) u^mu nabla_mu(delta psi) + V' delta psi
    delta q = [sqrt(Z) u^mu nabla_mu(delta psi) + V' delta psi]/D
    delta u^mu = -h^munu nabla_nu(delta psi)/sqrt(Z).

Set a=u^mu q_mu,
J_F^nu=2 A h^munu q_mu + 2 B a u^nu, and
K_F^nu=2(A+B)a h^munu q_mu/sqrt(Z). Varying both projector and flow
then gives delta F=J_F^nu nabla_nu(delta q)-K_F^nu nabla_nu(delta psi).
This checks the signs in the v0.5 worldline-variation report.

With W the proper-time worldline distribution,
S_p=-m0 integral sqrt(-g) W F, integration by parts gives the scalar
source contribution

    delta S_p = m0 integral sqrt(-g) [nabla_nu(W J_F^nu) delta q
                                      -nabla_nu(W K_F^nu) delta psi].

Together with S_psi=-integral sqrt(-g)[(nabla psi)^2/2+V], the environment
equation is Box(psi)-V' plus this distributional source equal to zero.
Substitution of delta q supplies both the u.nabla(delta psi) and V' terms.
The source is supported on worldlines, not smooth for finite particle count.

## Metric variation

For covariant delta g_ab at fixed psi,

    delta g^munu=-g^mu(a g^b)nu delta g_ab
    delta Z=Z u^a u^b delta g_ab
    delta q=R^ab delta g_ab, R^ab=Z u^a u^b/(2D)
    delta u^mu=C^(mu|ab) delta g_ab
    C^(mu|ab)=-g^mu(a u^b)-u^mu u^a u^b/2.

The projector varies as delta h^munu=delta g^munu+delta u^mu u^nu+
u^mu delta u^nu. The algebraic metric part is

    M^ab = A[-g^mu(a g^b)nu + C^(mu|ab)u^nu + u^mu C^(nu|ab)]q_mu q_nu
           + 2 B a C^(mu|ab)q_mu.

Thus delta F=M^ab delta g_ab+J_F^nu nabla_nu(R^ab delta g_ab).
The second term contains the derivative of delta g and the derivative of R;
dropping it would be an error. The proper-time line measure varies as
delta ds=-(1/2)ds U^a U^b delta g_ab. With Hilbert convention
delta S_m=(1/2) integral sqrt(-g) T^ab delta g_ab, integration by parts
gives

    T_int^ab = m0 W F U^a U^b - 2 m0 W M^ab
               + 2 m0 nabla_nu(W J_F^nu) R^ab.

The canonical scalar stress is
T_psi^ab=psi^a psi^b-g^ab[(nabla psi)^2/2+V].

For the irrotational current action, hold vector density calJ fixed. The
mass-current term has calN=sqrt(-g)n and delta calN=-(calN/2)U^aU^b delta
g_ab. It yields the continuum form with W replaced by proper density n.
The potential ell variation gives partial_mu calJ^mu=0 and the current
equation partial_mu ell + m0 F U_mu=0. Probe current U and environmental
flow u are distinct off the chosen background.

## Integrity and limits

The algebraic variations above are independently differentiated from the
definitions and match the reported expressions. A component-by-component
symbolic expansion of the full distributional metric equation is not
present. Products and point evaluation require regularization/finite-size
care. The v0.5.1 ES continuum action is a chosen completion with probes
excluded from their own environmental T source; it is not a general action
for arbitrary matter.
