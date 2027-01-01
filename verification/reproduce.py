"""Run the current evolution diagnostics, compare every row and regenerate assets."""
import csv
import math
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
out = Path(sys.argv[1]).resolve()
if not __debug__ or out.exists():
    raise SystemExit("Enable assertions and pass a new output path")
def run(*args):
    subprocess.run([sys.executable, "-B", *args], cwd=root, check=True)

def records(path):
    with path.open(encoding="utf8") as stream:
        reader = csv.reader(stream)
        if next(reader) != ["test","ell","scale","scaled_value","reference_or_flow_norm"]:
            raise ValueError("Wrong column names")
        result = {}
        for test, ell, x, y, ref in reader:
            key = (test,int(ell),float(x))
            if key in result:
                raise ValueError(key)
            result[key] = (float(y),float(ref))
    return result

run("src/verify.py",out)
run("tests/adversarial.py")
actual = records(out/"checks.csv")
expected = records(root/"data/checks.csv")
assert len(actual)==80 and actual.keys()==expected.keys()
for key, values in actual.items():
    for got, want in zip(values,expected[key]):
        # Graph errors subtract two nearby matrix exponentials before rescaling.
        tolerance = 2e-4 if key[0].startswith("slow_") else 2e-7
        assert math.isfinite(got) and abs(got-want)<=tolerance*max(1,abs(want)), (key,got,want)
run("src/assets.py",out/"checks.csv",out)
for name in ["tables/asymptotes.tex","figures/limits.pdf"]:
    fresh = (out/name).read_bytes()
    reference = (root/"manuscript"/name).read_bytes()
    if name.endswith(".tex"):
        assert fresh==reference
    else:
        assert fresh.startswith(b"%PDF-") and len(fresh)>5000
    print(name,"byte match:",fresh==reference)
print("All 80 keyed records agree within documented tolerances.")
