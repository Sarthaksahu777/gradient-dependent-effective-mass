# GDEM final pre-manuscript red-team audit

**Audit date:** 23 December 2026

**Scope:** committed history through `v0.5.1/closure/`, plus inspection of the
current working-tree v0.5.1 source, reports, tests and outputs. All new audit
material is in this directory. No historical file was edited.

## Executive finding

The most defensible result is a specialized canonical analysis, not a new
fundamental theory claim. For the specified closed Einstein-static (ES)
quadratic completion with a canonical environment scalar and irrotational
probe dust, the generic nonzero-temporal-coupling branch has three scalar
canonical pairs. The uncoupled scalar-plus-dust baseline has two. The audit
independently reconstructed the constraint matrix, constraint-gradient
independence, clock gauge matrix, reduced determinant and normal-mode
polynomial. These checks support the reported count and finite-grid spectrum
within their stated domain.

The temporal-coupling degree-of-freedom statement applies only for `B != 0`,
`l >= 2`, positive probe density, `kappa > 0`, and a regular generic
constraint chart on the ES background. It does not follow for the original
prescribed-background point-particle action by itself or for arbitrary
environmental matter. The `l=0`, exceptional `l=1`, zero-density and `B=0`
branches must remain separate.

The root point-particle action is exactly rewritable as a geodesic action for
`g_tilde=F^2 g` when `F>0`. This is point-action/trajectory equivalence, not
equivalence of complete gravitational theories. The root trajectory code
uses prescribed `q` profiles; the `Tuu` environment helpers are not wired
into those runs. The v0.4 toy, v0.5 flat-FLRW example and v0.5.1 ES canonical
completion are different calculations.

The novelty boundary is narrow. Established prior art already covers
generalized physical metrics, derivative-dependent conformal couplings,
scalar-fluid derivative interactions, EMT-coupled fields, and Hamiltonian
degeneracy methods. Drobczyk (2025) is a close density-source precedent, but
uses a rest-frame stress scalar in a potential. No exact match for the
complete GDEM composite sequence was established in this bounded targeted
search; that is not proof of priority. The paper should claim a model-specific
constraint/stability analysis, not priority for broad GDEM or a new universal
force. Primary-source references and operator comparisons are in
`17_literature_verification.csv` and `18_novelty_red_team.md`.

## Adversarial verification results

### Repository and provenance

The active branch is `v0.5.1` at
`eaa95cb3d13dbfc255d38a4e7084fbde24407c05`. The closure commit adds 21 files
under `v0.5.1/closure/`; the parent and earlier version snapshots are
recorded in `01_repository_integrity.md`. No tracked v0.2-v0.5 file changed
in that commit. However, the v0.5.1 README, source, experiments, reports,
tests and results were untracked at audit time. Thus the committed closure
does not by itself preserve the working source said to generate several
v0.5.1 reports and outputs.

Test results: root 18 passed; v0.4 8 passed; v0.5 collection failed with a
SyntaxError from a literal `\\n` at line 117, so zero tests ran; working-tree
v0.5.1 3 passed. The closure canonical audit and this audit's symbolic
reconstruction passed. Exact environment versions and commands are in
`01_repository_integrity.md` and `14_reproducibility_report.md`.

The fresh headless output run was incomplete. In a blank temporary output
directory, the root runner wrote twelve data CSVs, then stopped advancing
before its figure/table stage or the next version runner. After no further
output or file changes for an extended period, the process was interrupted.
This is not an end-to-end clean reproduction. Existing CSVs/PNGs are not
counted as fresh-run evidence. The full runner finding is recorded in
`14_reproducibility_report.md`.

### Mathematical and canonical checks

- The projector `h^{mu nu}=g^{mu nu}+u^mu u^nu` is the orthogonal projector
  for signature `(-,+,+,+)` and `u.u=-1`. The scalar definitions and
  dimensionful/natural-unit conversion are audited in files 03-04.
- The logarithm requires `1+rho_E/rho_* > 0`; `F>0` is additionally required
  for a regular positive conformal particle metric. These domain assumptions
  are not automatic for arbitrary stress tensors or sources.
- The particle variation, force, Hamiltonian and flat prescribed-background
  limits are audited in file 05. Metric and scalar variations, worldline
  source terms, distributional caveats and the on-shell Noether identity are
  audited in files 06-07. There is no general nonlinear solver for arbitrary
  source configurations.
- For `B != 0`, elementary pairs leave a 14-dimensional phase space. The
  six nontrivial constraint gradients are independent (generic minor
  `kappa*mu*s^2/3`); the constraint bracket rank is four, giving two first-
  class and four second-class constraints. The clock conditions add two
  independent gradients and have bracket determinant `kappa^2`. Hence
  `14 - 2*2 - 4 = 6` reduced dimensions, or three scalar pairs. The
  uncoupled ES scalar-plus-irrotational-dust baseline has two pairs.
- The extra reduced term is
  `H_extra=-D0^2 p_alpha^2/(4 a^3 rho_d B kappa^4)`. Its sign is negative
  for positive B and positive for negative B under the stated positive
  prefactors. This energy sign alone does not prove exponential growth.
- The six-dimensional evolution matrix determinant and independent
  momentum-elimination determinant agree exactly with the characteristic
  polynomial. The scan has 4860 roots over 810 nonzero-B sets and 540 B=0
  comparison rows. The reported `8.11e-11` uses a unit-floor normalization;
  true root-relative maximum is `9.07e-11`. An 80-digit check at one exact
  rational point finds `1.42e-13` maximum absolute difference. This is not
  an exhaustive conditioning study. Details: files 08-15.
- The B=0 branch was re-derived from the original action. Its generic count
  is two pairs; positive A has a kinetic-sign crossing. The ES baseline
  already has a growing mode, so that instability is not a coupling-induced
  discovery. File 13 states the branch conditions and limitations.

### Physical interpretation and claims

The mode scan contains real growing/decaying pairs, oscillatory pairs and
complex quartets for parts of the finite grid. Their occurrence depends on
parameters and harmonic number. No measured parameters, physical cutoff,
strong-coupling scale or validated EFT band is supplied. A universal
high-harmonic gradient-instability claim therefore does not follow. The
negative-energy direction should be described explicitly; “Ostrogradsky
ghost” is too broad without a theorem and regime-specific analysis.

The specified covariant action gives an on-shell total conservation identity.
The available check is structural, not a componentwise nonlinear numerical
solution, and idealized point-source products may require regularization or
finite-size assumptions. Full distinctions among point particles, discrete
worldlines and coarse-grained dust are in files 06-07.

The claims matrix and safe terminology are in files 19-20. The claim sheet,
reproduction manifest, referee decision and correction list are files 22-25.

## Referee-style decision

**Verdict B — Manuscript preparation is justified after specific
reproducibility, citation and reporting corrections.** The exact corrections
are listed in `25_REMAINING_CORRECTIONS.csv`. They concern source provenance,
completion of the clean runner, one historical test-collection error if that
suite is represented as validated, and precise bibliography/error wording.
They do not require reopening the physical model or inventing new couplings.

Mathematical confidence in the audited generic constraint count and
characteristic polynomial: **high (about 0.9)**. Confidence that the overall
work is currently in a publishable manuscript-ready state: **moderate (about
0.75)**, chiefly limited by incomplete source provenance and the unfinished
clean-output run. Novelty confidence is lower: the action-level difference
looks specialized and potentially distinct, but priority is unresolved. This
verdict is professional judgment, not evidence that a journal would accept
the work.

No manuscript has been drafted. The audit stops here.
