"""Exact zonal coefficients. P and theta are lambda times rational series."""
import sympy as sp
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
from pathlib import Path
import json
R,x,h=ring("x,h",QQ)
q=sp.Rational
L=q(8,13)
D=4
modes=range(D+1)
def trim(a):
    return R.from_dict({k:v for k,v in a.items() if k[1]<2})
class Jet:
    def __init__(self,a):
        self.c=a if isinstance(a,list) else [R(a)]+[R.zero]*D
    def __add__(self,b):
        return Jet([a+c for a,c in zip(self.c,jet(b).c)])
    __radd__=__add__
    def __neg__(self): return self*(-1)
    def __sub__(self,b): return self+-jet(b)
    def __rsub__(self,b): return -self+b
    def __mul__(self,b):
        b=jet(b)
        return Jet([trim(sum(self.c[j]*b.c[i-j] for j in range(i+1))) for i in modes])
    __rmul__=__mul__
    def map(self,f): return Jet([f(c) for c in self.c])
    def diff(self): return self.map(lambda p:p.diff(x))
    def power(self,p):
        assert self.c[0].get((0,0),0)==1
        return series(self-1,lambda i:sp.binomial(p,i))
def jet(a): return a if isinstance(a,Jet) else Jet(a)
def series(a,f):
    result=Jet(0)
    for i in reversed(range(D+2)):
        result=result*a+f(i)
    return result
def exp(a): return series(a,lambda i:1/sp.factorial(i))
def shear(p):
    # invert the odd polynomial momentum constraint from highest power
    v=R.zero
    while p:
        i,j=max(p)
        assert i%2
        term=-p[i,j]*x**(i-1)*h**j/(2*(i+4))
        v+=term
        p=p-2*((1-x*x)*term.diff(x)-5*x*term)
    return (1-x*x)*v
def mean(p,j):
    return sum(sp.Rational(v)*sp.catalan(i//2)/4**(i//2) for (i,k),v in p.items() if k==j and i%2==0)
U=[R.one,2*x]
for i in range(2*D-1): U.append(2*x*U[-1]-U[-2])
def energy(terms,row=-1,mode=0):
    def field(r):
        return Jet([sum(R(v)*U[2*i] for i,v in enumerate(t[r,:])) for t in terms]
                   +[R.zero]*(D+1-len(terms)))+Jet(h*U[2*mode] if r==row else 0)
    z,P,T,d,a=map(field,range(5))
    n=a+1
    w=(P.diff()*q(-1,3)+P*z.diff()+(1+d)*T.diff()).map(shear)
    g=Jet(1-x*x)
    slope=(n*(5*n*n+1)*q(1,6)).power(-1)*q(-1,3)
    grad=exp(-2*z)*g
    F=1+grad*slope*slope*a.diff()*a.diff()*q(9,16)
    return (n*exp(-3*z)*(3*w*w-P*P*q(1,12))*L
            -exp(z)*(3*n+g*(2*a.diff()*z.diff()+n*z.diff()*z.diff()))
            +exp(3*z)*(n*q(3,2)-n.power(-1)*q(1,2))
            +(1+d)*(n*(F*F+grad*T.diff()*T.diff()*L).power(q(1,2))-1))
def solve():
    zero=sp.zeros(5,D+1)
    tangent=zero.copy()
    tangent[:,1]=sp.Matrix([1,0,q(-5,4),13,q(-10,13)])
    terms=[zero,tangent]
    for n in range(2,D+1):
        sol=zero.copy()
        for i in range(n+1):
            s=4*i*(i+1)
            K=q(1,4*(s-3))
            b=q(-s,2*(s-3))
            c=s*q(1,2)+q(3*s,4*(s-3))
            W=3-2*s
            mat=sp.Matrix([[n,-2*K,-b,0,0],[6-2*s,n*L,0,0,W],
                [0,0,n*L,0,-1],[0,b,2*c,n,0],[W,0,0,1,s*q(1,8)-1]])
            Z,P,T,d,a=[mean(energy(terms,r,i).c[n],1) for r in range(5)]
            rhs=sp.Matrix([P/L,-Z,d,-T/L,-a])
            if not i:
                # mean potential is reconstructed, fixed particle number
                mat[3,3]=1
                rhs[3]=0
            sol[:,i]=mat.inv()*rhs
            assert mat*sol[:,i]==rhs
        terms.append(sol)
        assert mean(energy(terms).c[n],0)==0
        print(n,sol.evalf(7),flush=True)
    return terms
if __name__=="__main__":
    assert __debug__
    terms=solve()
    path=Path("verification/run/exact-zonal.json")
    path.write_text(json.dumps([a.tolist() for a in terms],default=str,indent=2))
