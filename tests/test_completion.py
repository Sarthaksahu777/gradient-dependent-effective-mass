"""Regression checks for the nonlinear reduction and expanding solutions."""
from pathlib import Path
import sys
import numpy as np
import sympy as sp
from scipy.special import eval_chebyu

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import expanding
import tuned


def test_radial_selection_and_fixed_charge():
    x = np.linspace(-1,1,101)
    y = eval_chebyu(2,x)
    assert np.allclose(y*y,1+y+eval_chebyu(4,x))
    assert np.allclose(y**3,1+3*y+2*eval_chebyu(4,x)+eval_chebyu(6,x))
    terms, shifts, residuals, charges = tuned.series()
    assert max(residuals+charges)<2e-5
    assert abs(terms[1,0,0]-46.7051282)<1e-5
    # Mean P includes -18 <zeta dot(zeta)> from the volume density.
    assert abs(terms[1,0,0]+1.5+terms[1,1,0]/(12*np.sqrt(8/13)))<1e-5
    assert np.all(terms[:,3,0]==0)


def test_flow_schur():
    b, y, f, m, k = sp.symbols("b y f m k",positive=True)
    F = f+b*y**2
    E = sp.sqrt(m*m*F**2+k**2)
    assert sp.simplify(E.diff(y,2)-2*b*m*m*F/E-4*b*b*y*y*m*m*k*k/E**3)==0


def test_homogeneous_lift():
    scale, c, D = sp.symbols("a c D",positive=True)
    ratio = scale**(-11)*(D/(D+c*(scale**(-6)-1)/2))**2
    assert ratio.diff(scale).subs(scale,1)==-11+6*c/D


def test_background_equivalence_and_symplecticity():
    info, data, matrix = expanding.integrate(-.2,.1,4)
    assert info["symplectic"] < 1e-6
    assert info["energy_drift"] < 1e-7
    assert np.allclose(data[:,6],1)
    assert abs(np.linalg.det(matrix[-1])-1)<1e-7
    grad, hessian, _ = expanding.functions()
    state = np.array([0.,-6.,np.log(3.),0.,0.,1.])
    flow = expanding.J @ grad(*state,0,.1,4).ravel()
    assert np.allclose(flow,[1,-12,0,0,1,0])
    assert abs(hessian(*state,0,.1,4)[1,1])<1e-12


def test_lapse_splitting_from_unprojected_gradient():
    # Differentiate the local Hamiltonian twice in the lapse test field
    # and once along the growing tangent. Integrate angular derivatives
    # with the S2 eigenvalue and radial derivatives directly.
    from scipy.special import roots_chebyu
    x, t, h, y, dy, angular = sp.symbols("x t h y dy angular")
    r = 1-x*x
    z = t*(4*x*x-1)
    N = 1-sp.Rational(10,13)*z+h*y
    norm = r*N.diff(x)**2 + 2*r*N.diff(x)*h*dy + h*h*(r*dy**2+angular/r)
    slope = -2/(N*(5*N**2+1))
    density = -sp.exp(3*z)/(2*N)+(1+13*z)*N*sp.Rational(9,16)*sp.exp(-2*z)*slope**2*norm
    variation = density.diff(h,2).subs(h,0).diff(t).subs(t,0)
    nodes, weights = roots_chebyu(32)
    for j,(radial,ratio) in enumerate(zip([4*x*x-1,x*sp.sqrt(r),r],[1,.5,-.5])):
        form = variation.subs({y:radial,dy:radial.diff(x),angular:j*(j+1)*radial**2})
        num = weights @ sp.lambdify(x,form,"numpy")(nodes)
        den = weights @ sp.lambdify(x,radial**2,"numpy")(nodes)
        assert abs(num/den-135/26*ratio)<1e-12


def test_clock_threshold_against_scalar_time():
    from scipy.integrate import solve_ivp
    grad, _, diag = expanding.functions()
    def rhs(t,y):
        return np.r_[expanding.J @ grad(*y[:6],0,.1,1).ravel(),diag(*y[:6],0,.1,1)[1]]
    def threshold(t,y):
        return 1/diag(*y[:6],0,.1,1)[1]-.15
    threshold.terminal = True
    sol = solve_ivp(rhs,(0,.3),[0,-6,np.log(3.),0,0,1,0],events=threshold,
                    rtol=1e-11,atol=1e-13,max_step=.0005)
    reference = expanding.clock_event()
    assert sol.status == 1
    assert abs(sol.t[-1]-reference["clock"])<1e-9
    assert abs(sol.y[-1,-1]-reference["proper"])<1e-9
