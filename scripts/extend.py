"""Refinement studies with the original acceptance gates."""
import numpy as np
from tuned import series
from expanding import integrate
import json
from pathlib import Path

if __name__=="__main__":
    assert __debug__
    out=Path("verification/run")
    for step in [.0005,.00025,.000125,.0000625]:
        try:
            a,_,x=integrate(.2,.1,24,max_step=step)
            b,_,y=integrate(.2,.1,24,method="RK45",tol=2e-11,max_step=step)
            err=float(np.max(abs(x-y)/(1+abs(y))))
            print("step",step,"difference",err)
            assert err<1e-6
        except AssertionError:
            print("rejected",step)
            continue
        (out/"k24.json").write_text(json.dumps([step,a,b,err],indent=2))
        np.save(out/"k24.npy",x)
        break
    else:
        raise AssertionError("No accepted transfer")
    import sys
    if "--contour-trial" not in sys.argv:
        sys.exit(0)
    a=series(48,.010,.003,4)
    b=series(60,.011,.004,4)
    diff=float(np.max(abs(a[0]-b[0])))
    print("degree four",a[0][-1],a[2:],b[2:],diff)
    assert max(a[2]+a[3]+b[2]+b[3]+[diff])<2e-5
    (out/"four.json").write_text(json.dumps([a[0].tolist(),*a[1:],diff],indent=2))
