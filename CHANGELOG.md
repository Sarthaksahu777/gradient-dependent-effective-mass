# Static spectrum audit

- Added an independent matrix formulation and comparisons of all 5,400 individual labels. Fixed loss of rational offsets in array classification and added a spatial solver for nearly singular cases.
- Derived collision ordering at fixed positive temporal coupling and inertia after constraint reduction. Rebuilt the article and supplement.
- Included harmonic figures in the normal reproduction run, added a separate build output option and placed the new checks in the isolated workflow.
- Replaced the landing page and added [audit results](docs/static-audit.md) and [literature comparisons](docs/literature.md). Original release notes follow.

# Paper 1 release changes

The release is based on Git commit 1be5926c7f9ec00ba7a2344afd06d435fb86fc80 and the subsequent review snapshot. It adds the confirmed author and affiliation, AI disclosure, focused future work, the limiting curvature residue, an explicit complexification argument, DOI corrections and an isolated reproduction runner. The [manifest](verification/manifest.tsv) identifies the release payload. The remaining notes record the scientific changes since the previous candidate.

## Article

- Updated the abstract, discussion and conclusion in manuscript/main.tex. Preserved the original static action, sign proof and tuned constraint chain.
- Added manuscript/dust-proof.tex for the stationary mass-law assumptions and direct dust-potential reduction. Eliminating the lapse by reconstruction avoids taking a singular inverse at zero temporal slope.
- Reworked manuscript/signature.tex. Separated rate and time percentages, derived the exact discrete instability bands and established the forward evolution obstruction. Added manuscript/figures/harmonics.pdf as Figure 2. The original growth comparison is now Figure 3.
- Rebuilt manuscript/main.pdf and the one-page docs/research-summary.pdf. Updated both source formats of the summary.

## Supplement

- Qualified the symplectic pairing as on shell in transition.tex. The rejected off-shell test and its corrected identity are in independent.
- Added fast.tex in Appendix C, including the cubic lapse projection, normalization and restricted second-order response.
- Added radial.tex in Appendix D. The direct action with shift retained gives a separate determinant and exact nonresonance proof. Kept the earlier cubic and quartic calculations as comparisons.
- Added endpoint.tex in Appendix E. The regular parametrization explains the earlier adaptive failure and distinguishes three threshold crossings from the terminal clock boundary.
- Rebuilt supplementary-material.pdf. The longer computations stay in the supplement and executable evidence.

## Software and evidence

- Preserved the separately developed investigation in independent, including failed searches and source. Reports there describe the previous comparison. Newly generated results for this revision are under verification/run/audit.
- Added scripts/review_checks.py to run seven independent programs in temporary storage and compare exact radial data without changing the archive. Added scripts/harmonics.py for symbolic discriminant checks, numerical matrix matching, CSV and the new vector figure.
- Added tests/test_review.py for the spectrum transitions, static cubic source, radial means and nodal events. Repeated all four test directories. Existing tolerances were retained.
- Use verification/check_manifest.py for a portable check of the distributed files.
- Updated README.md, completion decision, classification, methods, limitations, results, verification instructions and remaining questions. Historical snapshot documents and older versioned reports remain evidence of earlier stages.
