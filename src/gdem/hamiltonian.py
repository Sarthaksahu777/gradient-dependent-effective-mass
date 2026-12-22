"""Relativistic Hamiltonian particle dynamics and solve_ivp integration."""
from __future__ import annotations
from dataclasses import dataclass
import numpy as np
from numpy.typing import NDArray
from scipy.integrate import solve_ivp
from .coupling import Coupling

@dataclass(frozen=True)
class Particle:
    m0: float = 1.0
    c: float = 1.0

def hamiltonian(x: NDArray, p: NDArray, t: float, field, coupling: Coupling, particle: Particle):
    F, gradF, Ft=coupling.evaluate(field.evaluate(x,t))
    if not np.isfinite(F) or F <= 0: raise ValueError(f"invalid coupling F={F}; action requires F>0")
    H=float(np.sqrt(particle.c**2*(p@p)+particle.m0**2*particle.c**4*F**2))
    return H, F, gradF, Ft

def rhs(t: float, y: NDArray, field, coupling: Coupling, particle: Particle) -> NDArray:
    dim=field.dim; x=y[:dim]; p=y[dim:]
    H,F,gradF,_=hamiltonian(x,p,t,field,coupling,particle)
    dx=particle.c**2*p/H
    dp=-particle.m0**2*particle.c**4*F*gradF/H
    return np.r_[dx,dp]

def integrate(field, coupling: Coupling, particle: Particle, x0, p0, t_span,
              samples: int=1001, rtol: float=1e-10, atol: float=1e-12,
              max_step: float=np.inf, method: str="DOP853"):
    y0=np.r_[np.asarray(x0,dtype=float),np.asarray(p0,dtype=float)]
    ts=np.linspace(t_span[0],t_span[1],samples)
    sol=solve_ivp(rhs,t_span,y0,args=(field,coupling,particle),method=method,
                  t_eval=ts,rtol=rtol,atol=atol,max_step=max_step)
    if not sol.success: raise RuntimeError(f"integration failed: {sol.message}")
    return sol.t,sol.y.T

def observables(ts, states, field, coupling: Coupling, particle: Particle):
    dim=field.dim; rows=[]
    for t,y in zip(ts,states):
        x=y[:dim]; p=y[dim:]; H,F,gradF,Ft=hamiltonian(x,p,float(t),field,coupling,particle)
        rows.append((F,H,Ft, np.linalg.norm(gradF),np.linalg.norm(p),np.linalg.norm(p)/H*particle.c))
    return np.asarray(rows)
