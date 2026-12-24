# Internal pre-release assessment

The direct spatial Legendre transform, tuned constraint closure, characteristic determinant, positive-B boundary and exceptional kinetic blocks are derived in the [supplement](../manuscript/supplementary-material.pdf). The [classification table](master-classification.md) specifies assumptions for each count. The [verification note](verification-note.md) gives the corrected fixed-momentum limit. The phase plot varies two couplings on one slice. The numerical archive spans multiple slices.

The analytic inputs to symbolic regeneration are the integrated extrinsic-curvature identity, the conformal curvature expression after integration by parts, the static background identities and the linear response of q. The scripts expand the remaining mode terms, check the two Legendre transforms separately, and compare two formulations of the spectrum. The previously reported missing parenthesis in (S22) was absent from the supplied source. Both U and W are balanced.

The flat expanding result assumes an on-shell comoving background. The local data in Appendix B establish a regular example. Appendices D through G establish lifting along a homogeneous family, formal solvability in the growing even zonal sector, finite-time transfer and regular current reduction. General continuation and stability remain [open](open-questions.md).

The [test log](../verification/science.txt) covers the four test directories. The historical v0.5 collection error came from a trailing literal backslash-n. Its removal preserved the test expressions. The [regeneration log](../verification/science.txt) reports both root comparisons and their worst parameter sets. The [archive check](../verification/science.txt) uses stored files separately.
