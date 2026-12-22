"""Symbolic checks for core identities and low-speed expansion."""
import sympy as sp

def symbolic_checks():
    x,t,A,k,w,alpha,beta,ell,tau,c,m=sp.symbols("x t A k w alpha beta ell tau c m", positive=True)
    q=A*sp.cos(k*x-w*t)
    F=1+alpha*ell**2*sp.diff(q,x)**2+beta*(c*tau)**2*sp.diff(q,t)**2
    Fx=sp.simplify(sp.diff(F,x)); Ft=sp.simplify(sp.diff(F,t))
    expected=2*A**2*k*(alpha*ell**2*k**2+beta*(c*tau)**2*w**2)*sp.sin(k*x-w*t)*sp.cos(k*x-w*t)
    p=sp.symbols("p", real=True)
    h=sp.sqrt(c**2*p**2+m**2*c**4*F**2)
    dx=sp.simplify(sp.diff(h,p))
    dp=sp.simplify(-sp.diff(h,x))
    hamilton_dx_id=sp.simplify(dx-c**2*p/h)
    hamilton_dp_id=sp.simplify(dp+m**2*c**4*F*sp.diff(F,x)/h)
    # Independently build the one-dimensional Euler-Lagrange equation with
    # F(x,t), then solve it for acceleration and expand around v=0.
    xx,tt,vv,aa=sp.symbols("x_0 t_0 v a", real=True)
    FF,FFx,FFt=sp.symbols("F F_x F_t", positive=True)
    gamma=1/sp.sqrt(1-vv**2/c**2)
    L=-m*c**2*FF*sp.sqrt(1-vv**2/c**2)
    p_lagr=sp.simplify(sp.diff(L,vv))
    L_x=sp.simplify(-m*c**2*FFx*sp.sqrt(1-vv**2/c**2))
    p_dot=gamma*vv*(FFt+vv*FFx)+FF*gamma*aa+FF*gamma**3*vv**2*aa/c**2
    euler_lagrange=sp.Eq(p_dot+c**2*FFx/gamma,0)
    a_el=sp.solve(euler_lagrange,aa)[0]
    el_identity=sp.simplify((p_dot+c**2*FFx/gamma).subs(aa,a_el))
    newtonian=sp.simplify(sp.series(a_el,vv,0,2).removeO())
    # The q second derivative is included as an explicit independent symbolic result.
    qxx=sp.simplify(sp.diff(q,x,2))
    return {"F":sp.simplify(F),"Fx":Fx,"Ft":Ft,"travel_expected":expected,
            "travel_Fx_identity":sp.simplify(Fx-expected),"hamilton_dx":dx,
            "hamilton_dp":dp,"hamilton_dx_identity":hamilton_dx_id,
            "hamilton_dp_identity":hamilton_dp_id,"qxx":qxx,
            "L_velocity_derivative":p_lagr,"L_x_derivative":L_x,
            "EL_acceleration":a_el,"EL_residual_after_substitution":el_identity,
            "newtonian_acceleration_series":newtonian}
