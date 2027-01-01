"""Render the article's table and figure from diagnostic records."""
import csv
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

source, root = map(Path, sys.argv[1:])
with source.open(encoding="utf8") as stream:
    rows = list(csv.reader(stream))[1:]
if len(rows) != 80:
    raise ValueError("Expected 80 diagnostics")
series = {}
for name, ell, scale, value, ref in rows:
    series.setdefault(name, []).append((int(ell),float(scale),float(value),float(ref)))
headers = [
    ("uv_1_-1","1","-1",r"\alpha_l/k"),
    ("uv_0_1","0","1",r"\alpha_l/\sqrt{k}"),
    ("uv_0_-1","0","-1",r"\alpha_l/\sqrt{k}"),
    ("low_0.125","1/8","10^{-10}",r"b^{1/2}\alpha_2"),
    ("low_0.25","1/4","10^{-10}",r"b^{1/4}\alpha_2")]
lines=[r"\begin{tabular}{@{}llllrr@{}}\toprule",
       r"$a_0$ & $b$ & $l$ & Scaled rate & Measured & Limit\\\midrule"]
for name,a,b,quantity in headers:
    ell,x,y,ref=series[name][-1]
    assert (ell==10000 if name.startswith('uv') else (ell==2 and x==1e-10))
    lines.append(r"$%s$ & $%s$ & %d & $%s$ & %.6f & %.6f\\"%(a,b,ell,quantity,y,ref))
lines.append(r"\bottomrule\end{tabular}")
for directory in ("tables","figures"):
    (root/directory).mkdir(exist_ok=True,parents=True)
(root/'tables/asymptotes.tex').write_bytes(('\n'.join(lines)+'\n').encode())
plt.rcParams.update({"font.size":9,"pdf.fonttype":42,"axes.spines.top":False,
                     "axes.spines.right":False,"axes.titleweight":"bold"})
fig, axes=plt.subplots(1,2,figsize=(7.8,3.15),layout="constrained")
for ax,title,ylabel in zip(axes,["A   Loss of a uniform bound","B   Convergence in projection"],
                           [r"Maximum real part $\alpha_2$","Response or error"]):
    ax.set_title(title,loc="left",fontsize=10,pad=10,color="#18384B")
    ax.set(xlabel=r"Temporal parameter $b$",ylabel=ylabel)
    ax.grid(color="#dbe2e7",linewidth=.6)
    ax.set_axisbelow(True)
    ax.tick_params(which="minor",length=0)
for i,(key,legend,factor) in enumerate([
        ("low_0.125",r"$a_0=1/8$",lambda b:b**(-.5)),
        ("low_0.25",r"$a_0=1/4$",lambda b:b**(-.25)),
        ("pulse_0.75","Unit pulse",lambda b:(b/4)**.5),
        ("slow_0.75","Graph error",lambda b:b/4)]):
    # l=2 and a0=.75 imply omega squared = 4/b.
    x,y=zip(*[(b,v*factor(b)) for ell,b,v,_ in series[key] if ell==2])
    axes[i//2].loglog(x,y,['o-','s--'][i%2],label=legend,color=['#006783','#b74222'][i%2],
                      linewidth=1.6,markersize=4)
for ax in axes:
    ax.legend(frameon=False,fontsize=8,loc="best")
fig.savefig(root/"figures/limits.pdf",metadata={"CreationDate":None,"Creator":"GDEM"})
