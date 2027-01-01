"""Check the publication tree and optionally assemble a reviewer ZIP from its manifest."""
import argparse
import hashlib
from pathlib import Path
import re
import zipfile

root = Path(__file__).resolve().parents[1]
manifest = root/"SHA256SUMS.txt"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--zip",type=Path)
args=parser.parse_args()
names=set()
for row in manifest.read_text(encoding="utf8").splitlines():
    digest,name=row.split("  ",1)
    p=(root/name).resolve()
    if p.relative_to(root).as_posix()!=name or name in names:
        raise ValueError(name)
    if hashlib.sha256(p.read_bytes()).hexdigest()!=digest:
        raise ValueError(name)
    names.add(name)
for required in ("README.md","CITATION.cff","verification/reproduce.py","manuscript/main.tex",
                 "manuscript/supplementary.tex","src/verify.py","tests/adversarial.py","data/checks.csv",
                 "manuscript/pdf/GDEM-Manuscript.pdf","manuscript/pdf/GDEM-Supplementary.pdf",
                 "manuscript/pdf/GDEM-Research-Summary.pdf"):
    if required not in names:
        raise ValueError(required)
links=0
for name in names:
    if name.endswith(".md"):
        path=root/name
        for target in re.findall(r'\]\((?!https?:|mailto:)([^)]+)\)',path.read_text(encoding="utf8")):
            relative=(path.parent/target.split("#")[0]).resolve().relative_to(root).as_posix()
            if relative not in names|{manifest.name}:
                raise ValueError((name,target))
            links+=1
print(len(names),"verified entries,",links,"local links")
if args.zip:
    args.zip.parent.mkdir(exist_ok=True, parents=True)
    with zipfile.ZipFile(args.zip,"x",compression=zipfile.ZIP_DEFLATED) as z:
        for name in sorted(names|{manifest.name}):
            z.write(root/name,"GDEM-1.0.0/"+name)
    print(args.zip,hashlib.sha256(args.zip.read_bytes()).hexdigest())
