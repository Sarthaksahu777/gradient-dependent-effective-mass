"""Reproduce v0.5 symbolic expansion and self-consistent FLRW check."""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from independent_expansion import flrw_background_equations, run


def main():
    out = ROOT / "results"
    out.mkdir(parents=True, exist_ok=True)
    run(out)

    # Dimensionless illustrative values. The branch's model gives no measured
    # values, so this is only a numerical constraint-preservation check.
    pars = {"M_Pl": 1.0, "B": 0.01, "rho_star": 0.5,
            "rho_Lambda": 0.02, "m_env*N_env": 0.2,
            "m_probe*N_probe": 0.05}
    aval = sp.symbols("a", positive=True)
    rho_env = pars["m_env*N_env"] / aval**3
    C = (3 * pars["M_Pl"]**2 * aval
         + 9 * pars["B"] * pars["m_probe*N_probe"]
         * rho_env**2 / (aval**2 * (pars["rho_star"] + rho_env)**2))
    Vtot = aval**3 * pars["rho_Lambda"] + pars["m_env*N_env"] + pars["m_probe*N_probe"]
    dC = sp.lambdify(aval, sp.diff(C, aval), "numpy")
    Cfun = sp.lambdify(aval, C, "numpy")
    Vfun = sp.lambdify(aval, Vtot, "numpy")
    dV = sp.lambdify(aval, sp.diff(Vtot, aval), "numpy")

    a0 = 1.0
    v0 = np.sqrt(float(Vfun(a0) / Cfun(a0)))

    def rhs(_t, y):
        a, adot = y
        addot = (float(dV(a)) - float(dC(a)) * adot**2) / (2 * float(Cfun(a)))
        return [adot, addot]

    sol = solve_ivp(rhs, (0.0, 1.0), [a0, v0], method="DOP853",
                    rtol=1e-11, atol=1e-13, dense_output=True)
    if not sol.success:
        raise RuntimeError(sol.message)
    ts = np.linspace(0.0, 1.0, 201)
    ys = sol.sol(ts)
    rows = []
    residuals = []
    for t, a, adot in zip(ts, ys[0], ys[1]):
        re = pars["m_env*N_env"] / a**3
        H = adot / a
        D = pars["rho_star"] + re
        Fbar = 1 + 9 * pars["B"] * H**2 * re**2 / D**2
        residual = float(Cfun(a) * adot**2 - Vfun(a))
        residuals.append(residual)
        rows.append((t, a, adot, H, re, Fbar, residual))
    with (out / "flrw_background.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["t", "a", "adot", "H", "rho_env", "F_background", "constraint_residual"])
        writer.writerows(rows)

    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    ax.plot(ts, ys[0], label="scale factor a(t)")
    ax.plot(ts, [r[5] for r in rows], label="background F")
    ax.set(xlabel="t (illustrative units)", ylabel="dimensionless value",
           title="Flat-FLRW environmental dust + probe dust minisuperspace")
    ax.text(0.02, 0.97,
            "Illustrative dimensionless parameters\n"
            "M_Pl=1, B=0.01, rho*=0.5, rho_Lambda=0.02\n"
            "m_env N_env=0.2, m_probe N_probe=0.05; a(0)=1\n"
            "Conserved comoving dust counts; not a perturbation forecast",
            transform=ax.transAxes, va="top", ha="left", fontsize=8,
            bbox={"boxstyle": "round", "facecolor": "white", "alpha": 0.85,
                  "edgecolor": "0.8"})
    ax.legend(frameon=False)
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(out / "flrw_background.png", dpi=180)
    plt.close(fig)

    report = {"parameters": pars, "initial_a": a0, "initial_adot": float(v0),
              "time_interval": [0.0, 1.0], "solver": "DOP853",
              "rtol": 1e-11, "atol": 1e-13,
              "maximum_absolute_constraint_residual": float(np.max(np.abs(residuals))),
              "scope": "self-consistent homogeneous minisuperspace background only; not ADM perturbations"}
    (out / "flrw_background_check.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    print("Wrote v05_symbolic_derivations.json, flrw_background.csv/png, and background check JSON")
    print("maximum constraint residual", report["maximum_absolute_constraint_residual"])


if __name__ == "__main__":
    main()
