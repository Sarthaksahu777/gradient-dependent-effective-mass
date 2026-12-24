> Historical baseline record. See [the integrated assessment](referee-gap-assessment.md) for current test and manuscript status.

# Repository audit

Inspection date: 24 December 2026. Branch `v0.5.1`, commit `abab16d`, message “Record final GDEM corrections, reproducibility and paper decision.” Local branches verified:

- `v0.3` — `1d6ff02` (“Snapshot v0.3 baseline”)
- `v0.4` — `ad2af49` (“Add v0.4 GDEM theoretical audit”)
- `v0.5` — `32bc14d` (“Add v0.5 independent GDEM audit”)
- `v0.5.1` — `abab16d` (“Record final GDEM corrections, reproducibility and paper decision”, current `HEAD`)

No Git remote and no tags are configured.

## What Git already contained

`git ls-files` lists 167 tracked files. The tracked top-level entries are `src/`, `tests/test_model.py`, `experiments/run_all.py`, `results/`, `report/`, `v0.4/`, `v0.5/`, `v0.5.1/` (including all 21 files of `v0.5.1/closure/`), `README.md`, `requirements.txt`, and `pyproject.toml`.

The tracked `README.md` described the earlier prescribed-background particle study and the command `python experiments/run_all.py`. `pyproject.toml` names the package `gdem-investigation` version `0.2.0` and points pytest at `tests/` only. The particle code defines

\[
F=1+\alpha \ell_s^2 |\nabla q|^2+\beta (c\tau_t)^2 \dot q^2
\]

in `src/gdem/coupling.py`. That ansatz is not the curved decomposition \(G_s,G_t\) of the manuscript.

## Public repository inclusion and exclusions

The publication tree on branch `main` (branched from `v0.5.1` at `abab16d`) stages the authoritative research, manuscript, documentation, scripts, tests, and archived scientific outputs:

- `manuscript/` — authoritative article and supplement sources, `references.bib`, `figures/growth.pdf`, `tables/counts.tex`, `main.pdf` (9 pages), `supplementary-material.pdf` (7 pages).
- `docs/` — reading notes, repository audit, presentation guide, and one-page summary (`research-summary.md`, `research-summary.tex`, `research-summary.pdf`).
- `scripts/` — `verify_scan.py` and `reproduce_results.py`.
- `environment/` — `requirements.txt` and `environment-notes.md`.
- `CITATION.cff`, `README.md`, `.gitignore`, `.gitattributes`, `pyproject.toml`, `requirements.txt`.
- `v0.5.1/` — `README.md`, `closure/` (all 21 files including `05_mode_spectrum.csv` and `09_baseline_comparison.csv`), `src/`, `tests/`, `experiments/`, `results/`, `report/`, and `final_audit/` (excluding the two local-path audit notes listed below).
- `src/` (excluding generated `src/gdem_investigation.egg-info/`, untracked non-destructively from the Git index), `tests/`, `experiments/`, `results/`, `report/`, `v0.4/`, and `v0.5/`.

Local-only archives, superseded drafts, internal notes, and files containing local filesystem paths are preserved on disk and excluded from Git via `.gitignore`. All 21 files in `v0.5.1/closure/` are tracked in Git. Note that `v0.5.1/final_audit/12_verified_spectrum.csv` and `13_baseline_reproduced.csv` are distinct files with different SHA-256 hashes from the two `closure/` CSVs.

## Scientific sources used for verification

- `manuscript/main.tex` — abstract, actions, equation of motion, conformal identity, Einstein-static background, phase-space count, characteristic polynomial, sign tests, scan design, and Table 1 interpretation.
- `manuscript/supplementary.tex` — covariant variations, exchange identity, Dirac preservation, reduction to \(P(z)\), spatial-only branch, and numerical verification metrics (`8.1104e-11` unit-floor, `9.0677e-11` strict relative, and the single-point 80-digit comparison).
- `manuscript/dirac.tex`, `manuscript/coefficients.tex`, `manuscript/quadratic.tex` — canonical definitions, bracket rank, clock gauge, and reduced Hamiltonian coefficients.
- `manuscript/tables/counts.tex` — six mode-pattern count rows summing to 945 sets.
- `manuscript/references.bib` — all 15 cited references (15 cited in `main.tex`, 15 defined, 0 missing, 0 uncited).
- `scripts/verify_scan.py` and `scripts/reproduce_results.py` — SHA-256 checks, classification tolerance \(2\times10^{-8}\), and byte-exact table/figure regeneration.
- `v0.5.1/final_audit/audit_machine_results.json` — exact machine-readable verification metrics.

## Verification checks performed

- `scripts/reproduce_results.py`: passed (exit 0); verified 945 parameter sets (4,860 rows in `05_mode_spectrum.csv`: 405 \(B<0\), 405 \(B>0\); 540 rows in `09_baseline_comparison.csv`: 135 \(B=0\)); exact byte match for `manuscript/tables/counts.tex` and `manuscript/figures/growth.pdf`.
- PDF page counts: `manuscript/main.pdf` = 9 pages, `manuscript/supplementary-material.pdf` = 7 pages, `docs/research-summary.pdf` = 1 page (rebuilt from `docs/research-summary.tex` and visually inspected; previously 2 pages before layout revision).
- Test suites: `v0.5.1/tests/test_constraint_checks.py` (3 passed), `tests/` (18 passed), `v0.4/tests/` (8 passed). `v0.5/tests/test_independent_derivations.py` fails collection due to a stray literal `\n` token on line 117 and was left unchanged.
- `CITATION.cff` parses as valid YAML; relative Markdown links across `README.md` and `docs/*.md` have 0 broken targets; pattern scan for credential/key strings and local machine paths across the public documentation, manuscript, citation, environment, and scripts returned 0 hits.

## Preservation and backup

- All four historical branches (`v0.3`, `v0.4`, `v0.5`, `v0.5.1`) and existing research data were preserved without history rewrites or destructive Git operations.
- An external pre-existing backup directory created earlier on 24 December 2026 was verified to exist and was left untouched.
- A separate pre-edit snapshot of the documentation files modified during finalization was saved outside the working tree before editing.

## Decisions remaining for a person

Author name, license selection, formal AI-disclosure wording, committing the staged publication snapshot on `main`, configuring a Git remote, and any public release or DOI assignment. None of those actions was performed.
