# v0.5 assumption register

| ID | Assumption | Model/result | Status or limitation |
|---|---|---|---|
| B1 | Signature `(-,+,+,+)`, c=1 | All v0.5 equations | u.u=-1; x^0=t in proper-time units. |
| B2 | `rho_*>0`, `rho_E>=0`, `D=rho_*+rho_E>0` | Log source | V0 must obey `κ²/2+V0>=0`; perturbations remain in domain. |
| B3 | Scalar gradient timelike, `Z>0`, future-oriented | u derived from ψ | κ>0 benchmark. κ=0 is outside this chart, not a regular interior point. |
| B4 | Fixed Minkowski and `M_Pl -> infinity` | Independent quadratic benchmark | Does not solve Einstein equations with positive homogeneous matter. |
| B5 | V=V0 constant | Benchmark | V'=0; no scalar potential mass. |
| B6 | Probe continuum is initially homogeneous and at rest | Benchmark | Proper density n0 in local rest frame; U=(1,0), equal to u only on background. |
| B7 | Environment stress excludes probes | All T_env definitions | Avoids point-particle self-stress products. |
| B8 | Background qbar is constant | Benchmark | Makes Fbar=1; δF begins at O(π²). If qbar varies, quadratic terms change. |
| B9 | Number current is conserved and single-stream | Continuum dust | At caustics a single nU description fails; use multiple streams/kinetic theory. |
| B10 | Spatial coarse-graining scale is larger than interparticle spacing and smaller than wavelengths | Worldline-to-fluid limit | Weak/distributional convergence only; finite-N Fourier normal modes do not follow. |
| B11 | Irrotational dust action used for dynamical probe discussion | Probe dust | Vorticity needs additional potentials; scalar quadratic decoupling around Fbar=1 remains at leading order. |
| B12 | Two finite-G backgrounds are used: flat FLRW with environmental dust/probe dust in `run_v05.py`; closed Einstein-static FLRW with canonical scalar/probe dust in the ADM reports | Gravity-restored background work | Both are self-consistent but are different matter actions. The numerical dust background is not the ADM perturbation completion. |
| B13 | B may be positive or negative in algebra; usual discussion takes B>0 | Stability | No parameter value or sign is observationally established. |
| B14 | Point source evaluated on smooth fields | Discrete worldlines | `π_tt(z)` is not a bounded trace on a generic 3D finite-energy field space; finite-size smearing is needed for a fundamental variational problem. |
| B15 | Continuum action uses proper probe density n and separate velocity U | Continuum derivation | U and environmental u coincide only for the selected homogeneous background. |
| B16 | EFT cutoff not specified by model | EFT report | A cutoff cannot be selected only to hide an extra mode. |
| B17 | Targeted literature review, not exhaustive priority proof | Novelty | Exact composite prescription remains unresolved. |

## Result classes

- **Derived exactly:** benchmark expansion from the specified action; frozen
  continuum Fourier Hessian and polynomial; minisuperspace FLRW equations.
- **Conditional:** persistence of the extra mode in a full gravitational
  completion, finite-size probe, or alternate environmental matter model.
- **Not established:** ghost freedom, an EFT hierarchy, a distinct observable,
  or universal environmental four-velocity.
