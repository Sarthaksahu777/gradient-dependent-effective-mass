"""Verify relative paths and raw SHA-256 entries in the deliverable manifest."""
import hashlib
from pathlib import Path, PurePosixPath
import re

ROOT = Path(__file__).resolve().parents[1]


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def main():
    manifest = ROOT / "SHA256SUMS.txt"
    seen = set()
    for row in manifest.read_text(encoding="utf-8").splitlines():
        digest, separator, location = row.partition("  ")
        relative = PurePosixPath(location)
        if (not separator or not re.fullmatch(r"[a-f0-9]{64}", digest)
                or relative.is_absolute() or "\\" in location or ":" in location
                or ".." in relative.parts or relative in seen):
            raise ValueError(f"Invalid manifest entry: {row}")
        file = (ROOT / relative).resolve()
        if not file.is_relative_to(ROOT) or not file.is_file() or sha256(file) != digest:
            raise ValueError(f"Missing or changed file: {relative}")
        seen.add(relative)
    required = {"README.md", "CITATION.cff", "manuscript/main.tex", "manuscript/supplementary.tex",
                "manuscript/pdf/GDEM-Manuscript.pdf", "manuscript/pdf/GDEM-Supplementary.pdf",
                "verification/reproduce_static.py", "verification/quality-audit.md"}
    missing = required - {p.as_posix() for p in seen}
    if missing:
        raise ValueError(f"Required manifest entries missing: {sorted(missing)}")
    print(f"Verified {len(seen)} raw SHA-256 entries.")


if __name__ == "__main__":
    main()

