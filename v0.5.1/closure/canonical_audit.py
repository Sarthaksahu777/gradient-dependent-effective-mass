"""Independent exact checks of the v0.5.1 scalar-harmonic constraint algebra."""
from __future__ import annotations

import json
from pathlib import Path

import sympy as sp


def sstr(x):
    return sp.sstr(sp.factor(x))


def run():
    a, M2, k, s, mu, m, gt, gs, V0 = sp.symbols(
        "a M2 kappa s mu m gt gs V0", nonzero=True, real=True)
    pi, Q, al, ze, chi, theta, v = sp.symbols(
        "pi Q alpha zeta chi theta v", real=True)
    ppi, pQ, pal, pz, pchi, ptheta, pv = sp.symbols(
        "p_pi p_Q p_alpha p_zeta p_chi p_theta p_v", real=True)
    qs = [pi, Q, al, ze, chi, theta, v]
    ps = [ppi, pQ, pal, pz, pchi, ptheta, pv]

    def pb(f, g):
        return sp.factor(sum(sp.diff(f, q)*sp.diff(g, p)
                             - sp.diff(f, p)*sp.diff(g, q)
                             for q, p in zip(qs, ps)))

    phit = pal + k*pQ
    ct = k*ppi - 2*M2*a**3*s*ze + m*ptheta
    cchi = (-s*pz/3 + 2*M2*a**3*(s/a**2-s**2/3)*chi
            + a**3*k*s*pi - mu*m*s*(v+chi))
    cv = -mu*s*(theta + m*(v+chi))
    constraints = [phit, ct, pchi, cchi, pv, cv]

    H = (ppi*Q - pQ**2/(4*gt) - pz**2/(12*M2*a**3) - s*pz*chi/3
         + M2*a**3*(s/a**2-s**2/3)*chi**2
         - M2*a**3/2*(6/a**2*(ze**2/2+al*ze)
                      + 2*s*ze**2 + 4*s*al*ze)
         - a**3*(Q**2/2 + k*Q*(3*ze-al)
                 + k**2/2*(sp.Rational(9, 2)*ze**2-3*al*ze+al**2)
                 - k*s*chi*pi - s*pi**2/2
                 - V0*(3*al*ze+sp.Rational(9, 2)*ze**2))
         + gs*s*(Q-k*al)**2 - mu*s*v*theta + m*al*ptheta
         - mu*m*s*(v+chi)**2/2)

    rhod = m*mu/a**3
    bg = {M2: a**2*(k**2+rhod)/2, V0: k**2+rhod/2}
    matrix = sp.Matrix([[pb(x, y) for y in constraints] for x in constraints])
    d = a**3*s*(sp.Rational(2, 3)*M2*s-k**2)
    e = mu*m*s
    expected = sp.Matrix([
        [0,0,0,0,0,0], [0,0,0,d,0,e], [0,0,0,d,0,e],
        [0,-d,-d,0,-e,0], [0,0,0,e,0,e], [0,-e,-e,0,-e,0]])
    matrix_bg = matrix.subs(bg).applyfunc(sp.factor)
    expected_bg = expected.subs(bg).applyfunc(sp.factor)
    sc = matrix_bg.extract([1,3,4,5], [1,3,4,5])

    gammas = [phit, pchi-ct]
    gauges = [pi, Q]
    gauge_matrix = sp.Matrix([[pb(g, x) for x in gauges] for g in gammas])

    flows = [sp.factor(pb(c, H).subs(bg)) for c in constraints]
    expected_flows = [-ct, -cchi, -cchi, None, -cv, None]
    identities = [sp.simplify(flows[i]-expected_flows[i].subs(bg)) == 0
                  for i in (0,1,2,4)]
    multiplier_matrix = sp.Matrix([
        [pb(cchi,pchi), pb(cchi,pv)],
        [pb(cv,pchi), pb(cv,pv)]])
    preservation_free = sp.Matrix([flows[3], flows[5]])
    multiplier_solution = sp.Matrix([-al-ze, ze])
    multiplier_matrix_bg = multiplier_matrix.subs(bg).applyfunc(sp.factor)
    multiplier_residual = (preservation_free +
                           multiplier_matrix_bg*multiplier_solution).applyfunc(sp.factor)
    shift_flow_expected = -d*al+(e-d)*ze
    current_flow_expected = -e*al

    # Directly verify the homogeneous static background identities.
    dme = sp.factor((d-e).subs(bg))
    dme_expected = a**3*s*(k**2+rhod)*(a**2*s/3-1)

    return {
        "constraint_matrix_matches_report": matrix_bg == expected_bg,
        "constraint_matrix": [[sstr(x) for x in row] for row in matrix_bg.tolist()],
        "second_class_complement_determinant": sstr(sc.det()),
        "full_determinant_identity": sp.simplify(
            sc.det()-(e**2*(d-e)**2).subs(bg)) == 0,
        "generic_rank": matrix_bg.rank(),
        "rank_l1_d_eq_e": expected.subs(d,e).rank(),
        "rank_l0_s_eq_0": expected.subs(s,0).rank(),
        "background_d_minus_e": sstr(dme),
        "background_d_minus_e_matches": sp.simplify(dme-dme_expected) == 0,
        "gauge_matrix": [[sstr(x) for x in row] for row in gauge_matrix.tolist()],
        "gauge_determinant": sstr(gauge_matrix.det()),
        "constraint_hamiltonian_brackets": [sstr(x) for x in flows],
        "primary_secondary_flow_identities_verified": all(identities),
        "shift_current_free_flow_identities_verified": (
            sp.simplify(flows[3]-shift_flow_expected.subs(bg)) == 0 and
            sp.simplify(flows[5]-current_flow_expected.subs(bg)) == 0),
        "shift_current_multiplier_matrix": [[sstr(x) for x in row]
                                             for row in multiplier_matrix.tolist()],
        "shift_current_multiplier_determinant": sstr(multiplier_matrix.det()),
        "shift_current_multiplier_solution": [sstr(x) for x in multiplier_solution],
        "shift_current_multiplier_residual": [sstr(x) for x in multiplier_residual],
        "first_class_generators": [sstr(g) for g in gammas],
    }


if __name__ == "__main__":
    result = run()
    path = Path(__file__).resolve().parent / "constraint_verification.json"
    path.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
