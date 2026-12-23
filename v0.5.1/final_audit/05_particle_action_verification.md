# Point-particle action verification

For a timelike curve and F>0, take S_p=-m0 integral F ds, with
ds=sqrt(-g_munu dx^mu dx^nu) in c=1. The action is reparameterization
invariant.

## Covariant worldline equation

Varying the curve and projecting orthogonally to U^mu=dx^mu/ds, with
U^mu U_mu=-1, gives

    U^nu nabla_nu U^mu = -(g^munu + U^mu U^nu) nabla_nu ln F.

Its contraction with U_mu vanishes, preserving normalization. This is a
force from a scalar mass factor; it does not identify probe velocity U with
environment velocity u.

## Coordinate-time Hamiltonian in the flat prescribed-background code

For x0=ct and gamma=(1-v^2/c^2)^(-1/2),

    L=-m0 c^2 F/gamma, p=m0 F gamma v,
    H=sqrt(c^2 p^2 + m0^2 c^4 F^2)=m0 c^2 F gamma.

Hamilton equations are xdot=c^2 p/H,
pdot=-m0^2 c^4 F grad(F)/H, and
Hdot=m0^2 c^4 F F_t/H. The last equation is explicit work by a
time-varying prescribed background, not a total-system conservation test.
In a general curved spacetime there is no coordinate-time Hamiltonian or
conserved energy without an appropriate time-translation symmetry.

The coordinate Lagrange equation is

    d(F gamma v)/dt = -(c^2/gamma) grad(F).

At leading nonrelativistic order,
a=-c^2 grad(ln F)-v partial_t(ln F) plus O(v^2/c^2 corrections). The
convective term -v (v dot grad(ln F)) is second order in speed. These
equations are implemented in `src/gdem/hamiltonian.py` and
`src/gdem/lagrangian.py`; the root test suite passes.

## Scope of conformal equivalence

For gtilde_munu=F^2 g_munu, d(stilde)=F ds only on F>0. The same
worldline action is exactly the length action in gtilde. This proves
equality of the particle actions and trajectories under that metric
description, given the same F and background. It does not prove equality
of complete gravity/environment theories. That would require transforming
all sector actions and fields through a regular invertible field
redefinition. No such full transformation is established.

## Regularity

The coordinate-time Legendre map is regular on the positive branch for
finite smooth F>0 and |v|<c. At F=0 it degenerates; at F<0 the positive
square-root Hamiltonian no longer represents the signed worldline action.
The covariant force also requires enough regularity for grad(F). This is a
test-particle result, not a proof that a distributional environment source
has a well-defined solution.
