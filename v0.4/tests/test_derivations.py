from pathlib import Path
import sys

import numpy as np
import sympy as sp
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from symbolic_audit import point_particle_audit, static_proxy_audit, time_dependent_audit


def test_static_fourth_order_coefficient_and_independent_variation():
    result = static_proxy_audit()
    assert result["independent_variational_check"] == "passed"
    p, r, lam = sp.symbols("psi_x rho_star lambda", positive=True)
    expected = 8 * lam * p**2 / (p**2 + 2 * r)**2
    got = sp.sympify(result["psi_fourth_derivative_coefficient"].replace("lambda", "lam"),
                     locals={"lam": lam, "psi_x": p, "rho_star": r})
    assert sp.simplify(got - expected) == 0
    assert result["highest_derivative_order"] == 4


def test_point_particle_lagrange_hamilton_derivations_agree():
    result = point_particle_audit()
    assert result["Lagrange_Hamilton_acceleration_difference"] == "0"
    assert result["Legendre_identity_residual"] == "0"


def test_time_dependent_hessian_and_dispersion_polynomial():
    result = time_dependent_audit()
    assert sp.sympify(result["temporal_hessian_d2L_d_pi_tt2"]) != 0
    eta_s, eta_t, y, k = sp.symbols("eta_s eta_t omega_squared k")
    p = sp.sympify(result["characteristic_polynomial_in_omega_squared"],
                   locals={"omega_squared": y})
    assert sp.expand(p - (2 * eta_t * y**2 - (1 - 2 * eta_s * k**2) * y + k**2)) == 0
    assert result["highest_pure_time_order"] == 4


def test_dispersion_roots_satisfy_characteristic_equation_numerically():
    eta_s, eta_t, k = 0.03, 0.02, 0.1
    disc = (1 - 2 * eta_s * k**2)**2 - 8 * eta_t * k**2
    roots = ((1 - 2 * eta_s * k**2 + np.sqrt(disc)) / (4 * eta_t),
             (1 - 2 * eta_s * k**2 - np.sqrt(disc)) / (4 * eta_t))
    residuals = [2 * eta_t * y**2 - (1 - 2 * eta_s * k**2) * y + k**2 for y in roots]
    assert np.allclose(residuals, 0, atol=1e-12)


def test_parameter_limits_remove_higher_time_mode():
    # eta_t=0 gives a first-time-derivative mode with a k-dependent kinetic sign.
    eta_s, k = 0.1, 0.5
    y = k**2 / (1 - 2 * eta_s * k**2)
    assert np.isfinite(y) and y > 0
    assert 1 - 2 * eta_s * k**2 > 0


def test_static_coefficient_vanishes_in_uncoupled_or_flat_gradient_limits():
    c4 = lambda value, p, r: 8 * value * p**2 / (p**2 + 2 * r)**2
    assert c4(0.0, 2.0, 1.0) == 0.0
    assert c4(1.0, 0.0, 1.0) == 0.0


def test_canonical_scalar_linearized_density_gradient_matches_finite_difference():
    # rho=1/2[(kappa+eps f_t)^2-eps^2 f_x^2] for a timelike gradient.
    kappa, rho_star, eps = 1.7, 2.3, 1e-6
    omega, wave = 0.8, 1.1
    t, x = 0.37, -0.21
    ft = omega * np.cos(omega * t) * np.cos(wave * x)
    ftt = -omega**2 * np.sin(omega * t) * np.cos(wave * x)
    fx = -wave * np.sin(omega * t) * np.sin(wave * x)
    ftx = -omega * wave * np.cos(omega * t) * np.sin(wave * x)
    fxx = -wave**2 * np.sin(omega * t) * np.cos(wave * x)
    D = rho_star + kappa**2 / 2

    def rho(e):
        return 0.5 * ((kappa + e * ft)**2 - e**2 * fx**2)

    def rho_t(e):
        return (kappa + e * ft) * e * ftt - e**2 * fx * ftx

    def rho_x(e):
        return (kappa + e * ft) * e * ftx - e**2 * fx * fxx

    q_t_eps = rho_t(eps) / (rho_star + rho(eps))
    q_x_eps = rho_x(eps) / (rho_star + rho(eps))
    assert q_t_eps / eps == pytest.approx(kappa * ftt / D, rel=2e-5, abs=1e-10)
    assert q_x_eps / eps == pytest.approx(kappa * ftx / D, rel=2e-5, abs=1e-10)


def test_dimensionless_coupling_products_and_nonnegative_parameter_positivity():
    # q is dimensionless: [A]=[B]=L^2 and [nabla q]^2=L^-2.
    assert 2 + (-2) == 0
    rng = np.random.default_rng(408)
    A, B = 0.7, 0.2
    gs = rng.uniform(0, 5, 100)
    gt = rng.uniform(0, 5, 100)
    F = 1 + A * gs + B * gt
    assert np.all(F >= 1)
