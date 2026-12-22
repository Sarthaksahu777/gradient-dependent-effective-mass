"""Minkowski invariant evaluation and boost utilities (signature -+++)."""
import numpy as np

ETA=np.diag([-1.0,1.0,1.0,1.0])

def boost_x(v: float):
    """Active Lorentz boost matrix mapping contravariant components; |v|<1."""
    if abs(v)>=1: raise ValueError("boost speed must be subluminal (c=1)")
    g=1/np.sqrt(1-v*v)
    return np.array([[g,-g*v,0,0],[-g*v,g,0,0],[0,0,1,0],[0,0,0,1]])

def invariants(q_cov, u_contra):
    q=np.asarray(q_cov,float); u=np.asarray(u_contra,float)
    u_cov=ETA@u
    qs=float(u@q)
    gs=float(q@ETA@q+qs*qs)
    gt=qs*qs
    return gs,gt

def coupling_from_invariants(q_cov, u_contra, params):
    """Evaluate F for a fixed scalar gradient and supplied environment velocity."""
    gs,gt=invariants(q_cov,u_contra)
    return float(1+params.alpha*params.ell_s**2*gs+params.beta*(params.c*params.tau_t)**2*gt)
