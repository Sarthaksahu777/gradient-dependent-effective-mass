"""Direct evolution of curvature, shift, dust potential, number, lapse, lapse rate."""
import mpmath as m
from itertools import permutations
import json
from fractions import Fraction as Q
m.mp.dps=80
def matrix(l,t,V):
    s=l*(l+2)
    W=3-2*s
    def flow(z,c,y,d,a=0,b=0):
        if t==0: a=-(W*z+d)/(2*V)
        v=[-c-y/2,-a-z,a,-s*(c+y)]
        return v+[b,-2*(W*z+d+2*V*a)/t] if t else v
    return m.matrix([flow(*row) for row in m.eye(6 if t else 4).tolist()]).T
def eig(l,t,V):
    M=matrix(l,t,V)
    roots,X=m.eig(M)
    res=max(m.norm(M*X[:,i]-u*X[:,i])/m.norm(X[:,i])/(1+abs(u)) for i,u in enumerate(roots))
    assert res<m.mpf('1e-45'),res
    return roots,res
def assignment(a,b):
    return min(max(abs(x-y)/abs(x) for x,y in zip(a,p)) for p in permutations(b))
def pred(t,V,kind):
    h=m.sqrt(abs(t))
    e=m.sign(t)
    if kind=='fixed':
        x=[(4*V+13+i*m.sqrt((4*V+13)**2-128*V))/(8*V) for i in [-1,1]]
        z=[a-t*(a-1)*a*a/(8*V*a-4*V-13) for a in x]+[-4*V/t-13/(4*V)]
    else:
        z=[m.mpf(8)/13]
        if kind=='outer': z+=[13/(4*V),-4*V/t]
        else:
            v=V/h
            for i in [-1,1]:
                if kind=='fold':
                    y=2*v
                    y+=i*m.sqrt(5*h/(e*y))
                else: y=(-2*v+i*m.sqrt(4*v*v+13*e))/e
                z.append(y/h)
    return [i*m.sqrt(a) for a in z for i in [-1,1]]
def record(z): return [m.nstr(z.real,35),m.nstr(z.imag,35)]
def run():
    rows=[]
    for sign in [-1,1]:
        for kind in ['fixed','outer','zero','inner','fold']:
            if kind=='fold' and sign>0: continue
            errs=[]
            for r in [2,4,6]:
                h=m.mpf(10)**(-r)
                t=sign*h*h
                V=dict(fixed=-m.mpf(2)/5,outer=m.sqrt(h),zero=0,inner=h,fold=h*m.sqrt(13)/2)[kind]
                a,res=eig(2,t,V)
                err=assignment(a,pred(t,V,kind))
                errs.append(float(err))
                rows.append([sign,kind,r,float(res),float(err),list(map(record,a))])
            print(sign,kind,errs)
            assert errs[0]>errs[1]>errs[2] and errs[2]<.001
    json.dump(rows,open('paths.json','w'),indent=1)
    rates=[]
    for l in [2,3,4,5,6,8,10,20,100]:
        for coupled in ([False,True] if l==2 else [True]):
            t=-m.mpf(1)/225 if coupled else 0
            V=-m.mpf('.5')+(m.mpf(l*(l+2))/90 if coupled else 0)
            a,res=eig(l,t,V)
            b,_=check_low(l,coupled)
            assert assignment(a,b)<1e-38
            peak=max(u.real for u in a)
            if l==2: rates.append(peak)
            print(l,coupled,'peak',m.nstr(peak,16),'roots',*[m.nstr(u,8) for u in a])
    x,y=rates
    print('delta, times, percent rate and time',*[m.nstr(v,18) for v in [y-x,1/x,1/y,100*(y/x-1),100*(x/y-1)]])
    print('worst residual',max(r[3] for r in rows))
def check_low(l,c):
    with m.workdps(50):
        return eig(l,-m.mpf(1)/225 if c else 0,-m.mpf('.5')+(m.mpf(l*(l+2))/90 if c else 0))
if __name__=='__main__': run()
