# Repository reconstruction

## Starting snapshot

The working branch began at v0.4 commit `ad2af49`. No v0.2/v0.3/v0.4 file is
modified on this branch. Historical v0.3 simulation code is a flat-space
coordinate-time particle integrator with analytic prescribed q fields. v0.4
added the canonical-scalar action and one continuum quadratic example, plus
reports and symbolic checks.

## v0.4 result dependency audit

| Result | Starting action/equation | Assumptions | Scope |
|---|---|---|---|
| Point equation | `S_p=-m0 integral F ds` | Smooth external F, F>0, metric fixed for worldline variation | One worldline; variable scalar mass/conformal geodesic. |
| Canonical-scalar source variation | `S_env=-integral sqrt(-g)[(∂ψ)^2/2+V]`, u derived from ψ | Z>0, positive log domain | Formal point source; distributional E_p. |
| Metric variation in v0.4 | First variation of the same point action | `δg_{μν}` covariant convention; derivative terms integrated by parts | Exact linear functional expression, but no expanded T_int tensor was previously given. |
| Static fourth-order C4 | `I_proxy=integral dx F(ψ_x,ψ_xx)` | Smooth 1D profile; no particle worldline | Proxy functional only, not the point action. |
| v0.4 quadratic scalar action | Canonical scalar plus frozen homogeneous continuum probe term `-m n0 F` | Fixed Minkowski metric, scalar clock background, probe positions held at background at quadratic order | Continuum-probe reduced action. |
| Ostrogradsky Hamiltonian | Fourier mode of the v0.4 quadratic continuum action | `eta_t != 0`; real mode coordinate | Demonstrates an unbounded Hamiltonian in that reduced model. |
| Dispersion branches | Same Fourier oscillator | Constant eta coefficients, translationally invariant continuum | Not a dispersion relation of a finite discrete worldline set. |
| v0.5 flat-FLRW numerical background | Einstein-Hilbert minisuperspace + environmental dust worldlines + probe dust worldlines with F | Flat FLRW, comoving single-stream dust, lapse retained, environmental density excludes probes | Self-consistent homogeneous constraint/evolution; not the canonical-scalar ADM perturbation model. |
| v0.5 Einstein-static ADM benchmark | Einstein-Hilbert + canonical scalar + continuum probe current with F | Closed FLRW, constant V, scalar clock, comoving probe dust | Exact background and GDEM principal quadratic term; complete reduced perturbation action not derived. |

## Findings

1. The static C4 result comes from a different action. Its coefficient is not
   transferable to `S_p` without taking a justified continuum/regularized
   limit.
2. The frozen continuum Hessian is reached from a smooth density only after a
   coarse-graining assumption. For a finite collection, the operator is
   worldline supported and Fourier modes do not diagonalize the system.
3. In the benchmark with background `qbar=constant`, `F-1=O(pi^2)`. This is
   why probe displacement and density perturbations do not couple to π at
   quadratic order in that particular limit.
4. The v0.4 fixed-Minkowski background is not a solution of Einstein's
   equations with nonzero homogeneous positive scalar/probe energy. The
   v0.5 FLRW minisuperspace calculation corrects that background issue.
5. The branch contains two deliberately separate finite-G constructions.
   The numerical flat-FLRW experiment has an environmental dust source and
   checks its homogeneous lapse constraint. The ADM principal-sector report
   instead uses a canonical scalar on an Einstein-static closed background.
   Neither result transfers to the other matter action.
6. A full ADM perturbation result needs an off-shell probe-current action and
   consistent metric/lapse/shift variation. A background equation or a
   singular principal Hessian alone cannot establish the reduced mode count.
