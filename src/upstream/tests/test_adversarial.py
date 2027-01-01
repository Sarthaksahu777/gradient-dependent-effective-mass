"""Exact checks on the original canonical chart and the regular domain."""
from fractions import Fraction as F
from pathlib import Path
import sys

import numpy as np
import pytest
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_grid import flow, match, polynomial_rates
from spectrum import audit, classify, coefficients


def test_collision_geometry():
    x, a, b, d = sp.symbols("x a b d", positive=True)
    # a,b are positive cube roots, d may have either sign in the identities.
    curve = -x-a**3/x-b**3/(x-1)
    p = (x-1)*(x**2+d*x+a**3)+b**3*x
    assert sp.cancel(p-x*(x-1)*(d-curve)) == 0
    center = a/(a+b)
    assert sp.cancel(curve.diff(x, 2).subs(x, center)) == 0
    assert sp.cancel(curve.diff(x).subs(x, center)+1-(a+b)**3) == 0
    assert sp.cancel(curve.diff(x, 3)-6*a**3/x**4-6*b**3/(x-1)**4) == 0
    assert sp.expand(p.subs({b: 1-a, d: 1-3*a})-(x-a)**3) == 0
    # Distinct exterior and interior folds, including both interior endpoints.
    for t in (-2, sp.Rational(1, 4), sp.Rational(3, 4), 2):
        h = 1/(sp.S(t)**-2+(sp.S(t)-1)**-2)
        fold = -t-h*(1/sp.S(t)+1/(sp.S(t)-1))
        assert sp.cancel(p.subs({a**3: h, b**3: h, d: fold})
                         -(x-t)**2*(x-h/t**2)) == 0


def test_triple_root_original_hamiltonian():
    R = sp.Rational
    rho, star, A, B, s = R(5, 8), R(19, 16), R(173, 208)*R(72, 5), R(2304, 13), 8
    G, D = (1+rho)/2, star+(3+rho)/2
    C = 2*G*(1-R(s, 3))
    K = -1/(12*G)-s/(18*C)
    b, c = s*rho/(3*C), rho*s/2-s*rho**2/(2*C)
    U, W = G*(3-s), 3-2*G*s
    V, r = rho*A*s/D**2-R(1, 2), -D**2/(4*rho*B)
    H0, J = 4*c-b**2/K, (2*K*W-b)**2/K
    assert (4*r*V, -r*H0, -r*J) == (-R(1, 2), R(1, 8), R(1, 8))
    a, pa, z, pz, t, pt, u, w = sp.symbols("a pa z pz t pt u w")
    H = r*pa**2+K*pz**2+b*pz*t+c*t**2+U*z**2+V*a**2+a*(W*z+pt)
    M = sp.diag(*([sp.Matrix([[0, 1], [-1, 0]])]*3))*sp.hessian(H, (a, pa, z, pz, t, pt))
    P = (u-1)*(u**2+4*r*V*u-r*H0)-r*J*u
    assert sp.expand(P-(u-R(1, 2))**3) == 0
    assert sp.expand(M.charpoly(w).as_expr()-P.subs(u, w**2)) == 0
    for rate in (-sp.sqrt(2)/2, sp.sqrt(2)/2):
        assert [6-((M-rate*sp.eye(6))**i).rank() for i in range(1, 5)] == [1, 2, 3, 3]


def test_dirac_regular_domain():
    R, k, m, mu, s, tau = sp.symbols("a3 kappa m mu s tau", positive=True)
    V, gt = sp.symbols("V gt")
    G = (R*k**2+m*mu)/(2*tau)
    q = sp.symbols("pi Q a z t chi v")
    p = sp.symbols("pp pQ pa pz pt pc pv")
    pi, Q, a, z, t, chi, v = q
    pp, pQ, pa, pz, pt, pc, pv = p
    W, U = 3*R*k**2-2*G*s, G*(3*tau-s)
    # Static identities applied before taking Poisson brackets.
    H = (pp*Q-pQ**2/(4*gt)-(pz+2*G*s*chi)**2/(12*G)+G*s*tau*chi**2
         +V*(a-Q/k)**2+U*z**2+W*a*z-3*R*k*Q*z+R*s*(k*chi*pi+pi**2/2)
         +m*a*pt-mu*s*(v*t+m*(v+chi)**2/2))
    omega = sp.BlockMatrix([[sp.zeros(7), sp.eye(7)], [-sp.eye(7), sp.zeros(7)]]).as_explicit()

    def grad(*expressions):
        return sp.Matrix(expressions).jacobian(q+p)

    phi = pa+k*pQ
    ct, cc, cv = (-grad(phi, pc, pv)*omega*grad(H).T).applyfunc(sp.expand)
    assert sp.expand(ct-(k*pp-2*G*s*z+m*pt)) == 0
    assert sp.expand(cc-s*(-pz/3+2*G*(tau-s/3)*chi+R*k*pi-mu*m*(v+chi))) == 0
    assert sp.expand(cv+mu*s*(t+m*(v+chi))) == 0
    d, e = s*(2*G*s/3-R*k**2), mu*m*s
    block = sp.Matrix([[0, 0], [d, e], [d, e], [e, e]])
    C = grad(phi, ct, pc, pv, cc, cv)
    expected = sp.BlockMatrix([[sp.zeros(4), block], [-block.T, sp.zeros(2)]]).as_explicit()
    assert (C*omega*C.T-expected).applyfunc(sp.cancel).is_zero_matrix
    assert sp.cancel(C[:, [9, 7, 12, 13, 5, 6]].det()-k*e*(d-e)) == 0
    assert sp.cancel(d-e-s*(R*k**2+m*mu)*(s/(3*tau)-1)) == 0
    generators = grad(phi, pc-ct)
    assert (generators*omega*C.T).applyfunc(sp.cancel).is_zero_matrix
    assert (generators*omega*grad(pi, Q).T).det() == k**2
    ut, uc, uv = sp.symbols("ut uc uv")
    preservation = grad(ct, cc, cv)*omega*grad(H+ut*phi+uc*pc+uv*pv).T
    target = sp.Matrix([-cc, -d*a+(e-d)*z-d*uc-e*uv, -e*(a+uc+uv)])
    assert (preservation-target).applyfunc(sp.cancel).is_zero_matrix


def test_energy_congruences():
    K, m, h, u = sp.symbols("K m H0 minusU", positive=True)
    b, W, r, V = sp.symbols("b W r V", real=True)
    c = h/(4*m**2)+b**2/(4*K)
    a, pa, z, p, t, pt = sp.symbols("alpha pa z p t pt")
    core = K*p**2+b*p*t+c*t**2-u*z**2
    w = W*z+m*pt
    # Independent square coordinates. Their Jacobians must be nonsingular.
    y = p+b*t/(2*K)
    l = w+V*a
    T = sp.Matrix([pa, y, t, z, a+l, a-l]).jacobian([pa, p, t, z, a, pt])
    assert T.det() == -2*m
    H = r*pa**2+core+a*l
    assert sp.cancel(sp.hessian(H, (pa, p, t, z, a, pt))/2
                     -T.T*sp.diag(r, K, h/(4*m**2), -u, sp.S.One/4, -sp.S.One/4)*T).is_zero_matrix
    # No temporal kinetic term in the spatial Lagrangian.
    Hs = core+a*(V*a+w)
    assert sp.diff(Hs, a, 2) == 2*V
    S = sp.Matrix([y, t, z, w]).jacobian([p, t, z, pt])
    assert S.det() == m
    reduced = Hs.subs(a, -w/(2*V))
    assert (sp.hessian(reduced, (p, t, z, pt))/2
            -S.T*sp.diag(K, h/(4*m**2), -u, -1/(4*V))*S).applyfunc(sp.cancel).is_zero_matrix
    # At V=0 impose w=0 and eliminate t at fixed canonical P=p+Wt/m.
    P = sp.Symbol("P")
    tuned = core.subs(p, P-W*t/m)
    extremum = sp.solve(tuned.diff(t), t)[0]
    J = (2*K*W-m*b)**2/K
    assert sp.cancel(tuned.subs(t, extremum)-K*h*P**2/(h+J)+u*z**2) == 0


def test_binary_and_exact_tuning():
    for A, size in [(F(3, 10), 2), (.3, 4)]:
        key = (1, 1, A, 0, 3)
        assert flow(*key).shape == (size, size)
        assert len(polynomial_rates(*key)) == size
        assert len(np.roots(coefficients(*key))) == size//2


def test_multiplicity_and_assignment():
    roots = np.array([1., 1., -1., -1.])
    assert match(roots, roots[::-1])[0] == 0
    assert match(roots, np.array([1., 1., 1., -1.]))[0] == 2
    for bad in ([1, -1], [1, -1, np.nan, 1], np.eye(4)):
        with pytest.raises(ValueError):
            match(roots, bad)
    with pytest.raises(TypeError):
        classify(np.array([2.5+1j], dtype=np.complex64), .5, 2)
    key = (1, 1, 0, 0, 2)
    modes = polynomial_rates(*key)
    with pytest.raises(AssertionError):
        audit({key: np.array([modes[0], modes[0], modes[2], modes[3]])})
