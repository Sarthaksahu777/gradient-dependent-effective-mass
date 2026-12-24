from pathlib import Path
import json,sys
import numpy as np
import sympy as sp
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'scripts'))
import harmonics

def test_band_boundaries():
    harmonics.prove()
    for l in (2,4,5,6,8,9,10,100):
        lower,peak,error=harmonics.spectrum(l)
        assert 0<lower<1
        assert (peak>1)==(l>=5)
    assert abs(harmonics.spectrum(5)[1]-6.034205584711388)<1e-11

def test_fast_source():
    # Pure lapse slice, independently differentiate the full static density.
    x,e=sp.symbols('x e')
    Y=4*x*x-1
    N=1+e*Y
    qN=-2/(N*(5*N**2+1))
    L=1/(2*N)-sp.Rational(9,16)*N*qN**2*(1-x*x)*sp.diff(N,x)**2
    terms=sp.Poly(L.diff(e,3).subs(e,0)/6,x).terms()
    assert sum(c*sp.catalan(i//2)/4**(i//2) for (i,),c in terms)==sp.Rational(7,12)

def test_radial_gate():
    data=json.loads((root/'verification/run/audit/radial.json').read_text())
    assert len(data)==6 and sp.Rational(data[1][0][0])==sp.Rational(3643,78)
    assert all(sp.Rational(row[3][0])==0 for row in data)
    assert abs(float(sp.Rational(data[5][1][0]))-3796769.7303811745)<1e-6

def test_clock_events():
    rows=(root/'verification/run/audit/events.txt').read_text().splitlines()
    times=[float(x.split()[-1]) for x in rows if x.startswith("threshold")]
    assert len(times)==3 and times==sorted(times)
    final=np.array(rows[0].split()[1:],float)
    assert final[3]>0 and abs(final[2])<1e-12
    assert abs(final[-1]-.354424413474901)<1e-11
