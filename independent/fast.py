"""Second harmonic in time, same l=2 in space. Projection of full third variation."""
import sympy as s
import mpmath as m
from linear import eig
x,z,a,y,d,b,u,v,w,B=s.symbols('x z a y d b zd ad yd B')
Y=4*x*x-1
R=Y.diff(x)
g=1-x*x
D=g*R**2
p=u*Y+x*b*R
grav=(3*z-a)*Y*(-3*p**2+2*p*g*b*8)-b*z*D*(-6*p+2*g*b*8)
cur=3*(z**3/6+a*z**2/2)*Y**3+D*Y*(2*a*z**2+(z+a)*z**2)
clock=(-s.Rational(9,2)*z**3-9*a*z**2+3*z*a**2/2-a**3/2)*Y**3
dust=-d*b*y*D*Y-(d+a-2*z)*Y*D*y**2/2
space=-(d-2*z-s.Rational(13,3)*a)*Y*D*a**2/16
time=-B/9*((d-s.Rational(19,3)*a)*v**2*Y**3-2*v*Y*b*a*D)
poly=s.Poly(grav+cur+clock+dust+space+time,x)
cubic=sum(c*s.catalan(i//2)/4**(i//2) for (i,),c in poly.terms() if i%2==0)
r=s.Symbol('r')
args=[z,a,y,d,b,u,v,w,B,r]
source=s.lambdify(args,[cubic.diff(f)-r*cubic.diff(df) if df else cubic.diff(f)
                          for f,df in zip(args,[u,v,w,None,None])],'mpmath')
m.mp.dps=80
for power in [2,4,6,8]:
    h=m.mpf(10)**(-power)
    t=h*h
    roots,_=eig(2,t,0)
    f=max(w.real for w in roots)
    Z=1/(2*(f*f-1))
    C=-(Z+1)/f
    T=1/f
    delta=-8*(C+T)/f
    k=2*f
    forcing=m.matrix(source(Z,1,T,delta,C,f*Z,f,1,-9*t/4,k))
    A=m.matrix([[10+6*k*k,13,0,0,16*k],[13,-t*k*k/2,0,-1,0],
               [0,0,-8,-k,-8],[0,-1,k,0,0],[-16*k,0,-8,0,-16]])
    response=m.lu_solve(A,-forcing)
    val=h*response[1]
    print(power,m.nstr(forcing[1],18),m.nstr(val,18),m.nstr(val-14/(15*m.sqrt(13)),10))
assert abs(val-14/(15*m.sqrt(13)))<m.mpf('1e-7')
