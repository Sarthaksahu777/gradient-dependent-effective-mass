# ADM quadratic-action audit

Use the Einstein-static background from `self_consistent_background.md` and
ADM variables

```math
ds^2=-N^2dt^2+h_{ij}(dx^i+N^i dt)(dx^j+N^j dt),
N=1+alpha,\quad N_i=D_i chi,\quad h_{ij}=a_0^2 e^{2zeta}\gamma_{ij},
\quad psi=kappa t+pi.
```

The exact sectors before perturbation expansion are

```math
S_g=\frac{M_{Pl}^2}{2}\int N\sqrt h
[{}^{(3)}R+K_{ij}K^{ij}-K^2],
```

```math
S_psi=\int N\sqrt h\left[
\frac{(\dot psi-N^iD_i psi)^2}{2N^2}
-\frac12h^{ij}D_i psiD_j psi-V0\right],
```

with the probe current action in `continuum_limit_derivation.md`. This ADM
form retains lapse and shift until their equations are varied.

Because the background q is constant,

```math
delta Z=2kappa(pi_dot-kappa alpha),\quad
q_1=\frac{kappa}{D0}(pi_dot-kappa alpha).
```

At quadratic order the GDEM contribution is explicitly

```math
S_{GDEM}^{(2)}=-m0n0\frac{kappa^2}{D0^2}\int dt d^3x a_0^3\sqrt{gamma}
[A|D_i(pi_dot-kappa alpha)|^2
+B(pi_ddot-kappa dot(alpha))^2].
```

The spatial derivative is the background covariant derivative on the
3-sphere. For scalar harmonics, `-D²Y_l=k_l²Y_l` with
`k_l²=l(l+2)/a0²`. The flat-space expression is recovered locally at large l.

The ordinary Einstein-Hilbert ADM kinetic term contains K_ij, so it depends
on dot(zeta) and spatial derivatives of chi, but not dot(alpha) or dot(chi).
The canonical scalar has pi_dot and alpha algebraically. The dust current
action is first order in its velocity potential/current. The GDEM temporal
term is the new source of dot(alpha) and pi_ddot. Probe density perturbations
multiply F2 and therefore do not couple to pi at quadratic order about this
constant-q background; their usual metric/dust quadratic terms remain.

This is the explicit highest-derivative portion and variable structure of
the ADM quadratic system. The complete reduced scalar action after solving
the lapse/shift and dust-current constraints is not claimed in this file.
