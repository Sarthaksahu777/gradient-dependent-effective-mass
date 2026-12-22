"""Independent symbolic checks for the v0.4 GDEM research branch.

The checks keep the old spatial proxy distinct from the point-particle action.
They also derive the quadratic time-dependent continuum-probe toy model used
in the v0.4 stability report. All expressions use c=1 and signature (-,+,+,+).
"""
from __future__ import annotations

import json
from pathlib import Path

import sympy as sp


def static_proxy_audit():
    """Euler--Lagrange equation for I_proxy=int dx F(psi', psi'')."""
    p, q2, q3, q4, rho_star, lam = sp.symbols(
        "psi_x psi_xx psi_xxx psi_xxxx rho_star lambda", positive=True
    )
    F = 1 + lam * p**2 * q2**2 / (rho_star + p**2 / 2) ** 2

    def Dx(expr):
        return (sp.diff(expr, p) * q2 + sp.diff(expr, q2) * q3
                + sp.diff(expr, q3) * q4)

    euler = sp.factor(-Dx(sp.diff(F, p)) + Dx(Dx(sp.diff(F, q2))))
    c4 = sp.factor(sp.diff(euler, q4))

    # Independent built-in variational derivation.
    x = sp.symbols("x", real=True)
    psi = sp.Function("psi")
    F_functional = 1 + lam * sp.diff(psi(x), x)**2 * sp.diff(psi(x), x, 2)**2 / (
        rho_star + sp.diff(psi(x), x)**2 / 2
    )**2
    built_in = sp.euler_equations(F_functional, psi(x), x)[0].lhs
    jet_map = {
        psi(x): sp.Symbol("psi"),
        sp.diff(psi(x), x): p,
        sp.diff(psi(x), x, 2): q2,
        sp.diff(psi(x), x, 3): q3,
        sp.diff(psi(x), x, 4): q4,
    }
    built_in_jet = sp.factor(built_in.xreplace(jet_map))
    if sp.simplify(euler - built_in_jet) != 0:
        raise AssertionError("manual and SymPy Euler--Lagrange results disagree")

    return {
        "functional": "I_proxy = integral dx F(psi_x, psi_xx)",
        "F": sp.sstr(F),
        "Euler_Lagrange": sp.sstr(euler),
        "psi_fourth_derivative_coefficient": sp.sstr(c4),
        "highest_derivative_order": 4,
        "independent_variational_check": "passed",
    }


def point_particle_audit():
    """Independent coordinate-time Lagrange and Hamilton equations."""
    m, c, F, Ft, Fx, v, accel, p = sp.symbols(
        "m c F F_t F_x v a p", positive=True
    )
    gamma = 1 / sp.sqrt(1 - v**2 / c**2)
    L = -m * c**2 * F / gamma
    p_lag = sp.diff(L, v)
    p_dot = sp.diff(p_lag, F) * (Ft + v * Fx) + sp.diff(p_lag, v) * accel
    euler = sp.factor(p_dot - sp.diff(L, F) * Fx)
    a_lagrange = sp.factor(sp.solve(euler, accel)[0])
    a_coordinate = sp.factor(
        (-c**2 * Fx / (F * gamma**2) - v * (Ft + v * Fx) / F)
        / (1 + gamma**2 * v**2 / c**2)
    )

    H = sp.sqrt(c**2 * p**2 + m**2 * c**4 * F**2)
    p_sub = m * F * gamma * v
    # Check squared energies to avoid SymPy's unresolved square-root branch;
    # m, c, F, and gamma are positive on the timelike domain.
    legendre = sp.factor(H.subs(p, p_sub)**2 - (m * c**2 * F * gamma)**2)
    h_x = sp.diff(H, F) * Fx
    h_t = sp.diff(H, F) * Ft
    result = {
        "L": sp.sstr(L),
        "canonical_momentum": sp.sstr(p_lag),
        "Euler_Lagrange_acceleration": sp.sstr(a_lagrange),
        "coordinate_acceleration_formula": sp.sstr(a_coordinate),
        "Lagrange_Hamilton_acceleration_difference": sp.sstr(sp.simplify(a_lagrange - a_coordinate)),
        "Hamiltonian": sp.sstr(H),
        "Legendre_identity_residual": sp.sstr(legendre),
        "Hamiltonian_x_gradient": sp.sstr(h_x),
        "Hamiltonian_time_derivative": sp.sstr(h_t),
    }
    if sp.simplify(a_lagrange - a_coordinate) != 0 or legendre != 0:
        raise AssertionError("particle Lagrange/Hamilton derivations disagree")
    return result


def time_dependent_audit():
    """Linearized field equation for a homogeneous continuum of test lines."""
    t, x = sp.symbols("t x", real=True)
    eta_s, eta_t = sp.symbols("eta_s eta_t", real=True)
    pi = sp.Function("pi")(t, x)
    pi_t = sp.diff(pi, t)
    pi_x = sp.diff(pi, x)
    pi_tx = sp.diff(pi, t, x)
    pi_tt = sp.diff(pi, t, 2)

    # L2 = canonical massless scalar plus the quadratic GDEM contribution
    # after coarse-graining a homogeneous, static population of probe lines.
    L2 = sp.Rational(1, 2) * pi_t**2 - sp.Rational(1, 2) * pi_x**2
    L2 -= eta_s * pi_tx**2 + eta_t * pi_tt**2
    euler = (sp.diff(L2, pi) - sp.diff(sp.diff(L2, pi_t), t)
             - sp.diff(sp.diff(L2, pi_x), x)
             + sp.diff(sp.diff(L2, pi_tx), t, x)
             + sp.diff(sp.diff(L2, pi_tt), t, 2))
    euler = sp.collect(sp.expand(euler), [sp.diff(pi, t, 4), sp.diff(pi, t, 2, x, 2)])
    hessian = sp.diff(L2, pi_tt, 2)
    y, k = sp.symbols("omega_squared k", real=True)
    characteristic = sp.expand(2 * eta_t * y**2 - (1 - 2 * eta_s * k**2) * y + k**2)
    roots = sp.solve(characteristic, y)
    return {
        "quadratic_action_density": sp.sstr(L2),
        "Euler_Lagrange": sp.sstr(euler),
        "temporal_hessian_d2L_d_pi_tt2": sp.sstr(hessian),
        "highest_pure_time_order": 4,
        "highest_pure_space_order": 2,
        "highest_mixed_derivative": "d^4 pi/(dt^2 dx^2)",
        "characteristic_polynomial_in_omega_squared": sp.sstr(characteristic),
        "omega_squared_roots": [sp.sstr(r) for r in roots],
    }


def run(output_dir: Path | None = None):
    result = {
        "conventions": {"metric_signature": "(-,+,+,+)", "c": 1},
        "point_particle": point_particle_audit(),
        "static_proxy": static_proxy_audit(),
        "time_dependent_continuum_toy": time_dependent_audit(),
    }
    if output_dir is not None:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "v04_symbolic_checks.json").write_text(
            json.dumps(result, indent=2) + "\n", encoding="utf-8"
        )
    return result


if __name__ == "__main__":
    here = Path(__file__).resolve().parents[1]
    print(json.dumps(run(here / "results"), indent=2))
