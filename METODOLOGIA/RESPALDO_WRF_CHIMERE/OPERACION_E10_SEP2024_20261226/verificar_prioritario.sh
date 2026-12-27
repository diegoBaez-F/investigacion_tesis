#!/usr/bin/env bash
set -euo pipefail

listas=$(cd -- "$(dirname -- "$0")" && pwd)
proyecto=/opt/apps/chimere/projects/paraguay_fire_2024
archivo=gdrive_archivo:WRF_CHIMERE_ARCHIVO
historico="$archivo/cluster/paraguay_fire_2024"
septiembre="$archivo/compute-0-0/paraguay_fire_2024_sep2024"

verificar_lote() {
    local origen="$1" destino="$2" lote="$3"
    printf '\n%s\n' "$lote"
    rclone check "$origen" "$destino" --one-way --checkers 4 \
        --files-from-raw "$listas/$lote.files" --combined "$listas/$lote.check"
}

verificar_lote "$proyecto" "$historico" 01_e10_proyecto
verificar_lote "$proyecto" "$septiembre" 02_sep2024_proyecto
verificar_lote /home/dbaez/investigacion_tesis \
    "$septiembre/evidencia_revision/investigacion_tesis" 03_sep2024_evaluacion
verificar_lote /home/dbaez/tesis/data/mades/raw \
    "$septiembre/evidencia_revision/MADES_originales" 04_sep2024_mades_originales
