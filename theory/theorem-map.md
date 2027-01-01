# Derivation and evidence map

Read the [paper](../manuscript/pdf/GDEM-Manuscript.pdf) with the [supplement](../manuscript/pdf/GDEM-Supplementary.pdf). The [assumptions](assumptions.md) delimit every row.

| Claim | Audit path | Independent check or boundary |
|---|---|---|
| Uniform solution | Supplement variation and expansion, fixed densitized current and two integrations by parts | Zero background gradient cancels the first-order mass correction. Retain the clock potential and dust when taking the control. |
| Proposition 1 | Quadratic action, primary preservation, direct spatial reduction and scalar count cross-check | reduction_check.py eliminates velocity and shift before differentiating. Rank at double tuning uses a positive remaining kinetic coefficient. Dipole and homogeneous reductions are separate. |
| Energy and Proposition 2 | Complete momentum square then evaluate determinant at zero and inverse radius squared | audit_algebra.py and symbolic-identities.json. Indefinite inertia alone does not classify exponents. |
| Positive temporal folds | Article §5, supplement pole reconstruction and graph derivatives | test_adversarial.py and test_static_audit.py. The isolated triple point uses rank, independently of floating-point ordering. |
| Fixed harmonic singular limits | Supplement balance equation and inner layer | Distinguish the powers −1/2 and −1/4 in exponent magnitude. Neither implies decoupling. |
| Proposition 3 | Rescale squared rate by spatial eigenvalue, normalize a single growing harmonic | Analytic argument for fixed couplings. Finite plots cannot prove this limit. |
| Prepared mode | Supplement pole normalization and discriminant isolation | reduction_check.py rational intervals and audit_algebra.py exact discriminant. No nonlinear initial-data claim. |

Machine checks start at explicit expressions. They do not formally certify the covariant variation, boundary assumptions or nonlinear constraint algebra.
