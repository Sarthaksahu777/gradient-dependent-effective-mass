"""Nonautonomous flat modes in scalar time. Initial a=N=M=kappa=mu=m=rho_star=1."""
from functools import lru_cache
import json
from pathlib import Path
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

J = np.kron(np.eye(3), [[0,1],[-1,0]])


@lru_cache(None)
def functions():
    u, P, q, p, theta, j, A, B, k = sp.symbols("u P q p theta j A B k")
    variables = (u, P, q, p, theta, j)
    N = (2*sp.exp(q)-5)**(-sp.Rational(1,2))
    G = sp.exp(3*u)
    s = k**2/sp.exp(2*u)
    Fb = 1+p**2/(4*j**2*B)
    energy = -N*P**2/(12*G)+G*(3*N/2-1/(2*N))+j*N-N*p**2/(4*j*B)
    hessian = sp.hessian(energy, variables)
    shear = sp.Matrix([P,-sp.Rational(1,3),p,0,j,0])
    hessian += 3*N/(2*G)*shear*shear.T
    hessian[0,0] -= 2*s*G*N
    hessian[0,2] -= 2*s*G*N.diff(q)
    hessian[2,0] = hessian[0,2]
    hessian[2,2] += 2*s*j*N*A
    hessian[4,4] += s*j*N/Fb
    def numeric(expr):
        return sp.lambdify((*variables,A,B,k),expr,"numpy",cse=True)
    return numeric(sp.Matrix([energy.diff(x) for x in variables])), numeric(hessian), numeric([energy,N,Fb])


def integrate(A,B,k,H=1.,method="DOP853",tol=1e-10, max_step=.00025):
    grad, hessian, diagnostics = functions()
    def derivative(t,state):
        args = (*state[:6],A,B,k)
        flow = J @ hessian(*args)
        return np.r_[J @ grad(*args).ravel(), (flow @ state[6:].reshape(6,6)).ravel()]
    initial = np.r_[0.,-6*H,np.log(3.),0.,0.,1.,np.eye(6).ravel()]
    sol = solve_ivp(derivative,(0,.22),initial,method=method,rtol=tol,atol=tol*1e-2,
                    max_step=max_step,t_eval=np.linspace(0,.22,501))
    if not sol.success:
        print(A,B,k,H,sol.t[-1],sol.y[:6,-1], diagnostics(*sol.y[:6,-1],A,B,k))
    assert sol.success, sol.message
    bg = sol.y[:6].T
    matrices = sol.y[6:].T.reshape(-1,6,6)
    E,N,F = np.array([diagnostics(*y,A,B,k) for y in bg]).T
    assert min(N)>0 and min(F)>0 and max(bg[:,1])<0
    error = np.max(abs(matrices.transpose(0,2,1) @ J @ matrices-J))
    print(A,B,k,H,error,np.ptp(E))
    assert error < 1e-6 and np.ptp(E)<1e-7
    # Unit initial clock-coordinate perturbation, in the fixed canonical basis.
    signal = matrices[:,:,2]
    info = dict(A=A,B=B,k=k,H=H,energy_drift=float(np.ptp(E)),symplectic=float(error),
        a_end=float(np.exp(bg[-1,0])),N_end=float(N[-1]),min_F=float(min(F)),
        gain=float(np.linalg.norm(matrices[-1],2)), final=signal[-1].tolist(),
        q_crossings=int(np.count_nonzero(np.diff(np.sign(signal[:,2])))))
    return info, np.column_stack([sol.t,bg,N,F,signal]), matrices


def clock_event():
    # Use proper time on the fixed-energy surface H = -1.
    grad, _, diagnostics = functions()
    def rhs(t,state):
        args = (*state,0,.1,1)
        return np.r_[J @ grad(*args).ravel(),1]/diagnostics(*args)[1]
    def event(t,state):
        return 2*np.exp(state[2])-5-.15**2
    event.terminal = True
    initial = [0.,-6.,np.log(3.),0.,0.,1.,0.]
    sol = solve_ivp(lambda t,x: rhs(t,x[:6]),(0,1),initial,events=event,
                    method="DOP853",rtol=1e-10,atol=1e-12,max_step=.001)
    assert sol.status==1
    return dict(proper=float(sol.t[-1]),clock=float(sol.y[-1,-1]),inverse_lapse=.15)


def run(folder):
    folder = Path(folder)
    fig,axes=plt.subplots(1,2,figsize=(6.6,3),layout="constrained")
    records=[]
    (folder/"clock-event.json").write_text(json.dumps(clock_event()))
    for index,case in enumerate([(-.2,.1,16),(.2,.1,16),(.2,-.1,16),(-.2,.1,16,1.01),(-.2,.1,4)]):
        info,data,matrices=integrate(*case)
        _,_,reference=integrate(*case,method="RK45",tol=2e-11)
        err=np.max(abs(matrices-reference)/(1+abs(reference)))
        assert err<1e-6
        info["crosscheck"]=float(err)
        records.append(info)
        np.savetxt(folder/f"expansion-{index}.csv",data,delimiter=",",comments="",
                   header="t,u,P,q,p,ell,j,N,F,zeta,dP,dq,dp,theta,dj")
        np.save(folder/f"transfer-{index}.npy",matrices)
        if index<3:
            label=rf"$({case[0]},{case[1]})$"
            for ax,col in zip(axes,[11,9]):
                ax.plot(data[:,0],data[:,col],label=label,color=["#22577a","#b16623","#007f69"][index])
    for ax,title in zip(axes,[r"$\delta q$",r"$\zeta$"]):
        ax.set(xlabel=r"$t\sqrt{\kappa}$",ylabel=title)
        ax.set_yscale("symlog",linthresh=1.)
        ax.grid(alpha=.2)
    axes[0].legend(fontsize=7,frameon=False)
    (folder/"figures").mkdir(exist_ok=True)
    fig.savefig(folder/"figures/expansion.pdf",metadata={"CreationDate":None})
    plt.close(fig)
    (folder/"expansion.json").write_text(json.dumps(records,indent=2))


if __name__ == "__main__":
    run("verification/run")
