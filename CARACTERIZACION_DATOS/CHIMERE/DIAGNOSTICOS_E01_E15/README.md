# Diagnósticos WRF–CHIMERE de los episodios E01–E15

Este expediente reúne los guiones, informes, tablas resumidas y figuras de los diagnósticos realizados entre el 27/12/2026 y el 31/12/2026 sobre las simulaciones WRF–CHIMERE de E01–E15:

- `balance_pm25_asuncion/`: copiado de `/home/dbaez/balance_pm25_asuncion_20261227`.
- `ciclo_diario_E01_E15/`: copiado de `/home/dbaez/ciclo_diario_E01_E15_20261228`.
- `cotejo_E13/`: copiado de `/home/dbaez/cotejo_E13_20261228`.
- `entrega_meteo_E01_E15/`: tablas, 60 figuras PDF y los 6 guiones (desde `.trabajo/`) de `/home/dbaez/entrega_meteo_E01_E15`.
- `estructura_3d_E01_E15/`: guiones, informe, 80 tablas y 3 figuras PDF de `/home/dbaez/estructura_3d_E01_E15_20261228`.
- `origen_penacho_E12/`: copiado de `/home/dbaez/origen_penacho_E12_20261228`.
- `recorrido_E10_E12/` y `recorrido_E13_E15/`: copiados de `/home/dbaez/recorrido_E10_E12_20261231` y `/home/dbaez/recorrido_E13_E15_20261231`.

## Recorrido del penacho simulado en E12

El subexpediente [recorrido del 30 de agosto de 2020](origen_penacho_E12/recorrido_30-08-2020/) archiva el atlas horario de PM₂,₅, viento y cortes verticales, el inventario de detecciones FIRMS y las tablas y figuras de GFAS y de emisiones preprocesadas. Sus 13 productos son copias del paquete entregado. `LEEME.txt` describe la ventana temporal, las fuentes guardadas, las transformaciones y el alcance del diagnóstico. `tiempos.txt` registra la ejecución original.

Se incluyen los cinco guiones originales. Para reproducir el análisis, copie el subexpediente a un directorio de trabajo y ejecute `firms.py`, `emisiones.py` y `recorrido.py` en el entorno de análisis de `cluster`. `malla.py` reúne las rutas y la geometría compartidas. Se requieren los archivos locales archivados, las bibliotecas del entorno `chimere-analysis` y `grib_get_data` de ecCodes. `empaquetar.py` arma el paquete de entrega y actualiza los tiempos de la copia de trabajo. Las sumas del subexpediente se verifican con `sha256sum -c SHA256SUMS.txt` desde su propio directorio.

## Archivos pesados conservados fuera de Git

| Producto excluido | Ubicación en disco local | Tamaño aprox. | Cómo se regenera |
|---|---|---:|---|
| Datos 3D extraídos, 3.513 fotogramas PNG y videos `.mp4` | `/home/dbaez/estructura_3d_E01_E15_20261228/datos/` y `salidas/` | 10,26 GiB | `scripts/orquestador.py` (`extraer3d.py`, `eventos.py`, `figuras.py`, `resumen_E01_E15.py`) sobre las salidas NetCDF WRF–CHIMERE de E01–E15. |
| Cortes intermedios `.npz` de balance | `/home/dbaez/balance_pm25_asuncion_20261227/cortes/` | 503 MB | `scripts/extraer.py`, `balance.py`, `analisis.py` y `especies.py`. |
| Caché `.trabajo/` (`.npz` WRF/FNL) de entrega meteorológica | `/home/dbaez/entrega_meteo_E01_E15/.trabajo/` | 299 MB | `scripts/regionales.py`, `fnl.py`, `completar_observados.py`, `completar_finales.py` y `verificar_entrega.py`. |
| Datos intermedios de ciclo diario y cotejo E13 | `/home/dbaez/ciclo_diario_E01_E15_20261228/datos/` y `/home/dbaez/cotejo_E13_20261228/datos/` | 7,7 MB | `scripts/extraer.sh` / `01_extraer.py` y `01_extraer_chimere.py` respectivamente. |

## Integridad

Las huellas SHA-256 de todos los archivos versionados en este expediente constan en `SHA256SUMS.txt` y se comprueban con `sha256sum -c SHA256SUMS.txt`.
