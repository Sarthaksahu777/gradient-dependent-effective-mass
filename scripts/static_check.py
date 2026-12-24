"""Independent polynomial checks in curvature units. Run from root."""
import csv
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
from itertools import permutations
import mpmath as mp

out = Path("verification/run")


def classify():
    seen = set()
    counts = Counter()
    for row in csv.DictReader((out/"positive-b-parameters.csv").open()):
        x,y,A,B,l = key = tuple(map(F,list(row.values())[:5]))
        assert key not in seen and B>0
        seen.add(key)
        s = l*(l+2)
        d = (y+F(3,2)+x/2)**2
        t = 2*x*B/d
        w = 1-2*x*A*s/d
        a,b,c = (w-t)/t,(s-3/(1+x)-w)/t,-x*s/(1+x)/t
        disc = a*a*b*b-4*b**3-4*a**3*c-27*c*c+18*a*b*c
        assert disc
        label = ("One real pair and a quartet" if disc<0 else
                 "Three real pairs" if a<0 and b>0 else "One real and two imaginary pairs")
        assert label == row["region"]
        counts[label]+=1
    assert len(seen)==405
    return counts


def roots(t,v):
    # t = 1/r. Factor out the bounded positive root before solving the quadratic.
    f = lambda z: (z-1)*(t*z*z+4*v*z-8)-5*z
    p = mp.findroot(f,(0,1))
    if not t:
        return [p,2/(v*p)]
    a = 1-4*v/t-p
    d = mp.sqrt(a*a+32/(t*p))
    return [p,(a+d)/2,(a-d)/2]


def limits():
    for sign in [-1,1]:
        for kind in ["fixed-","fixed+","zero","inner","collision","outer"]:
            if kind=="collision" and sign>0:
                continue
            errors=[]
            for n in (3,6,9):
                h = mp.mpf(10)**(-n)
                t = sign*h*h
                v = {"fixed-":-.5,"fixed+":.25,"zero":0,"inner":h,
                     "collision":mp.sqrt(13)*h/2,"outer":mp.sqrt(h)}[kind]
                actual=roots(t,v)
                if kind.startswith("fixed"):
                    pred=[z-t*(z-1)*z*z/(8*v*z-4*v-13) for z in roots(0,v)]
                    pred.append(-4*v/t-13/(4*v))
                elif kind=="outer":
                    pred=[mp.mpf(8)/13,13/(4*v),-4*v/t]
                else:
                    pred=[mp.mpf(8)/13]
                    for pm in [-1,1]:
                        y=(-2*v/h+pm*mp.sqrt(4*(v/h)**2+13*sign))/sign
                        if kind=="collision":
                            y+=pm*mp.sqrt(h*5/(sign*y))
                        pred.append(y/h)
                # Compare unordered exponent pairs including both square-root signs.
                def err(z,u):
                    return min(abs(mp.sqrt(z/u)+k) for k in [-1,1])
                errors.append(float(min(max(map(err,actual,p)) for p in permutations(pred))))
            print(sign,kind,errors)
            assert errors[-1]<errors[0] and errors[-1]<1e-4


if __name__=="__main__":
    assert __debug__
    mp.mp.dps=80
    print(classify())
    base=mp.sqrt(roots(0,-.5)[0])
    z=roots(-mp.mpf(1)/225,-mp.mpf(37)/90)
    rate=mp.sqrt(z[0])
    print("baseline, coupled, delta, times, frequencies",
          *[float(a) for a in (base,rate,rate-base,1/base,1/rate,*[mp.sqrt(-u) for u in z[1:]])])
    limits()
