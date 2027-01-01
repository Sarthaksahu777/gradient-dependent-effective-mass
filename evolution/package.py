"""Verify the candidate manifest and optionally create a portable ZIP."""
import argparse
import hashlib
from pathlib import Path
import zipfile

root = Path(__file__).resolve().parents[1]
manifest = root / "evolution/SHA256SUMS.txt"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--zip", type=Path)
args = parser.parse_args()
names = []
for row in manifest.read_text(encoding="utf8").splitlines():
    digest, name = row.split("  ", 1)
    path = (root/name).resolve()
    if path.relative_to(root).as_posix() != name or name in names:
        raise ValueError(name)
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(name)
    names.append(name)
print(len(names), "candidate entries verified")
if args.zip:
    args.zip.parent.mkdir(exist_ok=True, parents=True)
    with zipfile.ZipFile(args.zip, "x", compression=zipfile.ZIP_DEFLATED) as bundle:
        for name in names + ["evolution/SHA256SUMS.txt"]:
            bundle.write(root/name, "GDEM-Evolution/"+name)
        bundle.writestr("GDEM-Evolution/START-HERE.txt",
                        "Open evolution/README.md and evolution/pdf/GDEM-Evolution.pdf.\n"
                        "The manuscript/ directory contains supporting parent material.\n")
    print(args.zip, hashlib.sha256(args.zip.read_bytes()).hexdigest())
