import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
import numpy as np
import pytest
from gdem import *
from gdem.coupling import Coupling,Parameters
from gdem.fields import *
from gdem.hamiltonian import hamiltonian,rhs,integrate
from gdem.lagrangian import acceleration,canonical_momentum
from gdem.conservation import energy_series,traveling_invariant
from gdem.covariance import boost_x,invariants,ETA
from gdem.analysis import symbolic_checks
from gdem.integrator import integrate_rk4
from gdem.conformal import effective_metric,action_integrands,worldline_length_factor
from gdem.disformal import metric as disformal_metric,particle_factor,determinant_ratio
from gdem.environment import composite_density,density_gradient,q_and_gradient
from gdem.higher_derivatives import static_canonical_scalar_audit
from gdem.covariance import coupling_from_invariants

def test_uniform_standard_mechanics():
    f=Uniform1D(); c=Coupling(Parameters(.7,.5,.8,.6)); m=Particle(2,1)
    t,y=integrate(f,c,m,[0],[.4],(0,10),101)
    assert np.allclose(y[:,1],.4,rtol=0,atol=1e-12)
    assert np.allclose(y[:,0],.4/np.sqrt(.4**2+2**2)*t,rtol=0,atol=1e-10)

def test_linear_gradient_has_constant_coupling_and_no_force():
    f=Linear1D(2,.3); c=Coupling(Parameters(.7,.5,.8,.6)); d=f.evaluate(np.array([1.]),0)
    F,g,Ft=c.evaluate(d)
    assert F==pytest.approx(1+.7*.8**2*.3**2)
    assert np.allclose(g,0) and Ft==0

def test_profile_coupling_closed_forms():
    A,k,w,x,t=.4,1.7,.8,.31,.72
    f=Sinusoidal1D(1,A,k); cp=Coupling(Parameters(.6,0,.9,1,1))
    F,_,_=cp.evaluate(f.evaluate(np.array([x]),0))
    assert F==pytest.approx(1+.6*.9**2*A**2*k**2*np.sin(k*x)**2)
    f=Temporal1D(1,A,w); cp=Coupling(Parameters(0,.3,1,.7,1))
    F,g,Ft=cp.evaluate(f.evaluate(np.array([0.]),t))
    assert F==pytest.approx(1+.3*.7**2*A**2*w**2*np.sin(w*t)**2)
    assert np.allclose(g,0) and np.isfinite(Ft)

def test_analytic_coupling_gradient_matches_independent_difference():
    f=TravelingWave1D(1,.3,1.2,.7); cp=Coupling(Parameters(.4,.8,.5,.6,1)); x=.23; t=.41; h=1e-6
    F,g,Ft=cp.evaluate(f.evaluate(np.array([x]),t))
    Fx=(cp.evaluate(f.evaluate(np.array([x+h]),t))[0]-cp.evaluate(f.evaluate(np.array([x-h]),t))[0])/(2*h)
    Ftime=(cp.evaluate(f.evaluate(np.array([x]),t+h))[0]-cp.evaluate(f.evaluate(np.array([x]),t-h))[0])/(2*h)
    assert g[0]==pytest.approx(Fx,rel=1e-8,abs=1e-9)
    assert Ft==pytest.approx(Ftime,rel=1e-8,abs=1e-9)

def test_hamiltonian_and_lagrangian_equations_agree():
    f=TravelingWave1D(1.2,.4,1.1,.7); cp=Coupling(Parameters(.3,.4,.8,.6,1)); m=Particle()
    x=np.array([.3]); v=np.array([.17]); t=.4; F,g,Ft=cp.evaluate(f.evaluate(x,t)); p=canonical_momentum(v,F)
    y=np.r_[x,p]; dy=rhs(t,y,f,cp,m); a=acceleration(v,F,g,Ft)
    H=hamiltonian(x,p,t,f,cp,m)[0]
    assert np.allclose(dy[:1],v,atol=1e-12)
    gamma=1/np.sqrt(1-v@v)
    dp_lagrangian=F*gamma*a+gamma*v*(Ft+v@g)+F*gamma**3*v*(v@a)
    assert np.allclose(dy[1:],dp_lagrangian,atol=1e-11)
    assert dy[1]==pytest.approx(-F*g[0]/H,abs=1e-12)

def test_temporal_momentum_conserved_and_work_identity():
    f=Temporal1D(1.1,.5,.8); cp=Coupling(Parameters(0,.7,1,.9,1)); m=Particle()
    t,y=integrate(f,cp,m,[0],[.3],(0,20),1001)
    assert np.ptp(y[:,1])<1e-11
    H=energy_series(t,y,f,cp,m)
    assert np.ptp(H)>1e-3
    deriv=np.gradient(H,t)
    predicted=[]
    for ti,yi,Hi in zip(t,y,H):
        F,_,Ft=cp.evaluate(f.evaluate(yi[:1],ti)); predicted.append(F*Ft/Hi)
    assert np.max(np.abs(deriv[5:-5]-np.array(predicted)[5:-5]))<2e-5

def test_static_energy_and_traveling_noether_invariant():
    fs=Sinusoidal1D(1.2,.5,1.1); cp=Coupling(Parameters(.5,0,.7,1,1)); m=Particle()
    t,y=integrate(fs,cp,m,[-1],[.4],(0,30),1001)
    assert np.ptp(energy_series(t,y,fs,cp,m))/energy_series(t,y,fs,cp,m)[0]<2e-9
    fw=TravelingWave1D(1.2,.5,1.1,.7); cp=Coupling(Parameters(.4,.3,.7,.8,1))
    t,y=integrate(fw,cp,m,[-1],[.4],(0,30),1001)
    inv=traveling_invariant(t,y,fw,cp,m)
    assert np.ptp(inv)/np.max(abs(inv))<3e-9

def test_newtonian_limit():
    f=TravelingWave1D(1.2,.4,1.1,.7); cp=Coupling(Parameters(.5,.4,.7,.8,1)); x=np.array([.37]); t=.22
    F,g,Ft=cp.evaluate(f.evaluate(x,t)); errors=[]
    for speed in (.01,.005):
        v=np.array([speed]); exact=acceleration(v,F,g,Ft)
        approx=-g/F-v*Ft/F
        errors.append(abs(exact[0]-approx[0]))
    assert errors[1] < errors[0]/3

def test_covariant_invariants_are_lorentz_scalars():
    q=np.array([.3,.5,-.2,.1]); u=np.array([1.,0,0,0]); base=invariants(q,u)
    L=boost_x(.63); qp=np.linalg.inv(L).T@q; up=L@u
    assert np.allclose(invariants(qp,up),base,rtol=1e-13,atol=1e-13)
    assert up@ETA@up==pytest.approx(-1)

def test_invalid_F_is_reported_without_clipping():
    f=Sinusoidal1D(1,.5,1); cp=Coupling(Parameters(-10,0,1,1,1))
    with pytest.raises(ValueError,match="requires F>0"):
        hamiltonian(np.array([np.pi/2]),np.array([.1]),0,f,cp,Particle())

def test_symbolic_traveling_derivative_and_3d_interface():
    check=symbolic_checks()
    assert check["travel_Fx_identity"]==0
    assert check["hamilton_dx_identity"]==0
    assert check["hamilton_dp_identity"]==0
    assert check["EL_residual_after_substitution"]==0
    assert str(check["newtonian_acceleration_series"])=="(-F_t*v - F_x*c**2)/F"
    f=PeriodicND(2.0,.2,[.7,1.1,1.5]); cp=Coupling(Parameters(.3,0,.8,1,1))
    t,y=integrate(f,cp,Particle(),[0,0,0],[.1,.05,.02],(0,1),101)
    assert y.shape==(101,6)
    assert np.all(np.isfinite(y))

def test_gaussian_second_derivative():
    f=Gaussian1D(.8,1.3); x=.47; d=f.evaluate(np.array([x]),0)
    expected=(x*x/f.sigma**4-1/f.sigma**2)*d.q
    assert d.hess[0,0]==pytest.approx(expected)

def test_independent_rk4_crosscheck():
    f=Sinusoidal1D(1.2,.4,1.1); cp=Coupling(Parameters(.3,0,.7,1,1)); m=Particle()
    td,yd=integrate(f,cp,m,[-1.1],[.3],(0,8),801,rtol=1e-12,atol=1e-14)
    tr,yr=integrate_rk4(f,cp,m,[-1.1],[.3],(0,8),.01)
    # Compare at shared tenth-unit sample times (indices 0,10,20,... in RK4).
    assert np.max(np.linalg.norm(yr[::10]-yd[::10],axis=1))<2e-7

def test_conformal_metric_is_exact_worldline_equivalence():
    g=np.diag([-1.,1.,1.,1.]); F=1.7; dx=np.array([2.,.4,.2,0.])
    gt=effective_metric(g,F)
    assert np.allclose(gt,F**2*g)
    assert worldline_length_factor(g,dx,F)==pytest.approx(F)
    original,effective=action_integrands(g,dx,F,m0=2,c=1)
    assert original==pytest.approx(effective)

def test_disformal_term_is_not_a_position_only_mass_factor():
    g=np.diag([-1.,1.,1.,1.]); grad=np.array([0.,1.,0.,0.])
    assert np.allclose(disformal_metric(g,grad,1.4,0),1.4*g)
    a=particle_factor(g,[1.,0,0,0],grad,1,.4)
    b=particle_factor(g,[2.,1.,0,0],grad,1,.4)
    assert a!=pytest.approx(b)
    assert determinant_ratio(1,.4,g,grad)==pytest.approx(1.4)

def test_composite_density_chain_rule_and_log_gradient():
    T=np.diag([3.,.5,.5,.5]); T[1,0]=T[0,1]=.5
    u=np.array([1.,0,0,0]); dT=np.zeros((4,4,4)); du=np.zeros((4,4))
    dT[1,0,0]=.6; du[1,1]=.1
    rho=composite_density(T,u); dr=density_gradient(T,u,dT,du)
    assert rho==pytest.approx(3)
    assert dr[1]==pytest.approx(.6+.05+.05)
    q,gq=q_and_gradient(rho,dr,2)
    assert q==pytest.approx(np.log(2.5))
    assert gq[1]==pytest.approx(.7/5)

def test_environment_velocity_changes_F_at_fixed_density_gradient():
    qcov=np.array([0.,.8,0,0]); p=Parameters(.5,.7,.6,.9,1)
    stationary=np.array([1.,0,0,0]); speed=.6; gamma=1/np.sqrt(1-speed**2)
    moving=np.array([gamma,gamma*speed,0,0])
    F0=coupling_from_invariants(qcov,stationary,p); F1=coupling_from_invariants(qcov,moving,p)
    assert F1>F0

def test_composite_scalar_density_reaches_fourth_order_in_toy_eom():
    result=static_canonical_scalar_audit()
    assert result["highest_derivative_order"]==4
    assert result["psi_fourth_derivative_coefficient"]!=0
