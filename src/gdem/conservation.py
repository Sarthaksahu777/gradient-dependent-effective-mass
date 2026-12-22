"""Noether quantities and relative drift helpers."""
import numpy as np
from .hamiltonian import hamiltonian

def energy_series(ts, states, field, coupling, particle):
    d=field.dim
    return np.array([hamiltonian(y[:d],y[d:],float(t),field,coupling,particle)[0] for t,y in zip(ts,states)])

def traveling_invariant(ts, states, field, coupling, particle):
    if not getattr(field,"k",0): raise ValueError("traveling wave requires nonzero k")
    return energy_series(ts,states,field,coupling,particle)-(field.w/field.k)*states[:,-1]

def relative_drift(a):
    a=np.asarray(a,float); scale=max(float(np.max(np.abs(a))),np.finfo(float).tiny)
    return (a-a[0])/scale
