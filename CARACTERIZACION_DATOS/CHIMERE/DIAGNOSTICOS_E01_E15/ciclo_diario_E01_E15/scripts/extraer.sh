#!/bin/bash
# Reparte las fechas de E01-E15 entre cluster y compute-0-0 (solo lectura).
set -euo pipefail
cd "$(dirname "$0")/.."
PY=/home/dbaez/env/miniconda3/envs/chimere-analysis/bin/python
P=/opt/apps/chimere/projects/paraguay_fire_2024/08_chimere_runs_2019_2020
EST=$($PY -I -c "
import pandas as pd
d=pd.read_csv('/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/FIUNA/CARACTERIZACION_OBSERVACIONAL_MULTIFRACCION_DESARROLLO_2A/estaciones_fiuna.tsv',sep='\t')
print(','.join(f'{r.id}:{r.latitud}:{r.longitud}' for r in d.itertuples()))")
$PY -I -c "
import pandas as pd
e=pd.read_csv('/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/GFAS/OPENCODE/tablas/episodios_e01_e15.tsv',sep='\t')
print('\n'.join(sorted({d.strftime('%Y%m%d') for r in e.itertuples() for d in pd.date_range(r.inicio,r.fin_exclusivo,freq='D',inclusive='left')})))" > datos/fechas.txt
L=(); R=()
while read -r f; do if [ -f "$P/chim_paraguay_fnl_cams_gfas_${f}00_24_out.nc" ]; then L+=("$f"); else R+=("$f"); fi; done < datos/fechas.txt
echo "fechas: ${#L[@]} en cluster, ${#R[@]} en compute-0-0"
$PY -I scripts/01_extraer.py "$EST" "$(IFS=,; echo "${L[*]}")" > datos/chimere_cluster.csv &
p1=$!
ssh -o BatchMode=yes compute-0-0 "$PY -I - $EST $(IFS=,; echo "${R[*]}")" < scripts/01_extraer.py > datos/chimere_compute.csv &
p2=$!
wait $p1; wait $p2
echo terminado; wc -l datos/chimere_*.csv
