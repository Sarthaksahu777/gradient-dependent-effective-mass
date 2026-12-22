"""Independent fixed-step classical RK4 integrator for cross-checks."""
from __future__ import annotations
import numpy as np
from numpy.typing import NDArray
from .hamiltonian import rhs

def integrate_rk4(field, coupling, particle, x0, p0, t_span, step: float):
    """Integrate a state with fixed RK4 steps, shortening the final step if needed."""
    if step <= 0: raise ValueError("step must be positive")
    t0,tf=map(float,t_span); y=np.r_[np.asarray(x0,float),np.asarray(p0,float)]
    times=[t0]; states=[y.copy()]; t=t0
    while t < tf:
        h=min(step,tf-t)
        k1=rhs(t,y,field,coupling,particle)
        k2=rhs(t+h/2,y+h*k1/2,field,coupling,particle)
        k3=rhs(t+h/2,y+h*k2/2,field,coupling,particle)
        k4=rhs(t+h,y+h*k3,field,coupling,particle)
        y=y+h*(k1+2*k2+2*k3+k4)/6; t=t+h
        times.append(t); states.append(y.copy())
    return np.asarray(times),np.asarray(states)
