import sympy as s
import numpy as np
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import expanding, static_check


def test_dirac_from_hamiltonian():
    a,p,z,P,t,d=s.symbols("a p z P t d")
    K,b,c,U,W,m=s.symbols("K b c U W m")
    X=s.Matrix([a,p,z,P,t,d])
    J=s.diag(*([s.Matrix([[0,1],[-1,0]])]*3))
    H=K*P**2+b*P*t+c*t**2+U*z**2+a*(W*z+m*d)
    flow=J*s.Matrix([H]).jacobian(X).T
    chain=[p]
    for i in range(3):
        chain.append((s.Matrix([chain[-1]]).jacobian(X)*flow)[0])
    A=s.Matrix(chain).jacobian(X)
    S=2*K*W**2-2*m*b*W+2*m**2*c
    assert s.expand((A*J*A.T).det()-S**4)==0
    assert s.simplify(chain[-1].diff(a)-S)==0


def test_smooth_response_and_lift():
    n,b,k,D,t,g,q,u,v,w=s.symbols("n b k D t g q u v w")
    Q=s.log(1+k**2*(n**-2-1)/(2*D))
    F=1+q*Q**2/2+t*(Q.diff(n)*u/n)**2+g*(Q.diff(n)*v)**2+w*Q**3
    H=s.hessian(n*F,(n,u,v)).subs({n:1,u:0,v:0})
    assert s.simplify(H-k**4/D**2*s.diag(q,2*t,2*g))==s.zeros(3)
    ratio=(b**-5*n**4*Q.diff(n)**2*D**2/k**4).subs(n,b**3)
    assert s.simplify(ratio.diff(b).subs(b,1)+11-6*k**2/D)==0


def test_transfer_variation():
    # Independent directional second differences of the constrained energy.
    X=np.array([.1,-6,np.log(3.),.03,0.,1.])
    A,B,k=.2,.1,4
    H=expanding.functions()[1](*X,A,B,k)
    for v in np.random.default_rng(42).normal(size=(24,6)):
        def energy(t):
            u,P,q,p,_,j=X+t*v
            N=(2*np.exp(q)-5)**(-.5)
            G=np.exp(3*u)
            background=N*(-P**2/(12*G)+1.5*G+j-p**2/(4*j*B))-G/(2*N)
            z,dP,y,dp,T,dj=t*v
            W=.75*(X[1]*z-dP/3+X[3]*y+T)
            grad=16*np.exp(-.2)
            return background+4*W*W/(3*np.exp(.3))+grad*(
                np.exp(.3)*(6*z*y-z*z)+A*y*y+T*T/(2*(1+.03**2/.4)))
        h=.0001
        curvature=sum(c*energy(i*h) for i,c in zip(range(-2,3),[-1,16,-30,16,-1]))/(12*h*h)
        assert abs(curvature-v@H@v)<2e-6


def test_exact_regions():
    assert sum(static_check.classify().values())==405
