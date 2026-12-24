"""Cross-check archived matrix modes, formal series, joint Hessian and clock end."""
from pathlib import Path
import csv
import json
import numpy as np
import sympy as s
from scipy.integrate import solve_ivp
from expanding import functions,J
from static_check import roots,out,mp


def response():
    mp.mp.dps=60
    for A,B,t,v,file in [(0,0,0,-.5,"09_baseline_comparison"),(.1,.01,-mp.mpf(1)/225,-mp.mpf(37)/90,"05_mode_spectrum")]:
        with (out/(file+".csv")).open() as stream:
            rates=[complex(*map(float,row[10:12] if B else row[6:8])) for row in list(csv.reader(stream))[1:]
                   if list(map(float,row[:5]))==[1,1,A,B,2]]
        for z in roots(t,v):
            w=complex(mp.sqrt(z))
            assert max(min(abs(a-u) for a in rates) for u in [w,-w])<1e-12
            def vector(y):
                Z=.5/(y*y-1)
                P=10*(y*Z+.8/y)
                return np.array([1,y*float(t)/2,Z,P,1/y,(.8*P-10.4/y)/y])
            V=vector(w)
            a,p,Z,P,T,d=V
            residual=w*p+2*float(v)*a-13*Z+d
            assert abs(residual)<1e-11
            assert abs(vector(-w)@J@V-w*(float(t)+8/w**4+5/(w*w-1)**2))<1e-10
        print(file,"matrix roots, eigenvectors and pairing passed")


def zonal():
    terms=json.loads((out/"exact-zonal.json").read_text())
    a=np.array([[[float(s.Rational(x)) for x in row] for row in mat] for mat in terms])
    a[:,[1,2],:]*=np.sqrt(8/13)
    trial=json.loads((out/"zonal.json").read_text())
    b=np.array(trial["coefficients"])
    b[:,2,0]=trial["mean_potential"]
    err=np.max(abs(b-a[1:4,:,:4]))
    print("cubic floating against rational",err)
    assert err<2e-5


def schur():
    y,b,v,w,r=s.symbols("y b v w r",real=True)
    F=1+b*y*y
    L=-F*s.sqrt(1-v*v-w*w-r*r)
    H=s.hessian(L,(y,v,w,r)).subs({w:0,r:0})
    S=H[0,0]-H[0,1]**2/H[1,1]
    assert s.simplify(S+s.sqrt(1-v*v)*(2*b+4*b*b*y*y*v*v/F))==0
    assert S.subs({b:-s.Rational(1,2),y:1,v:s.sqrt(2)/2}).simplify()==0
    print("current Schur and cancellation passed")


def clock():
    grad,_,diag=functions()
    def flow(t,x):
        return J@grad(*x,0,.1,1).ravel()
    for method,tol in [("DOP853",1e-10),("RK45",2e-11)]:
        sol=solve_ivp(flow,(0,.5),[0,-6,np.log(3),0,0,1],method=method,
                      rtol=tol,atol=tol/100,max_step=.00025)
        print(method,sol.message,sol.t[-1],"inverse lapse",1/diag(*sol.y[:,-1],0,.1,1)[1])
        assert sol.t[-1]>.25118


if __name__=="__main__":
    assert __debug__
    response()
    zonal()
    schur()
    clock()
