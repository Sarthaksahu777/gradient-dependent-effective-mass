"""Regression checks for the exact identities and positive-B phase diagram."""
import importlib.util
import itertools
from pathlib import Path

import numpy as np

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "referee_checks.py"
SPEC = importlib.util.spec_from_file_location("referee_checks", SCRIPT)
CHECKS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECKS)


def test_exact_mode_reduction(tmp_path):
    output = tmp_path / "identities.json"
    CHECKS.symbolic(output)
    assert '"singular_brackets"' in output.read_text()


def test_discriminant_matches_positive_b_grid_eigenvalues():
    scan = CHECKS.scan
    counts = np.zeros(3, dtype=int)
    for x, y, A, B, ell in itertools.product(
        scan.XS, scan.YS, scan.AS, [value for value in scan.BS if value > 0], scan.LS
    ):
        coefficients = scan.coeffs(x, y, A, B, ell)
        index = int(CHECKS.classify(*CHECKS.parameters(coefficients)))
        rates = np.linalg.eigvals(scan.matrix6(coefficients))
        signature = (sum(abs(rates.imag) <= 2e-8), sum(abs(rates.real) <= 2e-8))
        assert signature == ((2, 0), (2, 4), (6, 0))[index]
        counts[index] += 1
    assert counts.tolist() == [85, 256, 64]
