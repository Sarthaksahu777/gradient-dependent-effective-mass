# Final research closure report

**Investigation date:** 23 December 2026  
**Scope:** unmodified v0.5.1; all new calculations and reports are under
`v0.5.1/closure/`.

## Closure findings

1. **Independently verified mathematics.** The canonical momenta,
   elementary second-class pairs, six-constraint Poisson matrix, determinant
   `e^2(d-e)^2`, Einstein-static expression for `d-e`, multiplier
   preservation equations, and reduced normal-mode characteristic
   polynomial were reconstructed directly. Exact symbolic checks are
   recorded by `canonical_audit.py`. The proposed polynomial is correct for
   the displayed reduced Hamiltonian. Its roots agree with the independent
   six-dimensional matrix eigenvalues to maximum relative error
   `8.2e-11` over the declared scan.

2. **Constraint count.** For generic `l>=2`, positive probe density and
   `B!=0`, the nontrivial constraint matrix has rank four, with two
   first-class constraints and two second-class pairs. From 14 phase-space
   dimensions,
   `14-2(2)-4=6`: **three scalar degrees of freedom**. The uncoupled
   canonical-scalar plus irrotational-dust baseline has two.

3. **Gauge fixing.** With `Gamma=(Phi_t,p_chi-C_t)` and clock conditions
   `(pi,Q)`,
   `G=[[0,-kappa],[kappa,0]]`, so `det G=kappa^2 != 0`. The conditions are
   independent on the extended phase space; preserving `pi=0` gives `Q=0`,
   and preserving `Q=0` fixes the remaining time-gauge multiplier. The
   invariant `r=Q-kappa alpha` remains `-kappa alpha`; the temporal pair is
   not gauged away. The `l=1` spatial conformal-Killing residual remains
   outside this time-gauge check and needs the shear restored before a count.

4. **Additional mode.** The `B!=0` temporal mode survives all generic
   `l>=2` constraints. The primary degeneracy relation constrains the
   momentum in the null Hessian direction; it does not set the invariant
   temporal momentum to zero. At `B=0`, the Hessian rank changes and the
   original action must be reduced separately.

5. **Normal-mode spectrum.** The root type depends on the full parameters.
   In the representative `x=y=1,l=2,A=0,kappa B=+10^-4` scan point, the
   roots are approximately `+/-0.80645`, `+/-2.48017 i`, and
   `+/-212.11671 i`: a baseline growing pair, a low oscillatory pair, and a
   high oscillatory pair. Changing only B to `-10^-4` makes the high pair
   real, `+/-212.14735`. Across sampled positive-B points, complex
   growth/oscillation quartets also occur for portions of the A=0 and A>0
   grids. An unbounded Hamiltonian for B>0 is not by itself an exponential
   instability.

6. **Einstein-static baseline instability.** The separately derived
   `A=B=0` spectrum already has a real growing/decaying pair in sampled
   `l>=2` modes; its homogeneous mode is also unstable. These ordinary
   Einstein-static instabilities are not attributed to GDEM. The scan
   isolates additional behavior beyond that baseline.

7. **Spatial-only branch.** For `A!=0,B=0`, derivation from the original
   action leaves no additional temporal pair and two generic inhomogeneous
   scalar degrees of freedom. For positive A, the scalar kinetic factor
   changes sign at `k_s=(2 eta_s)^-1/2`; above it the lapse-eliminated
   momentum form has a wrong-sign direction. Negative A avoids that
   particular crossing but retains the ES baseline instability. The branch
   is potentially usable only below an independently justified cutoff;
   none is supplied.

8. **EFT.** The conditions `|eta_s| Lambda^2<<1` and
   `|eta_t| Lambda^2<<1` are necessary but no physical cutoff, probe spacing,
   body size, higher-operator suppression, strong-coupling estimate, or UV
   completion is specified. The extra mode cannot be placed inside or
   outside a physical EFT. The finite-worldline point source additionally
   needs short-distance regularization; the continuum result needs a
   nonempty coarse-graining window.

9. **Established prior art.** Variable-mass particle mechanics and its
   conformal metric representation are established. Derivative-dependent
   conformal matter metrics, scalar-fluid derivative interactions,
   stress-energy couplings, and Hamiltonian degeneracy tests also have
   established prior art. Drobczyk (2025) uses projected stress energy in a
   scalar potential, with a different coupling from the GDEM density
   gradient. De Vicente (2026) studies a scalar-controlled material mass
   scale without the GDEM density-gradient source.

10. **Potentially distinct contribution.** The possible specialized
    difference is the sequence from a selected composite rest-frame density
    through a logarithmic map and projected gradient squares into a
    variable particle mass, together with the explicit ES constraint
    analysis. The targeted search did not locate the exact sequence, but
    this does not establish priority. No distinct calibrated observable is
    demonstrated; at fixed F, the trajectory law is standard.

11. **Paper readiness.** A cautious model-specific mathematical or
    negative-result manuscript can be drafted. The work is not ready to
    claim a new fundamental theory, universal ghost freedom, an EFT
    completion, or empirical support. The exact composite-source priority
    needs expert literature review, but no missing calculation is essential
    to the limited generic `l>=2` constraint claim. The `l=1` case is
    explicitly excluded.

## Overall outcome: C

**C. Defensible mathematical/negative-result research contribution.** The
evidence supports a model-specific additional-degree-of-freedom result for
the canonical-scalar and irrotational-dust ES completion with `B!=0`, plus a
parameter-dependent linear spectrum and a separately derived spatial-only
branch. It does not establish a new fundamental theory or a distinct
physical prediction of the full GDEM prescription.

## Single most defensible research claim

> In the specified canonical-scalar plus irrotational-dust Einstein-static
> completion, a nonzero temporal coefficient B leaves one additional scalar
> canonical pair after the full generic `l>=2` constraint and clock-gauge
> reduction; the mode's linear root type is parameter dependent, and the
> separately derived `B=0` spatial-only branch removes this temporal pair
> but develops a positive-A spatial kinetic sign change above `k_s`.

The point-particle action remains a variable-mass/conformal mechanics model;
the claim is about this explicit gravitational completion and its
consistency, not about all possible environments or ultraviolet theories.
