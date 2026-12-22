# Research log

## 2026-12-23 — GDEM v0.3 direction correction and novelty audit

- Preserved the v0.2 equations and all prior synthetic-background simulation modules.
- Added the exact point-particle identity `S_p=-m0 c integral F ds = -m0 c integral ds_tilde` for `g_tilde=F^2 g` and `F>0`; distinguished this from complete-theory equivalence.
- Added modules for conformal action equality, disformal directional factors, composite `Tuu` gradients, and a canonical-scalar higher-derivative order audit.
- Added tests for conformal equivalence, the disformal limit/non-equivalence, composite-density chain rule, relative environment velocity, and the toy fourth-order term.
- Extended the experiment runner with conformal/disformal checks, four-velocity sensitivity, and a symbolic higher-derivative report. These are mathematical checks; no dynamic environment is simulated.
- Audited the five requested publications plus Bekenstein (1993), Zumalacárregui et al. (2010), and Noller (2012). The broad derivative-dependent conformal matter-coupling structure is established prior art. The composite logarithmic `Tuu` prescription remains a possible specialization, with novelty unestablished.
- Added a candidate total action and q-source variation to the audit. Higher-order equations are identified as a consistency question, not a proven instability.
- Final run: `python experiments/run_all.py` completed, writing 18 figures, 16 data CSVs, 10 table CSVs, and two symbolic JSON files. The full `python -m pytest` run collected 18 tests; 18 passed with one third-party AnyIO deprecation warning. `python -m compileall -q src tests experiments` also completed successfully.
