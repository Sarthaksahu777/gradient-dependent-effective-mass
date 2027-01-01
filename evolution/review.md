# Adversarial review and verdict

These are three internal passes. AI assistance was extensive. No outside reviewer was contacted.

## 1. Mathematics

- **Try a high-frequency eigenbasis with a bounded spectral abscissa.** That argument is incomplete near collisions. The proof instead splits off a skew rotation, treats finitely many low matrices by their exponential series, and never needs diagonalization of the slow block.
- **Attempt a uniform reduction based on the sign of A/B alone.** Failed. For C=R=1, a₀=1/8 and b positive, the quadrupole squared rate diverges like 1/b. At a₀=1/4 it diverges like √(13/b). The strict threshold in Theorem 2 handles both failures.
- **Attempt to extend the uniform estimate to the fixed norm.** Failed. A unit initial T produces an acceleration divided by k of order 1/√|b|. Theorem 2 scales that coordinate and only compares the four projected observables. The exact pulse also proves sharpness.
- **Check parity and signs without iterating.** The second script prescribes the exact fast frequency squared O and the U component j of the graph. It sets g₁=−cj/(1+O), w=1/(Oj), u=(O−D_f)w. Direct symbolic substitution into the six-dimensional generator annihilates the oscillator and projected slow residuals. This check includes the sign of the resolvent in supplement F.
- **Test the exponential endpoint.** The leading kernels have dimensions four and two respectively. A Jordan block there could cost derivatives. Rank and characteristic identities exclude it. Only the rescaled endpoint norm is claimed for a₀=0.

## 2. Physics

The lapse still has dynamics on the nonzero temporal branch. In the Hamiltonian −UT makes the energy unbounded at fixed nonzero T. An oscillatory fast solution does not remove a ghost or justify discarding the oscillator. Even the lower-order branch retains a real growing exponent. Positive finite-time bounds are compatible with both statements.

The earlier quadrupole delay has no bearing on a nonlinear lifetime. Its positive A and B place it outside the Sobolev region. The present results do not transfer to moving backgrounds, entropy or vorticity modes, multistream data, a microscopic regulator, a vanishing clock gradient or compact-space second-order consistency. The generalized curvature example changes the mass law and is a counterexample to universality of the numerical threshold. It is not a proposed cure.

## 3. Computation

The symbolic charpoly check initially compared different SymPy symbols with the same printed name because of assumptions. The polynomial indeterminate is now assumption-free. The tuned positive-b fourth root is real. The 1/√2 factor belongs only to the growing complex quartet for negative b. Tests cover both signs.

The 75-digit check uses an unnormalized determinant built from the action coefficients. The matrix exponential test uses an independently assembled first-order generator in scaled coordinates. Neither high working precision nor a small lift residual proves uniformity. The analytic bounds supply that step. The old 945-set workflow was outside this investigation.

## Verdict C — narrow mathematical contribution with a defensible result

The main gain over the parent is a uniform operator result with a sharp singular-limit distinction. The fixed static geometry, linearized state space, parameter-dependent topology and unresolved equivalence with other slow-fast systems limit the claim. Before a journal decision obtain specialist review of the data norm, the exact projector and the family of admissible perturbations. Confirm attribution and AI disclosure with the author. No publication, merge or release is authorized by this local result.
