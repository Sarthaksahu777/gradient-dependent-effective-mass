"""Check the paper spectra and rebuild Table 1 and Figure 1 away from source."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
CLOSURE = ROOT / "v0.5.1" / "closure"
DATA = ("05_mode_spectrum.csv", "09_baseline_comparison.csv")


def run(*args):
    subprocess.run([sys.executable, "-B", *args], check=True,
                   env={**os.environ, "MPLBACKEND": "Agg", "PYTHONOPTIMIZE": ""})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--regenerate", action="store_true",
                        help="Run the released eigensolver and require exact CSV matches")
    parser.add_argument("--output", type=Path, help="New directory for keeping outputs")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="gdem-") as tmp:
        work = Path(tmp)
        data = CLOSURE
        if args.regenerate:
            data = work
            run(shutil.copy2(CLOSURE / "mode_scan.py", work))
            for name in DATA:
                if (data / name).read_bytes() != (CLOSURE / name).read_bytes():
                    raise SystemExit(f"{name} differs from the archive. Check platform, "
                                     "numerical libraries and line endings.")
            print("Both regenerated CSVs match the supplied bytes.")
        run(ROOT / "scripts" / "verify_scan.py", data, work)
        for name in ("tables/counts.tex", "figures/growth.pdf"):
            payload = (work / name).read_bytes()
            original = (ROOT / "manuscript" / name).read_bytes()
            if name.endswith(".tex") and payload.splitlines() != original.splitlines():
                raise SystemExit("Table 1 differs from the supplied table.")
            print(name, hashlib.sha256(payload).hexdigest(),
                  "byte match" if payload == original else "bytes differ, inspect rendering or line endings")
        if args.output:
            shutil.copytree(work, args.output)
    print("Verified 945 parameter sets and Table 1.")


if __name__ == "__main__":
    main()
