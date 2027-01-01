"""Checks independent of the archived matrix implementation."""
from fractions import Fraction as F
from pathlib import Path
import sys

import numpy as np
import pytest
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_grid import check, flow, match, polynomial_rates
from spectrum import classify


def test_archive_labels_and_both_solvers():
    report = check()
    assert report["sets"] == 945
    assert report["labels"] == {"real-growing": 1501, "real-decaying": 1501,
                                "purely-oscillatory": 2058, "complex-growth-oscillation": 340}


def test_rational_offsets_survive_broadcast():
    eps = F(1, 10**25)
    values = [F(5, 2)+i*eps for i in (-1, 0, 1)]
    assert classify(values, .5, 2).tolist() == [0, 3, 1]
    with pytest.raises(ValueError):
        classify([1], 0, 2)


def test_collision_order_and_triple_point():
    x, d = sp.symbols("x d")
    # gamma = 1. The inner folds merge at h=1/8.
    for h, count in [(F(1, 64), 4), (F(1, 8), 3), (F(1, 4), 2)]:
        p = (x-1)*(x*x+d*x+h)+h*x
        delta = sp.Poly(sp.discriminant(p, x), d)
        assert delta.count_roots(-sp.oo, sp.oo) == count
        if count == 3:
            assert sp.expand(p.subs(d, -sp.S.Half)-(x-sp.S.Half)**3) == 0
            assert delta.diff().eval(-sp.S.Half) == 0
    # Two outer three-root regions and a bounded inner one.
    assert [classify(t, F(1, 64), F(1, 64)) for t in
            (-2, -1, F(-1, 2), 0, 1)] == [2, 0, 2, 0, 1]


@pytest.mark.parametrize("B", [0, -1e-12, 1e-12])
def test_tuning_and_small_temporal_coupling(B):
    key = (1, 1, 9/16, B, 2)
    rates = np.linalg.eigvals(flow(*key))
    assert len(rates) == (6 if B else 2)
    assert match(rates, polynomial_rates(*key))[0] < 2e-8
    if B == 0:
        assert np.allclose(rates**2, 8/13)


def test_constraint_rank_and_clock():
    # Rows are gradients in (pi,Q,alpha,zeta,theta,chi,v,p_pi,...,p_v).
    # a=m=kappa=rho_d=1, G=1. Keep L symbolic through the brackets.
    s = sp.Symbol("L")
    pi, Q, a, z, t, chi, v, pp, pq, pa, pz, pt, pc, pv = sp.eye(14).tolist()
    def row(values):
        return sp.Matrix([values])
    phi = row(pa)+row(pq)
    ct = row(pp)-2*s*row(z)+row(pt)
    cv = -s*(row(t)+row(v)+row(chi))
    cc = s*(-row(pz)/3+2*(1-s/3)*row(chi)+row(pi)-row(v)-row(chi))
    gradients = sp.Matrix.vstack(phi, ct, row(pc), row(pv), cc, cv)
    omega = sp.BlockMatrix([[sp.zeros(7), sp.eye(7)], [-sp.eye(7), sp.zeros(7)]]).as_explicit()
    brackets = gradients*omega*gradients.T
    assert sp.factor(brackets[2:, 2:].det()) == 4*s**4*(s-3)**2/9
    assert brackets.subs(s, 3).rank() == 2
    assert gradients.subs(s, 8).rank() == 6
    generators = sp.Matrix.vstack(phi, row(pc)-ct)
    assert (generators*omega*gradients.T).applyfunc(sp.expand).is_zero_matrix
    assert (generators*omega*sp.Matrix.vstack(row(pi), row(Q)).T).det() == 1


@pytest.mark.parametrize("direction", [0, 1])
def test_spatial_neighbours_keep_finite_pair(direction):
    A = np.nextafter(9/16, direction)
    rates = polynomial_rates(1, 1, A, 0, 2)
    # At these points the direct binary64 flow can lose both slow rates.
    a = 1-16*sp.Rational(float(A))/9
    z = sp.Symbol("z")
    exact = sp.solve(a*z**2+(sp.Rational(13, 2)-a)*z-4, z)
    reference = np.array([complex(sp.sqrt(root).evalf(80)) for root in exact])
    assert match(np.r_[reference, -reference], rates)[0] < 1e-14
    assert min(abs(rates)) == pytest.approx(np.sqrt(8/13))
