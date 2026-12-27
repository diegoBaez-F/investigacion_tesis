# Evidencia y trazabilidad de la revisión de §5.3.1

- **Expediente base:** [Caracterización FIRMS–GFAS](../../CARACTERIZACION_DATOS/GFAS/CARACTERIZACION_INCENDIOS_FIRMS_GFAS/RESUMEN.md), commit de origen `2ed61fc`. Se verificaron las 13 entradas de su manifiesto SHA-256. Se cotejaron los resultados de §5.3.1 con las tablas 01, 02 y 04 del expediente.
- **Ventana y geometría:** 30 fechas de inicio diario UTC para cada septiembre en GFAS. En los GRIB de 2019 y 2020 se verificaron los promedios de 00 a 24 UTC, la fecha final de validez y la ausencia de días duplicados o faltantes. En los NetCDF diarios de 2024 se comprobaron las marcas de las 00 UTC y la identidad geométrica de los recortes. La equivalencia con GRIB disponible para el 1–12 de septiembre de 2024 se apoya en la comprobación previa del expediente. Extensión 73,80–43,20° O y 36,50–10,20° S, con 80.478 celdas de 0,1°, 64.841 continentales y 30.707 con centro interior a la huella WRF–CHIMERE. Se conservó la máscara continental y la huella Lambert del expediente. Límites nacionales y litorales de Natural Earth, escala 1:50 millones, a partir de la copia local. Coordenadas de referencia de Asunción: 25,30° S, 57,60° O.
- **Integración:** se acumuló el flujo diario de PM₂,₅ en kg m⁻² s⁻¹ con 86.400 s por día y se convirtió a t km⁻². Para las masas en kt se integró por el área esférica de cada celda. Los 90 campos continentales son finitos y no negativos. Se reprodujeron las cuatro masas de septiembre en la tabla 02 y la masa total y fracción interior de 2024 de la tabla 04, con la precisión de publicación. La escala común cubre de 0,01 a 100 t km⁻² con una categoría para valores positivos inferiores; el máximo conjunto observado es 82,99 t km⁻².
- **Fracciones de celdas y de área:** el 80,57 % de las celdas de la malla se clasifica como continental y el 47,36 % de estas celdas tiene el centro dentro de WRF–CHIMERE. Con la suma de áreas esféricas de las celdas completas, los denominadores correspondientes son 9.055.616,8 km² (malla) y 7.377.248,7 km² (celdas continentales). El conjunto interior suma 3.472.657,1 km². Las fracciones de área son 81,47 % y 47,07 %, respectivamente. No son superficies de polígonos de costa o del contorno del modelo.
- **VIIRS:** se reutilizaron las filas mensuales y anuales de la tabla 01. Se conserva el criterio de detecciones de incendios de vegetación con FRP positiva y la exclusión de los 36 días de cobertura indeterminada. Para la presentación se convirtieron los MW a GW. La clasificación anual y la excepción estacional de 2023 proceden de esas mismas tablas.
- **Sensibilidad al hueco de VIIRS en septiembre de 2024:** al excluir el día 26 también en las tres integraciones de GFAS, las masas continentales resultan 759,1, 621,3 y 1.377,9 kt en 2019, 2020 y 2024. El orden de los tres meses se conserva. Los mapas mantienen el mes completo disponible en GFAS.
- **Asignación aproximada por país:** se asignan celdas por coordenada central dentro de los polígonos de Natural Earth. El remanente continental sin asignar es inferior al 0,007 % de la masa de cada mes. La extensión de la figura incluye solo parte de algunos países.

## Archivos de evidencia y reproducción

| Archivo | Contenido |
|---|---|
| [comparacion_septiembre.tsv](comparacion_septiembre.tsv) | Masas continentales, interiores y exteriores, disponibilidad y resultados VIIRS para los tres meses. |
| [distribucion_nacional.tsv](distribucion_nacional.tsv) | Integración por país dentro de la extensión común. |
| [integracion_diaria_gfas.tsv](integracion_diaria_gfas.tsv) | Las 90 integraciones diarias, rutas fuente y SHA-256 de cada campo de flujo recortado. |
| [serie_viirs_2019_2025.tsv](serie_viirs_2019_2025.tsv) | Filas mensuales y anuales reutilizadas de la tabla 01. |
| [campos_septiembre.npz](campos_septiembre.npz) | Campos mensuales de PM₂,₅ en t km⁻², coordenadas y máscaras. |
| [reproducir.py](reproducir.py) | Generador local de las figuras y tablas. Lee únicamente los insumos existentes. |

Desde la raíz de `investigacion_tesis`, con el entorno `env_asu`:

```bash
python RESULTADOS/REVISION_5_3_1/reproducir.py
```
