"""Run deterministic experiments, save all numerical outputs and figures."""
from __future__ import annotations
import json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.integrate import simpson
from gdem import *
from gdem.hamiltonian import observables
from gdem.conservation import energy_series, traveling_invariant, relative_drift
from gdem.analysis import symbolic_checks
from gdem.integrator import integrate_rk4
from gdem.conformal import action_integrands
from gdem.disformal import particle_factor,determinant_ratio
from gdem.covariance import coupling_from_invariants,invariants
from gdem.higher_derivatives import static_canonical_scalar_audit

ROOT=Path(__file__).resolve().parents[1]
FIG=ROOT/"results/figures"; DATA=ROOT/"results/data"; TABLE=ROOT/"results/tables"
for p in (FIG,DATA,TABLE): p.mkdir(parents=True,exist_ok=True)
plt.rcParams.update({"figure.dpi":130,"savefig.dpi":180,"font.size":9,"axes.grid":True,"grid.alpha":.25})
BASE=Coupling(Parameters(alpha=.35,beta=.45,ell_s=.7,tau_t=.8,c=1.0)); M=Particle(1.0,1.0)

def run(name,field,x0,p0,end=20,n=1201,cp=BASE,rtol=1e-10,atol=1e-12,max_step=np.inf):
    t,y=integrate(field,cp,M,x0,p0,(0,end),n,rtol,atol,max_step)
    ob=observables(t,y,field,cp,M)
    d=field.dim
    df=pd.DataFrame({"t":t,**{f"x{i}":y[:,i] for i in range(d)},**{f"p{i}":y[:,d+i] for i in range(d)},
                     "F":ob[:,0],"H":ob[:,1],"F_t":ob[:,2],"gradF_norm":ob[:,3],"p_norm":ob[:,4],"speed":ob[:,5]})
    df.to_csv(DATA/f"{name}.csv",index=False)
    return t,y,df

def save(fig,name): fig.tight_layout(); fig.savefig(FIG/name,bbox_inches="tight"); plt.close(fig)

# 1 uniform: exact inertial motion
fu=Uniform1D(1.2); tu,yu,du=run("01_uniform",fu,[0.0],[.35],20)
# 2 linear spatial q: constant F and no force
fl=Linear1D(1.2,.1); tl,yl,dl=run("02_linear",fl,[0.0],[.35],20)
# 3 spatially periodic, static
fs=Sinusoidal1D(1.2,.5,1.2); ts,ys,ds=run("03_static_sinusoidal",fs,[-1.4],[.35],35)
# 4 homogeneous temporal field
ft=Temporal1D(1.2,.55,.8); tt,yt,dt=run("04_temporal",ft,[0.0],[.35],35)
# 5 traveling wave
fw=TravelingWave1D(1.2,.55,1.1,.7); tw,yw,dw=run("05_traveling",fw,[-1.0],[.35],35)
# 6 localized Gaussian field, scan three incident momenta
fg=Gaussian1D(.8,1.0); gaussian_runs=[]
for j,p0 in enumerate((.25,.6,1.2)):
    gaussian_runs.append(run(f"06_gaussian_p{j+1}",fg,[-4.0],[p0],16))
# 7 2D periodic environment and two incident momentum directions
f2=Periodic2D(1.2,.4,1.0,1.3); two_runs=[]
for j,p0 in enumerate(([.35,.08],[.12,.4])):
    two_runs.append(run(f"07_periodic2d_{j+1}",f2,[-2.3,-2.0],p0,24))

# Effective mass maps over each key scalar profile
x=np.linspace(-5,5,801); Fsp=np.array([BASE.evaluate(fs.evaluate(np.array([z]),0))[0] for z in x])
tgrid=np.linspace(0,20,801); Ftm=np.array([BASE.evaluate(ft.evaluate(np.array([0.]),z))[0] for z in tgrid])
pd.DataFrame({"x":x,"F_static_sinusoidal":Fsp,"force_per_m0c2":-np.array([BASE.evaluate(fs.evaluate(np.array([z]),0))[1][0] for z in x])}).to_csv(DATA/"profile_maps_1d.csv",index=False)
pd.DataFrame({"t":tgrid,"F_temporal":Ftm,"F_t":np.array([BASE.evaluate(ft.evaluate(np.array([0.]),z))[2] for z in tgrid])}).to_csv(DATA/"profile_maps_temporal.csv",index=False)
fig,ax=plt.subplots(); ax.plot(x,Fsp); ax.set(xlabel="x (normalized length)",ylabel="m_eff/m0 = F",title="Static sinusoidal effective mass"); save(fig,"01_effective_mass_position.png")
fig,ax=plt.subplots(); ax.plot(tgrid,Ftm); ax.set(xlabel="t (normalized time)",ylabel="m_eff/m0 = F",title="Homogeneous time-dependent effective mass"); save(fig,"02_effective_mass_time.png")
grad=np.array([BASE.evaluate(fs.evaluate(np.array([z]),0))[1][0] for z in x]); Href=np.sqrt(ys[0,1]**2+Fsp**2) if False else None
fig,ax=plt.subplots(); ax.plot(x,-grad,label="force on slowly moving particle (−∂xF)"); ax.axhline(0,color="k",lw=.5); ax.set(xlabel="x",ylabel="normalized force per rest mass",title="Static force profile"); ax.legend(); save(fig,"03_force_position.png")
fig,ax=plt.subplots(); ax.quiver(np.linspace(-2,2,17),np.linspace(-2,2,17),np.zeros((17,17)),np.zeros((17,17)),color="0.7")
xx,yy=np.meshgrid(np.linspace(-3,3,21),np.linspace(-3,3,21)); gx=[]; gy=[]
for X,Y in zip(xx.ravel(),yy.ravel()): gx.append(BASE.evaluate(f2.evaluate(np.array([X,Y]),0))[1][0]); gy.append(BASE.evaluate(f2.evaluate(np.array([X,Y]),0))[1][1])
ax.clear(); ax.quiver(xx,yy,-np.array(gx).reshape(xx.shape),-np.array(gy).reshape(yy.shape),np.hypot(gx,gy),cmap="viridis"); ax.set(xlabel="x",ylabel="y",title="Two-dimensional force field (rest-frame limit)"); save(fig,"04_acceleration_field.png")
fig,ax=plt.subplots(); ax.plot(ys[:,0],ys[:,1],label="static sinusoidal"); ax.plot(yw[:,0],yw[:,1],label="traveling wave"); ax.set(xlabel="x",ylabel="p",title="Particle phase-space trajectories"); ax.legend(); save(fig,"05_trajectories.png")
fig,ax=plt.subplots(); ax.plot(ts,ds.H-ds.H.iloc[0]); ax.set(xlabel="t",ylabel="H(t) − H(0)",title="Energy conservation in static field"); save(fig,"06_energy_static.png")
fig,ax=plt.subplots(); ax.plot(tt,dt.p0-dt.p0.iloc[0]); ax.set(xlabel="t",ylabel="p(t) − p(0)",title="Canonical momentum conservation in homogeneous field"); save(fig,"07_momentum_temporal.png")
fig,axs=plt.subplots(2,1,sharex=True); axs[0].plot(tw,yw[:,0],label="x(t)"); axs[0].plot(tw,yw[:,1],label="p(t)"); axs[0].legend(); axs[1].plot(tw,traveling_invariant(tw,yw,fw,BASE,M)); axs[1].set_ylabel("H − vφ p"); axs[1].set_xlabel("t"); axs[0].set_title("Traveling-wave interaction and Noether invariant"); save(fig,"08_traveling_wave.png")
fig,axs=plt.subplots(1,2,figsize=(9,3.5)); xx=np.linspace(-4,4,801); FF=np.array([BASE.evaluate(fg.evaluate(np.array([z]),0))[0] for z in xx]); axs[0].plot(xx,FF); axs[0].set(xlabel="x",ylabel="F",title="Gaussian effective potential / mc²")
for (t,y,d),p0 in zip(gaussian_runs,(.25,.6,1.2)): axs[1].plot(y[:,0],y[:,1],label=f"p0={p0}")
axs[1].set(xlabel="x",ylabel="p",title="Gaussian trajectories"); axs[1].legend(); save(fig,"09_gaussian_potential.png")

# Parameter studies and exact degeneracies in coefficient products.
alpha_vals=np.logspace(-5,1,48); eps_s=alpha_vals*(1.0*1.2*.5)**2; fig,ax=plt.subplots()
for p0 in (.15,.5,1.2):
    xmax=[]
    for alpha in alpha_vals:
        cp=Coupling(Parameters(alpha=alpha,beta=0,ell_s=1,tau_t=1,c=1))
        tt0,yy0=integrate(fs,cp,M,[-1.4],[p0],(0,14),241,rtol=1e-8,atol=1e-10)
        xmax.append(np.max(np.abs(yy0[:,0])))
    ax.semilogx(eps_s,xmax,label=f"p0={p0}")
ax.set(xlabel="epsilon_s = α(ell_s k A)^2",ylabel="max |x| over fixed interval",title="Spatial coupling sensitivity"); ax.legend(); save(fig,"10_parameter_sensitivity.png")
pd.DataFrame({"alpha":alpha_vals,"epsilon_s":eps_s,"ell_s":1.0,"k":1.2,"A":.5,"note":"epsilon_s=alpha*(ell_s*k*A)^2"}).to_csv(TABLE/"parameter_grid.csv",index=False)
pd.DataFrame([
 {"varied":"alpha, ell_s","alpha":a,"ell_s":ell,"epsilon_s":a*(ell*1.2*.5)**2,"beta":0,"tau_t":1,"epsilon_t":0}
 for a,ell in [(1,.5),(.25,1),(4,.25),(0,1)]
]+[
 {"varied":"beta, tau_t","alpha":0,"ell_s":1,"epsilon_s":0,"beta":b,"tau_t":tau,"epsilon_t":b*(tau*.8*.55)**2}
 for b,tau in [(1,.4),(.25,.8),(4,.2),(0,1)]
]+[
 {"varied":"profile amplitude / wave number","alpha":.35,"ell_s":.7,"epsilon_s":.35*(.7*k*a)**2,"beta":.45,"tau_t":.8,"epsilon_t":.45*(.8*w*a)**2,"A":a,"k":k,"omega":w}
 for a,k,w in [(.25,.8,.4),(.5,1.2,.8),(.7,1.8,1.1)]
]).to_csv(TABLE/"parameter_combinations.csv",index=False)

# Gaussian barrier sensitivity to width and spatial coupling.
gscan=[]
for sigma in (.5,.75,1.0,1.5,2.0):
    for alpha in (.05,.35,1.0):
        fscan=Gaussian1D(.8,sigma); cp=Coupling(Parameters(alpha,0,.7,1,1))
        Fmax=1+alpha*.7**2*.8**2/(np.e*sigma**2)
        gscan.append({"sigma":sigma,"alpha":alpha,"ell_s":.7,"A":.8,"F_max":Fmax,"barrier_height_over_m0c2":Fmax-1,"critical_incident_p_from_infinity":np.sqrt(Fmax**2-1)})
pd.DataFrame(gscan).to_csv(TABLE/"gaussian_sensitivity.csv",index=False)
fig,ax=plt.subplots()
for alpha in (.05,.35,1.0):
    subset=[r for r in gscan if r["alpha"]==alpha]; ax.plot([r["sigma"] for r in subset],[r["barrier_height_over_m0c2"] for r in subset],marker="o",label=f"alpha={alpha}")
ax.set(xlabel="Gaussian width sigma",ylabel="(F_max − 1)",title="Gaussian barrier sensitivity to width and coupling"); ax.legend(); save(fig,"15_gaussian_sensitivity.png")
pd.DataFrame([{"experiment":"static only","identified combination":"alpha*ell_s^2","separately identifiable":False},{"experiment":"homogeneous temporal only","identified combination":"beta*tau_t^2","separately identifiable":False},{"experiment":"single traveling wave","identified combination":"alpha*(ell_s*k)^2 + beta*(tau_t*omega)^2","separately identifiable":False},{"experiment":"independent spatial and temporal profiles","identified combinations":"alpha*ell_s^2 and beta*tau_t^2","separately identifiable":True,"condition":"known ell_s,tau_t and distinct profile sensitivities"}]).to_csv(TABLE/"identifiability.csv",index=False)

# Positivity map for negative exploratory spatial coupling; no clipping is applied.
an=np.linspace(-8,2,301); bn=np.linspace(-8,2,301); AA,BB=np.meshgrid(an,bn)
ws=(.7*1.1*.55)**2; wt=(.8*.7*.55)**2; minF=np.minimum(1,1+AA*ws+BB*wt)
fig,ax=plt.subplots(); im=ax.pcolormesh(AA,BB,minF,shading="auto",cmap="coolwarm",vmin=-1,vmax=1.5); ax.contour(AA,BB,minF,levels=[0],colors="black",linewidths=1.5); fig.colorbar(im,ax=ax,label="minimum F over wave phase"); ax.set(xlabel="α",ylabel="β",title="Traveling-wave positivity map (black: F=0)"); save(fig,"13_positivity.png")
pd.DataFrame({"alpha":AA.ravel(),"beta":BB.ravel(),"minimum_F":minF.ravel(),"valid_F_positive":(minF>0).ravel()}).to_csv(TABLE/"positivity_scan.csv",index=False)

# Conservation drift and solver convergence.
fig,ax=plt.subplots()
for label,kwargs in [("moderate",dict(rtol=1e-7,atol=1e-9,max_step=.2)),("high",dict(rtol=1e-10,atol=1e-12,max_step=.1)),("very high",dict(rtol=2e-13,atol=2e-15,max_step=.05))]:
    tc,yc=integrate(fs,BASE,M,[-1.4],[.35],(0,120),1201,**kwargs); ec=energy_series(tc,yc,fs,BASE,M); ax.semilogy(tc,np.maximum(abs(relative_drift(ec)),1e-18),label=label)
ax.set(xlabel="t",ylabel="relative |energy drift|",title="Static-field conservation drift"); ax.legend(); save(fig,"11_conservation_error.png")
ref_t,ref_y=integrate(fs,BASE,M,[-1.4],[.35],(0,80),801,rtol=2e-13,atol=2e-15,max_step=.02)
errs=[]
for label,rt,at,step in [("moderate",1e-7,1e-9,.3),("high",1e-10,1e-12,.1),("very high",2e-13,2e-15,.03)]:
    tc,yc=integrate(fs,BASE,M,[-1.4],[.35],(0,80),801,rtol=rt,atol=at,max_step=step); errs.append((label,float(np.max(np.linalg.norm(yc-ref_y,axis=1)))))
fig,ax=plt.subplots(); ax.bar([e[0] for e in errs],[e[1] for e in errs]); ax.set_yscale("log"); ax.set(ylabel="max state error vs tighter reference",title="DOP853 convergence comparison"); save(fig,"12_convergence.png")
pd.DataFrame(errs,columns=["setting","max_state_error_vs_reference"]).to_csv(TABLE/"convergence.csv",index=False)

# Vary solver tolerance, maximum step, total duration, and coupling independently.
crows=[]
def conservation_run(label, xval, alpha=.35, duration=30, rtol=1e-10, maxstep=np.inf):
    cp=Coupling(Parameters(alpha,0,.7,1,1)); t0,y0=integrate(fs,cp,M,[-1.4],[.35],(0,duration),601,rtol=rtol,atol=max(1e-14,rtol*1e-2),max_step=maxstep)
    ee=energy_series(t0,y0,fs,cp,M); crows.append({"study":label,"x":xval,"max_relative_energy_drift":float(np.max(abs(ee-ee[0]))/abs(ee[0]))})
for rt in (1e-5,1e-8,1e-11,1e-13): conservation_run("rtol",rt,rtol=rt)
for st in (.5,.25,.1,.05): conservation_run("max_step",st,maxstep=st)
for dur in (10,20,40,80): conservation_run("duration",dur,duration=dur,maxstep=.1)
for alpha in (0,.1,.35,1,5): conservation_run("alpha",alpha,alpha=alpha,maxstep=.1)
pd.DataFrame(crows).to_csv(TABLE/"conservation_sweeps.csv",index=False)
fig,axs=plt.subplots(2,2,figsize=(9,6))
for ax,label,xlab in zip(axs.ravel(),("rtol","max_step","duration","alpha"),("relative tolerance","maximum step","total time","alpha")):
    rows=[r for r in crows if r["study"]==label]; ax.loglog([r["x"] for r in rows],[max(r["max_relative_energy_drift"],1e-18) for r in rows],marker="o"); ax.set(xlabel=xlab,ylabel="maximum relative energy drift",title=label)
save(fig,"16_conservation_sweeps.png")

# Independent DOP853 versus fixed-step RK4 implementation cross-check.
td,yd=integrate(fs,BASE,M,[-1.1],[.3],(0,8),801,rtol=1e-12,atol=1e-14)
tr,yr=integrate_rk4(fs,BASE,M,[-1.1],[.3],(0,8),.01)
rkerr=float(np.max(np.linalg.norm(yr[::10]-yd[::10],axis=1)))
pd.DataFrame([{"comparison":"DOP853 vs fixed-step RK4","duration":8,"rk4_step":.01,"max_state_difference":rkerr}]).to_csv(TABLE/"integrator_crosscheck.csv",index=False)

# 2D maps and path overlays
fig,axs=plt.subplots(1,2,figsize=(9,4)); grid=np.linspace(-3,3,121); X,Y=np.meshgrid(grid,grid); FM=np.empty_like(X); GX=np.empty_like(X); GY=np.empty_like(X)
for index in np.ndindex(X.shape):
    Fv,g,_=BASE.evaluate(f2.evaluate(np.array([X[index],Y[index]]),0)); FM[index]=Fv; GX[index]=g[0]; GY[index]=g[1]
pd.DataFrame({"x":X.ravel(),"y":Y.ravel(),"F":FM.ravel(),"force_x":-GX.ravel(),"force_y":-GY.ravel()}).to_csv(DATA/"periodic2d_field_map.csv",index=False)
im=axs[0].pcolormesh(X,Y,FM,shading="auto",cmap="viridis"); fig.colorbar(im,ax=axs[0],label="F"); axs[0].set(title="F(x,y)",xlabel="x",ylabel="y")
axs[1].streamplot(grid,grid,-GX,-GY,density=1.1,color=FM,cmap="viridis");
for t2,y2,_ in two_runs: axs[1].plot(y2[:,0],y2[:,1],lw=1.2)
axs[1].set(xlabel="x",ylabel="y",title="Force streamlines and trajectories"); save(fig,"14_two_dimensional.png")

# Time-dependent external work relation and experiment summary CSVs
work=(dt.H.iloc[-1]-dt.H.iloc[0]); numerical=simpson(np.array([BASE.evaluate(ft.evaluate(np.array([0.]),z))[2] for z in tt])*np.array([M.m0**2*BASE.evaluate(ft.evaluate(np.array([0.]),z))[0]/H for z,H in zip(tt,dt.H)]),x=tt)
pd.DataFrame([
 {"case":"uniform","max_abs_p_drift":float(np.max(abs(du.p0-du.p0.iloc[0]))),"energy_drift":float(du.H.iloc[-1]-du.H.iloc[0])},
 {"case":"linear spatial gradient","F_range":float(dl.F.max()-dl.F.min()),"max_abs_p_drift":float(np.max(abs(dl.p0-dl.p0.iloc[0])))},
 {"case":"static sinusoidal","relative_energy_drift":float(np.max(abs(ds.H-ds.H.iloc[0]))/abs(ds.H.iloc[0]))},
 {"case":"temporal homogeneous","max_abs_p_drift":float(np.max(abs(dt.p0-dt.p0.iloc[0]))),"energy_change":float(work),"integrated Hamiltonian work":float(numerical)},
 {"case":"traveling wave","max_abs_H_minus_vphi_p_drift":float(np.max(abs(relative_drift(traveling_invariant(tw,yw,fw,BASE,M)))))},
 {"case":"Gaussian low-energy","initial p":.25,"final p":float(gaussian_runs[0][1][-1,1]),"reflected":bool(gaussian_runs[0][1][-1,1]<0)},
 {"case":"Gaussian higher-energy","initial p":.6,"final p":float(gaussian_runs[1][1][-1,1]),"transmitted":bool(gaussian_runs[1][1][-1,1]>0)}
]).to_csv(TABLE/"experiment_summary.csv",index=False)

# deterministic randomized property cases; test reports are output for audit
rng=np.random.default_rng(20261222); records=[]
for i in range(100):
    A=rng.uniform(.01,.7); k=rng.uniform(.2,2.0); alpha=rng.uniform(0,1); beta=rng.uniform(0,1); ell=rng.uniform(.1,1.5); tau=rng.uniform(.1,1.5); w=rng.uniform(.1,1.5)
    field=TravelingWave1D(1+A,A,k,w); cp=Coupling(Parameters(alpha,beta,ell,tau,1)); z=rng.uniform(-5,5); tr=rng.uniform(0,5); Fv,g,Ft=cp.evaluate(field.evaluate(np.array([z]),tr))
    good=bool(np.isfinite(Fv) and Fv>0 and np.all(np.isfinite(g)) and np.isfinite(Ft))
    integration="not_run"
    if good and i<20:
        try:
            tx,yx=integrate(field,cp,M,[z],[.2],(0,1),51,rtol=1e-8,atol=1e-10)
            integration=bool(np.all(np.isfinite(yx)))
        except Exception as exc:
            integration=f"FAILED: {type(exc).__name__}: {exc}"
    records.append({"case":i,"A":A,"k":k,"omega":w,"alpha":alpha,"beta":beta,"ell_s":ell,"tau_t":tau,"F":Fv,"finite_positive":good,"integration":integration})
pd.DataFrame(records).to_csv(DATA/"randomized_properties.csv",index=False)
checks=symbolic_checks(); (TABLE/"symbolic_checks.json").write_text(json.dumps({k:str(v) for k,v in checks.items()},indent=2),encoding="utf-8")
# Exact action-level conformal equivalence and a directional disformal contrast.
gM=np.diag([-1.,1.,1.,1.]); conf_rows=[]
for Fi,v in ((1.0,0.0),(1.2,.3),(2.5,.8)):
    gam=1/np.sqrt(1-v*v); tangent=np.array([gam,gam*v,.1,0.])
    original,metric_action=action_integrands(gM,tangent,Fi,m0=1.3,c=1)
    conf_rows.append({"F":Fi,"speed_x":v,"action_original":original,"action_effective_metric":metric_action,"absolute_difference":abs(original-metric_action)})
pd.DataFrame(conf_rows).to_csv(TABLE/"conformal_equivalence.csv",index=False)
phi_grad=np.array([0.,1.,0.,0.]); C,D=1.5,.2; speed_grid=np.linspace(0,.9,61); dis_rows=[]
for v in speed_grid:
    gam=1/np.sqrt(1-v*v); tangent=np.array([gam,gam*v,0,0])
    dis_rows.append({"particle_speed":v,"disformal_factor":particle_factor(gM,tangent,phi_grad,C,D),"GDEM_scalar_factor_example":1.3,"determinant_ratio":determinant_ratio(C,D,gM,phi_grad)})
pd.DataFrame(dis_rows).to_csv(DATA/"disformal_directional_comparison.csv",index=False)
fig,ax=plt.subplots(); ax.plot(speed_grid,[r["disformal_factor"] for r in dis_rows],label="disformal line-element factor"); ax.axhline(1.3,color="tab:red",ls="--",label="GDEM F (velocity independent)"); ax.set(xlabel="particle speed / c",ylabel="worldline factor",title="Disformal versus GDEM particle coupling"); ax.legend(); save(fig,"17_disformal_comparison.png")
# A change in environment rest velocity at fixed lab-frame q-gradient is physical;
# boosting q-gradient and u together leaves the invariants unchanged (tested above).
vels=np.linspace(-.9,.9,73); qcov=np.array([.2,.7,0.,0.]); vel_rows=[]
vp=Parameters(alpha=.35,beta=.45,ell_s=.7,tau_t=.8,c=1)
for v in vels:
    gam=1/np.sqrt(1-v*v); u=np.array([gam,gam*v,0.,0.]); Fv=coupling_from_invariants(qcov,u,vp)
    gs,gt=invariants(qcov,u)
    vel_rows.append({"environment_speed_over_c":v,"G_s":gs,"G_t":gt,"F":Fv})
pd.DataFrame(vel_rows).to_csv(DATA/"four_velocity_sensitivity.csv",index=False)
fig,ax=plt.subplots(); ax.plot(vels,[r["F"] for r in vel_rows]); ax.set(xlabel="environment speed / c in fixed lab frame",ylabel="F",title="Sensitivity to relative environmental four-velocity"); save(fig,"18_four_velocity_sensitivity.png")
hd=static_canonical_scalar_audit(); (TABLE/"higher_derivative_order.json").write_text(json.dumps({k:str(v) for k,v in hd.items()},indent=2),encoding="utf-8")
print(f"Wrote {len(list(FIG.glob('*.png')))} figures, {len(list(DATA.glob('*.csv')))} data CSVs, {len(list(TABLE.glob('*.csv')))} tables")
print("convergence",errs,"temporal work",work,numerical,"random failures",sum(not r['finite_positive'] for r in records))
