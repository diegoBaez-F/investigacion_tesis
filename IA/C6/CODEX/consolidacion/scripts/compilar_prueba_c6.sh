#!/usr/bin/env bash
# Compila exclusivamente en una copia temporal. Uso: bash scripts/compilar_prueba_c6.sh
set -euo pipefail
expediente=$(cd "$(dirname "$0")/.." && pwd)
tesis=/home/dbaez/tesis_maestria
base=edff96613f5bcc4e854e66324a6d36a25d889443
prueba=$(mktemp -d /tmp/prueba-C6.XXXXXX)
git -C "$tesis" archive "$base" | tar -x -C "$prueba"
cp "$expediente/COMPOSICION_C6_FINAL.tex" "$prueba/capitulos/02_preentrenamiento_transferencia.tex"
cp "$expediente/figuras/fig_c6_cuantizacion.pdf" "$prueba/figuras/"
cd "$prueba"
printf '\n\\input{capitulos/02_preentrenamiento_transferencia}\n' >> capitulos/02_marco_teorico.tex
printf '\n' >> bibliografia/referencias.bib
cat "$expediente/REFERENCIAS_C6_FINAL.bib" >> bibliografia/referencias.bib
printf 'Copia temporal: %s\n' "$prueba"
if ! latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex > compilacion.txt 2>&1; then
  tail -40 compilacion.txt >&2
  exit 1
fi
printf 'PDF provisional: %s/main.pdf\n' "$prueba"
