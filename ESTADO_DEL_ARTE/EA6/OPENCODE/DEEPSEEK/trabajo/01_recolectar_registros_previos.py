#!/usr/bin/env python3
"""EA6: recoge los registros de fuentes de EA1–EA5 y la colección del investigador.

Salida: registros_ea1_a_ea5.json (lista de filas con cabecera y valores).
No modifica ningún registro de origen.
"""
import csv
import glob
import json
import os
import re
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(BASE, "..", "..", "..", ".."))


def main():
    out = []
    patos = sorted(glob.glob(os.path.join(ROOT, "EA[1-5]", "**", "REGISTRO_FUENTES_EA*.tsv"), recursive=True))
    patos.append(os.path.join(ROOT, "REGISTRO_COLECCION_INVESTIGADOR.tsv"))
    for f in patos:
        with open(f, encoding="utf-8", newline="") as fh:
            lector = csv.reader(fh, delimiter="\t")
            try:
                cab = next(lector)
            except StopIteration:
                print("vacío:", f, file=sys.stderr)
                continue
            for vals in lector:
                if not vals or not any((v or "").strip() for v in vals):
                    continue
                out.append({"bloque": os.path.relpath(f, ROOT).split(os.sep)[0],
                            "archivo": os.path.relpath(f, ROOT),
                            "cabecera": cab, "valores": vals})
    destino = os.path.join(BASE, "registros_ea1_a_ea5.json")
    with open(destino, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=0)
    print("filas", len(out), "->", destino)
    for o in out:
        d = dict(zip(o["cabecera"], o["valores"]))
        ref = d.get("Referencia") or d.get("Autores_anio") or d.get("Versión o tipo") or ""
        sha = [x for x in o["valores"] if re.fullmatch(r"[0-9a-f]{64}", (x or "").strip())]
        ruta = [x for x in o["valores"] if ".pdf" in (x or "").lower() or ".docx" in (x or "").lower()]
        print("\t".join([o["bloque"], o["valores"][0], ref[:58], sha[0][:10] if sha else "-",
                         (ruta[-1] if ruta else "-")[-56:]]))


if __name__ == "__main__":
    main()
