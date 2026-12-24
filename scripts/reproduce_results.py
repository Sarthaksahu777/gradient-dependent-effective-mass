"""Reproduce the referee revision, or independently verify stored evidence."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
CLOSURE = ROOT / "v0.5.1" / "closure"


def run(*args):
    subprocess.run([sys.executable, "-B", *map(str, args)], check=True,
                   env={**os.environ, "MPLBACKEND": "Agg", "PYTHONOPTIMIZE": ""})


def main():
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive-only", action="store_true",
                        help="Check stored hashes and spectra without rerunning eigensolvers")
    parser.add_argument("--regenerate", action="store_true",
                        help="Run independent regeneration (the default)")
    parser.add_argument("--output", type=Path, default=Path("reproduced-results"))
    args = parser.parse_args()
    if args.archive_only and args.regenerate:
        parser.error("--archive-only and --regenerate are mutually exclusive")
    output = args.output.resolve()
    if output.is_relative_to(CLOSURE):
        parser.error("Output must be outside the archived evidence directory")
    if args.archive_only:
        run(ROOT / "scripts" / "verify_scan.py", CLOSURE, output)
    else:
        run(ROOT / "scripts" / "referee_checks.py", output)
        from audit_grid import check
        from harmonics import run as harmonics
        print(check())
        harmonics(output)
        from tuned import run as tuned_series
        from expanding import run as expanding_modes
        tuned_series(output / "zonal.json")
        expanding_modes(output)
        from referee_checks import compare
        compare(CLOSURE, output, output)
        run(ROOT / "scripts" / "verify_scan.py", output, output, "--regenerated")
        (output / "figures" / "positive-b-phase.pdf").write_bytes(
            (output / "positive-b-phase.pdf").read_bytes())
    generated_table = output / "tables" / "counts.tex"
    assert generated_table.read_text().splitlines() == (
        ROOT / "manuscript" / "tables" / "counts.tex").read_text().splitlines()
    print(f"Spectrum checks, counts table and growth figure complete in {output}")


if __name__ == "__main__":
    main()
