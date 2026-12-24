"""Symbolic identities underlying the count, projections and asymptotics."""
import sympy as S
D,d,H,tau,V,t,w=S.symbols("D d H tau V t w",nonzero=True)
a,pa,X,P,y,p=S.symbols("a pa X P y p")
coords=S.Matrix([a,pa,X,P,y,p])
J=S.diag(*([S.Matrix([[0,1],[-1,0]])]*3))
def grad(f):return S.Matrix([f]).jacobian(coords)
Ham=(P+d*y)**2/(2*D)-D*tau*X**2/2+H*y*y/4+a*p
chain=[pa]
for i in range(3):
    chain.append((grad(chain[-1])*J*grad(Ham).T)[0])
C=S.Matrix(chain).jacobian(coords)
S0=H/2+d*d/D
assert S.factor((C*J*C.T).det()-S0**4)==0
assert S.simplify(chain[-1].diff(a)-S0)==0
z=S.Symbol("z")
def vec(u):
    x=d/D/(u*u-tau)
    return S.Matrix([1,t*u/2,x,D*u*x-d/u,1/u,-2*V-t*u*u/2])
I=t*z/2+2*V-H/(2*z)-d*d/D/(z-tau)
assert S.factor((vec(-w).T*J*vec(w))[0]-2*w*I.diff(z).subs(z,w*w)-2*I.subs(z,w*w)/w)==0
s,n,L=S.symbols("s n L")
A=S.Matrix([[2*s-6+6*n*n*L,2*s-3,0,0,2*s*n*L],
 [2*s-3,1-s/8,0,-1,0],[0,0,-s,-n,-s],[0,-1,n*L,0,0],[-2*s*n,0,-s,0,-2*s]])
F=(s-8)*z*z+(20-9*s)*z+4*s
assert S.factor(A.det()+s*(s-3)*F.subs(z,n*n*L)/2)==0
assert S.factor(A.extract([0,1,3],[0,1,2]).det().subs(s,0)-3*L*n*(2*n*n*L-5))==0
R=S.solve(F,s)[0]
print("resonance function",R,"derivative",S.factor(R.diff(z)))
for order in range(2,6):
    print(order,R.subs(z,S.Rational(8*order**2,13)))
print("brackets, pairing and both radial determinants verified")
