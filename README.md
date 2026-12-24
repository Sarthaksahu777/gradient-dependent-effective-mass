# Gradient-Dependent Effective Mass (GDEM)

[Article](manuscript/main.pdf) · [Mathematical supplement](manuscript/supplementary-material.pdf) · [One-page summary](docs/research-summary.pdf) · [Reproduction guide](verification/README.md) · [Audit and boundary tests](docs/static-audit.md)

**Sarthak Sahu, Independent Student Researcher, India.** Unpublished theoretical work available for critical review. No peer review or experimental validation has taken place.

## Research question

A particle can move through a prescribed mass profile without introducing another field. What happens when the profile depends on gradients of the energy density of a dynamical scalar? Paper 1 asks whether gravitational constraints remove the additional scalar motion, and how to distinguish its growth from that of an Einstein-static universe containing dust.

## Model

An environmental observer with unit four-velocity $u$ measures rest energy density $\rho_E$. Let $q=\ln(1+\rho_E/\rho_*)$. The probe action is $-m_0\int F\,ds$, with

$$
F=1+A(g^{\mu\nu}+u^\mu u^\nu)\nabla_\mu q\nabla_\nu q
+B(u^\mu\nabla_\mu q)^2 .
$$

The terms measure spatial and flow-parallel variation. Assume signature $(-+++)$, $\rho_*>0$, $\rho_*+\rho_E>0$ and $F>0$. For a prescribed environment the particle follows a geodesic of $F^2g$. The gravitational completion is a separate choice. Here it uses Einstein gravity, a canonical scalar with timelike gradient, and a distinct positive-density irrotational dust current.

## Paper 1 results

On the closed Einstein-static solution of radius $a$, count scalar canonical pairs **per real harmonic** $l\ge2$ at quadratic order.

| Coupling | Pairs | Spectrum |
|---|---:|---|
| $B<0$ | 3 | One growing rate below $1/a$, another above it and one oscillatory pair |
| $B>0$ | 3 | A growing rate below $1/a$ is guaranteed. The other exponents depend on the cubic discriminant. Repeated exponents have a single Jordan block each. |
| $B=0$, regular lapse elimination | 2 | The uncoupled system already grows. A second growing pair appears for positive lapse coefficient $V$. |
| $B=0$, tuned $V=0$ | 1 | A separate constraint chain leaves one growing pair. |

The [supplement](manuscript/supplementary.tex) treats the homogeneous and dipole sectors separately and gives conditions for extending the count to stationary smooth mass laws. The [audit](docs/static-audit.md) distinguishes energy signs from growth, orders the positive-$B$ collisions and documents a numerical failure near tuning.

For $A/B>0$ the formal continuum has arbitrarily fast short-wavelength growth. The calculation supplies no physical cutoff. A prepared harmonic, a finite-time transfer matrix or a formal nonlinear series cannot establish nonlinear stability or observational viability. See [limitations](docs/limitations.md) and [open questions](docs/open-questions.md).

## Reproduce the results

Use Python 3.11 or later in an activated virtual environment at the repository root. Keep assertions enabled.

~~~sh
python -m pip install -r requirements.txt
python -m pytest -q tests v0.4/tests v0.5/tests v0.5.1/tests
python scripts/audit_grid.py
python -B verification/high_precision.py
python -B scripts/reproduce_results.py --output reproduced-results
~~~

The two audits compare 945 sets and 5,400 labels using binary64 and 70-digit arithmetic. The last command regenerates the spectra, counts table, five figures and additional calculations. Use a fresh output directory. For isolated nonlinear checks, environment records and PDF builds see [verification](verification/README.md). The scan is illustrative and supplies no probabilities.

## Repository guide

| Location | Contents |
|---|---|
| [manuscript](manuscript/) | Current [article source](manuscript/main.tex), supplement, references and publication figures |
| [docs](docs/) | [Theory](docs/theoretical-framework.md), [literature comparison](docs/literature.md), [results](docs/results.md) and audit |
| [scripts](scripts/) and [tests](tests/) | Reproduction commands, symbolic and numerical regression checks |
| [verification](verification/) and [independent](independent/) | Release evidence, alternative calculations and recorded failed trials |
| [src/gdem](src/gdem/), [experiments](experiments/), [results](results/), [report](report/) | Earlier prescribed-background particle studies |
| [v0.4](v0.4/), [v0.5](v0.5/), [v0.5.1](v0.5.1/) | Historical audits. The [closure archive](v0.5.1/closure/) remains an input to current checks. |

## Citation and assistance

Cite Sarthak Sahu, *Derivative-Dependent Environmental Mass Couplings: Gravitational Constraints and Stability*, unpublished manuscript, with the Git revision used. See [CITATION.cff](CITATION.cff). No license has been selected.

Sarthak Sahu is the sole author. AI tools assisted substantially with derivations, counterexample searches, code, numerical checks, interpretation, literature review and drafting. Comparisons between methods are internal checks. See the [manuscript disclosure](manuscript/disclosure.tex).
