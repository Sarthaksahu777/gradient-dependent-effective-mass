# Higher-derivative analysis

## The old static expression

The v0.3 JSON corresponds to `I_proxy=integral dx F`, with
`rho=psi_x^2/2`, `q_x=psi_x psi_xx/(rho_*+psi_x^2/2)`, and
`F=1+lambda q_x^2`. Direct higher-derivative Euler variation gives

```math
E=-D_x(F_{psi_x})+D_x^2(F_{psi_xx}),\qquad
C_4=\frac{partial E}{partial psi_{xxxx}}
=\frac{8lambda psi_x^2}{(psi_x^2+2rho_*)^2}.
```

The v0.4 script obtains the same equation from SymPy's built-in
`euler_equations`, independently of the explicit jet derivative. C4 vanishes
for lambda=0 or psi_x=0, but is otherwise nonzero in the chosen domain.

This is not the point-particle action. A static particle at x_p has
`S_p=-m_0 c^2 integral dt F(t,x_p) sqrt(1-v^2/c^2)`. For a fixed particle,
its environmental variation is supported at x_p and includes derivatives of
worldline delta functions. A spatial integral of F is a continuum/smeared
proxy. The coefficient remains a correct result for that proxy and is not
relabelled as a point-particle equation.

## Time-dependent scalar completion

Take a canonical massless scalar on fixed Minkowski space, with signature
`(-,+,+,+)`, `Z=-∂ψ·∂ψ`, `u=-∂^μψ/sqrt(Z)`, and
`rho_E=Z/2`. Background `psi_0=kappa t` solves the free scalar equation and
has timelike gradient for kappa nonzero. Let `psi=psi_0+pi` with small
perturbations that preserve Z>0. Set `D=rho_*+kappa^2/2`. To first order,

```math
delta rho_E=kappa pi_t,\quad delta q=\frac{kappa}{D}pi_t,
\quad delta q_t=\frac{kappa}{D}pi_{tt},\quad
delta q_i=\frac{kappa}{D}pi_{ti}.
```

For a homogeneous static continuum of probe worldlines of number density n,
the unperturbed F is one. F-1 begins at quadratic order, so particle
displacements do not couple to pi at quadratic order. In the fixed-metric
test-sector limit, the scalar quadratic density is

```math
L_2=\frac12pi_t^2-\frac12(\nabla pi)^2
-eta_s(\nabla pi_t)^2-eta_t pi_{tt}^2,
```

```math
eta_s=m_0nA\frac{kappa^2}{D^2},\qquad
eta_t=m_0nB\frac{kappa^2}{D^2}.
```

The full quadratic equation is

```math
-pi_{tt}+\nabla^2pi-2eta_s\nabla^2pi_{tt}-2eta_t pi_{tttt}=0.
```

It contains fourth pure-time derivatives from the temporal GDEM term and
fourth-total-order mixed derivatives from the spatial term. It contains no
fourth pure-spatial derivative in this background. The highest-derivative
coefficients vanish when `n=0` or the corresponding coupling is zero. They
are proportional to `kappa^2` and approach zero as a timelike background
approaches `kappa=0`; at exactly kappa=0, `Z=0` and the chosen u is undefined,
so that endpoint is outside this expansion. The construction also requires
`D>0`.

This model is an explicit continuum limit, not a claim that an isolated point
particle gives a translation-invariant bulk dispersion relation. It is a
well-defined diagnostic of one natural coarse-grained completion.
