"""Read-only comparison after independent calculations. No candidate imports."""
from pathlib import Path
import json,sys,csv
from fractions import Fraction as Q
from linear import eig,assignment,m
root=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).resolve().parents[1])/"verification/run"
old=json.loads((root/"exact-zonal.json").read_text())
new=json.loads(Path("radial.json").read_text())
count=0
for n in range(1,5):
    for r,k in enumerate([0,5,2,3,1]):
        for i in range(5):
            own=Q(new[n-1][k][i]) if i<=n else Q(0)
            assert own==Q(old[n][r][i]),(n,r,i)
            count+=1
print('matched',count,'exact components including structural zeros')
for c,name in enumerate(["09_baseline_comparison","05_mode_spectrum"]):
    with (root/(name+".csv")).open() as file:
        rows=list(csv.DictReader(file))
    for l in ([2] if c==0 else [2,3,10,100]):
        saved=[m.mpc(r["sigma_real_over_sqrtkappa"],r["sigma_imag_over_sqrtkappa"]) for r in rows
               if list(map(float,list(r.values())[:5]))==[1,1,c/10,c/100,l]]
        rates,_=eig(l,-m.mpf(c)/225,-m.mpf('.5')+m.mpf(c*l*(l+2))/90)
        assert len(saved)==len(rates)
        error=assignment(rates,saved)
        print('coupled',c,'l',l,'worst relative error',float(error))
        assert error<m.mpf('1e-9')
