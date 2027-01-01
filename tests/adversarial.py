"""Independent checks using the oscillator frequency as input, without graph iteration."""
import sympy as s
import numpy as np
from scipy.linalg import expm, norm

if not __debug__:
    raise RuntimeError("Enable assertions")
# Invert the graph equations. O is Omega squared and j is g4.
c,O,j,z=s.symbols("c O j z", nonzero=True)
i=-c*j/(1+O)
D=c*i+(1+c**2)*j
w=1/(O*j)
u=(O-D)*w
S=s.Matrix([[0,1,c,0],[1,0,0,0],[i,0,0,j],[0,c,1+c**2,0]])
g=s.Matrix([[i,0,0,j]])
e=s.eye(4)[:,2]
A=s.Matrix([[0,1,c,0,0,0],[1,0,0,0,0,0],[0,0,0,0,1,0],
            [0,c,1+c**2,0,0,0],[0,0,0,0,0,1],[0,0,0,1/w,-u/w,0]])
X=s.eye(6)[:4,:]
d=s.eye(6)[4,:]-g*X
dp=d*A
def zero(M):
    assert all(s.factor(x)==0 for x in M)
zero(dp*A+O*d)
zero(g+w/u*g*S*S-s.Matrix([[0,0,0,1/u]]))
zero(X*A-S*X-e*d)
# Multiply the candidate projected coordinate by OI+S^2 to avoid symbolic inverses.
W=(O*s.eye(4)+S*S)*X+S*e*d+e*dp
zero(W*A-S*W)
rate=s.Symbol("rate")
assert s.factor(w*A.charpoly(rate).as_expr()-w*(rate**2+O)*S.charpoly(rate).as_expr())==0
print("Exact inverse graph, oscillator, projector and characteristic factorization passed.")
# Leading exponential matrix spectra and nullity, without sorting finite roots.
for a,b in [(1,-1),(-1,1),(1,1),(-1,-1)]:
    N=s.zeros(6)
    N[4,5]=1
    N[5,3]=s.Rational(1,b)
    N[5,4]=-s.Rational(a,b)
    assert N.rank()==2
    assert s.factor(N.charpoly(rate).as_expr()-rate**4*(rate**2+s.Rational(a,b)))==0
for b in (-1,1):
    N=s.zeros(6)
    N[2,4],N[3,1],N[3,2],N[4,5],N[5,3]=1,c,1+c*c,1,s.Rational(1,b)
    assert N.rank()==4
    assert s.factor(N.charpoly(rate).as_expr()-rate**2*(rate**4-(1+c*c)/b))==0
print("Leading matrices passed for both signs.")
# Raw acceleration counterexample using data with unit T and all other entries zero.
for sign in (1,-1):
    L=8
    k=L**.5
    u=sign*.75-2/L
    for n in (4,6,8):
        b=sign*10.**(-n)
        om=(L*u/b)**.5
        F=np.array(A[:5,:].subs(c,np.sqrt(1-3/L)).tolist()+[[0]*6],dtype=float)
        F[5,:]=[0,0,0,L/b,-om**2,0]
        y=expm(np.pi*F/(2*om))[:,4]
        ratio=abs(y[5])/om
        assert abs(ratio-1)<.0001
        print("b=%g raw acceleration/k=%.7g normalized by omega=%.9f"%(b,abs(y[5])/k,ratio))
# Stationary curvature example and reversed-sign tuned root.
assert s.Rational(1,8)-(2-s.Rational(4,9)*6/2)/8>0
for b in (-1e-8,1e-8):
    z=np.roots([b,-b,-13,8])
    ref=13**.25/(np.sqrt(2) if b<0 else 1)
    assert abs(max(np.sqrt(z.astype(complex)).real)*abs(b)**.25-ref)<.0002
print("Generalized curvature and both tuned signs passed.")
