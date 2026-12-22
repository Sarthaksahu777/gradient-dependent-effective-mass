# Environmental definition audit

`rho_E=T_mu_nu u^mu u^nu` is the energy density measured by the chosen unit
timelike observer/flow u. It is a scalar under coordinate changes, but its
value is not independent of the physical flow selected. If T has no unique
timelike flow, the prescription is incomplete until a frame-selection rule is
added.

| Environment | Candidate u and rho_E | Uniqueness and limits |
|---|---|---|
| One perfect fluid | Its normalized fluid velocity; `rho_E=rho` | Unique as a matter-flow prescription when a single fluid and its current are specified. The energy frame and particle-current frame can differ in dissipative fluids. |
| Several fluids | Choose a named component's velocity, or the Landau eigenvector of total T where it exists | Component choice is not unique. A Landau frame is not generally any component's rest frame. A unique timelike eigenvector must be established; it is not guaranteed for arbitrary T. |
| Canonical scalar | If `Z=-∇ψ·∇ψ>0`, `u=-∇ψ/sqrt(Z)` and `rho_E=Z/2+V` | Unique up to time orientation in the timelike-gradient domain. Null, spacelike, or vanishing gradient has no scalar-comoving timelike u. Negative V can also violate rho_E>=0. |
| Electromagnetic field | A timelike eigenvector of T can define an energy frame in suitable non-null cases | Null radiation has no timelike rest frame; degenerate cases can have more than one frame. A plasma/fluid velocity may be selected instead, but that is extra matter data. |
| Anisotropic matter / heat flux | Landau energy-flow frame, if a unique timelike eigenvector exists | A particle-current (Eckart-like) frame and energy frame need not agree when heat flux is present. Anisotropic stresses change eigenvalues but do not alone define a unique u. |
| Vacuum energy `T_mu_nu=-rho_v g_mu_nu` | Any unit timelike u gives `rho_E=rho_v` | u is completely undetermined by T. For constant rho_v, q is constant and GDEM adds no force. |
| Boundary or phase interface | Must specify a smooth T and u interpolation | A discontinuous T or flow makes ∇q distributional; products in F are not defined without a microscopic interface model or regularization. |
| Particle self-stress | Exclude it from `T_env` for a test-body action | A point source contains delta distributions; inserting it into q and then squaring derivatives creates undefined products. A finite-size or renormalized model is needed to include self-coupling. |

## Recommended example definition

The v0.4 example uses a canonical scalar as the environment and defines u
from the scalar gradient in the open domain `Z>0`. This avoids varying T and u
as independent fields: both are functionals of ψ and g. It is a specific
choice, not a universal definition for all environmental matter.

The previous code's `environment.py` accepts T, u, and their derivatives as
arrays. It verifies a chain rule only; it does not select a physical u or
enforce a stress-tensor model.
