"""Validate a supplied spectrum and produce its summary and growth figure."""
import csv, hashlib, itertools, math
from collections import defaultdict, Counter
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt

import argparse
if not __debug__:
    raise RuntimeError("Run without -O so verification assertions are active")
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("evidence", type=Path)
parser.add_argument("output", type=Path)
parser.add_argument("--regenerated", action="store_true",
                    help="Apply structural checks to fresh spectra without archive hashes")
args = parser.parse_args()
base = args.output
for sub in ("figures", "tables"):
    (base/sub).mkdir(parents=True, exist_ok=True)
groups = defaultdict(dict)
for name, digest in [
    ("05_mode_spectrum.csv","8507034df1e84d5b637136cae4521353d1a161e95172e44abd58d2d198b9c0fc"),
    ("09_baseline_comparison.csv","ddb407f56c1a6a7275ddf7761038a572e49044b9cc5a9a1c369ece85141be2ac")]:
    raw = (args.evidence/name).read_bytes()
    if not args.regenerated:
        assert hashlib.sha256(raw).hexdigest() == digest, name
    for row in csv.DictReader(raw.decode().splitlines()):
        key = tuple(float(row[k]) for k in ("x_rhod_over_kappa2","y_rhostar_over_kappa2","Ahat_kappaA","Bhat_kappaB","ell"))
        i = int(row["mode"])
        assert i not in groups[key]
        groups[key][i] = complex(float(row["sigma_real_over_sqrtkappa"]),float(row["sigma_imag_over_sqrtkappa"]))
levels = [2,3,10,100,1000]
assert set(groups) == set(itertools.product([.25,1,4],[.1,1,10],[-.1,0,.1],[-.1,-.01,-.0001,0,.0001,.01,.1],levels))
counts = defaultdict(Counter)
rates = {}
tol = 2e-8
for key,modes in groups.items():
    x,y,A,B,l = key
    assert set(modes)==set(range(1,7 if B else 5))
    zz = list(modes.values())
    assert all(math.isfinite(abs(z)) and abs(z)>tol for z in zz)
    for z in zz:
        for w in [-z,z.conjugate()]:
            assert min(abs(w-v) for v in zz)<tol*max(1,abs(z))
    real = sorted(z.real for z in zz if abs(z.imag)<=tol and z.real>tol)
    imag = sum(abs(z.real)<=tol and z.imag>tol for z in zz)
    mixed = sum(min(abs(z.real),abs(z.imag))>tol for z in zz)
    assert 0<real[0]<1
    V = -.5+x*A*l*(l+2)/(y+1.5+x/2)**2
    signature = len(real),imag,mixed
    if B<0:
        assert signature==(2,1,0) and real[1]>1
        branch = r"$B<0$"
    elif B>0:
        assert signature in [(1,2,0),(3,0,0),(1,0,4)]
        branch = r"$B>0$"
    else:
        assert V and ((V<0 and signature==(1,1,0)) or (V>0 and signature==(2,0,0) and real[1]>1))
        branch = r"$B=0$"
    counts[branch][signature]+=1
    rates[key]=real
print(dict(counts))
lines=[r"\begin{tabular}{lrrrr}\toprule Branch & Real pairs & Imaginary pairs & Quartets & Sets\\\midrule"]
for branch in [r"$B<0$",r"$B>0$",r"$B=0$"]:
    for (n,j,c),amount in sorted(counts[branch].items()):
        lines.append(f"{branch} & {n} & {j} & {c//4} & {amount}"+r"\\")
lines.append(r"\bottomrule\end{tabular}")
(base/"tables/counts.tex").write_text("\n".join(lines)+"\n")
mpl.rcParams.update({"pdf.fonttype":42,"font.size":9,"axes.spines.top":False,"axes.spines.right":False})
fig,axs=plt.subplots(1,2,figsize=(6.25,2.75),layout="constrained")
for ax,(A,B,head) in zip(axs,[(0,-.01,r"(a)  $\hat A=0,\ \hat B=-0.01$"),(.1,0,r"(b)  $\hat A=0.1,\ \hat B=0$")]):
    ax.set_title(head,loc="left",fontsize=10)
    ax.axhline(1,ls="--",lw=.9,color="#617182")
    for index,(aa,bb,i,marker,color,label) in enumerate([(0,0,0,"o","#354356","Uncoupled"),(A,B,0,"x","#007975","Lower rate"),(A,B,1,"^","#b4421a","Upper rate")]):
        pts=[(l,rates[1,1,aa,bb,l][i]) for l in levels if len(rates[1,1,aa,bb,l])>i]
        ax.scatter(*zip(*pts),s=42 if not index else 24,marker=marker,color=color,facecolors="none" if not index else color,linewidths=1.1,label=label)
    ax.set(xscale="log",yscale="log",xlabel=r"Harmonic $l$",xlim=(1.4,1500),ylim=(.47,500))
    ax.set_xticks(levels,labels=levels)
    ax.set_yticks([1,10,100],labels=[1,10,100])
    ax.minorticks_off()
    if not B:
        lc=math.sqrt(1+9/.2)-1
        ax.axvline(lc,color="#78528b",ls=":",lw=1.2)
        ax.text(lc*1.15,150,r"$V=0$",color="#78528b")
axs[0].set_ylabel(r"Real growth rate $\sigma_+/\sqrt{\kappa}$")
axs[0].legend(frameon=False,fontsize=8,loc="upper left")
fig.savefig(base/"figures/growth.pdf",metadata={"CreationDate":None})
