# v0.5.1 complete scalar constraint result

## Conclusion

For the v0.5 canonical-scalar environment plus irrotational probe-dust
completion, with `B != 0`, `kappa>0`, and nonzero probe density, the
additional higher-derivative degree of freedom survives the gravitational
reduction. This is established independently in the exact homogeneous
unitary-gauge action and in the generic `l>=2` scalar-harmonic quadratic
Dirac system.

## Evidence

1. Expanding the full EH, scalar, current, and GDEM sectors gives the
   complete harmonic quadratic action in
   `complete_quadratic_scalar_action.md`.
2. The full canonical Hessian gives the exact primary relation
   `p_alpha+kappa p_Q=0`. In variables
   `r=Q-kappa alpha`, `s=alpha`, this is `p_s=0`, while `p_r=p_Q` is
   unconstrained by the Hessian.
3. For `l>=2`, the explicit constraint matrix has rank four: two
   first-class constraints and two second-class pairs. The algorithm closes
   with no new constraint on `p_r`. The reduced phase space has dimension
   six, or three scalar degrees of freedom versus two in GR plus the
   canonical environmental scalar and pressureless dust.
4. In homogeneous scalar-clock gauge, the exact action has rank-two Hessian
   in `(dot a,dot N)`, no primary or secondary constraints, and an
   unconstrained `p_N`. The B=0 baseline has a lapse primary constraint and
   its Hamiltonian secondary, leaving one homogeneous degree; B nonzero
   leaves two.
5. Unit-clock and scalar-retaining descriptions agree because
   `r=dot(pi)-kappa alpha` is invariant under the linear time
   reparametrization and becomes `-kappa deltaN` in unitary gauge.

## Scope

The generic inhomogeneous count uses the v0.5 scalar spatial gauge
`h_ij=a^2 exp(2 zeta) gamma_ij`; the shift constraint is retained. The
`l=1` matrix has a rank drop from residual scalar spatial-coordinate
freedom and needs the shear variable restored for a separate mode count.
The homogeneous `l=0` sector is independently and exactly reduced.

The additional degree count is a result about this quadratic completion.
It does not make the Einstein-static background stable or establish an EFT
cutoff. For B>0, the reduced Hamiltonian has an independent negative
`p_alpha^2` direction for generic `l>=2`. For B<0, the new momentum term
has the opposite sign, while the Einstein-static potential remains
unstable. A/B, harmonic number, and background restrictions are explicit
in `reduced_hamiltonian.md`.

The symbolic checks and the exact-rational `l=2` preservation sample are
reproducible with `../experiments/run_v051_checks.py`; the latter returns zero
for all six constraint time derivatives after solving the shift/current
multipliers.
