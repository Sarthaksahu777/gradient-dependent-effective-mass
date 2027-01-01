"""Build the article, supplement and summary from the bundled TeX and archived or fresh assets."""
import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def build(output, assets):
    output.mkdir(parents=True, exist_ok=False)
    version = subprocess.check_output(["pdflatex", "--version"], text=True, errors="replace")
    print(version.splitlines()[0], flush=True)
    latex = ["pdflatex", "-interaction=nonstopmode", "-halt-on-error"]
    if "MiKTeX" in version:
        latex.append("--disable-installer")
    with tempfile.TemporaryDirectory(prefix="gdem-paper-build-") as tmp:
        work = Path(tmp) / "manuscript"
        shutil.copytree(ROOT / "manuscript", work, ignore=shutil.ignore_patterns("pdf"))
        if assets:
            for relative in ("figures/growth.pdf", "figures/harmonics.pdf", "tables/counts.tex"):
                shutil.copyfile(assets / relative, work / relative)
        for source, target in (("main", "GDEM-Manuscript"), ("supplementary", "GDEM-Supplementary"), ("summary", "GDEM-Research-Summary")):
            commands = [[*latex, source + ".tex"]]
            if source == "main":
                commands.append(["bibtex", source])
            commands.extend([[*latex, source + ".tex"]] * 2)
            for command in commands:
                result = subprocess.run(command, cwd=work, capture_output=True, text=True,
                                        errors="replace")
                if result.returncode or "Warning--" in result.stdout:
                    print((result.stdout + result.stderr)[-5000:])
                    raise RuntimeError(f"Build failed: {command}")
            log = (work / f"{source}.log").read_text(errors="replace")
            unwanted = ("Overfull", "undefined references", "undefined citations", "multiply defined")
            trouble = [line for line in log.splitlines() if any(term in line for term in unwanted)]
            if trouble:
                raise ValueError("\n".join(trouble))
            shutil.copyfile(work / f"{source}.pdf", output / f"{target}.pdf")
            print(next(line for line in log.splitlines() if line.startswith("Output written")), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--assets", type=Path, help="A completed static reproduction output directory")
    options = parser.parse_args()
    build(options.output.resolve(), options.assets.resolve() if options.assets else None)

