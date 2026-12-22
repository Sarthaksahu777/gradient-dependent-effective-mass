# Perturbation and stability report

## Dispersion relation

For a Fourier mode `pi ~ exp(-i omega t+i k.x)`, let `y=omega^2`. The exact
quadratic characteristic equation is

```math
2eta_t y^2-(1-2eta_s k^2)y+k^2=0.
```

For eta_t nonzero,

```math
y_\pm=\frac{1-2eta_s k^2\pm
\sqrt{(1-2eta_s k^2)^2-8eta_t k^2}}{4eta_t}.
```

When eta_t>0 and k is small, both roots are real and nonnegative. At k=0,
they are `0` and `1/(2eta_t)`. The second root is an extra high-frequency
mode. It is associated with the unbounded Hamiltonian in
`degeneracy_analysis.md`; the pathology is not diagnosed merely by seeing a
fourth derivative. At larger k the discriminant may become negative, which
gives complex omega^2 and exponential/oscillatory growth. The exact onset
depends on eta_s and eta_t.

For eta_t=0, `omega^2=k^2/(1-2eta_s k^2)`. Positive eta_s gives a kinetic
singularity at `k=1/sqrt(2eta_s)` and negative kinetic coefficient beyond.
With both coefficients zero, the canonical result `omega^2=k^2` is recovered.

## Signs and background dependence

The Hessian coefficient is proportional to `m_0 n B kappa^2/D^2`. It vanishes
if there is no probe density, no timelike scalar background, or no temporal
coupling. For the commonly intended positive B, it is nonzero in the selected
background. No tachyon occurs on the small-k branch before the discriminant
fails, but absence of a tachyon does not remove the ghost-like unbounded mode.
The spatial coefficient changes the k-dependent kinetic sign.

The calculation omits metric perturbations by taking the decoupling limit
`M_Pl -> infinity`. It does not establish that gravity constraints, a
finite-size worldline, or another environmental definition cannot alter the
mode count. It does establish that a simple continuum completion with B>0 is
not automatically a stable fundamental theory.

## Numerical check

`experiments/run_v04.py` evaluates both roots from the analytic polynomial for
illustrative dimensionless eta coefficients, writes the values to CSV, and
plots omega branches. A test substitutes numeric roots back into the
characteristic polynomial. The plot is a consistency visualization, not a
physical forecast or a fit.
