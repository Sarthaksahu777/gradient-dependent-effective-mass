"""Comparison with rank-one scalar disformal matter metrics."""
from __future__ import annotations
import numpy as np

def metric(g, grad_phi, C: float, D: float):
    """Build gbar=C g + D dphi dphi (D=0 is the conformal subcase)."""
    g=np.asarray(g,float); p=np.asarray(grad_phi,float)
    return C*g+D*np.outer(p,p)

def determinant_ratio(C: float, D: float, g, grad_phi):
    """det(gbar)/det(g)=C^3(C + D g^{-1}(dphi,dphi)) in four dimensions."""
    g=np.asarray(g,float); p=np.asarray(grad_phi,float)
    return float(C**3*(C+D*(p@np.linalg.inv(g)@p)))

def particle_factor(g, dx, grad_phi, C: float, D: float):
    """Directional line-element factor; depends on particle direction if D != 0."""
    g=np.asarray(g,float); dx=np.asarray(dx,float); p=np.asarray(grad_phi,float)
    base=-float(dx@g@dx)
    if base <= 0: raise ValueError("base tangent must be timelike")
    transformed=-float(dx@metric(g,p,C,D)@dx)
    if transformed <= 0: raise ValueError("disformal metric makes this tangent non-timelike")
    return np.sqrt(transformed/base)
