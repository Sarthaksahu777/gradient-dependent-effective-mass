"""Reproducible symbolic and quadratic-dispersion checks for v0.4."""
from __future__ import annotations

import csv
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from symbolic_audit import run as run_symbolic


def main():
    out = ROOT / "results"
    out.mkdir(parents=True, exist_ok=True)
    run_symbolic(out)

    # Illustrative dimensionless coefficients only; no fit or measured scale.
    eta_s, eta_t = 0.03, 0.02
    ks = np.linspace(0.0, 0.5, 201)
    rows = []
    low, high = [], []
    for k in ks:
        disc = (1.0 - 2.0 * eta_s * k * k) ** 2 - 8.0 * eta_t * k * k
        if disc < 0:
            rows.append((k, disc, np.nan, np.nan, np.nan, np.nan,
                         1.0 - 2.0 * eta_s * k * k))
            continue
        root = np.sqrt(disc)
        y1 = (1.0 - 2.0 * eta_s * k * k - root) / (4.0 * eta_t)
        y2 = (1.0 - 2.0 * eta_s * k * k + root) / (4.0 * eta_t)
        ylo, yhi = sorted((y1, y2))
        wlo = np.sqrt(ylo) if ylo >= 0 else np.nan
        whi = np.sqrt(yhi) if yhi >= 0 else np.nan
        rows.append((k, disc, ylo, yhi, wlo, whi,
                     1.0 - 2.0 * eta_s * k * k))
        low.append((k, wlo))
        high.append((k, whi))

    csv_path = out / "v04_dispersion.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["k", "discriminant", "omega2_low", "omega2_high",
                         "omega_low", "omega_high", "kinetic_factor_K"])
        writer.writerows(rows)

    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    ax.plot(*np.asarray(low).T, label="low branch")
    ax.plot(*np.asarray(high).T, label="higher branch (ghost in this toy)")
    ax.plot(ks, ks, "--", color="0.45", label="canonical scalar: omega=k")
    ax.set(xlabel="k (illustrative units)", ylabel="omega (illustrative units)",
           title="v0.4 reduced continuum toy dispersion")
    ax.legend(frameon=False)
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(out / "v04_dispersion.png", dpi=180)
    plt.close(fig)

    print("Wrote v04_symbolic_checks.json, v04_dispersion.csv, and v04_dispersion.png")
    print(f"eta_s={eta_s}; eta_t={eta_t}; these values are illustrative, not fitted")


if __name__ == "__main__":
    main()
