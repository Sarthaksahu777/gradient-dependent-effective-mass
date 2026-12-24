"""Build in isolated directories and render the current article package."""
import argparse
import subprocess
import tempfile
import shutil
from pathlib import Path
from PIL import Image, ImageOps

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, help="New directory for PDFs and contact sheets")
args = parser.parse_args()
if not __debug__:
    parser.error("Run without optimization to enable checks")
if args.output:
    args.output.mkdir(parents=True)
review = args.output or root / "verification"
papers = [("manuscript","main","main"), ("manuscript","supplementary","supplementary-material"),
          ("docs","research-summary","research-summary")]
for folder, source, name in papers:
    with tempfile.TemporaryDirectory(dir=review) as temp:
        cwd = Path(temp)/folder
        shutil.copytree(root/folder, cwd)
        latex = ["pdflatex","-halt-on-error","-interaction=nonstopmode","-jobname="+name,source+".tex"]
        commands = [latex]
        if folder == "manuscript":
            commands.extend([["bibtex",name],latex])
        commands.append(latex)
        for command in commands:
            result = subprocess.run(command,cwd=cwd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            if result.returncode or b"Warning--" in result.stdout:
                print(result.stdout.decode(errors="replace")[-1000:])
                raise RuntimeError(f"Failed build or bibliography warning in {command}")
        log = (cwd/(name+".log")).read_text(errors="replace")
        for line in log.splitlines():
            if "Warning" in line or "Overfull" in line:
                print(name,line)
        assert "undefined" not in log and "Overfull" not in log and "multiply defined" not in log
        shutil.copy2(cwd/(name+".pdf"),args.output or root/folder)
targets = [(args.output or root/f)/(n+".pdf") for f,_,n in papers]+sorted((root/"manuscript/figures").glob("*.pdf"))
for pdf in targets:
    with tempfile.TemporaryDirectory(dir=review) as tmp:
        subprocess.run(["pdftoppm","-scale-to","1100","-png",pdf,Path(tmp)/"page"],check=True)
        pages=sorted(Path(tmp).glob("*.png"))
        assert pages, pdf
        print(pdf.name,len(pages))
        if pdf.stem=="research-summary":
            assert len(pages)==1
        width=240 if len(pages)>1 else 650
        height=int(width*1.42) if pdf.parent.name!="figures" else 385
        cols=min(4,len(pages))
        sheet=Image.new("RGB",(cols*width,((len(pages)+cols-1)//cols)*height),"#dddfe0")
        for index,page in enumerate(pages):
            with Image.open(page) as im:
                sheet.paste(ImageOps.contain(im,(width-4,height-4)),(index%cols*width,index//cols*height))
        sheet.save(review/(pdf.stem+".png"))
