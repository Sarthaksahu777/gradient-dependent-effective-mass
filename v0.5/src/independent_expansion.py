"""Independent v0.5 expansion and FLRW background equations.

All equations use signature (-,+,+,+), c=1, and SymPy. The benchmark
expansion begins from the original canonical-scalar plus continuum worldline
action, not the v0.4 Fourier oscillator.
"""
from __future__ import annotations

import json
from pathlib import Path

import sympy as sp


def benchmark_expansion():
    kappa, rho_star, V0, A, B, m0, n0 = sp.symbols(
        "kappa rho_star V0 A B m0 n0", positive=True
    )
    pt, px, py, pz = sp.symbols("pi_t pi_x pi_y pi_z", real=True)
    ptt = sp.symbols("pi_tt", real=True)
    ptx, pty, ptz = sp.symbols("pi_tx pi_ty pi_tz", real=True)
    D0 = rho_star + kappa**2 / 2 + V0
    drho1 = kappa * pt
    drho2 = (pt**2 - px**2 - py**2 - pz**2) / 2
    q0 = sp.log(D0 / rho_star)
    q1 = drho1 / D0
    q2 = drho2 / D0 - drho1**2 / (2 * D0**2)
    qgrad_spatial_sq = (ptx**2 + pty**2 + ptz**2) * kappa**2 / D0**2
    qgrad_time_sq = (ptt * kappa / D0)**2
    F2 = sp.factor(A * qgrad_spatial_sq + B * qgrad_time_sq)
    L2 = sp.factor((pt**2 - px**2 - py**2 - pz**2) / 2 - m0 * n0 * F2)

    u0_background = 1
    u_spatial_first = [-px / kappa, -py / kappa, -pz / kappa]
    h_background = sp.diag(0, 1, 1, 1)
    h0i_first = u_spatial_first
    return {
        "metric_signature": "(-,+,+,+)",
        "background": "g=eta; psi_bar=kappa*t; V=V0; U_probe=u_env=(1,0,0,0)",
        "D0": sp.sstr(D0),
        "rho_E_background": sp.sstr(kappa**2 / 2 + V0),
        "q_background": sp.sstr(q0),
        "delta_rho_first": sp.sstr(drho1),
        "delta_rho_second": sp.sstr(drho2),
        "delta_q_first": sp.sstr(q1),
        "delta_q_second": sp.sstr(q2),
        "u0_background": sp.sstr(u0_background),
        "u_i_first_order": [sp.sstr(x) for x in u_spatial_first],
        "h_background": sp.sstr(h_background),
        "h_0i_first_order": [sp.sstr(x) for x in h0i_first],
        "G_s_second_order": sp.sstr(qgrad_spatial_sq),
        "G_t_second_order": sp.sstr(qgrad_time_sq),
        "F_second_order": sp.sstr(F2),
        "L2_from_original_actions": sp.sstr(L2),
        "probe_displacement_cross_order": "delta_x*(F-1) is cubic because F-1 starts at quadratic order",
    }


def flrw_background_equations():
    a, adot, lapse = sp.symbols("a adot N", positive=True)
    Mpl, B, rho_star, rho_lambda = sp.symbols(
        "M_Pl B rho_star rho_Lambda", positive=True
    )
    m_env, N_env, m_probe, N_probe = sp.symbols(
        "m_env N_env m_probe N_probe", positive=True
    )
    rho_env = m_env * N_env / a**3
    D = rho_star + rho_env
    H = adot / (a * lapse)
    Fbar = 1 + 9 * B * H**2 * rho_env**2 / D**2
    L = (-3 * Mpl**2 * a * adot**2 / lapse
         - lapse * a**3 * rho_lambda
         - lapse * m_env * N_env
         - lapse * m_probe * N_probe * Fbar)
    C = sp.factor(3 * Mpl**2 * a + 9 * B * m_probe * N_probe
                  * rho_env**2 / (a**2 * D**2))
    Vtot = a**3 * rho_lambda + m_env * N_env + m_probe * N_probe
    constraint_from_lapse = sp.factor(sp.diff(L, lapse))
    constraint_reduced = sp.factor(C * adot**2 / lapse**2 - Vtot)
    aeom_cosmic = sp.factor(2 * C * sp.Symbol("addot")
                            + sp.diff(C, a) * adot**2 - sp.diff(Vtot, a))
    H2 = sp.factor(Vtot / (C * a**2))
    H2_GR = sp.factor((a**3 * rho_lambda + m_env * N_env + m_probe * N_probe)
                      / (3 * Mpl**2 * a**3))
    return {
        "rho_env": sp.sstr(rho_env),
        "D": sp.sstr(D),
        "q_dot_proper": "-3 H rho_env/D",
        "F_background": sp.sstr(Fbar),
        "minisuperspace_L": sp.sstr(L),
        "kinetic_coefficient_C": sp.sstr(C),
        "potential_Vtot": sp.sstr(Vtot),
        "lapse_constraint_before_reduction": sp.sstr(constraint_from_lapse),
        "lapse_constraint_reduced": sp.sstr(constraint_reduced),
        "scale_factor_equation_N1": sp.sstr(aeom_cosmic),
        "H_squared_from_constraint": sp.sstr(H2),
        "B_zero_GR_check": sp.sstr(H2_GR),
    }


def run(output_dir: Path | None = None):
    payload = {
        "benchmark_expansion": benchmark_expansion(),
        "flrw_background": flrw_background_equations(),
    }
    if output_dir is not None:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "v05_symbolic_derivations.json").write_text(
            json.dumps(payload, indent=2) + "\n", encoding="utf-8"
        )
    return payload


if __name__ == "__main__":
    run(Path(__file__).resolve().parents[1] / "results")
