"""Radial Lagrangian weak equations, exact Q[x] polynomial coefficients."""
from sympy.polys.rings import ring
from sympy import Rational as Q, QQ, Matrix, zeros, binomial, factorial, catalan
from functools import lru_cache
import json,sys
R,x=ring('x',QQ)
L=Q(8,13)
g=1-x*x
M=int(sys.argv[1]) if len(sys.argv)>1 else 6
U=[R.one,2*x]
for i in range(2*M+1):
    U.append(2*x*U[-1]-U[-2])
def avg(p):
    return sum(Q(a)*catalan(i//2)/4**(i//2) for (i,),a in p.items() if i%2==0)
class S:
    def __init__(self,c):
        self.c=c if isinstance(c,list) else [R(c)]+[R.zero]*n
    def __add__(self,b): return S([p+q for p,q in zip(self.c,series(b).c)])
    __radd__=__add__
    def __neg__(self): return S([-p for p in self.c])
    def __sub__(self,b): return self+-series(b)
    def __rsub__(self,b): return -self+b
    def __mul__(self,b):
        b=series(b)
        return S([sum(self.c[j]*b.c[i-j] for j in range(i+1)) for i in range(n+1)])
    __rmul__=__mul__
    def pow(self,p):
        assert self.c[0]==1
        return expand(self-1,lambda i:binomial(p,i))
    def dx(self): return S([a.diff(x) for a in self.c])
    def dt(self): return S([i*a for i,a in enumerate(self.c)])
def series(b): return b if isinstance(b,S) else S(b)
def expand(z,f):
    t=S(0)
    for i in reversed(range(n+1)): t=t*z+f(i)
    return t
def exp(z): return expand(z,lambda i:1/factorial(i))
def eqs():
    z,a,T,d,b=[S([sum(R(v)*(U[2*i].diff(x) if r==4 else U[2*i])
                  for i,v in enumerate(t[r,:])) for t in terms]) for r in range(5)]
    N=1+a
    j=1+d
    X=z.dx()
    Y=T.dx()
    A=a.dx()
    B=b.dx()
    w=S(g)
    h=S(x)-w*X
    e=z.dt()+h*b
    iN=N.pow(-1)
    vol=exp(3*z)
    G=vol*iN
    P=G*(-6*e+2*w*B)
    grav=L*G*(-3*e*e+2*e*w*B)
    cur=exp(z)*(3*N+w*(2*A*X+N*X*X))
    sc=vol*(iN-3*N)*Q(1,2)
    den=(5*N*N+1)*Q(1,6)
    q2=(N*den).pow(-2)*Q(1,9)
    k=exp(-2*z)*w
    f=Q(9,16)*k*q2
    F=1+f*A*A
    FN=(F-1)*(-2*iN-Q(10,3)*N*den.pow(-1))
    E=(F*F+L*k*Y*Y).pow(Q(1,2))
    c=j*N*E.pow(-1)
    Z=3*grav+cur+3*sc+c*(2*F*(F-1)+L*k*Y*Y)-n*L*P
    Zd=2*exp(z)*w*(A+N*X)-L*w*b*P
    H=-grav*iN+exp(z)*(3+w*X*X)-vol*(iN*iN+3)*Q(1,2)-j*E-c*F*FN
    Hd=2*exp(z)*w*X-2*c*F*f*A
    Td=-j*w*b-c*k*Y
    J=1+L*T.dt()-L*w*b*Y-N*E
    # Energy after subtracting the dust drift. T is cyclic in its mean.
    energy=L*P*z.dt()-grav-cur-sc+j*(L*w*b*Y+N*E-1)
    pairs=[(Z,Zd),(H,Hd),(-n*j,Td),(J,S(0)),(P*h-j*w*Y,2*w*G*e)]
    def project(i):
        Y=U[2*i]
        return Matrix([avg(p.c[n]*test+q.c[n]*test.diff(x))
                       for r,(p,q) in enumerate(pairs)
                       for test in [Y.diff(x) if r==4 else Y]])
    return project,P.c[n],avg(energy.c[n])
def block(i):
    s=4*i*(i+1)
    return Matrix([[2*s-6+6*n*n*L,2*s-3,0,0,2*s*n*L],
                   [2*s-3,1-Q(s,8),0,-1,0],
                   [0,0,-s,-n,-s],
                   [0,-1,n*L,0,0],
                   [-2*s*n,0,-s,0,-2*s]])
terms=[zeros(5,M+1)]
data=[]
for n in range(1,M+1):
    terms.append(zeros(5,M+1))
    if n==1:
        terms[1][:,1]=Matrix([1,Q(-10,13),Q(-5,4),13,Q(-3,8)])
    else:
        source,_,_=eqs()
        for i in range(n+1):
            rows=[0,1,3] if not i else list(range(5))
            cols=[0,1,2] if not i else rows
            sol=-block(i).extract(rows,cols).inv()*source(i).extract(rows,[0])
            for k,v in zip(cols,sol): terms[n][k,i]=v
    check,P,energy=eqs()
    for i in range(n+2):
        assert check(i)==zeros(5,1),(n,i,check(i))
    assert energy==0 and terms[n][3,0]==0
    p=[avg(P*U[2*i]) for i in range(n+1)]
    data.append([list(terms[n][r,:n+1]) for r in range(5)]+[p])
    print(n,'mean z, lapse, max abs scaled entry',*[float(a) for a in
          (terms[n][0,0],terms[n][1,0],max(map(abs,list(terms[n])+p)))],flush=True)
with open('radial.json','w') as file: json.dump(data,file,default=str,indent=1)
