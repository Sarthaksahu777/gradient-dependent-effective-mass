"""Discrete spectrum for the article example, in curvature units."""
import csv
from pathlib import Path
from itertools import permutations
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

def prove():
    s,z=sp.symbols('s z')
    p=sp.expand(225*((z-1)*(z*z/225+(2-2*s/45)*z+s)+ (s-3)*z))
    assert sp.expand(p-z**3-(449-10*s)*z**2-(460*s-1125)*z+225*s)==0
    d=sp.discriminant(p,z)
    assert [sp.sign(d.subs(s,n)) for n in (24,25,83,84)]==[1,-1,-1,1]
    assert [sp.sign(a) for a in sp.Poly(d.subs(s,s+8),s).all_coeffs()]==[1,-1,1,1,1]
    assert sp.Poly(d,s).count_roots(8,sp.oo)==2
    return d

def spectrum(l):
    s=l*(l+2)
    z=np.roots([1,449-10*s,460*s-1125,-225*s])
    r=np.sqrt(z.astype(complex))
    # Different variables, direct evolution, including the shift.
    A=np.array([[0,-1,-.5,0,0,0],[-1,0,0,0,-1,0],[0,0,0,0,1,0],
                [0,-s,-s,0,0,0],[0,0,0,0,0,1],[450*(3-2*s),0,0,450,10*s-450,0]],float)
    eig=np.linalg.eigvals(A)
    expected=np.r_[r,-r]
    err=min(np.max(abs(np.array(p)-expected)/np.maximum(1,abs(expected))) for p in permutations(eig))
    assert err<1e-8
    assert sum(z.imag!=0)==(2 if 5<=l<=8 else 0)
    assert sum((z.real>0)&(z.imag==0))==(3 if l>=9 else 1)
    return min(v.real for v in r if v.real>0 and not v.imag),max(r.real),err

def run(folder=None):
    print('discriminant',prove())
    if folder is None:
        folder = Path(__file__).resolve().parents[1]/'verification/run'
    (folder/'figures').mkdir(parents=True, exist_ok=True)
    data=[(l,*spectrum(l)) for l in range(2,101)]
    with (folder/'harmonics.csv').open('w',newline='') as f:
        c=csv.writer(f)
        c.writerow(['l','lower','peak_real_part','matrix_error'])
        c.writerows(data)
    l,slow,peak,err=np.array(data).T
    print('worst matrix discrepancy',max(err))
    fig,axes=plt.subplots(1,2,figsize=(6.6,2.45),layout='constrained')
    for ax in axes:
        ax.grid(axis='y',alpha=.22)
        ax.spines[['top','right']].set_visible(False)
        ax.set_xlabel(r'Harmonic $l$')
        ax.tick_params(labelsize=8)
    ax=axes[0]
    ax.axvspan(4.5,8.5,color='#f4e6d2')
    ax.text(6.5,28,'Quartet',ha='center',fontsize=8)
    ax.scatter(l[:9],peak[:9],c='#a33b23',marker='^',s=24,label='Largest real part')
    ax.scatter(l[:9],slow[:9],edgecolors='#164665',facecolors='none',s=34,label='Lower rate')
    ax.set(xticks=range(2,11),ylim=(-1,36),ylabel=r'$a\,\mathrm{Re}\,\sigma$')
    ax.legend(loc='upper left',fontsize=7,frameon=False,ncol=2,columnspacing=.6,handletextpad=.1)
    ax=axes[1]
    ax.axhline(np.sqrt(10),color='#164665',ls='--',label=r'Limit $\sqrt{10}$')
    ax.scatter(l,peak/np.sqrt(l*(l+2)),s=6,c='#a33b23')
    ax.set(ylabel=r'$\max\,\mathrm{Re}\,\sigma/k_l$',ylim=(0,3.5),xlim=(0,102))
    ax.legend(loc='lower right',fontsize=8,frameon=False)
    fig.savefig(folder/'figures/harmonics.pdf',metadata={'CreationDate':None})
if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions")
    run()
