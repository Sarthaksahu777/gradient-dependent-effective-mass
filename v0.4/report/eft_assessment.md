# EFT assessment

The reduced continuum toy can be treated as a low-energy derivative expansion
only if its higher-derivative scales lie above the frequencies and wave
numbers of interest. A necessary smallness condition is

```math
|eta_s|k^2\ll1,\qquad |eta_t|omega^2\ll1.
```

One may define a provisional cutoff `Lambda` satisfying
`Lambda << min(1/sqrt(|eta_s|),1/sqrt(|eta_t|))`, where nonzero coefficients
are used. This is a regime condition, not a UV completion. Neither the GDEM
prompt nor the current numerical project supplies values for A, B, n, kappa,
or a microscopic cutoff, so no numerical EFT window is established.

For an order-reduced low-energy expansion, the leading equation is
`pi_tt-nabla^2 pi=0`. It may be used **inside terms already proportional to
eta** to replace `pi_tt` by `nabla^2 pi` and `pi_tttt` by `nabla^4 pi`, with
errors of the next order in `eta Lambda^2`. This keeps the light branch and
discards solutions whose frequency is of order `1/sqrt(|eta_t|)` only when
that scale is outside the chosen EFT domain. It does not prove the underlying
fundamental theory healthy, and it is not justified unless coefficients are
perturbative and the cutoff separation holds.

No cutoff, operator basis, UV completion, radiative stability, or matching
calculation is provided. Current v0.3 particle simulations use no EFT
truncation because they integrate the prescribed-background particle action
directly; they do not evolve the environment.
