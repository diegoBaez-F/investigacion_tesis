#!/bin/bash
set -eu
trap '' HUP
cd "$(dirname "$0")/.."
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/dbaez/env/miniconda3/envs/env_asu/bin/python

echo "[$(date -Is)] Iniciando flujo completo E13"
"$PY" -B scripts/ventana.py "$@" > salidas/00_ventana.log 2>&1

echo "[$(date -Is)] Descargando CMORPH y VIIRS GIBS faltantes"
"$PY" -B scripts/07_descargar_faltantes.py "$@" > salidas/07_descargas.log 2>&1

for tarea in 01_pm 00_igra 02_sondeos 05_era5_blh 06_lluvia 03_fuegos 04_archivo_hysplit 09_picos 10_figuras; do
    echo "[$(date -Is)] Ejecutando $tarea"
    "$PY" -B "scripts/$tarea.py" "$@" > "salidas/$tarea.log" 2>&1
done
echo "[$(date -Is)] Flujo completo E13 terminado con éxito"
