# Derivative-Dependent Environmental Mass Couplings

**Gravitational Constraints and Stability**

GDEM (gradient-dependent effective mass) is an independent theoretical investigation of a probe whose effective mass depends on the spatial and flow-parallel gradients of a logarithm of environmental rest-energy density. The manuscript analyzes one gravitational completion: Einstein gravity, a canonical scalar clock, and positive-density irrotational probe dust on a closed Einstein-static background.

| | |
|---|---|
| **Research question** | What follows if a probe mass depends on spatial and temporal gradients of an environmental energy-density scalar, and does the lapse constraint remove the resulting scalar mode? |
| **Completion** | Canonical scalar with timelike gradient, irrotational dust current, closed Einstein-static geometry of radius \(a\). |
| **Degree-of-freedom result** | For nonzero temporal coupling \(B\), positive densities, and generic scalar harmonics \(l\ge 2\): **three** scalar canonical pairs. The uncoupled scalar-plus-dust system on the same background has **two**. |
| **Stability result** | \(B<0\) forces an additional real growth rate above \(1/a\). The uncoupled Einstein-static background already has a real growth rate below \(1/a\). |
| **Status** | Prepared for academic review. Unpublished. Not peer reviewed. Not experimentally tested. Author name unconfirmed. No license selected. |

The degree-of-freedom count and the stability bounds are properties of this completion and background. Derivative-dependent matter metrics, variable-mass particle actions, and scalar-fluid gradient operators already appear in the literature cited below. This repository records one explicit construction and the calculation performed for it.

**Read first:** [one-page summary (PDF)](docs/research-summary.pdf) · [summary (Markdown)](docs/research-summary.md) · [manuscript source](manuscript/main.tex) · [article PDF](manuscript/main.pdf) · [supplement](manuscript/supplementary-material.pdf)

## Contents

1. [Research question and motivation](#research-question-and-motivation)
2. [Abstract](#abstract)
3. [Mathematical formulation](#mathematical-formulation)
4. [Specified gravitational completion](#specified-gravitational-completion)
5. [Methodology](#methodology)
6. [Main theoretical findings](#main-theoretical-findings)
7. [Computation and reproducibility](#computation-and-reproducibility)
8. [Repository structure](#repository-structure)
9. [Limitations and open questions](#limitations-and-open-questions)
10. [References](#references)
11. [Citation](#citation)
12. [Research status](#research-status)

## Research question and motivation

A mass that is prescribed along a worldline can change a trajectory without adding a field. If the environment determines that mass through the gradient of its rest energy, the coupling can differentiate a quantity that already contains a velocity. For a canonical scalar, the rest energy depends on \(\nabla\psi\), so \(\nabla q\) contains second derivatives of \(\psi\).

The manuscript asks two questions. Does the gravitational lapse constraint remove the mode associated with the temporal coupling? If a growing mode remains, how is it separated from the perturbation growth already present in a static universe filled with dust?

The background used for that comparison is closed and has constant density, so the coupling vanishes in the background solution and enters only the second variation. Discrete spherical harmonics supply the curvature radius \(a\) as a length.

## Abstract

The following is the abstract of [`manuscript/main.tex`](manuscript/main.tex).

> We study a probe mass coupled to spatial and flow-parallel gradients of \(q=\ln(1+\rho_E/\rho_*)\), where \(\rho_E\) is environmental rest energy density and \(\rho_*\) is a positive reference density. We take Einstein gravity with a canonical scalar clock of slope \(\kappa>0\) and positive-density irrotational probe dust on a closed Einstein-static background of radius \(a\). At quadratic order, generic scalar harmonics \(l\ge 2\) carry three canonical pairs for nonzero temporal coupling \(B\), compared with two in the uncoupled system. The latter already has a growing rate below \(1/a\). A polynomial sign test proves that \(B<0\) forces an additional growing rate above \(1/a\). For \(B>0\) a negative momentum direction survives, with parameter-dependent spectra. At \(B=0\), positive spatial coupling \(A\) adds a growing pair above a singular kinetic threshold. The calculation establishes neither nonlinear stability nor a physical cutoff.

## Mathematical formulation

Natural units \(c=\hbar=1\) and signature \((-+++)\). The environmental velocity \(u^\mu\) is a future-directed unit timelike vector. The probe velocity \(U^\mu\) is a separate field. They coincide on the Einstein-static background and can fluctuate independently.

\[
h^{\mu\nu}=g^{\mu\nu}+u^\mu u^\nu
\]

\[
\rho_E=T^{(\mathrm{env})}_{\mu\nu}u^\mu u^\nu,
\qquad
q=\ln\!\left(1+\frac{\rho_E}{\rho_*}\right)
\]

\[
G_s=h^{\mu\nu}\nabla_\mu q\nabla_\nu q,
\qquad
G_t=(u^\mu\nabla_\mu q)^2
\]

\[
F=1+AG_s+BG_t,
\qquad
m_{\mathrm{eff}}=m_0 F,
\qquad
S_p=-m_0\int F\,\mathrm{d}s
\]

The domain used for this construction is

\[
\rho_*>0,\qquad \rho_*+\rho_E>0,\qquad F>0.
\]

\(A\) and \(B\) have mass dimension \(-2\). Energy densities have dimension four. \(F\) and \(q\) are dimensionless. The same derivative structure can be written

\[
F-1=A\,\nabla_\mu q\nabla^\mu q+(A+B)\,(u^\mu\nabla_\mu q)^2.
\]

For a general smooth map \(q=f(\rho_E)\) the quadratic response depends on \(f'^2\). On a uniform background only that slope enters, so the quadratic spectrum does not select the logarithm. The logarithm is the map chosen for the action.

Varying the point-particle action at fixed endpoints and projecting orthogonal to \(U^\mu\) gives

\[
U^\nu\nabla_\nu U^\mu
=-(g^{\mu\nu}+U^\mu U^\nu)\nabla_\nu\ln F.
\]

For \(F>0\), the conformal metric \(\tilde g_{\mu\nu}=F^2 g_{\mu\nu}\) satisfies \(\mathrm{d}\tilde s=F\,\mathrm{d}s\). The point-particle action is then exactly \(-m_0\int\mathrm{d}\tilde s\). That identity equates the probe worldline theories. It leaves the gravitational action to be specified separately.

```mermaid
flowchart LR
  env["Environmental stress T_env"] --> rho["Rest density rho_E"]
  rho --> q["q = ln(1 + rho_E / rho_*)"]
  q --> inv["Invariants G_s and G_t"]
  inv --> F["F = 1 + A G_s + B G_t"]
  F --> Sp["Probe action -m_0 integral F ds"]
  Sp --> conf["Point-particle metric F^2 g"]
  Sp --> grav["Constraint and stability analysis"]
```

Further definitions, dimensions, and the flat-space Hamiltonian are in [the theoretical framework](docs/theoretical-framework.md).

## Specified gravitational completion

The analyzed field theory couples Einstein gravity and a canonical scalar to one irrotational dust current. It is the completion chosen for the constraint calculation, and it is not a prescription for an arbitrary environmental stress tensor.

\[
S_{g\psi}=\int\mathrm{d}^4x\sqrt{-g}\left(\frac{M^2}{2}R+\frac{Z}{2}-V_0\right),
\qquad
Z=-\nabla_\mu\psi\nabla^\mu\psi>0.
\]

\(M\) is the reduced Planck mass and \(V_0\) is constant. The future environmental frame is \(u^\mu=-\nabla^\mu\psi/\sqrt{Z}\). The canonical scalar stress then gives \(\rho_E=Z/2+V_0\), so \(\nabla q\) contains second derivatives of \(\psi\). The frame is undefined at \(Z=0\).

The probe sector used in the continuum calculation is a smooth irrotational dust stream, obtained formally by coarse graining a collection of worldlines away from caustics:

\[
S_d=\int\mathrm{d}^4x\left[-m_0\mathcal{N} F+\mathcal{J}^\mu\partial_\mu\ell\right],
\qquad
\mathcal{N}=\sqrt{-g_{\mu\nu}\mathcal{J}^\mu\mathcal{J}^\nu}.
\]

The total action is \(S_{g\psi}+S_d\). Current conservation and \(\partial_\mu\ell=-m_0 F U_\mu\) follow from varying \(\ell\) and \(\mathcal{J}^\mu\). On shell, the scalar and dust sectors can exchange energy and momentum. Their sum satisfies the conservation identity implied by the contracted Bianchi identity. The signs are derived in the supplement.

The closed Einstein-static background is

\[
\mathrm{d}s^2=-\mathrm{d}t^2+a^2\mathrm{d}\Omega_3^2,
\qquad
\psi=\kappa t,\quad \kappa>0,
\qquad
\rho_d=m_0 n_0>0.
\]

Because \(\nabla q=0\) on this solution, \(F\) and its first variation receive no correction. The background relations are

\[
\frac{2M^2}{a^2}=\kappa^2+\rho_d,
\qquad
V_0=\kappa^2+\frac{\rho_d}{2}.
\]

The same background is used for every branch of \(A\) and \(B\).

## Methodology

The analytical steps, all carried out in the manuscript and supplement, are:

1. Covariant variation of the point-particle action at fixed environment, followed by the Legendre transform in inertial Minkowski coordinates.
2. Exact rewriting of that particle action on the conformal metric \(F^2 g_{\mu\nu}\) wherever \(F>0\).
3. Replacement of a discrete worldline sum by the irrotational dust action above, and coupling to the canonical scalar through \(q(\rho_E)\).
4. Hamiltonian constraint analysis of the quadratic scalar sector at \(B\neq 0\), including the bracket matrix, first-class combinations, and clock gauge.
5. A separate elimination for \(B=0\), performed by setting \(B=0\) in the quadratic Lagrangian before solving the lapse constraint.
6. Reduction to a characteristic polynomial \(P(z)\) in \(z=\sigma^2\), and sign tests on \(P(0)\) and \(P(a^{-2})\).
7. A dimensionless scan of 945 parameter sets, archived and rechecked by the scripts below.

Vector and tensor harmonics are outside the calculation. The generic scalar count starts at \(l\ge 2\). Harmonics \(l=0\) and \(l=1\) are excluded from that count because the constraint rank changes. Details are in [methodology](docs/methodology.md).

## Main theoretical findings

### Phase space on the analyzed branch

After two elementary second-class pairs are removed, seven canonical pairs remain, with coordinates \((\pi,Q,\alpha,\zeta,\theta,\chi,v)\). On the Einstein-static background with \(\rho_d>0\), \(\kappa>0\), \(B\neq 0\), and generic \(l\ge 2\), the bracket matrix has rank four. Two constraints are first class and four are second class. The reduced phase-space dimension is

\[
\dim\Gamma_{\mathrm{red}}=14-2\cdot 2-4=6,
\qquad
N_{\mathrm{scalar}}=3.
\]

The uncoupled canonical-scalar plus irrotational-dust theory on the same background has two scalar pairs. The \(B=0\) branch also has its own constraint structure. Where the lapse coefficient \(V\neq 0\), that branch has two scalar pairs. The three-pair count is not a statement about every GDEM model.

### Reduced Hamiltonian and characteristic polynomial

In the scalar clock gauge the reduced quadratic Hamiltonian retains the lapse perturbation and its momentum. One coefficient is

\[
r=-\frac{D_0^2}{4\mu m_0 B\kappa^4}.
\]

For \(B>0\), and for the positive factors fixed by the background, \(r<0\). The term \(r p_\alpha^2\) is then unbounded below along that momentum. For \(B<0\), \(r>0\), while the cross term \(m_0\alpha p_\theta\) still makes the quadratic form indefinite. The sign of the Hamiltonian and the signs of the growth rates are different pieces of information. A negative-energy direction does not by itself assign a value of \(\sigma\).

Modes \(e^{\sigma t}\) with \(z=\sigma^2\) and \(\tau_a=a^{-2}\) obey the monic cubic

\[
P(z)=(z-\tau_a)\bigl(z^2+4rVz-r H_0\bigr)-r J z.
\]

The manuscript’s sign test gives:

| Branch | What the polynomial establishes |
|---|---|
| \(B<0\) | Exactly three simple roots, \(z_1<0<z_2<\tau_a<z_3\). One oscillatory pair, one real growth/decay pair with rate below \(1/a\), and one real growth/decay pair with rate above \(1/a\). The upper pair is absent from the uncoupled control. |
| \(B>0\) | At least one root in the interval \((0,\tau_a)\). The other two roots are both negative, both positive, or a complex-conjugate pair. All three patterns occur in the scan. |
| \(B=0\) | Reduced separately. One root lies in \((0,\tau_a)\). A second root lies above \(\tau_a\) when \(V>0\). At \(V=0\) the lapse equation changes and the polynomial degree drops. |

A negative real \(z\) is an oscillatory pair. A positive real \(z\) is a real growth/decay pair. A complex conjugate pair of \(z\) produces four exponents that both oscillate and grow or decay. Repeated roots need a separate check of the eigenvectors.

### Baseline

The lower interval \((0,\tau_a)\) is already occupied when \(A=B=0\). Growth below \(1/a\) is a property of this Einstein-static scalar-clock dust background. It does not identify a coupling-induced instability. The coupling-dependent statements are the second real rate for \(B<0\), the parameter-dependent remainder of the spectrum for \(B>0\), and the second real rate on the regular \(B=0\), \(V>0\) side of the positive-\(A\) threshold.

### Numerical scan

The archived grid uses \(x=\rho_d/\kappa^2\), \(y=\rho_*/\kappa^2\), \(\hat A=\kappa A\), \(\hat B=\kappa B\), with \(a\sqrt{\kappa}=m_0/\sqrt{\kappa}=1\), and

\[
\begin{aligned}
x&\in\{0.25,1,4\},&
y&\in\{0.1,1,10\},&
\hat A&\in\{-0.1,0,0.1\},\\
\hat B&\in\{0,\pm 10^{-4},\pm 0.01,\pm 0.1\},&
l&\in\{2,3,10,100,1000\}.
\end{aligned}
\]

That is 945 sets. In these units every set has a real rate below 1. All 405 sets with \(B<0\) have a second real rate above 1. The 405 sets with \(B>0\) split into 256 with one real pair and two imaginary pairs, 64 with three real pairs, and 85 with one real pair plus a complex quartet. Of the 135 sets with \(B=0\), 112 have one real pair and one imaginary pair, and 23 have two real pairs. These are the counts in [`manuscript/tables/counts.tex`](manuscript/tables/counts.tex). The figure is [`manuscript/figures/growth.pdf`](manuscript/figures/growth.pdf).

At large \(k_l^2\) with fixed nonzero \(A\) and \(B\), balancing the leading terms of \(P(z)\) produces a formal fast root \(z\sim (A/B)k_l^2\). The manuscript does not assign that extrapolation a physical short-distance regime.

In the numerical comparison reported in [`manuscript/supplementary.tex`](manuscript/supplementary.tex) (Section 6) and [`v0.5.1/final_audit/audit_machine_results.json`](v0.5.1/final_audit/audit_machine_results.json), matching the six matrix eigenvalues of the 810 nonzero-\(B\) sets (4,860 spectrum rows) against the roots of the analytic polynomial gives a maximum unit-floor difference of \(8.1104\times10^{-11}\) (denominator \(\max(1,|\lambda_i|)\)) and a maximum strict relative difference of \(9.0677\times10^{-11}\) (denominator \(|\lambda_i|\)). The 135 \(B=0\) sets account for 540 comparison rows (`09_baseline_comparison.csv`). A separate 80-digit comparison at the single rational point \((x,y,\hat A,\hat B,l)=(1,1,0,10^{-4},2)\) agrees to \(1.4211\times10^{-13}\) in absolute magnitude; that single-point check does not prove global numerical conditioning across the grid.

The derivations and the scope of each statement are collected in [results](docs/results.md).

## Computation and reproducibility

Two different calculations live in this working tree. They should not be treated as one numerical experiment.

| Layer | What it computes | How to run it |
|---|---|---|
| Manuscript spectra | Quadratic scalar eigenvalues of the Einstein-static completion, 945 archived sets | `python scripts/reproduce_results.py` |
| Constraint tests | Symbolic rank and identity checks for the v0.5.1 scalar constraints | `python -m pytest -q v0.5.1/tests/test_constraint_checks.py` |
| Prescribed-background particle package | Flat-space profiles for \(F=1+\alpha\ell_s^2|\nabla q|^2+\beta(c\tau_t)^2\dot q^2\) | `python -m pytest -q tests` |

The root package in `src/gdem` uses parameters \((\alpha,\beta,\ell_s,\tau_t)\). That expression is a prescribed-background ansatz in the code’s own coordinates. It is not the curved decomposition \(G_s,G_t\) of the manuscript, and its outputs are not predictions of the Einstein-static scan.

`python scripts/reproduce_results.py` checks the SHA-256 hashes of the two archived spectra, checks every parameter tuple, mode index, conjugation relation, and sign partner, classifies exponents at tolerance \(2\times 10^{-8}\), and rebuilds the count table. It compares that table with `manuscript/tables/counts.tex`. The optional flag `--regenerate` reruns `v0.5.1/closure/mode_scan.py` and requires the CSV bytes to match the archive. Exact bytes depend on line endings. Those two CSV files are marked `eol=crlf` in [`.gitattributes`](.gitattributes).

Versions recorded for the paper environment are in [`environment/requirements.txt`](environment/requirements.txt): Python 3.14.5, NumPy 2.4.6, SciPy 1.18.1, SymPy 1.14.0, mpmath 1.3.0, Matplotlib 3.11.0, pandas 3.0.3, pytest 9.2.0. The root [`requirements.txt`](requirements.txt) and [`pyproject.toml`](pyproject.toml) instead give lower bounds and call the particle package version 0.2.0. Installation notes, commands, and the tests actually run for this documentation pass are in [`environment/environment-notes.md`](environment/environment-notes.md).

The historical runner `python experiments/run_all.py` overwrites `results/`. It was not rerun while preparing this documentation. Latest local verification runs (see [`environment/environment-notes.md`](environment/environment-notes.md)) confirm: `scripts/reproduce_results.py` exits 0 with exact byte matches for `manuscript/tables/counts.tex` and `manuscript/figures/growth.pdf`; `v0.5.1/tests/test_constraint_checks.py` passes (3 passed); `tests` passes (18 passed); and `v0.4/tests` passes (8 passed). The v0.5 test module fails collection because `v0.5/tests/test_independent_derivations.py` ends with a stray `\n` token. That file was left unchanged.

## Repository structure

The layout follows the files that were already here. Historical snapshots were not moved.

```text
README.md                 this page
CITATION.cff              provisional citation; author and license unresolved
manuscript/               current LaTeX source, figure, table, and built PDFs
  main.tex
  supplementary.tex
  main.pdf                article PDF (9 pages)
  supplementary-material.pdf  mathematical supplement PDF (7 pages)
docs/                     reading notes and one-page summary for review
environment/              version pin used for the paper calculations
scripts/                  spectrum checker and reproduction entry point
src/gdem/                 prescribed-background particle package
tests/test_model.py       tests for that package
experiments/run_all.py    particle-profile runner; rewrites results/
results/                  archived output of the particle runner
report/                   notes on the particle package
v0.5.1/closure/           spectra, mode scan, and constraint audit used by the paper
v0.5.1/tests/             three symbolic constraint tests
v0.5.1/final_audit/       machine-readable and analytical verification reports
v0.5.1/report/            derivation reports
v0.4/  v0.5/              earlier audits; v0.5 tests do not collect
```

The publication branch `main` is branched from `v0.5.1` (`abab16d`); historical branches `v0.3` (`1d6ff02`), `v0.4` (`ad2af49`), `v0.5` (`32bc14d`), and `v0.5.1` (`abab16d`) are preserved unchanged. See [`docs/repository-audit.md`](docs/repository-audit.md) for the audit record and [`docs/repository-presentation.md`](docs/repository-presentation.md) for suggested GitHub metadata.

## Limitations and open questions

- The three-pair count is for the canonical-scalar, irrotational-dust, Einstein-static branch at generic \(l\ge 2\) with \(B\neq 0\), \(\kappa>0\), and \(\rho_d>0\).
- Defining \(u^\mu\) from \(\psi\) requires \(Z>0\).
- The continuum probe is one irrotational stream. Multistream flow, caustics, and point-particle self-fields need separate prescriptions.
- The Einstein-static background has its own growing mode below \(1/a\).
- Agreement between the scan, the polynomial, and the archived table is a consistency check of this calculation. It is not a measurement.
- No nonlinear stability theorem, physical ultraviolet cutoff, or calibrated parameter hierarchy is claimed.
- \(l=0\), \(l=1\), vector modes, and tensor modes are not included in \(N_{\mathrm{scalar}}=3\).
- The \(B\to 0\) limit of the nonzero-\(B\) reduced Hamiltonian is singular because \(r\propto 1/B\). The spatial-only branch is the direct \(B=0\) reduction.

A longer account is in [limitations](docs/limitations.md).

Open items that need a human decision before any public release: the confirmed author name, formal AI-assistance disclosure wording, license selection, and final publication approval. None of those actions was taken here.

## References

The manuscript bibliography is [`manuscript/references.bib`](manuscript/references.bib). The works that locate the construction relative to existing theory are:

1. J. D. Bekenstein, “Relation between physical and gravitational geometry,” Phys. Rev. D **48**, 3641 (1993), [doi:10.1103/PhysRevD.48.3641](https://doi.org/10.1103/PhysRevD.48.3641).
2. J. Noller, “Derivative chameleons,” JCAP **07**, 013 (2012), [doi:10.1088/1475-7516/2012/07/013](https://doi.org/10.1088/1475-7516/2012/07/013).
3. M. Zumalacárregui and J. García-Bellido, “Transforming gravity: From derivative couplings to matter to second-order scalar-tensor theories beyond the Horndeski Lagrangian,” Phys. Rev. D **89**, 064046 (2014), [doi:10.1103/PhysRevD.89.064046](https://doi.org/10.1103/PhysRevD.89.064046).
4. G. Ballesteros, “The effective theory of fluids at NLO and implications for dark energy,” JCAP **03**, 001 (2015), [doi:10.1088/1475-7516/2015/03/001](https://doi.org/10.1088/1475-7516/2015/03/001). The manuscript compares the two scalar-gradient contractions with that fluid basis and does not identify the actions.
5. T. S. Koivisto, E. N. Saridakis, and N. Tamanini, “Scalar-fluid theories: cosmological perturbations and large-scale structure,” JCAP **09**, 047 (2015), [doi:10.1088/1475-7516/2015/09/047](https://doi.org/10.1088/1475-7516/2015/09/047).
6. C. G. Böhmer, N. Tamanini, and M. Wright, “Einstein static universe in scalar-fluid theories,” Phys. Rev. D **92**, 124067 (2015), [doi:10.1103/PhysRevD.92.124067](https://doi.org/10.1103/PhysRevD.92.124067).
7. D. Langlois and K. Noui, “Hamiltonian analysis of higher derivative scalar-tensor theories,” JCAP **07**, 016 (2016), [doi:10.1088/1475-7516/2016/07/016](https://doi.org/10.1088/1475-7516/2016/07/016).
8. L. Ansell, T. Heinzl, and A. Ilderton, “Superintegrable relativistic systems in scalar background fields,” J. Phys. A **51**, 495203 (2018), [doi:10.1088/1751-8121/aae9fb](https://doi.org/10.1088/1751-8121/aae9fb).
9. C. Deffayet and S. Garcia-Saenz, “Degeneracy, matter coupling, and disformal transformations in scalar-tensor theories,” Phys. Rev. D **102**, 064037 (2020), [doi:10.1103/PhysRevD.102.064037](https://doi.org/10.1103/PhysRevD.102.064037).
10. A. Naruko, R. Saito, N. Tanahashi, and D. Yamauchi, “Ostrogradsky mode in scalar-tensor theories with higher-order derivative couplings to matter,” PTEP **2023**, 053E02 (2023), [doi:10.1093/ptep/ptad049](https://doi.org/10.1093/ptep/ptad049).
11. T. Ikeda, K. Takahashi, and T. Kobayashi, “Consistency of higher-derivative couplings to matter fields in scalar-tensor gravity,” Phys. Rev. D **108**, 044006 (2023), [doi:10.1103/PhysRevD.108.044006](https://doi.org/10.1103/PhysRevD.108.044006).

The bibliography also cites Jiménez, Cembranos, and Sánchez Velázquez (2018), Drobczyk (2025), De Vicente (2026), and the higher-order scalar-tensor effective description of Langlois, Mancarella, Noui, and Vernizzi (2017).

## Citation

Author metadata is provisional. Please request a confirmed citation before attributing the work. Until then, a cautious form is:

> [AUTHOR NAME TO BE CONFIRMED]. *Derivative-Dependent Environmental Mass Couplings: Gravitational Constraints and Stability.* Independent Research Project (Unaffiliated). Unpublished manuscript.

The machine-readable file is [`CITATION.cff`](CITATION.cff). It repeats the placeholder and does not claim a DOI, ORCID, versioned release, or license. `pyproject.toml` version `0.2.0` is the version string of the prescribed-background package only.

### License

No license has been selected, and this repository does not grant one. Rights remain with the people who hold them. Plausible choices, which can differ for the manuscript and the code, are:

| Choice | Consequence |
|---|---|
| No license, private review only | Recipients may read the copy they were given. Redistribution and reuse are not permitted by the repository. |
| MIT or Apache-2.0 for code, CC BY 4.0 for the text and figure | Reuse with attribution, including commercial use. Patent language differs between MIT and Apache-2.0. |
| MIT or Apache-2.0 for code, CC BY-NC 4.0 for the text | Noncommercial reuse of the manuscript. The code license would still need its own decision. |
| All rights reserved, with a short letter authorizing named reviewers | Closest to a private preprint circulation. |

Any of these needs explicit approval. Third-party bibliography data and the TeX fonts used to build the PDFs remain under their own terms.

### Assistance and authorship

An AI-assistance disclosure wording has not yet been formally approved for publication. The repository guide, summary, and supporting documentation were prepared with AI assistance and introduce no new scientific results. No AI system is an author. The author of record remains the unconfirmed placeholder in [`manuscript/layout.tex`](manuscript/layout.tex) and [`CITATION.cff`](CITATION.cff).

## Research status

This is independent theoretical research prepared for comment by people working in gravitation, scalar-tensor theory, cosmological perturbation theory, and Hamiltonian constraint analysis.

It is not published, not accepted, not peer reviewed, and not experimentally validated. No journal, preprint server, funding source, institution, supervisor, ORCID, or DOI is associated with the project in this repository. No Git remote is configured. Historical branches `v0.3`, `v0.4`, `v0.5`, and `v0.5.1` remain preserved at their original commits. Nothing has been pushed, tagged, or released.
