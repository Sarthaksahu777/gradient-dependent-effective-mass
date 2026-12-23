"""Symbolic checks for the v0.5.1 homogeneous and scalar-mode reductions."""
from __future__ import annotations

import json
from pathlib import Path

import sympy as sp


def homogeneous_checks():
    a, N, ad, Nd = sp.symbols("a N adot Ndot", positive=True)
    G, kappa, V0, rho_star, calM, B = sp.symbols(
        "M_Pl_sq kappa V0 rho_star calM B", positive=True
    )
    D = rho_star + V0 + kappa**2 / (2 * N**2)
    L = (-3 * G * a * ad**2 / N + 3 * G * N * a
         + a**3 * (kappa**2 / (2 * N) - N * V0) - calM * N
         - calM * B * kappa**4 * Nd**2 / (D**2 * N**7))
    H = sp.hessian(L, (ad, Nd))
    det_expected = 12 * G * a * calM * B * kappa**4 / (D**2 * N**8)

    x, y = sp.symbols("delta_a delta_N", real=True)
    rho_d = sp.symbols("rho_d", positive=True)
    V_es = kappa**2 + rho_d / 2
    G_es = a**2 * (kappa**2 + rho_d) / 2
    U = 3 * G * N * a + a**3 * (kappa**2 / (2 * N) - N * V0) - calM * N
    U_hessian = sp.hessian(U, (a, N))
    U_es = U_hessian.subs({N: 1, V0: V_es, G: G_es})
    static_subs = {N: 1, V0: V_es, G: G_es, calM: rho_d * a**3}
    lapse_residual = sp.simplify(sp.diff(U, N).subs(static_subs))
    scale_residual = sp.simplify(sp.diff(U, a).subs(static_subs))
    expected_U = sp.Matrix([
        [-3 * a * (kappa**2 + rho_d), -3 * a**2 * kappa**2],
        [-3 * a**2 * kappa**2, a**3 * kappa**2],
    ])
    c_static = sp.symbols("C_N")
    omega2 = sp.symbols("omega2")
    W_quad = sp.diag(-6 * G_es * a, -2 * c_static)
    char_poly = sp.factor((W_quad * omega2 + U_es).det())
    return {
        "D_N": sp.sstr(D),
        "homogeneous_action": sp.sstr(L),
        "velocity_hessian": sp.sstr(H),
        "velocity_hessian_determinant": sp.sstr(sp.factor(H.det())),
        "determinant_expected": sp.sstr(det_expected),
        "determinant_identity_verified": sp.simplify(H.det() - det_expected) == 0,
        "static_potential_hessian": sp.sstr(sp.simplify(U_es)),
        "static_potential_hessian_identity_verified": sp.simplify(U_es - expected_U) == sp.zeros(2),
        "static_lapse_equation_residual": sp.sstr(lapse_residual),
        "static_scale_equation_residual": sp.sstr(scale_residual),
        "static_frequency_polynomial": sp.sstr(char_poly),
        "static_conditions": {
            "V0": sp.sstr(V_es), "M_Pl_sq_over_a0_sq": sp.sstr((kappa**2 + rho_d) / 2)
        },
    }


def constraint_checks():
    d, e = sp.symbols("d e")
    C = sp.Matrix([
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, d, 0, e],
        [0, 0, 0, d, 0, e],
        [0, -d, -d, 0, -e, 0],
        [0, 0, 0, e, 0, e],
        [0, -e, -e, 0, -e, 0],
    ])
    sc = C.extract([1, 3, 4, 5], [1, 3, 4, 5])
    # Re-derive the bracket matrix from canonical Poisson brackets.
    a, M2, kappa, s, mu, m, gt, gs = sp.symbols(
        "a M2 kappa s mu m gt gs", positive=True
    )
    pi, Q, alpha, zeta, chi, theta, v = sp.symbols(
        "pi Q alpha zeta chi theta v"
    )
    ppi, pQ, palpha, pz, pchi, ptheta, pv = sp.symbols(
        "p_pi p_Q p_alpha p_zeta p_chi p_theta p_v"
    )
    ct = kappa * ppi - 2 * M2 * a**3 * s * zeta + m * ptheta
    cchi = (-s * pz / 3 + 2 * M2 * a**3 * (s / a**2 - s**2 / 3) * chi
            + a**3 * kappa * s * pi - mu * m * s * (v + chi))
    cv = -mu * s * (theta + m * (v + chi))
    phit, phichi, phiv = palpha + kappa * pQ, pchi, pv
    constraint_list = [phit, ct, phichi, cchi, phiv, cv]
    coordinates = [pi, Q, alpha, zeta, chi, theta, v]
    momenta = [ppi, pQ, palpha, pz, pchi, ptheta, pv]

    def pb(f, g):
        return sp.simplify(sum(
            sp.diff(f, q) * sp.diff(g, p) - sp.diff(f, p) * sp.diff(g, q)
            for q, p in zip(coordinates, momenta)
        ))

    C_derived = sp.Matrix([
        [pb(f, g) for g in constraint_list] for f in constraint_list
    ])
    rho_d = m * mu / a**3
    background_subs = {M2: a**2 * (kappa**2 + rho_d) / 2}
    d_actual = a**3 * s * (sp.Rational(2, 3) * M2 * s - kappa**2)
    e_actual = mu * m * s
    C_expected = C.subs({d: d_actual, e: e_actual})
    C_derived_on_background = C_derived.subs(background_subs).applyfunc(sp.simplify)

    Hc = (ppi * Q - pQ**2 / (4 * gt) - pz**2 / (12 * M2 * a**3)
          - s * pz * chi / 3 + M2 * a**3 * (s / a**2 - s**2 / 3) * chi**2
          - M2 * a**3 / 2 * (6 / a**2 * (zeta**2 / 2 + alpha * zeta)
                             + 2 * s * zeta**2 + 4 * s * alpha * zeta)
          - a**3 * (Q**2 / 2 + kappa * Q * (3 * zeta - alpha)
                    + kappa**2 / 2 * (sp.Rational(9, 2) * zeta**2
                                      - 3 * alpha * zeta + alpha**2)
                    - kappa * s * chi * pi - s * pi**2 / 2
                    - sp.Symbol("V0") * (3 * alpha * zeta
                                         + sp.Rational(9, 2) * zeta**2))
          + gs * s * (Q - kappa * alpha)**2 - mu * s * v * theta
          + m * alpha * ptheta - mu * m * s * (v + chi)**2 / 2)
    v0 = sp.Symbol("V0")
    evolution = pb(ct, Hc) + cchi
    evolution = sp.simplify(evolution.subs({**background_subs,
                                           v0: kappa**2 + rho_d / 2}))
    primary_evolution = sp.simplify(
        (pb(phit, Hc) + ct).subs({**background_subs,
                                 v0: kappa**2 + rho_d / 2})
    )

    # One exact rational point on the l=2 constraint surface. This checks
    # numerical preservation after solving for the two shift/current
    # multipliers, in addition to the symbolic chain identities above.
    point = {
        a: sp.Integer(1), M2: sp.Integer(1), kappa: sp.Integer(1),
        s: sp.Integer(8), mu: sp.Integer(1), m: sp.Integer(1),
        gt: sp.Integer(1), gs: sp.Integer(1), v0: sp.Rational(3, 2),
        pi: sp.Rational(1, 5), Q: sp.Rational(2, 5),
        alpha: sp.Rational(1, 10), zeta: sp.Rational(3, 10),
        pz: sp.Rational(7, 10), theta: sp.Rational(3, 20),
        chi: sp.Rational(7, 200), v: -sp.Rational(37, 200),
        ptheta: sp.Rational(1, 4), pQ: sp.Rational(3, 5),
        palpha: -sp.Rational(3, 5), pchi: sp.Integer(0),
        pv: sp.Integer(0),
    }
    point[ppi] = sp.Rational(91, 20)  # C_t=0 at this point.
    u_chi, u_v = sp.symbols("u_chi u_v")
    cchi_free = sp.simplify(pb(cchi, Hc))
    cv_free = sp.simplify(pb(cv, Hc))
    multiplier_matrix = sp.Matrix([
        [pb(cchi, phichi), pb(cchi, phiv)],
        [pb(cv, phichi), pb(cv, phiv)],
    ])
    free_vector = sp.Matrix([cchi_free, cv_free]).subs(point)
    multiplier_values = multiplier_matrix.subs(point).LUsolve(-free_vector)
    preservation_residuals = [
        pb(phit, Hc) + ct,
        pb(ct, Hc) + cchi,
        pb(phichi, Hc) + cchi,
        pb(cchi, Hc) + multiplier_matrix[0, 0] * multiplier_values[0]
        + multiplier_matrix[0, 1] * multiplier_values[1],
        pb(phiv, Hc) + cv,
        pb(cv, Hc) + multiplier_matrix[1, 0] * multiplier_values[0]
        + multiplier_matrix[1, 1] * multiplier_values[1],
    ]
    preservation_values = [sp.simplify(expr.subs(point)) for expr in preservation_residuals]
    return {
        "constraint_matrix": sp.sstr(C),
        "generic_rank": C.rank(),
        "generic_nullity": 6 - C.rank(),
        "first_class_null_vectors": [[1, 0, 0, 0, 0, 0], [0, -1, 1, 0, 0, 0]],
        "second_class_complement_determinant": sp.sstr(sp.factor(sc.det())),
        "l1_rank_when_d_equals_e": C.subs(d, e).rank(),
        "derived_matrix_matches_expected": C_derived_on_background.equals(
            C_expected.subs(background_subs).applyfunc(sp.simplify)
        ),
        "primary_preservation_plus_secondary_identity_verified": primary_evolution == 0,
        "ct_preservation_plus_shift_constraint": sp.sstr(evolution),
        "ct_preservation_identity_verified": evolution == 0,
        "l2_constraint_preservation_sample": {
            "point": {str(key): sp.sstr(value) for key, value in point.items()},
            "shift_current_multipliers": [sp.sstr(x) for x in multiplier_values],
            "constraint_time_derivative_residuals": [sp.sstr(x) for x in preservation_values],
            "all_constraints_preserved": all(x == 0 for x in preservation_values),
        },
    }


def reduced_kinetic_form_checks():
    G, a, s, mu, m, kappa = sp.symbols(
        "M_Pl_sq a s mu m kappa", positive=True
    )
    C0 = 2 * G * a**3 * (1 / a**2 - s / 3)
    pz, theta = sp.symbols("p_zeta theta")
    form = (-pz**2 / (12 * G * a**3) + mu * s * theta**2 / (2 * m)
            - s * (pz / 3 - mu * theta)**2 / (2 * C0))
    P = sp.hessian(form, (pz, theta)) / 2
    # Hessian(form)/2 is the matrix in form = x.T P x.
    rho_d = m * mu / a**3
    G_es = a**2 * (kappa**2 + rho_d) / 2
    det_es = sp.factor(P.det().subs(G, G_es))
    expected_det_es = a * mu * s * kappa**2 / (
        4 * m * (a**2 * s - 3) * (a**3 * kappa**2 + m * mu)**2
    )
    return {
        "C0": sp.sstr(C0),
        "quadratic_form_matrix": sp.sstr(P),
        "p_zeta_coefficient": sp.sstr(sp.factor(P[0, 0])),
        "determinant_on_background": sp.sstr(det_es),
        "determinant_identity_verified": sp.simplify(det_es - expected_det_es) == 0,
    }


def run(output: Path | None = None):
    payload = {
        "homogeneous": homogeneous_checks(),
        "constraint_algebra": constraint_checks(),
        "reduced_mode_form": reduced_kinetic_form_checks(),
    }
    if output is not None:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return payload


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[1] / "results" / "symbolic_constraint_checks.json"
    result = run(path)
    print(f"wrote {path}")
    print("homogeneous determinant:", result["homogeneous"]["velocity_hessian_determinant"])
