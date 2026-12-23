# GDEM paper readiness

**A — Ready for manuscript preparation.** All six corrections are closed for the bounded theoretical paper. The existing constraint reduction and independent characteristic-polynomial derivation support the central result. Both required runners exited successfully in a clean checkout and all three fresh files matched the recorded bytes. The [manifest](FINAL_REPRODUCIBILITY_MANIFEST.md) identifies the source commit, commands and hashes.

## Claim boundary

The original particle action with prescribed positive \(F\) admits the worldline rewrite \(\tilde g=F^2g\). This establishes no equivalence of gravitational theories. The continuum completion separately assumes a single-stream irrotational probe-dust current. The gravitational completion adds Einstein-Hilbert gravity and a canonical-scalar environment.

For that canonical-scalar environment and irrotational-dust probe coupled to Einstein gravity on the closed Einstein-static background, with \(B\ne0\), positive probe density, \(\kappa>0\) and generic \(l\ge2\) away from singular constraint and gauge surfaces, the quadratic system has **three scalar degrees of freedom**. The existing rank-four bracket calculation gives two first-class and four second-class constraints on a 14-dimensional phase space after elementary elimination, leaving six dimensions.

Under the same background and matter assumptions the separately reduced uncoupled comparison has two scalar pairs and already admits growth. The spatial-only \(B=0\) comparison requires its own reduction. The finite dimensionless scan shows parameter-dependent modes. Energy sign alone cannot establish growth. No universal instability, new fundamental law, experimental validation, demonstrated EFT regime or priority claim follows.

## Numerical correction

For each of 810 nonzero-\(B\) sets, take \(r_i\) from the fresh matrix eigenvalue columns and recompute \(\hat r_i\) with NumPy roots of the analytic polynomial from the row parameters. Independent nearest-root matching selected six distinct polynomial indices in every set. All reference magnitudes were nonzero. Taking maxima across all 4,860 matches without using the stored error column gives

\[
E_f=\max_i\frac{|r_i-\hat r_i|}{\max(1,|r_i|)}
=8.11041234\times10^{-11},\qquad
E_r=\max_i\frac{|r_i-\hat r_i|}{|r_i|}
=9.06771304\times10^{-11}.
\]

The historical scan's “relative” field uses the unit floor \(E_f\). Only \(E_r\) is strictly relative. The existing 80-digit benchmark covers one rational sample and leaves grid-wide conditioning unassessed.

## Historical limitations and citation

The v0.5 suite remains **collection-failed**. A literal backslash followed by n at line 117 of `v0.5/tests/test_independent_derivations.py` caused a SyntaxError before any tests ran. The original is unchanged. Neither that suite nor the incomplete root trajectory run supports the paper.

Use the verified publication record in place of the historical title. Martin Drobczyk, “A density-responsive scalar-field framework for singularity regularization and dynamical dark energy.” *Classical and Quantum Gravity* **42**, 225016 (2025). [DOI 10.1088/1361-6382/ae1ac1](https://doi.org/10.1088/1361-6382/ae1ac1), [arXiv:2506.12464](https://arxiv.org/abs/2506.12464).
