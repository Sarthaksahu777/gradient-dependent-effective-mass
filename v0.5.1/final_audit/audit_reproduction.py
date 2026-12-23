"""Independent symbolic and numerical checks for the final GDEM audit.

This file lives in the red-team audit directory and does not import the
historical closure scan. It reconstructs the constraint bracket matrix and
normal-mode matrices from the displayed canonical constraints/Hamiltonian.
Run with: python -B v0.5.1/final_audit/audit_reproduction.py
"""
from __future__ import annotations

import csv
import itertools
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as sp

OUT = Path(__file__).resolve().parent


def canonical_check():
    a, M2, kap, s, mu, m = sp.symbols("a M2 kappa s mu m", nonzero=True)
    pi, Q, alpha, zeta, chi, theta, vel = sp.symbols(
        "pi Q alpha zeta chi theta v"
    )
    ppi, pQ, pa, pz, pchi, ptheta, pv = sp.symbols(
        "p_pi p_Q p_alpha p_zeta p_chi p_theta p_v"
    )
    qs = [pi, Q, alpha, zeta, chi, theta, vel]
    ps = [ppi, pQ, pa, pz, pchi, ptheta, pv]
    phase = qs + ps

    Phi = kap*pQ + pa
    Ct = kap*ppi - 2*M2*a**3*s*zeta + m*ptheta
    Cchi = (-s*pz/3 + 2*M2*a**3*(s/a**2-s**2/3)*chi
            + a**3*kap*s*pi - mu*m*s*(vel+chi))
    Cv = -mu*s*(theta+m*(vel+chi))
    constraints = [Phi, Ct, pchi, Cchi, pv, Cv]

    def pb(f, g):
        return sp.factor(sum(sp.diff(f, q)*sp.diff(g, p)
                             - sp.diff(f, p)*sp.diff(g, q)
                             for q, p in zip(qs, ps)))

    bracket = sp.Matrix([[pb(f, g) for g in constraints]
                         for f in constraints])
    rho_d = m*mu/a**3
    d = a**3*s*(sp.Rational(2, 3)*M2*s-kap**2)
    e = mu*m*s
    background = {M2: a**2*(kap**2+rho_d)/2}
    reported = sp.Matrix([
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, d, 0, e],
        [0, 0, 0, d, 0, e],
        [0, -d, -d, 0, -e, 0],
        [0, 0, 0, e, 0, e],
        [0, -e, -e, 0, -e, 0],
    ])
    bracket_bg = bracket.subs(background).applyfunc(sp.factor)
    expected_bg = reported.subs(background).applyfunc(sp.factor)
    sc = bracket.extract([1, 3, 4, 5], [1, 3, 4, 5])
    gauge = [Phi, pchi-Ct]
    gauge_conditions = [pi, Q]
    gauge_matrix = sp.Matrix([[pb(g, c) for c in gauge_conditions]
                              for g in gauge])

    # Constraint and gauge gradient independence at a generic l=2 ES point.
    point = {a: 1, M2: 1, kap: 1, s: 8, mu: 1, m: 1}
    Jc = sp.Matrix(constraints).jacobian(phase).subs(point)
    Jcg = sp.Matrix(constraints + gauge_conditions).jacobian(phase).subs(point)
    d_minus_e = sp.factor((d-e).subs(background))
    d_minus_e_expected = a**3*s*(kap**2+rho_d)*(a**2*s/3-1)

    return {
        "constraint_matrix_matches": bracket_bg == expected_bg,
        "bracket_matrix": [[str(x) for x in row]
                           for row in bracket_bg.tolist()],
        "generic_bracket_rank": bracket_bg.rank(),
        "l1_rank_d_equals_e": reported.subs(d, e).rank(),
        "l0_rank_s_zero": reported.subs(s, 0).rank(),
        "second_class_complement_det_identity": (
            sp.factor(sc.det()-e**2*(d-e)**2) == 0),
        "constraint_jacobian_rank_l2": Jc.rank(),
        "constraints_plus_clock_gauge_jacobian_rank_l2": Jcg.rank(),
        "gauge_matrix": [[str(x) for x in row]
                         for row in gauge_matrix.tolist()],
        "gauge_determinant": str(sp.factor(gauge_matrix.det())),
        "d_minus_e_background": str(d_minus_e),
        "d_minus_e_identity": sp.factor(d_minus_e-d_minus_e_expected) == 0,
        "phase_dimension_after_elementary_pairs": 14,
        "first_class_count": 2,
        "second_class_count": 4,
        "physical_scalar_dof_l2": (14-2*2-4)//2,
        "assumptions": "kappa>0, mu*m>0, l>=2, B!=0",
    }


def reduced_matrix(r, kp, b, c, U, W, V, m=1.0):
    return np.array([
        [0, 2*r, 0, 0, 0, 0],
        [-2*V, 0, -W, 0, 0, -m],
        [0, 0, 0, 2*kp, b, 0],
        [-W, 0, -2*U, 0, 0, 0],
        [m, 0, 0, 0, 0, 0],
        [0, 0, 0, -b, -2*c, 0],
    ], dtype=float)


def symbolic_mode_check():
    sig, r, kp, b, c, U, W, V, m = sp.symbols(
        "sigma r Kp b c U W V m", nonzero=True
    )
    A = sp.Matrix([
        [0, 2*r, 0, 0, 0, 0],
        [-2*V, 0, -W, 0, 0, -m],
        [0, 0, 0, 2*kp, b, 0],
        [-W, 0, -2*U, 0, 0, 0],
        [m, 0, 0, 0, 0, 0],
        [0, 0, 0, -b, -2*c, 0],
    ])
    det_matrix = sp.factor((sig*sp.eye(6)-A).det())

    # Eliminate p_alpha, p_zeta and p_theta directly from the six Hamilton
    # equations for an exp(sigma*t) mode. The 3x3 determinant retains sigma=0.
    eliminated = sp.Matrix([
        [sig**3/(2*r)+2*V*sig, (W-m*b/(2*kp))*sig,
         m*b**2/(2*kp)-2*m*c],
        [2*kp*W-b*m, sig**2+4*kp*U, 0],
        [-m, 0, sig],
    ])
    det_eliminated = sp.factor(eliminated.det())
    relation = sp.factor(det_eliminated/det_matrix)
    stated = ((sig**2+4*kp*U)
              *(sig**4+4*r*V*sig**2+m**2*r*(b**2/kp-4*c))
              - sig**2*(2*kp*W/m-b)*(2*m*r*W-m**2*r*b/kp))
    return {
        "matrix_determinant_equals_stated_polynomial": (
            sp.factor(det_matrix-stated) == 0),
        "momentum_elimination_determinant_equals_matrix_polynomial": (
            sp.factor(det_eliminated- det_matrix/(2*r)) == 0),
        "elimination_determinant_over_matrix_determinant": str(relation),
        "characteristic_polynomial": str(sp.expand(det_matrix)),
    }


def scan_coefficients(x, y, ahat, bhat, ell):
    s = float(ell*(ell+2))
    M2 = (1+x)/2
    mu = x
    D0 = y+1.5+x/2
    gs = x*ahat/D0**2
    gt = x*bhat/D0**2
    C0 = 2*M2*(1-s/3)
    r = -1/(4*gt)
    kp = -1/(12*M2)-s/(18*C0)
    b = s*mu/(3*C0)
    c = mu*s/2-s*mu**2/(2*C0)
    U = M2*(3-s)
    W = 3-2*M2*s
    V = -0.5+gs*s
    return (r, kp, b, c, U, W, V)


def roots_and_match(matrix):
    eig = np.linalg.eigvals(matrix)
    # Evaluate the independently symbolically verified polynomial in the
    # closure report, then compare it with direct eigensolver output.
    r, kp, b, c, U, W, V = matrix[0, 1]/2, matrix[2, 3]/2, matrix[2, 4], 0, 0, 0, 0
    # The remaining coefficients are recovered from matrix entries without
    # reusing the input parameter record.
    W = -matrix[1, 2]
    U = -matrix[3, 2]/2
    V = -matrix[1, 0]/2
    b = matrix[2, 4]
    c = -matrix[5, 4]/2
    p = np.polymul([1.0, 0.0, 4*kp*U],
                   [1.0, 0.0, 4*r*V, 0.0, r*(b*b/kp-4*c)])
    cross = (2*kp*W-b)*(2*r*W-r*b/kp)
    p[-3] -= cross
    coeff = p
    roots = np.roots(coeff)
    perm = min(itertools.permutations(range(6)), key=lambda p: max(
        abs(eig[i]-roots[p[i]]) for i in range(6)))
    diffs = [abs(eig[i]-roots[perm[i]]) for i in range(6)]
    max_abs = max(diffs)
    max_unit_floor = max(diffs[i]/max(1.0, abs(eig[i])) for i in range(6))
    max_relative = max(diffs[i]/max(abs(eig[i]), 1e-300) for i in range(6))
    return eig, coeff, roots, perm, max_abs, max_unit_floor, max_relative


def classify(z, tol=2e-8):
    if abs(z.real) <= tol and abs(z.imag) <= tol:
        return "zero-frequency/marginal"
    if abs(z.real) <= tol:
        return "purely-oscillatory"
    if abs(z.imag) <= tol:
        return "real-growing" if z.real > 0 else "real-decaying"
    return "complex-growth-oscillation"


def generate_spectrum():
    xs, ys = (0.25, 1.0, 4.0), (0.1, 1.0, 10.0)
    ahats = (-0.1, 0.0, 0.1)
    bhats = (-0.1, -0.01, -0.0001, 0.0001, 0.01, 0.1)
    ells = (2, 3, 10, 100, 1000)
    fields = ["x_rhod_over_kappa2", "y_rhostar_over_kappa2",
              "Ahat_kappaA", "Bhat_kappaB", "ell", "mode",
              "sigma_real_over_sqrtkappa", "sigma_imag_over_sqrtkappa",
              "classification", "matrix_poly_abs_error",
              "previous_unit_floor_error", "true_relative_error"]
    rows, errors = [], []
    for x, y, ahat, bhat, ell in itertools.product(xs, ys, ahats, bhats, ells):
        mat = reduced_matrix(*scan_coefficients(x, y, ahat, bhat, ell))
        eig, _, _, perm, ma, mf, mr = roots_and_match(mat)
        errors.append((ma, mf, mr))
        for j, z in enumerate(sorted(eig, key=lambda value: (value.real, value.imag)), 1):
            rows.append({
                "x_rhod_over_kappa2": x, "y_rhostar_over_kappa2": y,
                "Ahat_kappaA": ahat, "Bhat_kappaB": bhat,
                "ell": ell, "mode": j,
                "sigma_real_over_sqrtkappa": z.real,
                "sigma_imag_over_sqrtkappa": z.imag,
                "classification": classify(z),
                "matrix_poly_abs_error": ma,
                "previous_unit_floor_error": mf,
                "true_relative_error": mr,
            })
    with (OUT/"12_verified_spectrum.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader(); w.writerows(rows)

    baseline_rows = []
    for x, y, ahat, ell in itertools.product(xs, ys, ahats, ells):
        r, kp, b, c, U, W, V = scan_coefficients(x, y, ahat, 0.0001, ell)
        # B=0 is derived by eliminating alpha from H, never by taking r->infinity.
        # Recover the B-independent coefficients from the formulas above.
        s = float(ell*(ell+2)); M2=(1+x)/2; mu=x; D0=y+1.5+x/2
        gs=x*ahat/D0**2; C0=2*M2*(1-s/3)
        kp=-1/(12*M2)-s/(18*C0); b=s*mu/(3*C0)
        c=mu*s/2-s*mu**2/(2*C0); U=M2*(3-s); W=3-2*M2*s
        V=-0.5+gs*s
        if abs(V) < 1e-12:
            for mode in range(1,5):
                baseline_rows.append({"x":x,"y":y,"Ahat":ahat,"ell":ell,
                                      "mode":mode,"sigma_real":"",
                                      "sigma_imag":"",
                                      "classification":"auxiliary-lapse-degenerate",
                                      "lapse_coefficient_V":V,
                                      "spatial_kinetic_factor":1-2*gs*s})
            continue
        mat4 = np.array([
            [0, 2*kp, b, 0],
            [-2*U+W*W/(2*V), 0, 0, W/(2*V)],
            [-W/(2*V), 0, 0, -1/(2*V)],
            [0, -b, -2*c, 0],
        ], dtype=float)
        for mode, z in enumerate(sorted(np.linalg.eigvals(mat4),
                                         key=lambda value:(value.real,value.imag)),1):
            baseline_rows.append({"x":x,"y":y,"Ahat":ahat,"ell":ell,
                                  "mode":mode,"sigma_real":z.real,
                                  "sigma_imag":z.imag,"classification":classify(z),
                                  "lapse_coefficient_V":V,
                                  "spatial_kinetic_factor":1-2*gs*s})
    bfields = list(baseline_rows[0])
    with (OUT/"13_baseline_reproduced.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=bfields)
        w.writeheader(); w.writerows(baseline_rows)
    return {
        "spectrum_rows": len(rows), "parameter_sets": len(errors),
        "baseline_rows": len(baseline_rows),
        "max_abs_matrix_polynomial_root_difference": max(x[0] for x in errors),
        "max_previous_unit_floor_normalized_difference": max(x[1] for x in errors),
        "max_true_relative_root_difference": max(x[2] for x in errors),
    }


def precision_check():
    # Exact rational x=y=1, A=0, B=1e-4, l=2 point.
    R = sp.Rational
    x=y=sp.Integer(1); ahat=sp.Integer(0); bhat=R(1,10000); ell=sp.Integer(2)
    sl=ell*(ell+2); M2=(1+x)/2; mu=x; D0=y+R(3,2)+x/2
    gs=x*ahat/D0**2; gt=x*bhat/D0**2
    C0=2*M2*(1-sl/3); r=-1/(4*gt)
    kp=-R(1,12)/M2-sl/(18*C0); b=sl*mu/(3*C0)
    c=mu*sl/2-sl*mu**2/(2*C0); U=M2*(3-sl); W=3-2*M2*sl; V=-R(1,2)+gs*sl
    Ar=sp.Matrix([
        [0,2*r,0,0,0,0],[-2*V,0,-W,0,0,-1],
        [0,0,0,2*kp,b,0],[-W,0,-2*U,0,0,0],
        [1,0,0,0,0,0],[0,0,0,-b,-2*c,0],
    ])
    poly=sp.Poly((sp.Symbol("z")*sp.eye(6)-Ar).det(),sp.Symbol("z"))
    high=[complex(v) for v in sp.nroots(poly,n=80,maxsteps=300)]
    Af=np.array(Ar,dtype=float)
    low=np.linalg.eigvals(Af)
    diffs=[min(abs(z-w) for w in high) for z in low]
    return {
        "point": "x=y=1, Ahat=0, Bhat=1e-4, l=2",
        "exact_polynomial_coefficients": [str(v) for v in poly.all_coeffs()],
        "double_matrix_eigenvalues": [[float(z.real),float(z.imag)] for z in low],
        "80_digit_polynomial_roots": [[float(z.real),float(z.imag)] for z in high],
        "max_double_to_80digit_nearest_absolute_error": float(max(diffs)),
        "conditioning_note": "nearly repeated/large roots require relative and precision checks; the double result is only a grid exploration",
    }


def main():
    checks = {
        "canonical": canonical_check(),
        "symbolic_modes": symbolic_mode_check(),
        "spectrum": generate_spectrum(),
        "precision": precision_check(),
    }
    (OUT/"audit_machine_results.json").write_text(
        json.dumps(checks, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(checks, indent=2))


if __name__ == "__main__":
    main()
