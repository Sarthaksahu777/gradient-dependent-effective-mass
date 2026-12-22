# Probe dynamics analysis

## Frozen homogeneous density

This is the v0.4 benchmark. Set the continuum probe current to a prescribed
homogeneous n0 and U=(1,0). It gives the translation-invariant Fourier
operator and nonzero temporal acceleration Hessian for B n0 kappa nonzero.
It has no probe density or velocity equations and no compensating response.

## Dynamical pressureless probe matter

Use the irrotational current action in `continuum_limit_derivation.md`. Around
the constant-q benchmark, `F=1+F2+O(pi^3)` with F2 quadratic. For
`n=n0+delta n`,

```math
nF=n0+delta n+n0F2+delta n F2+O(pi^3).
```

The term `delta n F2` is cubic, and the probe velocity perturbation enters
the current/line-element action at quadratic order independently. Therefore
the pi acceleration Hessian from `n0 F2` survives the inclusion of dynamical
probe positions/density **at quadratic order about this exact background**.
This statement depends on `qbar` constant and Fbar=1. If qbar has a nonzero
gradient, F has linear perturbations and density/velocity cross terms can
appear at quadratic order.

The conclusion does not establish full gravitational stability. In ADM
gravity the lapse also enters the quadratic higher-derivative combination,
and the constraint count can change.

## Finite-size probes

One possible regulator is a body profile w_R(ξ), normalized to one, with
`F(z)` replaced by `integral d^3ξ w_R(ξ)F(z+ξ)` in a body-frame effective
action. At wavelengths `kR<<1`, its Fourier form factor approaches one, so
the continuum coefficient is recovered at leading order. At `kR~1`, the
profile suppresses or reshapes the spatial response. Internal degrees of
freedom, binding stresses, and the correct covariant extended-body action
can add terms and constraints; this simple smearing is an EFT regulator, not
a derived microscopic model. A finite spatial size alone does not remove the
temporal derivative dependence.

## Physical model labels

- Finite sum of worldlines: localized distribution; no bulk Fourier
  dispersion relation.
- Coarse-grained frozen probes: homogeneous coefficient, no probe response.
- Conserved dynamical dust current: probe response included; the benchmark
  Hessian remains in the scalar block at quadratic order.
- Finite-size body: depends on its covariant profile/action; not uniquely
  determined by point-particle GDEM.
