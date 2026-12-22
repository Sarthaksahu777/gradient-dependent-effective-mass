from pathlib import Path
import sys

import numpy as np
import sympy as sp
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from independent_expansion import benchmark_expansion, flrw_background_equations


def test_quadratic_factor_is_derived_from_first_order_q_gradient():
    out = benchmark_expansion()
    k, D, A, B = sp.symbols("k D A B", positive=True)
    ptx, pty, ptz, ptt = sp.symbols("pi_tx pi_ty pi_tz pi_tt", real=True)
    F2 = sp.sympify(out["F_second_order"], locals={
        "kappa": k, "D0": D, "A": A, "B": B,
        "pi_tx": ptx, "pi_ty": pty, "pi_tz": ptz, "pi_tt": ptt,
        "V0": sp.Symbol("V0", positive=True),
        "rho_star": sp.Symbol("rho_star", positive=True),
    })
    Dactual = sp.Symbol("V0", positive=True) + k**2 / 2 + sp.Symbol("rho_star", positive=True)
    expected = k**2 / Dactual**2 * (A * (ptx**2 + pty**2 + ptz**2) + B * ptt**2)
    assert sp.simplify(F2 - expected) == 0
    assert out["u_i_first_order"] == ["-pi_x/kappa", "-pi_y/kappa", "-pi_z/kappa"]


def test_quadratic_action_matches_original_scalar_plus_probe_actions():
    out = benchmark_expansion()
    k, rs, V0, A, B, m0, n0 = sp.symbols(
        "kappa rho_star V0 A B m0 n0", positive=True
    )
    pt, px, py, pz, ptx, pty, ptz, ptt = sp.symbols(
        "pi_t pi_x pi_y pi_z pi_tx pi_ty pi_tz pi_tt", real=True
    )
    got = sp.sympify(out["L2_from_original_actions"], locals={
        "kappa": k, "rho_star": rs, "V0": V0, "A": A, "B": B,
        "m0": m0, "n0": n0, "pi_t": pt, "pi_x": px, "pi_y": py,
        "pi_z": pz, "pi_tx": ptx, "pi_ty": pty, "pi_tz": ptz,
        "pi_tt": ptt,
    })
    D0 = rs + k**2 / 2 + V0
    expected = (pt**2 - px**2 - py**2 - pz**2) / 2
    expected -= m0 * n0 * k**2 / D0**2 * (
        A * (ptx**2 + pty**2 + ptz**2) + B * ptt**2
    )
    assert sp.simplify(got - expected) == 0


def test_probe_density_perturbation_couples_only_at_cubic_order():
    eps, dn, f2, n0 = sp.symbols("eps dn f2 n0")
    expression = (n0 + eps * dn) * (1 + eps**2 * f2)
    series = sp.series(expression, eps, 0, 4).removeO().expand()
    assert sp.expand(series.coeff(eps, 2) - n0 * f2) == 0
    assert sp.expand(series.coeff(eps, 3) - dn * f2) == 0


def test_friedmann_constraint_reduces_to_gr_when_B_is_zero():
    out = flrw_background_equations()
    a, M, rL, meNe, mpNp = sp.symbols("a M_Pl rho_Lambda N_env*m_env N_probe*m_probe", positive=True)
    got = sp.sympify(out["B_zero_GR_check"], locals={
        "a": a, "M_Pl": M, "rho_Lambda": rL,
        "N_env": sp.Symbol("N_env", positive=True),
        "m_env": sp.Symbol("m_env", positive=True),
        "N_probe": sp.Symbol("N_probe", positive=True),
        "m_probe": sp.Symbol("m_probe", positive=True),
    })
    expected = (a**3 * rL + sp.Symbol("N_env", positive=True) * sp.Symbol("m_env", positive=True)
                + sp.Symbol("N_probe", positive=True) * sp.Symbol("m_probe", positive=True)) / (3 * M**2 * a**3)
    assert sp.simplify(got - expected) == 0


def test_einstein_static_background_conditions_are_consistent():
    kappa, rho_p, M = sp.symbols("kappa rho_p M", positive=True)
    V0 = kappa**2 + rho_p / 2
    rho_env = kappa**2 / 2 + V0
    rho_tot = rho_env + rho_p
    p_tot = kappa**2 / 2 - V0
    a2 = 2 * M**2 / (kappa**2 + rho_p)
    assert sp.simplify(rho_tot - 3 * M**2 / a2) == 0
    assert sp.simplify(rho_tot + 3 * p_tot) == 0


def test_restored_lapse_acceleration_hessian_is_rank_one_principal_part():
    kappa, eta_t = sp.symbols("kappa eta_t", nonzero=True)
    # Principal quadratic term: -eta_t (pi_ddot-kappa alpha_dot)^2.
    x, y = sp.symbols("pi_ddot alpha_dot")
    Lhigh = -eta_t * (x - kappa * y)**2
    H = sp.hessian(Lhigh, (x, y))
    assert sp.simplify(H.det()) == 0
    assert H.rank() == 1
    assert sp.simplify(H[0, 0]) == -2 * eta_t


def test_composite_velocity_metric_variation_preserves_normalization():
    g = np.array([[-1.3, 0.12], [0.12, 1.1]])
    gi = np.linalg.inv(g)
    psi_cov = np.array([1.4, 0.2])
    Z = -psi_cov @ gi @ psi_cov
    assert Z > 0
    u = -(gi @ psi_cov) / np.sqrt(Z)
    dg = np.array([[0.03, -0.01], [-0.01, 0.02]])
    C = np.empty((2, 2, 2))
    for mu in range(2):
        for a in range(2):
            for b in range(2):
                C[mu, a, b] = (-0.5 * (gi[mu, a] * u[b] + gi[mu, b] * u[a])
                               - 0.5 * u[mu] * u[a] * u[b])
    du = np.einsum("mab,ab->m", C, dg)
    dZ = (gi @ psi_cov) @ dg @ (gi @ psi_cov)
    normalization_residual = 2 * (g @ u) @ du + u @ dg @ u
    assert abs(normalization_residual) < 1e-12
    eps = 1e-6
    Z_shift = -psi_cov @ np.linalg.inv(g + eps * dg) @ psi_cov
    assert (Z_shift - Z) / eps == pytest.approx(dZ, rel=2e-6, abs=1e-8)

\n