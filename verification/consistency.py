"""Release cross-checks of the action, residue, radial coefficients and clock."""
import sympy as s
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
assert __debug__
G,L,C,R=s.symbols('G L C R',positive=True)
x,y,v,k=s.symbols('xd y v chi')
tau=(C+R)/(2*G)
q=L*tau
W=3*C-2*G*q
D=2*G*(L-3)
d=C*(L-3)
H=2*q*R*C/(C+R)
raw=-3*G*x*x-2*G*q*k*x-G*q*tau*k*k+R*q*((v+k)**2/2+v*y)+W*x*y
aux=s.solve([raw.diff(b) for b in [k,v]],[k,v],dict=True)[0]
assert s.simplify(raw.subs(aux)-D*x*x/2+d*x*y+H*y*y/4)==0
assert s.simplify(s.hessian(raw,(k,v)).det()+2*G*q*q*tau*R)==0
print("Auxiliary determinant and dust derivative form verified")
z,t,h,e,V,A,J,m,n=s.symbols('z t h e V H J m n')
I=t*z/2+2*V-A/(2*z)-J/(2*(z-tau))
curvature=1/((z-tau)**2*I.diff(z))
res=s.limit(curvature.subs({z:m/h,t:e*h*h}),h,0)
assert s.factor(res-2/(e*m**2+A+J))==0
# Eliminate t on a fast root at V=0 and approach the large positive z branch.
t0=s.solve(I.subs(V,0),t)[0]
assert s.limit(curvature.subs(t,t0),z,s.oo)==1/(A+J)
ratio=I.subs({V:0,z:4*z}).subs(t,t0)/(t0*z)
assert s.factor(s.limit(ratio,z,s.oo))==s.Rational(15,8)
print("Inner curvature residue and twice-rate denominator verified")
sres=8+(52*z-32)/(z*z-9*z+4)
assert s.factor(sres.diff(z)*(z*z-9*z+4)**2+4*(13*z**2-16*z+20))==0
assert 8<sres.subs(z,s.Rational(200,13))<24
data=root/'verification/run'
a=json.loads((data/'exact-zonal.json').read_text())
b=json.loads((data/'audit/radial.json').read_text())
assert len(b)==6
count=0
for i in range(1,5):
    for j,r in enumerate([0,5,2,3,1]):
        for l,v in enumerate(a[i][j]):
            assert s.Rational(v)==(s.Rational(b[i-1][r][l]) if l<=i else 0)
            count+=1
assert count==100
print(count,"common coefficients and nonresonance derivative verified")
b,P,p=s.symbols('b P p')
F=-P**2/(12*G)+3*G/2+1-5*p**2/2+b-G*b**2/2
flow=[-b*P/2,-b*(P**2/(4*G)+9*G/2-3*G*b*b/2),-5*(5+b**2)*p/2,(5+b**2)*(G*b-1)/2]
assert s.factor(sum(F.diff(a)*f for a,f in zip([G,P,b,p],flow)))==0
assert s.factor(2*flow[2].subs(b,0))==-25*p
print("Clock first integral and endpoint invariant slope verified")
