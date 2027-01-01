# Historias físicas de los episodios E01–E15 (2019–2020)

Este expediente versiona las fichas (`ficha.md`), índices (`salidas/README.md` / `epigrafes.md`), guiones, tablas resumidas y figuras finales (PDF en E04–E15, incluidos `fig_*_viirs.pdf`, y PNG en E01–E03 donde no existen PDF) de los quince episodios, junto con los guiones comunes de descarga (`descarga_comun/`) y las síntesis (`sintesis/`).

- `E01/` a `E15/`: copiados de `/home/dbaez/historia_fisica_E01_20261231` a `/home/dbaez/historia_fisica_E15_20270101`.
- `descarga_comun/`: guiones de `/home/dbaez/historia_fisica_E02_E15_20261231/scripts/`.
- `sintesis/`: copiados de `fichas_E01_E04_20270101`, `historia_humo_hysplit_E01_E04_20261231`, `historia_humo_indice_E01_E04_20261231` y `tabla_comparativa_E01_E15_20261231`.

## Archivos pesados o descargables conservados fuera de Git

| Producto excluido | Ubicación en disco local | Tamaño aprox. | Cómo se regenera |
|---|---|---:|---|
| Datos descargados por episodio (CMORPH, VIIRS GIBS, IGRA, METAR, FIRMS MODIS) | `/home/dbaez/historia_fisica_E01_20261231/datos/` .. `E15_20270101/datos/` y `/home/dbaez/historia_fisica_E02_E15_20261231/datos/` | 3,27 GiB | `descarga_comun/scripts/bajar_cmorph_gibs.py`, `bajar_metar.sh` y `scripts/07_descargar_faltantes.py` (en E13–E15) desde NOAA/NCEI (CMORPH), NASA GIBS (VIIRS), NASA FIRMS y IEM (METAR). |
| Corridas HYSPLIT leídas (sin reejecutar el modelo) | `/home/dbaez/paso4_humo_serie_20261227/runs/` y `/home/dbaez/historia_fisica_E01..E04_20261231/hysplit/` | 9,76 GiB | Ver `CARACTERIZACION_DATOS/HYSPLIT_PROCEDENCIA/README.md`. |
| Tablas crudas o derivables grandes (`fuegos_region.csv`, `fiuna_5min_*.csv`, `aod_modis_region.csv.gz`), `residencia_hysplit.npz`, PNG duplicados de E04–E15 y logs | `/home/dbaez/historia_fisica_E*_202*/salidas/` | ~310 MB | Ejecutar `scripts/procesar.sh` y `scripts/10_figuras.py` en la carpeta del episodio correspondiente usando los datos descargados y el archivo local de FIUNA, ERA5 BLH y HYSPLIT. |

## Integridad

Las huellas SHA-256 de todos los archivos versionados en este expediente constan en `SHA256SUMS.txt` y se comprueban con `sha256sum -c SHA256SUMS.txt`.
