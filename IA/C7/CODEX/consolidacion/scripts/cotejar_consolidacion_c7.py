#!/usr/bin/env python3
"""Cotejo documental con la entrega original, antes de revisar la prueba PDF."""
from hashlib import sha256
from pathlib import Path
import re

final = Path(__file__).resolve().parents[1]
original = final.parent

manifest = (original / "SHA256SUMS_C7.txt").read_text().splitlines()
assert len(manifest) == 26
for row in manifest:
    expected, rel = row.split(maxsplit=1)
    assert sha256((original / rel).read_bytes()).hexdigest() == expected, rel
print("Entrega original: verificadas 26 huellas.")

for rel in ("INVENTARIO_EXPERIMENTAL_C7.md", "REGISTRO_MECANISMOS_INTEGRACION_C7.tsv",
            "REGISTRO_HIPOTESIS_ESTIMANDOS_C7.tsv", "verificacion/FUENTES_C7.tsv"):
    assert (final / rel).read_bytes() == (original / rel).read_bytes(), rel
assert (final / "REFERENCIAS_C7_FINAL.bib").read_bytes() == (
    original / "REFERENCIAS_PROPUESTAS_C7.bib").read_bytes()
print("Inventario, mecanismos, hipótesis, fuentes y 13 referencias idénticos.")

rel = "REGISTRO_AFIRMACIONES_C7.tsv"
old = (original / rel).read_text().splitlines()
new = (final / rel).read_text().splitlines()
assert len(old) == 29 and new[:len(old)] == old
ids = [row.split("\t")[0] for row in new[1:]]
assert ids == [f"C7-{index:02d}" for index in range(1, 43)]
print("28 afirmaciones originales preservadas y 14 altas únicas.")

eqs = re.compile(r"\\begin\{equation\}.*?\\end\{equation\}", re.S)
old_eq = eqs.findall((original / "COMPOSICION_C7.tex").read_text())
new_eq = eqs.findall((final / "COMPOSICION_C7_FINAL.tex").read_text())
assert len(new_eq) == 6 and new_eq == old_eq
print("Seis ecuaciones numeradas y etiquetas de C7 idénticas.")
