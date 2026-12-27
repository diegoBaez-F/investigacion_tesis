#!/usr/bin/env bash
set -euo pipefail

if [[ $# != 2 || ! "$1" =~ ^(prioritario|auxiliar)$ || ! "$2" =~ ^(--dry-run|--copiar)$ ]]; then
    printf 'Uso: bash %s {prioritario|auxiliar} {--dry-run|--copiar}\n' "$0" >&2
    exit 2
fi

listas=$(cd -- "$(dirname -- "$0")" && pwd)
proyecto=/opt/apps/chimere/projects/paraguay_fire_2024
archivo=gdrive_archivo:WRF_CHIMERE_ARCHIVO
e10="$archivo/cluster/paraguay_fire_2024"
sep="$archivo/compute-0-0/paraguay_fire_2024_sep2024"
opciones=(--checksum --immutable --bwlimit 7.5M --transfers 2 --checkers 4
          --drive-chunk-size 64M --drive-stop-on-upload-limit --stats 30s)
if [[ "$2" == --dry-run ]]; then
    opciones+=(--dry-run)
fi

copiar_lote() {
    rclone copy "$1" "$2" --files-from-raw "$listas/$3.files" "${opciones[@]}"
}

if [[ "$1" == prioritario ]]; then
    copiar_lote "$proyecto" "$e10" 01_e10_proyecto
    copiar_lote "$proyecto" "$sep" 02_sep2024_proyecto
    copiar_lote /home/dbaez/investigacion_tesis "$sep/evidencia_revision/investigacion_tesis" 03_sep2024_evaluacion
    copiar_lote /home/dbaez/tesis/data/mades/raw "$sep/evidencia_revision/MADES_originales" 04_sep2024_mades_originales
else
    copiar_lote "$proyecto" "$e10" 05_e10_netcdf_adicionales
    copiar_lote "$proyecto" "$sep" 06_sep2024_emisf
fi
