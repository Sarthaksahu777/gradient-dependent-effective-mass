"""Independent static flow, polynomial and row-label check in scan units."""
from collections import Counter, defaultdict
import csv
from fractions import Fraction
from math import copysign, sqrt
from itertools import product, permutations
import json
from pathlib import Path

import numpy as np

ARCHIVE = Path(__file__).resolve().parents[1] / "v0.5.1" / "closure"
FIELDS = ("x_rhod_over_kappa2", "y_rhostar_over_kappa2", "Ahat_kappaA",
          "Bhat_kappaB", "ell")
GRID = ((.25, 1, 4), (.1, 1, 10), (-.1, 0, .1),
        (-.1, -.01, -.0001, 0, .0001, .01, .1), (2, 3, 10, 100, 1000))
TOL = 2e-8


def flow(x, y, A, B, ell):
    """Order zeta, zeta_dot, theta, shifted dust momentum, [alpha, alpha_dot]."""
    s = ell*(ell+2)
    # Decide the rank before rounding. For example float(3/10)*15
    # rounds to 4.5 even though its exact binary input lies below tuning.
    xr, yr, ar = map(Fraction, (x, y, A))
    density = yr + (3+xr)/2
    V = float(xr*ar*Fraction(s)/density**2 - Fraction(1, 2))
    density, x, B = float(density), float(x), float(B)
    # P = p_theta + b*zeta/(2K). D_c/(2K) = 3-s.
    h = x*s/(1+x)
    if B == 0 and V == 0:
        # The constrained pair has z = H0/(H0+J).
        return np.array([[0., 1.], [h/(s-3/(1+x)), 0.]])
    size = 6 if B else 4
    zeta, speed, theta, momentum, *lapse = np.eye(size)
    force = (3-s)*zeta + momentum
    alpha = lapse[0] if B else -force/(2*V)
    rows = [speed, zeta + alpha/(1+x), alpha, -h*theta]
    if B:
        rows.extend([lapse[1], density**2/(2*x*B)*(force+2*V*alpha)])
    return np.array(rows)


def spatial_rates(x, y, A, ell):
    """Solve the B=0 polynomial without rounding its degree or subtracting close roots."""
    x, y, A, ell = map(Fraction, (x, y, A, ell))
    s = ell*(ell+2)
    a = 1-2*x*A*s/(y+(3+x)/2)**2
    b = s-3/(1+x)-a
    c = -s*x/(1+x)
    if a == 0:
        squared = [-c/b]
    else:
        q = -.5*(float(b)+copysign(sqrt(b*b-4*a*c), b))
        squared = [q/float(a), float(c)/q]
    roots = np.sqrt(np.asarray(squared, dtype=complex))
    return np.r_[roots, -roots]


def polynomial_rates(x, y, A, B, ell):
    if B == 0:
        return spatial_rates(x, y, A, ell)
    s = ell*(ell+2)
    weight = 2*x/(y+1.5+x/2)**2
    p = np.polymul([1, -1], [B*weight, 1-A*weight*s, s*x/(1+x)])
    p[-2] += (s-3)/(1+x)
    roots = np.sqrt(np.roots(p).astype(complex))
    return np.r_[roots, -roots]


def label(rate):
    if abs(rate.real) <= TOL:
        return "purely-oscillatory" if abs(rate.imag) > TOL else "zero-frequency/marginal"
    if abs(rate.imag) > TOL:
        return "complex-growth-oscillation"
    return "real-growing" if rate.real > 0 else "real-decaying"


ORDERS = {n: np.array(list(permutations(range(n)))) for n in (2, 4, 6)}


def match(reference, candidate):
    """Bottleneck assignment, including repeated roots."""
    reference, candidate = map(np.asarray, (reference, candidate))
    if any(a.ndim != 1 or not np.isfinite(a).all() for a in (reference, candidate)):
        raise ValueError("Expected finite mode vectors")
    n = len(reference)
    if n not in ORDERS or len(candidate) != n:
        raise ValueError("Different multiplicities")
    errors = abs(reference[:, None]-candidate)/np.maximum(1, abs(reference[:, None]))
    costs = errors[np.arange(n), ORDERS[n]].max(axis=1)
    best = costs.argmin()
    return float(costs[best]), candidate[ORDERS[n][best]]


def check(folder=ARCHIVE):
    groups = defaultdict(dict)
    for name in ("05_mode_spectrum.csv", "09_baseline_comparison.csv"):
        with (folder/name).open(encoding="utf-8", newline="") as stream:
            for row in csv.DictReader(stream):
                key = tuple(float(row[field]) for field in FIELDS)
                mode = int(row["mode"])
                if mode in groups[key]:
                    raise ValueError((key, mode, "duplicate"))
                groups[key][mode] = (complex(float(row["sigma_real_over_sqrtkappa"]),
                                             float(row["sigma_imag_over_sqrtkappa"])),
                                     row["classification"])
    if set(groups) != set(product(*GRID)):
        raise ValueError("Unexpected parameter grid")
    worst, counts, failures = {}, Counter(), []
    for key, rows in groups.items():
        if set(rows) != set(range(1, 7 if key[3] else 5)):
            raise ValueError((key, "wrong mode indices"))
        saved, labels = zip(*rows.values())
        archive = np.array(saved)
        for mode, (value, expected) in rows.items():
            if label(value) != expected:
                failures.append((key, "archive label", mode, value, expected))
        direct = np.linalg.eigvals(flow(*key))
        roots = polynomial_rates(*key)
        for name, ref, candidate in (("archive_flow", archive, direct),
                                     ("archive_poly", archive, roots),
                                     ("flow_poly", direct, roots)):
            error, ordered = match(ref, candidate)
            if not error < TOL:
                failures.append((key, name, error))
            if name not in worst or error > worst[name][0]:
                worst[name] = error, key
            if name.startswith("archive"):
                for mode, expected, rate in zip(rows, labels, ordered):
                    if label(rate) != expected:
                        failures.append((key, name, mode, expected, label(rate)))
        counts.update(labels)
    if failures:
        raise ValueError(failures)
    return {"sets": len(groups), "labels": dict(counts), "worst": worst}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
