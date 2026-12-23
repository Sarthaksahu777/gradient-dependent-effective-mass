# Spatial-only branch (B=0) audit

This reduction begins from the original quadratic action with B set to zero,
not from the nonzero-B Hamiltonian. Then g_t=0, Q has no time derivative,
and its primary constraints are different. In scalar-clock gauge, the lapse
sector of the reduced Hamiltonian contains

    V alpha^2 + (W zeta + m p_theta) alpha,
    C_alpha=2V alpha+W zeta+m p_theta=0.

For V!=0, (p_alpha,C_alpha) is a second-class pair and
alpha=-(W zeta+m p_theta)/(2V). The resulting Hamiltonian is

    H_B0 = Kp p_zeta^2 + b p_zeta theta + c theta^2 + U zeta^2
           - (W zeta + m p_theta)^2/(4V).

The remaining inhomogeneous phase space has two pairs: the environmental
scalar and irrotational dust. At A=B=0 it is the usual two-scalar-mode
baseline. No additional temporal higher-derivative pair survives.

The exact coefficient is

    V=-a^3 kappa^2/2 (1-2 eta_s s),
    eta_s=rho_d A kappa^2/D0^2.

At fixed lapse, the scalar Q^2 coefficient in the action is proportional to
1-2 eta_s s. For A>0 it crosses zero at
k_s=(2 eta_s)^(-1/2), s=k_s^2; for a closed harmonic the nominal crossing
is l_*=-1+sqrt(1+a^2 k_s^2). In the lapse-eliminated Hamiltonian, the
p_theta^2 coefficient is -m^2/(4V), so its sign also changes at V=0.
For A<0 this specific coefficient does not cross at positive s.

This is not a health verdict: V=0 is an exceptional constraint surface and
requires a separate consistency analysis, and a finite cutoff might or
might not lie below the sign crossing. No physical cutoff is given. Negative
A avoids this particular crossing but the ES baseline has an existing
growing mode. The B=0 4x4 matrix is independently generated in
`13_baseline_reproduced.csv`; the scan marks V=0 rows as singular rather
than dividing by zero.

## Baseline comparison

At illustrative x=y=1, l=2, A=0, the baseline roots are approximately
sigma=+/-0.80645 and +/-2.47999 i. At l=10 they are +/-0.71305 and
/-10.86317 i; at l=100 they are +/-0.70718 and +/-100.98515 i. The
positive real pair exists with A=B=0, so it is not a GDEM-induced
instability. For positive A the spatial-only roots can acquire additional
instabilities around or above the sign-crossing region. The sampled values
are not fitted/observed and do not prove behavior between harmonics.

The reduced positive quadratic form in p_zeta and theta reported in the
closure is consistent for l>=2 on the ES background. It is not a complete
gradient-stability proof: theta is a dust coordinate, lapse elimination
mixes coordinate and momentum sectors, and no continuum EFT domain is
specified. Do not describe this branch as healthy without that evidence.
