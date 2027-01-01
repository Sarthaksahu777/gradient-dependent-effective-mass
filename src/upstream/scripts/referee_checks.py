"""Recompute algebra and the positive-B classification from the released model."""
import argparse
from collections import Counter
import csv
import itertools
import json
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from matplotlib.patches import Patch
import numpy as np
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
CLOSURE = ROOT / "v0.5.1" / "closure"
sys.path.insert(0, str(CLOSURE))
import mode_scan as scan

KEYS = ("x_rhod_over_kappa2", "y_rhostar_over_kappa2", "Ahat_kappaA",
        "Bhat_kappaB", "ell")
sys.path.insert(0, str(ROOT / "scripts"))
from spectrum import LABELS, audit, branches, classify


def symbolic(output):
    G, tau, k, mu, m, a3, kap, gs, gt = s.symbols(
        "G tau k_squared mu m a_cubed kappa gs gt", positive=True)
    al, ze, th, pa, pz, pt, chi, v = s.symbols(
        "alpha zeta theta p_alpha p_zeta p_theta chi v")
    za, aa = s.symbols("zeta_dot alpha_dot")
    K, b, c, U, V, W, r = s.symbols("K b c U V W r", nonzero=True)
    V0 = kap**2 / 2 + G*tau / a3
    assert s.simplify(V0.subs(G, (a3*kap**2+m*mu)/(2*tau))
                      - (kap**2+m*mu/(2*a3))) == 0
    # Intrinsic curvature after integrating the conformal Laplacian by parts.
    eps, Y, grad2 = s.symbols("epsilon Y gradY_squared")
    pi, Q, Qdot, delta, thdot = s.symbols("pi Q Q_dot delta theta_dot")
    lapse = 1+eps*al*Y
    conformal = eps*ze*Y
    curvature = (6*tau*lapse*s.exp(conformal)
                 +4*eps**2*al*ze*grad2*s.exp(conformal)
                 +2*eps**2*lapse*s.exp(conformal)*ze**2*grad2)
    # Integrated K_ij K^ij - K^2 using the spatial Ricci commutator.
    extrinsic = -6*za**2-4*k*za*chi-2*tau*k*chi**2
    scalar = s.exp(3*conformal)*(
        (kap+eps*Q*Y-eps**2*chi*pi*grad2)**2/(2*lapse)
        -lapse*(V0+eps**2*pi**2*grad2/2))
    number_norm = s.sqrt(lapse**2*(1+eps*delta*Y)**2
                         -eps**2*(v+chi)**2*grad2)
    dust = mu*((1+eps*delta*Y)*(m+eps*thdot*Y)
               +eps**2*v*th*grad2-m*number_norm)

    def second_order(expr):
        return s.series(expr, eps, 0, 3).removeO().expand().coeff(eps, 2).subs(
            {Y**2: 1, grad2: k})

    mode_action = (G*(second_order(curvature)+extrinsic)/2
                   +a3*second_order(scalar)+second_order(dust)
                   -gs*k*(Q-kap*al)**2-gt*(Qdot-kap*aa)**2)
    lag = (G/2*(-6*za**2-4*k*za*chi-2*k*tau*chi**2
                +6*tau*(ze**2/2+al*ze)+2*k*ze**2+4*k*al*ze)
           +a3*(kap**2/2*(s.Rational(9, 2)*ze**2-3*al*ze+al**2)
                -V0*(3*al*ze+s.Rational(9, 2)*ze**2))
           +mu*k*(v*th+m*(v+chi)**2/2)-m*al*pt
           -gs*k*kap**2*al**2-gt*kap**2*aa**2)
    expected_action = (
        lag.subs(pt, mu*delta) + mu*delta*thdot
        + a3*(Q**2/2+kap*Q*(3*ze-al)-kap*k*chi*pi-k*pi**2/2)
        - gs*k*(Q**2-2*kap*Q*al)-gt*(Qdot**2-2*kap*Qdot*aa)
    )
    assert s.simplify(mode_action-expected_action) == 0
    velocity = s.solve([s.diff(lag, za)-pz, s.diff(lag, aa)-pa], (za, aa))
    ham = (pz*za+pa*aa-lag).subs(velocity).expand()
    ham = ham.subs(v, -chi-th/m).expand()
    c0 = 2*G*(tau-k/3)
    chi_solution = (pz/3-mu*th)/c0
    assert s.simplify(s.diff(ham, chi).subs(chi, chi_solution)) == 0
    derived = ham.subs(chi, chi_solution).expand()
    coeffs = {r: -1/(4*gt*kap**2), K: -1/(12*G)-k/(18*c0),
              b: k*mu/(3*c0), c: mu*k/(2*m)-k*mu**2/(2*c0),
              U: G*(3*tau-k), V: -a3*kap**2/2+gs*k*kap**2,
              W: 3*a3*kap**2-2*G*k}
    reduced = r*pa**2+K*pz**2+b*pz*th+c*th**2+U*ze**2+V*al**2+al*(W*ze+m*pt)
    assert s.simplify((derived-reduced.subs(coeffs)).subs(G, (a3*kap**2+m*mu)/(2*tau))) == 0
    coordinates = s.Matrix([al, pa, ze, pz, th, pt])
    symplectic = s.diag(*([s.Matrix([[0, 1], [-1, 0]])]*3))

    def flow(energy):
        gradient = s.Matrix([s.diff(energy, q) for q in coordinates])
        return symplectic * gradient

    def bracket(f, g):
        return s.expand(sum(s.diff(f, q)*value for q, value in zip(coordinates, flow(g))))

    matrix = flow(reduced).jacobian(coordinates)
    rate = s.symbols("sigma")
    d_c = 2*K*W-m*b
    h0 = 4*m**2*(c-b**2/(4*K))
    coupling = d_c**2/K
    polynomial = (rate**2+4*K*U)*(rate**4+4*r*V*rate**2-r*h0)-r*coupling*rate**2
    assert s.expand(matrix.charpoly(rate).as_expr()-polynomial) == 0
    assert s.simplify((4*K*U).subs(coeffs)+tau) == 0
    # Spatial branch: remove the temporal coupling in the Lagrangian.
    spatial = lag.subs(gt, 0)
    assert spatial.diff(aa) == 0
    primary = mode_action.diff(Q).subs({gt: 0, gs: a3/(2*k)})
    assert s.simplify(primary-3*a3*kap*ze) == 0
    speed = s.solve(spatial.diff(za)-pz, za)[0]
    direct = (pz*za-spatial).subs(za, speed).subs(v, -chi-th/m).subs(chi, chi_solution)
    spatial_form = K*pz**2+b*pz*th+c*th**2+U*ze**2+V*al**2+al*(W*ze+m*pt)
    assert s.factor(direct-spatial_form.subs(coeffs)) == 0
    singular = spatial_form.subs(V, 0)
    assert s.factor(direct.subs(gs, a3/(2*k))-singular.subs(coeffs)) == 0
    stationary = -(W*ze+m*pt)/(2*V)
    spatial_matrix = flow(spatial_form.subs(al, stationary))[2:, :].jacobian(coordinates[2:, :])
    spatial_poly = (rate**2+4*K*U)*(4*V*rate**2-h0)-coupling*rate**2
    assert s.factor(4*V*spatial_matrix.charpoly(rate).as_expr()-spatial_poly) == 0
    secondary = W*ze+m*pt
    tertiary = bracket(secondary, singular)
    strength = bracket(secondary, tertiary)
    last = -bracket(tertiary, singular)
    assert s.simplify(strength-(h0+coupling)/2) == 0
    assert bracket(pa, singular) == -secondary
    assert s.expand(last-strength*al-2*U*d_c*ze) == 0
    assert s.expand(bracket(last, pa)-strength) == 0
    constraints = [pa, secondary, tertiary, last]
    brackets = s.Matrix(4, 4, lambda i, j: bracket(constraints[i], constraints[j]))
    assert s.expand(brackets.det()-strength**4) == 0
    momentum = s.symbols("P_zeta")
    pulled_back = singular.subs(pt, -W*ze/m).subs(pz, momentum-W*th/m)
    pulled_back = pulled_back.subs(th, m*d_c*momentum/strength)
    assert s.simplify(pulled_back-U*ze**2-K*h0/(h0+coupling)*momentum**2) == 0

    # Exceptional actions remove absent variables or fix spatial gauge before solving.
    homogeneous = lag.subs({k: 0, chi: 0, v: 0})
    assert s.hessian(homogeneous, (aa, za)) == s.diag(-2*gt*kap**2, -6*G)
    dipole = lag.subs({k: 3*tau, ze: 0, za: 0}).subs(v, -chi-th/m)
    dipole = dipole.subs(chi, s.solve(s.diff(dipole, chi), chi)[0])
    c1 = mu*3*tau*kap**2/(2*m*(kap**2+m*mu/a3))
    assert s.simplify((-s.diff(dipole, th, 2)/2-c1).subs(
        G, (a3*kap**2+m*mu)/(2*tau))) == 0

    # Exceptional chains and flat FLRW auxiliary determinant.
    assert s.diff(homogeneous.subs(gt, 0), al, 2) == a3*kap**2
    dipole_chain = s.Matrix([pa, m*pt, -2*m*c1*th, -2*m*m*c1*al])
    jac = dipole_chain.jacobian(coordinates)
    assert s.factor((jac*symplectic*jac.T).det()-16*m**8*c1**4) == 0
    Fb, beta, shift_source, B = s.symbols("F_b beta shift_source B", nonzero=True)
    flat = -3*G*za**2-2*G*k*chi*za-mu*m*B*aa**2*beta**2
    flat += mu*k*(v*th+m*Fb*(v+chi)**2/2)+k*chi*shift_source
    speeds = s.solve([flat.diff(za)-pz, flat.diff(aa)-pa], [za, aa])
    flat_h = (pz*za+pa*aa-flat).subs(speeds)
    assert s.factor(s.hessian(flat_h, (chi,v)).det()-2*G*mu*m*Fb*k**3/3) == 0
    aux = s.solve([flat_h.diff(v),flat_h.diff(chi)], [chi,v])
    assert s.factor(flat_h.subs(aux).diff(pz,2)) == 0
    assert s.factor(flat_h.subs(aux).diff(pa,2)+1/(2*mu*m*B*beta**2)) == 0
    f, es, et, z = s.symbols("f eta_s eta_t z")
    normalized = (z-tau)*(2*et*z**2+(1-2*es*k)*z+f*k)+(1-f)*(k-3*tau)*z
    assert s.expand(normalized.subs(tau,0)-z*(2*et*z**2+(1-2*es*k)*z+k)) == 0
    assert s.expand(normalized.subs(z,f*tau)).coeff(tau,1) == 0
    assert s.expand(normalized.subs(z,k*z)).coeff(k,3) == 2*et*z**3-2*es*z**2
    x, d, h, j, u, value, w = s.symbols("x d h j u v w")
    cubic = x**3+u*x**2+value*x+w
    discr = u**2*value**2-4*value**3-4*u**3*w-27*w**2+18*u*value*w
    assert s.expand(s.discriminant(cubic, x)-discr) == 0
    cubic = (x-1)*(x*x+d*x+h)+j*x
    t, gamma = s.symbols("t gamma")
    boundary_h = 1/(1/t**2+gamma/(t-1)**2)
    boundary_d = -t-boundary_h*(1/t+gamma/(t-1))
    for identity in (cubic, s.diff(cubic, x)):
        assert s.factor(identity.subs(j, gamma*h).subs({x: t, d: boundary_d, h: boundary_h})) == 0
    assert s.expand(cubic.subs({d: 1-3*t, h: t**3, j: (1-t)**3})-(x-t)**3) == 0
    # At the rational triple root, verify the actual flow has nullity one at both rates.
    triple = {K: 1, b: 0, c: s.Rational(1, 32), U: -s.Rational(1, 4),
              V: s.Rational(1, 8), W: s.sqrt(2)/8, m: 1, r: -1}
    assert s.factor(matrix.subs(triple).charpoly(rate).as_expr()) == (2*rate**2-1)**3/8
    for eigenvalue in (s.sqrt(2)/2, -s.sqrt(2)/2):
        assert (matrix.subs(triple)-eigenvalue*s.eye(6)).rank() == 5
    output.write_text(json.dumps({
        "scope": "Exact ADM and matter second variation and mode Hamiltonian identities",
        "mode_action": str(s.expand(mode_action)),
        "coefficients": {str(key): str(val) for key, val in coeffs.items()},
        "direct_spatial": str(direct), "spatial_poly": str(spatial_poly),
        "flat_auxiliary_det": str(s.factor(s.hessian(flat_h, (chi,v)).det())),
        "normalized_poly": str(normalized), "flow_matrix": str(matrix), "characteristic": str(polynomial),
        "singular_constraints": [str(val) for val in constraints],
        "singular_brackets": str(brackets), "discriminant": str(discr)
    }, indent=2) + "\n", encoding="utf-8")


def parameters(q):
    r, K, b, c, V, W = (q[k] for k in ("r", "Kp", "b", "c", "V", "W"))
    return 4*r*V, -4*r*(c-b*b/(4*K)), -r*(2*K*W-b)**2/K


def read_modes(path):
    groups = {}
    with path.open(newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            key = tuple(float(row[name]) for name in KEYS)
            rate = complex(float(row["sigma_real_over_sqrtkappa"]),
                           float(row["sigma_imag_over_sqrtkappa"]))
            groups.setdefault(key, []).append(rate)
    return groups


def compare(evidence, regenerated, output):
    counts = Counter()
    mismatch = 0.0
    parameter_rows = []
    all_fresh = {}
    for name in ("05_mode_spectrum.csv", "09_baseline_comparison.csv"):
        archive, fresh = (read_modes(folder / name) for folder in (evidence, regenerated))
        all_fresh.update(fresh)
        assert archive.keys() == fresh.keys()
        for key, old in archive.items():
            new = fresh[key]
            assert len(old) == len(new)
            error = min(max(abs(i-j)/max(1, abs(i)) for i, j in zip(old, perm))
                        for perm in itertools.permutations(new))
            mismatch = max(mismatch, error)
            if key[3] <= 0:
                continue
            d, h, j = parameters(scan.coeffs(*key[:-1], int(key[-1])))
            index = int(classify(d, h, j))
            signature = tuple(sum(predicate(z) for z in old) for predicate in (
                lambda z: abs(z.imag) <= 2e-8, lambda z: abs(z.real) <= 2e-8))
            assert signature == ((2, 0), (2, 4), (6, 0))[index], key
            counts[LABELS[index]] += 1
            parameter_rows.append(dict(zip((*KEYS, "d", "h", "j", "region"),
                                           (*key, d, h, j, LABELS[index]))))
    assert tuple(counts[label] for label in LABELS[:3]) == (85, 256, 64)
    assert mismatch < 2e-8, mismatch
    scan.write_csv(output / "positive-b-parameters.csv", parameter_rows)
    with (output / "05_mode_spectrum.csv").open() as stream:
        field = "polynomial_eigenvalue_max_relative_error"
        worst = max(csv.DictReader(stream), key=lambda row: float(row[field]))
    assert float(worst[field]) < 2e-8
    results = dict(independent_z_error_and_key=audit(all_fresh),
                   matrix_error=float(worst[field]), worst_key=[worst[k] for k in KEYS],
                   positive_B=dict(counts), archive_max_unit_floor_error=mismatch)
    (output / "spectral-comparison.json").write_text(json.dumps(results, indent=2) + "\n")
    print(results)


def phase(path):
    gamma = 5/8
    _, h0, j0 = parameters(scan.coeffs(1, 1, 0, .1, 2))
    assert np.isclose(j0/h0, gamma)
    d = np.linspace(-9, 9, 1100)
    h = np.geomspace(.003, 12, 850)
    d_grid, h_grid = np.meshgrid(d, h)
    colors = ("#eadbbf", "#91c3d4", "#b7d7a5")
    fig, ax = plt.subplots(figsize=(6.7, 3.8), layout="constrained")
    regions = classify(d_grid, h_grid, gamma*h_grid)
    assert regions.max() < 3
    ax.set_facecolor(colors[0])
    for region in (1, 2):
        ax.contourf(d_grid, h_grid, (regions == region).astype(float),
                    levels=[.5, 1.5], colors=[colors[region]])
    for t in (np.linspace(-10, -.001, 3000), np.linspace(.001, .999, 3000),
              np.linspace(1.001, 10, 3000)):
        h_edge = 1/(t**-2+gamma*(t-1)**-2)
        d_edge = -t-h_edge*(1/t+gamma/(t-1))
        ax.plot(d_edge, h_edge, color="#263648", linewidth=1)
    t = 1/(1+gamma**(1/3))
    ax.scatter(1-3*t, t**3, color="#263648", s=16, zorder=4)
    ax.set(xlim=(d[0], d[-1]), ylim=(h[0], h[-1]), yscale="log",
           xlabel=r"$d=4rV/\tau_a$", ylabel=r"$h=-rH_0/\tau_a^2$")
    ax.legend(handles=[Patch(facecolor=color, label=label)
                       for color, label in zip(colors, LABELS)],
              loc="upper center", fontsize=8, framealpha=.96)
    fig.savefig(path, metadata={"CreationDate": None})
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    (output / "figures").mkdir(exist_ok=True)
    symbolic(output / "symbolic-identities.json")
    print("Symbolic identities passed.")
    scan.OUT = output
    scan.main()
    phase(output / "positive-b-phase.pdf")
    branches(output / "figures" / "branches.pdf")


if __name__ == "__main__":
    main()
