"""Regular polynomial system along the candidate homogeneous data, no scalar-time stepper."""
import mpmath as mp
from pathlib import Path
import json
m=mp.mp
# G=a^3, P, inverse lapse s, momentum p, proper time, scalar time.
# Replace P^2/(4G) via the energy integral.
def rhs(X):
    G,P,s,p,T,t=X
    D=(5+s*s)/2
    return [-s*P/2,-s*(9*G+3+3*s-3*G*s*s-15*p*p/2),
            -5*D*p,D*(G*s-1),s,s*s]
def run(dps):
    m.dps=dps
    f=m.odefun(lambda r,X:rhs(X),0,[1,-6,1,0,0,0],degree=42,tol=mp.mpf(10)**(-dps+10))
    def event(v):
        i=1
        while f(mp.mpf(i)/100)[2]>v:
            i+=1
            assert i<500
        r=mp.findroot(lambda r:f(r)[2]-v,(mp.mpf(i-1)/100,mp.mpf(i)/100),solver='bisect',maxsteps=240)
        X=f(r)
        G,P,s,p,T,t=X
        err=abs(-P*P/(12*G)+3*G/2+1-5*p*p/2+s-G*s*s/2)
        print('target',v,'r',mp.nstr(r,25),'G P s p proper scalar',*[mp.nstr(x,22) for x in X],
              'constraint',mp.nstr(err,4),flush=True)
        assert err<mp.mpf('1e-24') and p>0
        return X
    return event(mp.mpf('.15'))+event(0)
if __name__=="__main__":
    a=run(40)
    b=run(60)
    err=max(abs(x-y) for x,y in zip(a,b))
    print('maximum absolute difference',mp.nstr(err,6))
    assert err<mp.mpf('1e-24')
