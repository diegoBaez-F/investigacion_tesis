#!/usr/bin/env python3
"""Compara la prueba compilada con los auxiliares y PDF oficiales (sólo lectura)."""
import re
import subprocess
import sys
from pathlib import Path


def run(*args):
    return subprocess.check_output(args)


def labels(root):
    records = {}
    for source in root.rglob("*.aux"):
        for match in re.finditer(
            r"^\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]*)\}",
            source.read_text(), re.MULTILINE
        ):
            name, number, page = match.groups()
            records[name] = number, page
    return records


def raster(pdf, first, last, target):
    target.mkdir(parents=True, exist_ok=True)
    run("pdftoppm", "-f", str(first), "-l", str(last), "-r", "55", "-gray",
        str(pdf), str(target / "p"))
    return {int(p.stem.split("-")[-1]): p for p in target.glob("p-*.pgm")}


def pgm(path):
    magic, shape, levels, values = path.read_bytes().split(b"\n", 3)
    width, height = map(int, shape.split())
    assert magic == b"P5" and levels == b"255" and len(values) == width * height
    return width, height, values


def main(official, candidate, scratch):
    before, after = labels(official), labels(candidate)
    changed = {label: (value, after.get(label)) for label, value in before.items()
               if after.get(label) != value}
    # La bibliografía se desplaza al añadir el bloque; las etiquetas científicas conservan página.
    print(f"Etiquetas previas: {len(before)}, cambios: {changed}")
    assert before and not changed
    for key, value in sorted(after.items(), key=lambda item: item[1]):
        if key not in before:
            print(key, *value)
    for relative in ("capitulos", "figuras", "tablas"):
        for src in (official / relative).iterdir():
            if src.is_file() and src.suffix in (".tex", ".pdf", ".png", ".jpg"):
                dest = candidate / src.relative_to(official)
                if src.name == "02_marco_teorico.tex":
                    assert dest.read_bytes().startswith(src.read_bytes()), src
                else:
                    assert src.read_bytes() == dest.read_bytes(), src
    assert (candidate / "bibliografia/referencias.bib").read_bytes().startswith(
        (official / "bibliografia/referencias.bib").read_bytes()
    )
    print("Fuentes, tablas, figuras y bibliografía anteriores verificadas por bytes.")
    baseline = raster(official / "main.pdf", 3, 142, scratch / "oficial")
    proof = raster(candidate / "main.pdf", 3, 142, scratch / "prueba")
    assert set(baseline) == set(proof) == set(range(3, 143))
    diffs = [i for i in baseline if baseline[i].read_bytes() != proof[i].read_bytes()]
    assert diffs in ([], [142]), diffs
    print("Páginas 3–141: rasters idénticos a 55 ppp.")
    width, height, one = pgm(baseline[142])
    w2, h2, two = pgm(proof[142])
    assert (width, height) == (w2, h2)
    body_end = max(row for row in range(int(height * 0.925))
                   if min(one[row * width:(row + 1) * width]) < 255)
    assert one[:(body_end + 1) * width] == two[:(body_end + 1) * width]
    print(f"Página 142 compartida: identidad hasta la última fila con tinta del cuerpo previo ({body_end}).")
    log = (candidate / "main.log").read_text()
    assert not re.search(r"(^!|undefined|^Overfull|^Underfull|Rerun to get)", log, re.M)
    print("Registro final XeLaTeX sin errores, referencias/citas indefinidas ni cajas fuera de medida.")


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
