from pathlib import Path
import sys

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from constraint_checks import constraint_checks, homogeneous_checks, reduced_kinetic_form_checks


def test_exact_unitary_hessian_is_rank_two_for_nonzero_B_and_probe_count():
    out = homogeneous_checks()
    assert out["determinant_identity_verified"]
    assert out["static_potential_hessian_identity_verified"]
    assert out["static_lapse_equation_residual"] == "0"
    assert out["static_scale_equation_residual"] == "0"


def test_scalar_harmonic_constraint_rank_and_l1_exception():
    out = constraint_checks()
    assert out["generic_rank"] == 4
    assert out["generic_nullity"] == 2
    assert out["l1_rank_when_d_equals_e"] == 2
    assert out["derived_matrix_matches_expected"]
    assert out["ct_preservation_identity_verified"]
    d, e = sp.symbols("d e")
    assert sp.factor(sp.sympify(out["second_class_complement_determinant"]) - e**2 * (d - e)**2) == 0


def test_reduced_positive_form_on_l_ge_2_background():
    out = reduced_kinetic_form_checks()
    G, a, s, mu, m, kappa = sp.symbols(
        "M_Pl_sq a s mu m kappa", positive=True
    )
    assert out["determinant_identity_verified"]
