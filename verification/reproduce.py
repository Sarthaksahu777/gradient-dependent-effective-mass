"""Recompute in a disposable copy without existing verification/run data."""
from pathlib import Path
import tempfile,shutil,subprocess,sys,os
root=Path(__file__).resolve().parents[1]
if not __debug__: raise RuntimeError("Enable assertions")
with tempfile.TemporaryDirectory() as tmp:
    work=Path(tmp)/'paper'
    def ignore(path,names):
        if Path(path)==root/'verification': return {'run','archive'}
        return {'.git','.venv','__pycache__','.pytest_cache','build','reproduced-results'}
    shutil.copytree(root,work,ignore=ignore)
    output=work/'verification/run'
    def run(*args):
        print('Running',*args,flush=True)
        result=subprocess.run([sys.executable,'-B',*args],cwd=work,stdout=subprocess.PIPE,
               stderr=subprocess.STDOUT,text=True,errors='replace',env={**os.environ,"PYTHONOPTIMIZE":"","MPLBACKEND":"Agg"})
        print(result.stdout.replace(str(work),'.').replace(str(Path(tmp)),'<temp>'),flush=True)
        result.check_returncode()
    run('scripts/reproduce_results.py','--archive-only','--output','verification/archive')
    run('scripts/reproduce_results.py','--output','verification/run')
    for module in ['static_check','exact_zonal','extend','crosscheck','review_checks']:
        run('scripts/'+module+'.py')
    run('verification/consistency.py')
    run('-m','pytest','-p','no:cacheprovider','-q','tests','v0.4/tests','v0.5/tests','v0.5.1/tests')
    for fig in ['growth','branches','positive-b-phase','expansion','harmonics']:
        f=output/'figures'/(fig+'.pdf')
        assert f.stat().st_size>1000 and b'/Subtype /Image' not in f.read_bytes()
        print(f.name,'matches supplied figure bytes:',f.read_bytes()==(root/'manuscript/figures'/f.name).read_bytes())
    for f in ['exact-zonal.json','audit/radial.json']:
        import json
        assert json.loads((output/f).read_bytes())==json.loads((root/'verification/run'/f).read_bytes())
    print('All science checks passed. Counts and rational data matched.',flush=True)
