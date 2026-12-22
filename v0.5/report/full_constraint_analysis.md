# Full constraint-analysis status

## Principal Hessian

Let `eta_t=m0 n0 B kappa²/D0²`. The highest-time-derivative ADM term is
`-eta_t(pi_ddot-kappa dot(alpha))²`. In coordinates `(pi_ddot,dot(alpha))`,
its Hessian is

```math
-2eta_t\begin{pmatrix}1&-kappa\\-kappa&kappa^2\end{pmatrix}.
```

For eta_t nonzero it has rank one, not two. If `Q=pi_dot`, the principal
momenta obey

```math
p_Q=-2eta_t(\dot Q-kappa\dot alpha),\qquad
p_alpha=2eta_t kappa(\dot Q-kappa\dot alpha),\qquad
p_alpha+kappa p_Q=0.
```

Thus restoring gravity changes the fixed-metric Hessian structure: the
acceleration term is degenerate in the enlarged `(Q,alpha)` sector and
produces a primary relation at principal quadratic order. The shift has no
time derivative in this principal term. The full theory also has spatial
diffeomorphism constraints and dust-current constraints.

## What is and is not established

- The fixed-metric oscillator has no primary acceleration constraint and an
  unbounded Ostrogradsky Hamiltonian.
- In the ADM quadratic principal sector, the lapse participates in the
  higher-derivative combination and the Hessian is singular. The fixed-metric
  Hamiltonian cannot be transferred without reduction.
- A singular Hessian alone does not prove ghost freedom. One must calculate
  the full primary constraint algebra, preserve constraints to find
  secondaries, fix gauge, solve lapse/shift and dust variables, and count the
  reduced phase space.
- That full Dirac reduction is not completed here. There is no identified
  mathematical obstruction to doing it. The uncomputed object is the
  complete scalar-harmonic quadratic action and its canonical constraint
  algebra with spatial-curvature terms, lapse and shift, the current-potential
  dust variables, and the lapse-dependent derivative term retained
  simultaneously. Eliminating lapse before forming momenta would discard
  the new primary relation. No secondary constraint or reduced phase-space
  count has been calculated, so the extra-mode fate cannot be inferred from
  this principal block.

Therefore gravity restoration makes the degree-of-freedom result **unresolved**.
Neither “the ghost certainly survives” nor “gravity cures it” is justified.
