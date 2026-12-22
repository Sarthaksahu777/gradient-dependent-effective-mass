"""Composite environmental density and its covariant first derivative."""
from __future__ import annotations
import numpy as np

def composite_density(T_cov, u_contra):
    """rho_E=T_mn u^m u^n using the supplied normalized environment velocity."""
    T=np.asarray(T_cov,float); u=np.asarray(u_contra,float)
    return float(np.einsum("mn,m,n->",T,u,u))

def density_gradient(T_cov, u_contra, nabla_T, nabla_u):
    """Compute ∂_a(T_mn u^m u^n) from covariant input derivatives.

    Shapes are T:(4,4), u:(4,), nabla_T:(4,4,4) with derivative index first,
    nabla_u:(4,4) with derivative index first and vector index second.
    """
    T=np.asarray(T_cov,float); u=np.asarray(u_contra,float)
    dT=np.asarray(nabla_T,float); du=np.asarray(nabla_u,float)
    first=np.einsum("amn,m,n->a",dT,u,u)
    velocity=np.einsum("mn,am,n->a",T,du,u)+np.einsum("mn,m,an->a",T,u,du)
    return first+velocity

def q_and_gradient(rho: float, grad_rho, rho_star: float):
    """q=log(1+rho/rho*) and ∂q=∂rho/(rho*+rho), requiring rho>=0."""
    grad=np.asarray(grad_rho,float)
    if rho_star <= 0 or rho < 0: raise ValueError("rho_star must be positive and rho nonnegative")
    return float(np.log1p(rho/rho_star)), grad/(rho_star+rho)
