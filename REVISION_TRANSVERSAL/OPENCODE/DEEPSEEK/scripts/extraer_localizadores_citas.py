#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Extrae todas las citas del capítulo 2 con sus localizadores (páginas, secciones,
ecuaciones, figuras) y las resume por clave bibliográfica.
Salidas: resultados/localizadores_citas.tsv y resultados/citas_por_clave.txt
Solo lectura.
"""
import os, re, collections, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import CAPITULO2, claves_bib, estado_documental, parsear_citas

AQUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(AQUI, "resultados")

filas = []
uso = collections.OrderedDict((k, []) for k in claves_bib())
for ruta in CAPITULO2:
    nombre = os.path.basename(ruta).replace("02_", "").replace(".tex", "")
    with open(ruta, encoding="utf-8") as f:
        lineas = f.read().splitlines()
    for i, linea in enumerate(lineas, 1):
        for cmd, pos, grupos in parsear_citas(linea):
            for pre, post, claves in grupos:
                nota = (pre or "") + (" | " if pre and post else "") + (post or "")
                for k in claves:
                    filas.append((nombre, i, cmd, nota, k))
                    if k in uso:
                        uso[k].append((nombre, i, nota))
                    else:
                        uso.setdefault(k, []).append((nombre, i, nota))

with open(os.path.join(RES, "localizadores_citas.tsv"), "w", encoding="utf-8") as f:
    f.write("archivo\tlinea\tcomando\tnota\tclave\n")
    for r in filas:
        f.write("\t".join(str(x).replace("\t", " ") for x in r) + "\n")

sin_nota = sum(1 for r in filas if not r[3])
con_nota = len(filas) - sin_nota
claves_registradas = set(claves_bib())
desconocidas = [k for k in uso if k not in claves_registradas]
estados = {k: estado_documental(k) for k in uso}
sal = []
sal.append("=" * 78)
sal.append("Citas del capítulo 2 por clave bibliográfica")
sal.append("=" * 78)
sal.append(f"Comandos de cita con grupos: {sum(1 for r in filas)} pares (nota, clave); "
           f"claves distintas: {len(uso)}")
sal.append(f"Pares con localizador explícito: {con_nota}; sin localizador: {sin_nota}")
sal.append(f"Claves citadas y ausentes en referencias.bib: {desconocidas}")
sal.append("")
for k, usos in uso.items():
    lib = estados[k]
    sal.append("-" * 78)
    sal.append(f"{k}  [{lib}]  {len(usos)} citas")
    vistas = []
    for arch, lin, nota in usos:
        if nota and nota not in vistas:
            vistas.append(nota)
    for v in vistas:
        sal.append(f"    {v}")
    archivos = collections.Counter(a for a, _, _ in usos)
    sal.append("    archivos: " + ", ".join(f"{a}({n})" for a, n in archivos.items()))

with open(os.path.join(RES, "citas_por_clave.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(sal) + "\n")
print("\n".join(sal[:6]))
print("...")
print("Disponibilidad documental:", dict(collections.Counter(estados.values())))
for estado in ("SIN_CATALOGAR", "ARCHIVO_NO_LOCALIZADO"):
    print(f"{estado}:", [k for k, valor in estados.items() if valor == estado])
