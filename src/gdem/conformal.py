"""Exact point-particle equivalence between F and a conformal metric."""
from __future__ import annotations
import numpy as np

def effective_metric(g, F: float):
    """Return g_tilde=F^2 g; positivity keeps signature and time orientation."""
    g=np.asarray(g,float)
    if F <= 0 or not np.isfinite(F): raise ValueError("conformal factor F must be finite and positive")
    return F*F*g

def interval_squared(g, dx):
    return float(np.asarray(dx,float)@np.asarray(g,float)@np.asarray(dx,float))

def worldline_length_factor(g, dx, F: float):
    """Return sqrt(-gtilde(dx,dx))/sqrt(-g(dx,dx)) for a timelike tangent."""
    base=-interval_squared(g,dx)
    if base <= 0: raise ValueError("worldline tangent must be timelike in the base metric")
    tilde=-interval_squared(effective_metric(g,F),dx)
    if tilde <= 0: raise ValueError("worldline tangent is not timelike in the effective metric")
    return np.sqrt(tilde/base)

def action_integrands(g, dx, F: float, m0: float=1.0, c: float=1.0):
    """Return original and effective-metric coordinate integrands (without dλ)."""
    root=np.sqrt(-interval_squared(g,dx))
    root_tilde=np.sqrt(-interval_squared(effective_metric(g,F),dx))
    return -m0*c*F*root, -m0*c*root_tilde
