#!/usr/bin/env bash
set -euo pipefail
src=$(cd "$(dirname "$0")/.." && pwd)
repo=/home/dbaez/tesis_maestria
base=21e0fcec736a0ab4f2209361de8505f2fdd97718
draft=$(mktemp -d /tmp/prueba-c7.XXXXXX)
cd "$draft"
git -C "$repo" archive "$base" | tar -x
cp "$src/COMPOSICION_C7_FINAL.tex" capitulos/02_integracion_validacion.tex
cp "$src/figuras/fig_c7_riesgos_informacion.pdf" figuras/
printf '\n\\input{capitulos/02_integracion_validacion}\n' >> capitulos/02_marco_teorico.tex
printf '\n' >> bibliografia/referencias.bib
cat "$src/REFERENCIAS_C7_FINAL.bib" >> bibliografia/referencias.bib
printf 'Copia temporal: %s\n' "$draft"
latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex > compilacion.txt 2>&1
printf 'PDF provisional: %s/main.pdf\n' "$draft"
