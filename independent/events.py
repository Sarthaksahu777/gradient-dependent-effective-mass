"""Independent adaptive steps with original pressure equation and zero events."""
from scipy.integrate import solve_ivp
def rhs(r,X):
    G,P,s,p,T,t=X
    D=(5+s*s)/2
    return [-s*P/2,-s*(P**2/(4*G)+4.5*G-1.5*G*s*s),
            -5*D*p,D*(G*s-1),s,s*s]
def stop(r,X): return X[2]
stop.terminal=True
def stationary(r,X):return X[3]
def threshold(r,X):return X[2]-.15
sol=solve_ivp(rhs,[0,2],[1,-6,1,0,0,0],events=[stop,stationary,threshold],
              method='DOP853',max_step=.0002,atol=1e-14,rtol=1e-12)
assert sol.status==1
for key,group in zip(['endpoint','turn','threshold'],sol.y_events):
    for row in group:print(key,*row)
assert abs(sol.y[-1,-1]-.3544244134749011)<1e-11
assert abs(sol.y[-2,-1]-.5240615161304596)<1e-11
