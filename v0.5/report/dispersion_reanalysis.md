# Dispersion reanalysis

The dispersion relation is derived from the action in
`independent_quadratic_action.md`, not copied from the v0.4 oscillator.
Writing y=omega² gives

```math
2eta_t y^2-(1-2eta_s k^2)y+k^2=0.
```

## Limits

| Limit | Equation / behavior | Classification |
|---|---|---|
| A=B=0 | `omega²=k²` | Canonical scalar. |
| A=0, B>0 | `2eta_t y²-y+k²=0`; at k=0 roots 0 and `1/(2eta_t)` | Extra higher-time-derivative mode; Hamiltonian unbounded. Roots are real/nonnegative while `1-8eta_t k²>=0`. Beyond that their discriminant is negative. |
| A=0, B<0 | Product of roots `k²/(2eta_t)<0` for nonzero k | One negative omega² (tachyonic branch) and an unbounded higher-derivative Hamiltonian. |
| A>0, B=0 | `omega²=k²/(1-2eta_s k²)` | Positive kinetic coefficient below `kcrit=1/sqrt(2eta_s)`; zero at kcrit; wrong-sign kinetic and negative omega² above. |
| A<0, B=0 | `K=1+2|eta_s|k²` | No kinetic sign flip in this truncated model; this does not certify the full theory. |
| n0=0 | eta_s=eta_t=0 | No probe coupling and no GDEM quadratic operator. |
| kappa->0+ | eta_s,eta_t tend to zero | Formal limit; at kappa=0, Z=0 and scalar-comoving u is undefined. |
| Long wavelength, eta_t>0 | `omega²_light=k²+2(eta_s+eta_t)k^4+O(k^6)` | Perturbative light branch; extra branch tends to `1/(2eta_t)`. |
| Short wavelength | Controlled by K(k) and discriminant | The quadratic EFT-like truncation cannot be extrapolated past its derivative scales without further terms. |

For eta_t>0, K>0, and nonnegative discriminant, both roots are nonnegative
because their sum and product are positive. The high-frequency root is still
associated with the unbounded Hamiltonian; real frequency does not imply
positive energy. If eta_t<0, the roots have opposite signs for k nonzero.

## Relation to v0.4

The benchmark reproduces v0.4's coefficients, K(k), Hessian, Hamiltonian,
and polynomial exactly for the frozen continuum limit. The new result is the
derivation from the original point action after a stated continuum
coarse-graining step. The finite-discrete system has localized coefficients,
so it has no identical bulk dispersion polynomial. The static C4 calculation
remains a separate `integral dx F` proxy. No algebraic discrepancy was found;
the important correction is model scope.
