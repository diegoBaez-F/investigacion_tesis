#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/dbaez/env/miniconda3/envs/env_asu/bin/python
for tarea in 01_pm 00_igra 02_sondeos 06_lluvia 03_fuegos 04_archivo_hysplit; do
    "$PY" -B "scripts/$tarea.py" >"salidas/$tarea.log" 2>&1
done
printf '%s\n' 'Procesamiento completado'
