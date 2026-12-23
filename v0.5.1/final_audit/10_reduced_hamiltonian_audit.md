# Reduced Hamiltonian audit

After canonicalizing the complete action, impose the constraints and the
local scalar-clock gauge pi=Q=0. The current and shift equations give
v+chi=-theta/m and

    chi=(p_zeta/3-mu theta)/C0,
    C0=2 M^2 a^3(1/a^2-s/3).

For l>=2, C0!=0. The reduced canonical pairs are
(zeta,p_zeta), (alpha,p_alpha), and (theta,p_theta), with
p_Q=-p_alpha/kappa. The Hamiltonian in
`v0.5.1/closure/04_reduced_normal_mode_analysis.md` follows from direct
Legendre transformation and constraint substitution.

The temporal term is

    H_extra = -p_alpha^2/(4 g_t kappa^2)
             = -D0^2 p_alpha^2/(4 a^3 rho_d B kappa^4).

It is an unconstrained reduced direction: the full constraint-gradient
rank is six, the gauge conditions fix pi and Q, and the surviving invariant
r=Q-kappa alpha becomes -kappa alpha in this gauge. Preservation fixes
shift/current multipliers and does not impose p_alpha=0. Its coefficient
has sign -sign(B); for B>0 this direction makes the quadratic Hamiltonian
unbounded below, while for B<0 this particular momentum term is positive.

Unbounded energy and exponential growth are different statements. A
negative-energy oscillator can have imaginary frequency. The full mode
matrix contains coordinate mixing and the ordinary ES instability, so the
root spectrum, not the sign of H_extra, classifies growth. Calling the
direction a negative-energy/ghost-like mode is justified in this specified
quadratic completion; it is not a universal verdict for GDEM or a complete
EFT diagnosis.

The B=0 limit cannot be obtained by setting B=0 in this Hamiltonian:
g_t vanishes and the Hessian rank changes. That branch is reduced separately
in `13_spatial_only_branch_audit.md`.
