"""Independent decimal-input check via the dust-potential Euler equations."""
import csv
from collections import Counter, defaultdict
from pathlib import Path

import mpmath as mp


def roots(key):
    x, y, A, B, ell = map(mp.mpf, key)
    L = ell*(ell+2)
    # D*zeta''-D*zeta-d*y' = 0, with y the dust potential divided by mass.
    # The second equation is d*zeta'+(H0/2-2V*z-t_r*z^2/2)*y = 0.
    D, d = (1+x)*(L-3), L-3
    H0 = 2*x*L/(1+x)
    density = (3+x)/2+y
    V = x*A*L/density**2-mp.mpf("0.5")
    tr = -4*x*B/density**2
    coefficients = [-D*tr/2, D*(tr/2-2*V), D*(H0/2+2*V)+d**2, -D*H0/2]
    while not coefficients[0]:
        coefficients.pop(0)
    squared = mp.polyroots(coefficients, extraprec=200, maxsteps=250)
    return [sign*mp.sqrt(z) for z in squared for sign in (-1, 1)]


def classification(rate):
    # The grid excludes collisions. Separate at a much smaller scale than 2e-8.
    if abs(rate.real) < mp.mpf("1e-40"):
        return "purely-oscillatory"
    if abs(rate.imag) < mp.mpf("1e-40"):
        return "real-growing" if rate.real > 0 else "real-decaying"
    return "complex-growth-oscillation"


@mp.workdps(70)
def main():
    directory = Path(__file__).resolve().parents[1]/"v0.5.1"/"closure"
    groups = defaultdict(list)
    for file in ("05_mode_spectrum.csv", "09_baseline_comparison.csv"):
        with (directory/file).open(newline="", encoding="utf8") as stream:
            for row in csv.DictReader(stream):
                key = tuple(row[name] for name in ("x_rhod_over_kappa2", "y_rhostar_over_kappa2",
                                                   "Ahat_kappaA", "Bhat_kappaB", "ell"))
                value = mp.mpc(row["sigma_real_over_sqrtkappa"], row["sigma_imag_over_sqrtkappa"])
                groups[key].append((value, row["classification"]))
    counts = Counter()
    worst = (0, None)
    separation = mp.inf
    for key, rows in groups.items():
        values = roots(key)
        # Require a unique edge for every mode at the stated tolerance.
        # A perfect matching with ambiguous neighbours would fail this test.
        hits = []
        for saved, label in rows:
            costs = [abs(saved-z)/max(1, abs(saved)) for z in values]
            indices = [i for i, cost in enumerate(costs) if cost < mp.mpf("2e-8")]
            if len(indices) != 1 or classification(values[indices[0]]) != label:
                raise ValueError((key, saved, label, indices))
            hits.extend(indices)
            counts[label] += 1
            if min(costs) > worst[0]:
                worst = min(costs), key
            separation = min(separation, sorted(costs)[1])
        if sorted(hits) != list(range(len(values))):
            raise ValueError((key, "multiplicity"))
    if len(groups) != 945 or counts.total() != 5400:
        raise ValueError("Incomplete archive")
    print(len(groups), counts)
    print("Maximum unit-floor error", mp.nstr(worst[0], 12), worst[1])
    print("Minimum second-nearest cost", mp.nstr(separation, 12))


if __name__ == "__main__":
    main()
