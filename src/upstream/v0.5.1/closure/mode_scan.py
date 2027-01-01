"""Reproducible dimensionless mode scan for the v0.5.1 closure audit.

Units: kappa=1, a=1, m=1.  The Einstein-static equations then set
M_Pl**2=(1+x)/2 and V0=1+x/2, where x=rho_d/kappa**2.  y=rho_star/kappa**2.
All scan values are dimensionless illustrations, not measured parameters.
"""
from __future__ import annotations

import csv
import itertools
import math
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent
XS = (0.25, 1.0, 4.0)
YS = (0.1, 1.0, 10.0)
AS = (-0.1, 0.0, 0.1)  # Ahat = kappa*A
BS = (-0.1, -0.01, -0.0001, 0.0001, 0.01, 0.1)  # Bhat = kappa*B
LS = (2, 3, 10, 100, 1000)


def coeffs(x: float, y: float, ahat: float, bhat: float, ell: int):
    s = float(ell * (ell + 2))
    m2 = (1.0 + x) / 2.0
    mu = x
    d0 = y + 1.5 + x / 2.0
    gs = x * ahat / d0**2
    gt = x * bhat / d0**2
    c0 = 2.0 * m2 * (1.0 - s / 3.0)
    r = -1.0 / (4.0 * gt) if gt != 0 else 0.0
    kp = -1.0 / (12.0 * m2) - s / (18.0 * c0)
    b = s * mu / (3.0 * c0)
    c = mu * s / 2.0 - s * mu**2 / (2.0 * c0)
    u = m2 * (3.0 - s)
    w = 3.0 - 2.0 * m2 * s
    v = -0.5 + gs * s
    return {"s": s, "M2": m2, "mu": mu, "D0": d0, "gs": gs,
            "gt": gt, "C0": c0, "r": r, "Kp": kp, "b": b,
            "c": c, "U": u, "W": w, "V": v,
            "eta_s": gs, "eta_t": gt}


def matrix6(q):
    r, kp, b, c, u, w, v = (q[k] for k in ("r", "Kp", "b", "c", "U", "W", "V"))
    return np.array([
        [0, 2*r, 0, 0, 0, 0],
        [-2*v, 0, -w, 0, 0, -1],
        [0, 0, 0, 2*kp, b, 0],
        [-w, 0, -2*u, 0, 0, 0],
        [1, 0, 0, 0, 0, 0],
        [0, 0, 0, -b, -2*c, 0],
    ], dtype=float)


def characteristic_coefficients(q):
    r, kp, b, c, u, w, v = (q[k] for k in ("r", "Kp", "b", "c", "U", "W", "V"))
    p1 = np.polymul([1.0, 0.0, 4*kp*u],
                    [1.0, 0.0, 4*r*v, 0.0, r*(b*b/kp - 4*c)])
    cross = (2*kp*w - b) * (2*r*w - r*b/kp)
    p2 = np.polymul([1.0, 0.0, 4*kp*u],
                    [1.0, 0.0, 4*r*v, 0.0, r*(b*b/kp - 4*c)])
    p2[-3] -= cross
    # Polynomial is monic and even; np.polymul above is the first product.
    return p2


def classify(z: complex, tol: float = 2e-8):
    re, im = float(z.real), float(z.imag)
    if abs(re) <= tol and abs(im) <= tol:
        return "zero-frequency/marginal"
    if abs(re) <= tol:
        return "purely-oscillatory"
    if abs(im) <= tol:
        return "real-growing" if re > 0 else "real-decaying"
    return "complex-growth-oscillation"


def eigen_rows(x, y, ahat, bhat, ell):
    q = coeffs(x, y, ahat, bhat, ell)
    mat = matrix6(q)
    eig = np.linalg.eigvals(mat)
    p_analytic = characteristic_coefficients(q)
    roots = np.roots(p_analytic)
    # One-to-one relative matching avoids a misleading nearest-root check at
    # repeated or nearly repeated roots.
    match_error = min(
        max(float(abs(eig[i]-roots[p[i]]) / max(1.0, abs(eig[i])))
            for i in range(6))
        for p in itertools.permutations(range(6))
    )
    for j, z in enumerate(sorted(eig, key=lambda z: (z.real, z.imag)), 1):
        yield {"x_rhod_over_kappa2": x, "y_rhostar_over_kappa2": y,
               "Ahat_kappaA": ahat, "Bhat_kappaB": bhat,
               "ell": ell, "s_over_kappa": q["s"], "D0_over_kappa2": q["D0"],
               "eta_s_kappa2": q["eta_s"], "eta_t_kappa2": q["eta_t"],
               "mode": j, "sigma_real_over_sqrtkappa": z.real,
               "sigma_imag_over_sqrtkappa": z.imag,
               "classification": classify(z),
               "polynomial_eigenvalue_max_relative_error": match_error}


def spatial_only_matrix(q):
    """B=0 reduction after solving the algebraic lapse equation, V != 0."""
    kp, b, c, u, w, v = (q[k] for k in ("Kp", "b", "c", "U", "W", "V"))
    return np.array([
        [0, 2*kp, b, 0],
        [-2*u + w*w/(2*v), 0, 0, w/(2*v)],
        [-w/(2*v), 0, 0, -1/(2*v)],
        [0, -b, -2*c, 0],
    ], dtype=float)


def write_csv(path: Path, rows):
    rows = list(rows)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    rows = []
    for x in XS:
        for y in YS:
            for ahat in AS:
                for bhat in BS:
                    for ell in LS:
                        rows.extend(eigen_rows(x, y, ahat, bhat, ell))
    write_csv(OUT / "05_mode_spectrum.csv", rows)

    base = []
    for x in XS:
        for y in YS:
            for ahat in (-0.1, 0.0, 0.1):
                for ell in LS:
                    q = coeffs(x, y, ahat, 0.0, ell)
                    if abs(q["V"]) < 1e-12:
                        for mode in range(1, 5):
                            base.append({"x_rhod_over_kappa2": x,
                                         "y_rhostar_over_kappa2": y,
                                         "Ahat_kappaA": ahat, "Bhat_kappaB": 0,
                                         "ell": ell, "mode": mode,
                                         "sigma_real_over_sqrtkappa": "",
                                         "sigma_imag_over_sqrtkappa": "",
                                         "classification": "auxiliary-lapse-degenerate",
                                         "eta_s_kappa2": q["eta_s"],
                                         "spatial_kinetic_factor": 1-2*q["eta_s"]*q["s"],
                                         "lapse_coefficient_V": q["V"]})
                        continue
                    mat = spatial_only_matrix(q)
                    for j, z in enumerate(sorted(np.linalg.eigvals(mat), key=lambda z: (z.real,z.imag)), 1):
                        base.append({"x_rhod_over_kappa2": x,
                                     "y_rhostar_over_kappa2": y,
                                     "Ahat_kappaA": ahat, "Bhat_kappaB": 0,
                                     "ell": ell, "mode": j,
                                     "sigma_real_over_sqrtkappa": z.real,
                                     "sigma_imag_over_sqrtkappa": z.imag,
                                     "classification": classify(z),
                                     "eta_s_kappa2": q["eta_s"],
                                     "spatial_kinetic_factor": 1-2*q["eta_s"]*q["s"],
                                     "lapse_coefficient_V": q["V"]})
    write_csv(OUT / "09_baseline_comparison.csv", base)

    max_roots = max(float(row["polynomial_eigenvalue_max_relative_error"]) for row in rows)
    summary = (f"rows={len(rows)}; B_nonzero_parameter_sets={len(rows)//6}; "
               f"max_polynomial_vs_matrix_eigenvalue_relative_error={max_roots:.6e}; "
               f"baseline_rows={len(base)}")
    print(summary)
    assert math.isfinite(max_roots)


if __name__ == "__main__":
    main()
