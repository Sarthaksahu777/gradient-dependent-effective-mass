"""Build the article, supplement and summary from the bundled TeX and archived or fresh assets."""
import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def build(output):
    output.mkdir(parents=True, exist_ok=True)
    version = subprocess.check_output(["pdflatex", "--version"], text=True, errors="replace")
    print(version.splitlines()[0], flush=True)
    latex = ["pdflatex", "-interaction=nonstopmode", "-halt-on-error"]
    if "MiKTeX" in version:
        latex.append("--disable-installer")
    with tempfile.TemporaryDirectory(prefix="gdem-paper-build-") as tmp:
        work = Path(tmp) / "manuscript"
        work.mkdir()
        for name in ['layout.tex','references.bib']:
            shutil.copyfile(ROOT/'manuscript'/name,work/name)
        shutil.copytree(ROOT/'manuscript'/'derivations',work/'derivations')
        for item in (ROOT/'evolution').iterdir():
            if item.suffix in ('.tex','.bib'):
                shutil.copyfile(item,work/item.name)
        for source, target in (('paper','GDEM-Evolution'),('supplement','GDEM-Evolution-Supplement'),('summary','GDEM-Evolution-Summary')):
            commands = [[*latex, source + ".tex"]]
            if source == "paper":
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
    build(parser.parse_args().output.resolve())
