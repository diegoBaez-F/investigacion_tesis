#!/bin/bash
# Espera la lectura de AOD y las comparaciones de PM2,5; luego AOD, union y figuras.
cd "$(dirname "$0")/.." || exit 1
PY=/home/dbaez/env/miniconda3/envs/env_asu/bin/python; export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
while pgrep -u "$USER" -f 'scripts/02_aod.py|scripts/03_comparar.py pm' >/dev/null; do sleep 20; done
for f in salidas/aod_2019.csv salidas/aod_2020.csv salidas/A_pm.csv salidas/B_pm.csv; do [ -s $f ] || { echo "FALLO: falta $f"; exit 1; }; done
$PY scripts/03_comparar.py aod > salidas/03_aod.log 2>&1 && $PY scripts/06_unir.py && $PY scripts/04_figuras.py && echo TERMINADO "$(date)" || echo "FALLO $(date)"
