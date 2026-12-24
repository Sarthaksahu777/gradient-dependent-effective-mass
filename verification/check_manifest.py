"""Verify the distributed sources. Text line endings are canonicalized to LF."""
import hashlib,csv
from pathlib import Path
root=Path(__file__).resolve().parents[1]
manifest=root/"verification/manifest.tsv"
def digest(p):
    raw=p.read_bytes()
    if p.suffix.lower() not in {'.pdf','.npy','.png','.jpg','.jpeg','.zip'} and b'\0' not in raw:
        raw=raw.replace(b'\r\n',b'\n')
    return hashlib.sha256(raw).hexdigest()
if __name__=='__main__':
    with manifest.open(encoding='utf8') as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    for row in rows:
        p=root/row['path']
        if p==manifest and row['sha256']=='self': continue
        if digest(p)!=row['sha256']: raise ValueError(row['path'])
    print("Verified",len(rows)-1,"SHA-256 digests plus the manifest self-marker.")
