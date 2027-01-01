# Source of truth

| Question | Authoritative source | Resolution |
|---|---|---|
| What belongs to this candidate? | [Manifest](../SHA256SUMS.txt) and tag v1.0.0-rc.1 | Manifest covers every tracked file except itself. Local recovery archives and outreach are outside the research tree distributed to reviewers. |
| Which manuscript? | [main.tex](../manuscript/main.tex) includes main-results.tex. [supplementary.tex](../manuscript/supplementary.tex) includes derivations and supplement-limits.tex. | The PDFs under manuscript/pdf are builds of these sources. Summary is an entry point only. |
| Which derivation? | [Claim map](../theory/theorem-map.md) | Use the regular clock reduction and direct spatial branch. Substituting B=0 into the inverse kinetic coefficient is singular. |
| Which code? | src/upstream plus verification | Selected historical source from static audit 7d74cf6, with orchestration, algebra checks and build tools in verification. Use the guide for entry points. |
| Which numbers? | src/upstream/v0.5.1/closure contains reference CSVs and generator. data/static-run contains fresh outputs. | Identical matched rates on the grid. Rounded near-tuned spectra can lose roots, so exact tuning takes precedence. |
| Which graphics? | data/static-run/figures and tables | Generated copies correspond byte for byte to the TeX inputs under manuscript. The two locations distinguish run products from standalone build inputs. |
| Which history? | [History](research-history.md) and parent Git tree | Prior expanding, trajectory and nonlinear studies are outside the paper. The previous local review and pre-publication dossier are retained offline. |

The early interpretation of longer growth time as an improvement is inadequate because the reference itself grows and the continuum rate diverges. The earlier 14-test subset excluded a grid comparison. This candidate exercises both active modules in full. Cross-version priority and second-order integrability remain open.
