from pathlib import Path
import sys
import numpy as np
from fractions import Fraction as F

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from spectrum import classify, coefficients


def test_multiple_roots_and_one_ulp():
    assert classify(-.5, .125, .125) == 4
    # (x+1)^2 (x-1/2)
    assert classify(F(5,2), F(1,2), 2) == 3
    d = np.array([np.nextafter(2.5, 0), 2.5, np.nextafter(2.5, 3)])
    labels = classify(d, .5, 2.)
    assert labels.tolist() == [0, 3, 1]


def test_direct_tuned_polynomial():
    assert np.allclose(np.roots(coefficients(1, 1, 9/16, 0, 2)), [8/13])


def test_grid_signs():
    d, h = np.meshgrid(np.linspace(-9, 9, 1100), np.geomspace(.003, 12, 850))
    u, v = d-1, 1.625*h-d
    result = classify(d, h, .625*h)
    depressed = 4*(u*u-3*v)**3-(2*u**3-9*u*v-27*h)**2
    assert np.array_equal(result == 0, depressed < 0)
    assert (result < 3).all()


def test_local_expanding_solution():
    import sympy as sp
    a, N, da, dN = sp.symbols("a N da dN", positive=True)
    beta = sp.diff(sp.log(1+sp.Rational(3,2)+1/(2*N**2)), N)
    background = (-3*a*da**2/N+a**3*(1/(2*N)-3*N/2)
                  -N-beta**2*dN**2/(10*N))
    initial = {a: 1, N: 1, da: 1, dN: 0}
    assert sp.hessian(background, (da, dN)).subs(initial) == sp.diag(-6, -sp.Rational(1,45))
    for field, speed in [(a, da), (N, dN)]:
        # Evaluate both Euler equations with zero accelerations.
        residual = (background.diff(speed, a)*da + background.diff(speed, N)*dN
                    - background.diff(field))
        assert residual.subs(initial) == 0


def test_finite_curvature_and_fast_correction():
    import sympy as sp
    z, s, tau, es, et, f = sp.symbols("z s tau es et f", nonzero=True)
    clock = 2*et*z**2 + (1-2*es*s)*z + s
    poly = (z-tau)*(clock-(1-f)*s)+(1-f)*(s-3*tau)*z
    assert sp.expand(poly-(z-tau)*clock-(1-f)*tau*(s-3*z)) == 0
    ratio = es/et
    fast = ratio*s-(ratio+1)/(2*et*ratio)
    assert sp.simplify(poly.subs(z, fast).expand().coeff(s, 2)) == 0
    assert sp.simplify(poly.subs(z, fast).expand().coeff(s, 3)) == 0


def test_cubic_lapse_factor():
    import sympy as sp
    N, kap, offset = sp.symbols("N kappa offset", positive=True)
    q = sp.log(offset+kap**2/(2*N**2))
    vertex = N*q.diff(N)**2
    slope = (vertex.diff(N)/vertex).subs(N, 1)
    assert sp.simplify(slope+5-2*kap**2/(offset+kap**2/2)) == 0
