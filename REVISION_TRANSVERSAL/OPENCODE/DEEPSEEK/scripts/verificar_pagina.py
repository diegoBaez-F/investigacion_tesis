#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Imprime el texto de la página impresa solicitada de una fuente de la biblioteca.
Uso:
  python3 verificar_pagina.py CLAVE PAGINA_IMPRESA [PAGINA_FINAL] [--desplazamiento N] [--buscar PATRÓN]
Página impresa = página PDF + desplazamiento. Si no se indica, usa el desplazamiento
cotejado que figura en comun.py. Con --buscar muestra solo las líneas que coinciden
con la expresión regular. Solo lectura.
"""
import os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import ruta_pdf, DESPLAZAMIENTO


def texto(clave, pagina, desplazamiento=None):
    d = DESPLAZAMIENTO.get(clave) if desplazamiento is None else desplazamiento
    if d is None:
        raise SystemExit("Sin desplazamiento conocido para esta clave; indique --desplazamiento")
    pdf = pagina - d
    r = subprocess.run(["pdftotext", "-layout", "-f", str(pdf), "-l", str(pdf), ruta_pdf(clave), "-"],
                       capture_output=True, text=True).stdout
    return pdf, r


def main():
    a = sys.argv[1:]
    despl = None
    patron = None
    positional = []
    i = 0
    while i < len(a):
        if a[i] == "--desplazamiento":
            despl = int(a[i + 1]); i += 2
        elif a[i] == "--buscar":
            patron = a[i + 1]; i += 2
        else:
            positional.append(a[i]); i += 1
    clave = positional.pop(0)
    pags = [int(x) for x in positional]
    for p in range(pags[0], pags[-1] + 1):
        pdf, t = texto(clave, p, despl)
        print("=" * 78)
        print(f"{clave}: página impresa {p} (PDF {pdf})")
        print("=" * 78)
        if patron:
            for linea in t.splitlines():
                if re.search(patron, linea):
                    print("  " + linea.strip()[:200])
        else:
            print(t)


if __name__ == "__main__":
    main()
