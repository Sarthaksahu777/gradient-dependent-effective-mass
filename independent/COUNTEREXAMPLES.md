# Falsification attempts

## Within the proposed static theorem

- **No counterexample found.** A normalized mass \(F=\exp[c(q-q_0)^2/2]\) has no gradient slopes, yet at \(c=C/(R q_N^2)\) it makes V zero for every harmonic. This defeats a criterion using only the spatial gradient slope. The shifted V in the actual proposition includes this term. Sections 2 and 3 of MATHEMATICAL_AUDIT.md leave a positive surviving mass even in this simultaneous tuning.
- **No counterexample from mixing.** Varying a smooth coefficient of \((q-q_0)G_t\) or \(G_t^2\) cannot restore a missing quadratic velocity. The former is at least cubic and the latter quartic. The positive regular factors D, H and S forbid a second kinetic cancellation after eliminating the auxiliaries. A singular field transformation that divides by the vanishing slope does not preserve initial data.
- **No extra radial resonance.** The nearest suspicious fourth-order scalar spatial value is \(24448/521\), close to 48 but different. Orders above four cannot reach the allowed next eigenvalue. See audit section 5 and identities.txt. This only tests one symmetry sector.

## Successful counterexamples to broader interpretations

1. **Removing the constant-gradient assumption.** Let \(x=G_t\) and \(F=\exp[c(x-x_0)+d(x-x_0)^2/2]\) with \(x_0>0,c\ne0,d=-c/(2x_0)-c^2\). At \(Y^2=x_0\), \(F_x=c\) but \(F_{YY}=2c+4x_0(d+c^2)=0\). Conversely c zero and d nonzero gives zero slope with nonzero curvature. Both laws are positive. This is a pointwise kinetic counterexample, not an on-shell count across an evolving singular surface.
2. **Ignoring current response.** On clock slices take \(F=1+B Y^2,\ B<0,\ |B|Y^2=1/2\), and \(|D\ell|^2=m^2 F^2\). Then \(v^2=1/2\). The reduced E curvature in section 8 vanishes although \(F_{YY}=2B\ne0\). This defeats a raw velocity test on flowing data. It does not change the comoving static count.
3. **Extending generic counts to exceptional harmonics.** A normalized smooth mass with the first example's tuning gives no local homogeneous pair at fixed number and zero temporal slope because the lapse imposes X zero. The dipole has no curvature coordinate in its conformal Killing gauge. Neither case is covered by the proposition.
4. **Equating rapid motion with weak coupling.** The original mass law itself at \(A=9/16,B=-9h^2/4\) in unit parameters gives \(h\alpha_2\to14/(15\sqrt{13})\) for the forcing of audit section 6. This coefficient diverges before rescaling by h. It challenges uniform perturbation theory for a growing fast excitation. It says nothing universal about a prepared low-frequency sector.
5. **Inferring spatial control from one oscillator.** At the exact parameters of the proposed physical example, a normalized l=5 growing oscillation gains about 1839 over the quadrupole e-fold. Arbitrarily high harmonics give arbitrarily large gains. This disproves a general finite-time Sobolev estimate from the isolated quadrupole test. It does not falsify its eigenvalue.
6. **Treating the first clock threshold as monotone approach to failure.** The scalar speed crosses 0.15 three times in events.txt. The first local minimum stays positive. The final zero is a separate event.
