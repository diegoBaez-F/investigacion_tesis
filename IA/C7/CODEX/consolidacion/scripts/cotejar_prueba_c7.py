#!/usr/bin/env python3
"""Coteja composición, etiquetas, fuentes y raster de las páginas previas a C7."""
import re
from pathlib import Path
import subprocess
import sys


def run(*args):
    return subprocess.check_output(args)


def labels(path):
    pattern = re.compile(r"^\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]*)\}", re.M)
    return {name: (num, page) for f in path.rglob("*.aux")
            for name, num, page in pattern.findall(f.read_text())}


def rasters(pdf, last, path):
    path.mkdir(parents=True, exist_ok=True)
    run("pdftoppm", "-f", "3", "-l", str(last), "-r", "55", "-gray",
        str(pdf), str(path/"p"))
    return {int(f.stem.split("-")[-1]): f for f in path.glob("p-*.pgm")}


def verify(base, draft, tmp):
    old = labels(base)
    new = labels(draft)
    assert old and all(new[k] == v for k, v in old.items())
    print(f"Etiquetas previas conservadas: {len(old)}")
    for key, (num, page) in new.items():
        if key.startswith(("sec:c7_", "eq:c7_")):
            print(key, num, page)
    assert set(num for k,(num, _) in new.items() if k.startswith("eq:c7_")) == {
        f"2.{i}" for i in range(209,215)
    }
    for rel in ("capitulos", "tablas", "figuras", "bibliografia"):
        folders = base/rel
        for old_file in folders.rglob("*"):
            if not old_file.is_file() or old_file.suffix not in {".tex",".bib",".pdf",".png",".jpg"}:
                continue
            name = old_file.relative_to(base)
            path = draft/name
            data = old_file.read_bytes()
            other = path.read_bytes()
            if name.name in {"02_marco_teorico.tex","referencias.bib"}:
                assert other.startswith(data), name
            else:
                assert other == data, name
    print("Fuentes previas, tablas y figuras conservadas, con inclusión modular y anexado bibliográfico.")
    previous_last = int(new["sec:c7_integracion_validacion"][1])
    first = rasters(base/"main.pdf", previous_last, tmp/"oficial")
    second = rasters(draft/"main.pdf", previous_last, tmp/"prueba")
    assert set(first) == set(second) == set(range(3,previous_last+1))
    assert all(first[p].read_bytes() == second[p].read_bytes() for p in first)
    print(f"Rasters de la PDF 3 hasta la {previous_last} idénticos a 55 ppp.")
    log = (draft/"main.log").read_text()
    assert not re.search(r"(^!|undefined|^Overfull|^Underfull|Missing character|Rerun to get)",log,re.M)
    print("Registro final sin referencias indefinidas, cajas fuera de medida o errores.")


if __name__ == "__main__":
    verify(*map(Path,sys.argv[1:]))
