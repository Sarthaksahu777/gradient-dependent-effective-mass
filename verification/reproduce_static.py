"""Reproduce the finite static evidence for the reconstructed manuscript."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = ROOT / "src/upstream"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="New output directory")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run with assertions enabled")
    output = args.output.resolve()
    if output.is_relative_to(UPSTREAM) or output.is_relative_to(ROOT / "manuscript"):
        parser.error("Choose a fresh directory outside the source and manuscript")
    output.mkdir(parents=True, exist_ok=False)
    os.environ.update(OPENBLAS_NUM_THREADS="1", MPLBACKEND="Agg")
    sys.path.insert(0, str(UPSTREAM / "scripts"))

    from harmonics import run as harmonics
    from referee_checks import CLOSURE, compare, scan

    def run(*args):
        command = [sys.executable, "-B", *map(str, args)]
        print("Run", Path(args[0]).name, flush=True)
        subprocess.run(command, cwd=UPSTREAM, check=True)

    print(sys.version, flush=True)
    run(ROOT / "verification/reduction_check.py")
    run(ROOT / "verification/audit_algebra.py")
    scan.OUT = output
    scan.main()
    compare(CLOSURE, output, output)
    run("scripts/verify_scan.py", output, output, "--regenerated")
    harmonics(output)
    run("verification/high_precision.py")
    run("-m", "pytest", "-p", "no:cacheprovider", "-q",
        "tests/test_static_audit.py", "tests/test_adversarial.py")
    comparisons = {}
    for name in ("figures/growth.pdf", "figures/harmonics.pdf", "tables/counts.tex"):
        supplied = ROOT / "manuscript" / name
        generated = output / name
        comparisons[name] = generated.read_bytes() == supplied.read_bytes()
    if not comparisons["tables/counts.tex"]:
        # TeX table rows, including labels and counts, must agree across line endings.
        if (output / "tables/counts.tex").read_text().splitlines() != (
                ROOT / "manuscript/tables/counts.tex").read_text().splitlines():
            raise ValueError("Regenerated table disagrees with manuscript table")
    print("Manuscript asset byte matches", json.dumps(comparisons, sort_keys=True))


if __name__ == "__main__":
    main()

