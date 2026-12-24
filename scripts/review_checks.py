"""Run all passing independent checks in an isolated temporary directory."""
from pathlib import Path
import sys,subprocess,shutil,tempfile,json
from fractions import Fraction
root=Path(__file__).resolve().parents[1]
assert __debug__
with tempfile.TemporaryDirectory() as tmp:
    work=Path(tmp)
    for p in (root/'independent').glob('*.py'):
        shutil.copyfile(p,work/p.name)
    dest=root/'verification/run/audit'
    dest.mkdir(exist_ok=True,parents=True)
    for name,args in [('identities',[]),('linear',[]),('fast',[]),('radial',['6']),
                      ('endpoint',[]),('events',[]),('compare',[str(root)])]:
        r=subprocess.run([sys.executable,'-B',name+'.py',*args],cwd=work,
             stdout=subprocess.PIPE,text=True,check=True)
        (dest/(name+'.txt')).write_text(r.stdout,encoding='utf8')
        print(name,r.stdout.splitlines()[-1],flush=True)
    for name in ['radial.json','paths.json']:
        shutil.copyfile(work/name,dest/name)
    assert json.loads((work/'radial.json').read_bytes())==json.loads((root/'independent/radial.json').read_bytes())
    print("Exact archived radial coefficients matched through degree six.")
