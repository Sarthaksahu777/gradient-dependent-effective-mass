"""Exact reductions and targeted counterexamples. Run with assertions enabled."""
import csv
import sys
from pathlib import Path
import numpy as np
import sympy as sp
import mpmath as mp
from scipy.linalg import expm, norm

if not __debug__:
    raise RuntimeError("Enable assertions")
out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
if any(out.iterdir()): raise FileExistsError(out)
C,R,D,A,B,L,r,c,u,w,z = sp.symbols("C R D A B L r c u w z",nonzero=True)
r=sp.Symbol('r')
G = (C+R)/2
H = 2*C*R*L/(C+R)
d = C*(L-3)
V = -C/2 + R*C**2*A*L/D**2
tr = -4*R*C**2*B/D**2
lam = 2*(C+R)*C/D**2
gamma = (C+R)/R
assert sp.factor(4*V/H-lam*A+gamma/L)==0
assert sp.factor(tr/H+lam*B/L)==0
# Quadrupole threshold from the original lapse coefficient, then the shifted law.
curvature=sp.Symbol("curvature")
threshold=sp.solve(V.subs(L,8),A)[0]
assert sp.factor(threshold-D**2/(16*R*C))==0
shift=V+R*C**2*curvature/(2*D**2)
assert sp.factor(4*shift/H-lam*A+(gamma-lam*curvature/2)/L)==0
assert sp.factor(2*d**2/(2*G*(L-3)*H)-(gamma-1)*(1-3/L))==0
# Generator in (X,P,Y,U,T,Y''). Compare against Euler determinant.
M=sp.Matrix([[0,1,c,0,0,0],[1,0,0,0,0,0],[0,0,0,0,1,0],
             [0,c,1+c*c,0,0,0],[0,0,0,0,0,1],[0,0,0,1/w,-u/w,0]])
f=(z-1)*(w*z*z+u*z-1)-c*c*z
assert sp.factor(w*M.charpoly(r).as_expr()-f.subs(z,r*r))==0
N=M[:4,:4]
N[2,3]=1/u
assert sp.factor(u*N.charpoly(r).as_expr()-f.subs({z:r*r,w:0}))==0
k,h,b=sp.symbols('k h b', positive=True)
assert sp.simplify(sp.limit(f.subs({w:b/k**2,z:k**2*h})/k**4,k,sp.oo)-h**2*(b*h+u))==0
assert sp.simplify(sp.limit(f.subs({w:b/k**2,u:-gamma/k**2,z:k*h})/k,k,sp.oo)-h*(b*h*h-1-c*c))==0
print("Exact coefficient, generator, spatial and two high-frequency identities passed.")
# C=R=1, D=3. Input a0=lambda*A, b=-lambda*B.
rows=[]
def add(test,ell,param,val,reference):
    rows.append([test,ell,float(param),float(val),float(reference)])
def abscissa(L,a0,b):
    # Independent cubic obtained directly from dimensional Hamiltonian coefficients.
    L=mp.mpf(L)
    H=L
    J=L-3
    V=-mp.mpf('.5')+a0*L/4
    tr=b
    roots=mp.polyroots([tr,4*V-tr,-4*V-H-J,H],maxsteps=300,extraprec=250)
    return max(mp.re(mp.sqrt(x)) for x in roots)
mp.mp.dps=75
for a0,b,power,ref in [(1,-1,1,1),(0,1,.5,2**.25),(0,-1,.5,2**(-.25))]:
    for l in (10,100,1000,10000):
        L=l*(l+2)
        value=abscissa(L,a0,b)/mp.sqrt(L)**power
        add(f"uv_{a0}_{b}",l,mp.sqrt(L),value,ref)
    assert abs(value-ref)<.001
for a0,power,ref in [(mp.mpf('0.125'),.5,1),(mp.mpf('.25'),.25,13**.25)]:
    for n in (4,6,8,10):
        b=mp.mpf(10)**(-n)
        value=abscissa(8,a0,b)*b**power
        add(f"low_{a0}",2,b,value,ref)
    assert abs(value-ref)<.001

def test_limit(l,a0,sign):
    L=l*(l+2)
    c=np.sqrt(1-3/L)
    u=a0-2/L
    M=np.array([[0,1,c,0],[1,0,0,0],[0,0,0,1/u],[0,c,1+c*c,0.]])
    e=np.eye(4)[2]
    q=M[2]
    prev=None
    for n in (2,3,4,5,6):
        b=sign*10.**(-n)
        om=np.sqrt(u*L/b)
        # Original velocity T and acceleration/omega, without the proof's shift.
        F=np.zeros((6,6))
        F[:4,:4]=M-np.outer(e,q)
        F[2,4]=1
        F[4,5]=om
        F[5,:4]=om*q
        F[5,4]=-om
        graph=q.copy()
        for _ in range(40):
            S=M+np.outer(e,graph-q)
            graph=q-graph@S@S/om**2
        S=M+np.outer(e,graph-q)
        lift=np.vstack((np.eye(4),graph,graph@S/om))
        assert norm(F@lift-lift@S)<1e-8
        t=.45
        flow=expm(t*F)
        assert norm(flow,2)<100
        assert norm(flow@lift-lift@expm(t*S))<2e-8
        prepared=norm(expm(t*S)-expm(t*M),2)*om**2
        impulse=expm(np.pi*F/(2*om))[:,4]
        raw=abs(impulse[2])*om
        add(f"slow_{a0}",l,abs(b),prepared,norm(flow,2))
        add(f"pulse_{a0}",l,abs(b),raw,1)
        assert 0<prepared<100 and raw<2
        if n==6:
            assert abs(raw-1)<.001 and abs(prepared/prev-1)<.002
        prev=prepared
for l in (2,10,100):
    test_limit(l,.75,1)
    test_limit(l,-.75,-1)
# A regular spatial branch with u=0 at l=2 has z=1/(1+c^2).
assert sp.factor(f.subs({w:0,u:0,z:1/(1+c*c)}))==0
with (out/'checks.csv').open('w',newline='') as stream:
    writer=csv.writer(stream,lineterminator='\n')
    writer.writerow(['test','ell','scale','scaled_value','reference_or_flow_norm'])
    writer.writerows(rows)
print(len(rows),"diagnostics passed. Final values by series:")
last={}
for row in rows:
    key=(row[0],row[1] if row[0].startswith(('pulse','slow')) else None)
    last[key]=row
for row in last.values():
    print(row)
