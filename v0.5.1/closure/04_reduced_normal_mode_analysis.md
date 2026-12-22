# Reduced normal-mode analysis

## Coefficients from the reduced Hamiltonian

Write the historical reduced Hamiltonian as

```math
H=rp_\alpha^2+K_pp_\zeta^2+bp_\zeta\theta+c\theta^2
+m\alpha p_\theta+U\zeta^2+W\alpha\zeta+V\alpha^2.
```

The complete action and the shift/current constraints give

```math
r=-\frac{1}{4g_t\kappa^2}
=-\frac{D_0^2}{4a^3\rho_d B\kappa^4},\qquad
C_0=2M_{Pl}^2a^3\left(\frac{1}{a^2}-\frac{s}{3}\right),
```
```math
K_p=-\frac{1}{12M_{Pl}^2a^3}-\frac{s}{18C_0},\quad
b=\frac{s\mu}{3C_0},\quad
c=\frac{\mu s}{2m}-\frac{s\mu^2}{2C_0},
```
```math
U=M_{Pl}^2a^3\left(\frac{3}{a^2}-s\right),\quad
W=a^3(3\kappa^2-2M_{Pl}^2s),\quad
V=-\frac{a^3\kappa^2}{2}+g_s\kappa^2s.
```

Here `g_s=a^3 rho_d A kappa^2/D0^2`, `g_t=a^3 rho_d B kappa^2/D0^2`,
`mu=a^3 rho_d/m`, `s=l(l+2)/a^2`, and `m=m0`. The sign of the free
`p_alpha^2` coefficient is `-sign(B)`. For `B>0`, the reduced Hamiltonian
is unbounded below along this momentum direction. That fact alone does not
imply an exponentially growing linear root.

## Six Hamilton equations and characteristic polynomial

For the canonical order `(alpha,p_alpha,zeta,p_zeta,theta,p_theta)`,

```math
\dot\alpha=2rp_\alpha,\qquad
\dot p_\alpha=-2V\alpha-W\zeta-mp_\theta,
```
```math
\dot\zeta=2K_pp_\zeta+b\theta,\qquad
\dot p_\zeta=-2U\zeta-W\alpha,
```
```math
\dot\theta=m\alpha,\qquad
\dot p_\theta=-bp_\zeta-2c\theta.
```

Taking the determinant of `sigma I-A_H` for this six-dimensional matrix
gives

```math
\begin{aligned}
P(\sigma)={}&(\sigma^2+4K_pU)
\left[\sigma^4+4rV\sigma^2
+m^2r\left(\frac{b^2}{K_p}-4c\right)\right]\\
&-\sigma^2\left(2K_p\frac{W}{m}-b\right)
\left(2mrW-\frac{m^2rb}{K_p}\right)=0.
\end{aligned}
```

The proposed expression is correct for this Hamiltonian. Exact symbolic
expansion of the determinant and the displayed polynomial gives zero
difference. Since it is even, let `z=sigma^2`; the cubic is

```math
(z+4K_pU)[z^2+4rVz+m^2r(b^2/K_p-4c)]
-z(2K_pW/m-b)(2mrW-m^2rb/K_p)=0.
```

For a real negative `z`, the pair is purely oscillatory; for a real positive
`z`, it is a real growing/decaying pair; complex `z` produces a
growth/oscillation quartet; `z=0` is marginal. This classification comes
from roots, not from the Hamiltonian energy sign.

## Matrix eigenvalues and dimensionless scan

`mode_scan.py` independently builds the six-dimensional matrix and compares
its eigenvalues with roots of the characteristic polynomial for 810
dimensionless parameter sets. The scan imposes the ES equations exactly by
setting `kappa=a=m=1`, `x=rho_d/kappa^2`, `y=rho_*/kappa^2`,
`M_Pl^2=(1+x)/2`, and `V0=1+x/2`. It samples

- `x in {0.25,1,4}` and `y in {0.1,1,10}`;
- `kappa A in {-0.1,0,+0.1}`;
- `kappa B in {-0.1,-0.01,-0.0001,+0.0001,+0.01,+0.1}`;
- `l in {2,3,10,100,1000}`.

These are dimensionless illustrations, not measured or preferred parameters.
The largest one-to-one relative discrepancy between the six polynomial roots
and six matrix eigenvalues is `8.2e-11` across the scan. The detailed roots
are in `05_mode_spectrum.csv`; conventions and reproducibility notes are in
`06_mode_spectrum_data_and_methods.md`.

Across the sampled `B<0` sets, the roots consist of two real growing/decaying
pairs and one purely oscillatory pair. With `B>0,A<0`, the sampled roots
contain one real pair and two oscillatory pairs. For `B>0,A=0` and `B>0,A>0`,
the scan also contains complex growth/oscillation quartets in parts of the
grid. These are scan findings, not sign-only theorems for every possible
parameter choice.

At the representative point `x=y=1`, `l=2`, `A=0`, and
`kappa B=+10^-4`, the six roots are approximately
`+/-0.80645`, `+/-2.48017 i`, and `+/-212.11671 i`, in units of
`sqrt(kappa)`. Changing only `B` to `-10^-4` gives
`+/-0.80645`, `+/-2.47982 i`, and `+/-212.14735`. The first real pair is
already present in the Einstein-static baseline. The large additional pair
is oscillatory for this positive-B sample and exponentially growing/decaying
for the negative-B sample. As `|B|` becomes small, that branch moves to
frequency magnitude proportional to `|B|^-1/2`; this is a singular limit,
not a license to use the nonzero-B chart at `B=0`.

## Interpretation limits

The spectra establish linear roots of the stated reduced quadratic model.
They do not establish an EFT window or a UV completion. A negative-energy
oscillator can have imaginary `sigma` and remain linearly oscillatory, while
a real positive `sigma` is a linear exponential instability. The usual
Einstein-static growing pair must be separated from any additional
higher-derivative pair, as done in `07_uncoupled_baseline.md`.
