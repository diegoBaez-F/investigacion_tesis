import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

official, draft, delivery = (Path(p).resolve() for p in sys.argv[1:4])
original = Path(sys.argv[4]).resolve() if len(sys.argv) > 4 else delivery.parent

def run(*args):
    return subprocess.check_output(args)

def text_pages(pdf):
    return run("pdftotext","-layout",str(pdf),"-").decode().split("\f")[:-1]

old, new = (text_pages(p / "main.pdf") for p in (official, draft))
assert len(old) == 142 and len(new) == 150, (len(old),len(new))
differences = [i for i,(a,b) in enumerate(zip(old[:135],new[:135]),1) if a != b]
assert differences == [2], differences
print("PDF base 142 pp., prueba 150 pp. El texto de PDF 1–135 difiere sólo en el índice.")

def labels(root):
    s=(root/"capitulos/02_marco_teorico.aux").read_text()
    return {k:(n,p) for k,n,p in re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{([^}]+)\}", s, re.M)}
base, proof = labels(official), labels(draft)
assert len(base) == 224 and all(proof.get(k)==v for k,v in base.items()), len(base)
print(f"{len(base)} etiquetas precedentes conservan número y página.")
for k,v in proof.items():
    if k not in base:
        print(k,*v)
assert sorted(int(n[2:]) for k,(n,p) in proof.items() if k.startswith("eq:")) == list(range(1,197))
assert sorted(int(n[2:]) for k,(n,p) in proof.items() if k.startswith("fig:")) == list(range(1,26))

paths=run("git","-C",str(official),"ls-files","-z").decode().split("\0")[:-1]
exceptions={"capitulos/02_marco_teorico.tex","bibliografia/referencias.bib"}
for name in paths:
    if name not in exceptions and (name.endswith((".tex",".bib")) or name.startswith("figuras/")):
        assert (official/name).read_bytes() == (draft/name).read_bytes(), name
chapter="capitulos/02_marco_teorico.tex"
assert (draft/chapter).read_bytes()==(official/chapter).read_bytes()+b"\\input{capitulos/02_aprendizaje_profundo_secuencial}\n"
bib="bibliografia/referencias.bib"
assert (draft/bib).read_bytes()==(official/bib).read_bytes()+(delivery/"REFERENCIAS_C5_FINAL.bib").read_bytes()
assert (draft/"capitulos/02_aprendizaje_profundo_secuencial.tex").read_bytes()==(delivery/"COMPOSICION_C5_FINAL.tex").read_bytes()
assert (draft/"figuras/fig_c5_soporte_mascara.pdf").read_bytes()==(original/"figuras/fig_c5_soporte_mascara.pdf").read_bytes()
entry=r"\\entry\{([^}]+)\}"
ref_ids, pdf_ids = (re.findall(entry,(x/"main.bbl").read_text()) for x in (official,draft))
assert len(ref_ids)==34 and len(pdf_ids)==49 and pdf_ids[:34]==ref_ids
assert re.findall(r"^\s*\[(\d+)\]", "".join(new[146:]), re.M)==[str(i) for i in range(1,50)]
log=(draft/"main.log").read_text(errors="replace")
assert not re.search(r"undefined|(?:Overfull|Underfull) \\[hv]box|(?:LaTeX|Package \S+) Warning|^!", log,re.M)
assert not re.search(r" - (?:WARN|ERROR)\b", (draft/"main.blg").read_text())
print("Referencias [1]–[49], las primeras 34 conservadas. Sin remisiones indefinidas ni desbordamientos.")
with TemporaryDirectory(prefix="c5-raster-") as d:
    root=Path(d)
    for p,tag in ((official,"a"),(draft,"b")):
        run("pdftoppm","-r","72","-f","3","-l","135",str(p/"main.pdf"),str(root/tag))
    for i in range(3,136):
        assert (root/f"a-{i:03}.ppm").read_bytes()==(root/f"b-{i:03}.ppm").read_bytes(),i
print("Igualdad de rasters a 72 ppp en PDF 3–135. Fuentes y figuras previas preservadas.")
