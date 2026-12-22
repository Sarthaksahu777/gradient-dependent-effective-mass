"""Symbolic derivative-order audit for a composite canonical-scalar density."""
from __future__ import annotations
import sympy as sp

def static_canonical_scalar_audit():
    """Audit a 1D static canonical scalar with rho=psi_x^2/2.

    q_x=psi_x psi_xx/(rho_*+psi_x^2/2), so a local proxy for F depends on
    psi_x and psi_xx. Its Euler-Lagrange equation consequently reaches psi_xxxx.
    This establishes derivative order only, not a ghost or stability result.
    """
    P,Q,R,S,rho_star,lam=sp.symbols("psi_x psi_xx psi_xxx psi_xxxx rho_star lambda",positive=True)
    rho=P**2/2
    qx=P*Q/(rho_star+rho)
    F=1+lam*qx**2
    def Dx(expr):
        return sp.diff(expr,P)*Q+sp.diff(expr,Q)*R+sp.diff(expr,R)*S
    euler=sp.factor(-Dx(sp.diff(F,P))+Dx(Dx(sp.diff(F,Q))))
    coeff4=sp.factor(sp.diff(euler,S))
    return {"rho":rho,"q_x":qx,"F":F,"Euler_Lagrange":euler,
            "psi_fourth_derivative_coefficient":coeff4,
            "highest_derivative_order":4}
