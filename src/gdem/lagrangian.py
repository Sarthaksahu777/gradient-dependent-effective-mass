"""Euler-Lagrange form and exact coordinate acceleration."""
import numpy as np

def acceleration(v, F, gradF, Ft, c=1.0):
    v=np.asarray(v,float); gradF=np.asarray(gradF,float)
    beta2=float(v@v)/(c*c)
    if beta2>=1: raise ValueError("particle speed must be less than c")
    gamma=1/np.sqrt(1-beta2)
    # d(F gamma v)/dt = -(c^2/gamma) grad(F), solved for acceleration.
    rhs=-(c*c/(F*gamma*gamma))*gradF-(v/F)*(Ft+v@gradF)
    return np.linalg.solve(np.eye(v.size)+(gamma*gamma/(c*c))*np.outer(v,v),rhs)

def canonical_momentum(v, F, m0=1.0, c=1.0):
    v=np.asarray(v,float); gamma=1/np.sqrt(1-(v@v)/(c*c))
    return m0*F*gamma*v
