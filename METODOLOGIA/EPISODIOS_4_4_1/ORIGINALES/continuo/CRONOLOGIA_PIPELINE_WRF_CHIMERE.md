# Cronología forense del pipeline

Se distingue **tiempo simulado UTC** de **tiempo real de ejecución PYT**. Los mtimes no prueban por sí solos autoría; se cruzaron con logs/journal cuando fue posible.

| Tiempo real observado | Tiempo simulado | Evento | Evidencia / clasificación |
|---|---|---|---|
| 2023 (mtime preservado) | climatología mensual | datasets LMDz/GOCART de origen | mtimes de BIGFILES; **CONFIRMADO** como antigüedad de archivos, no como fecha de copia a nodos |
| 2026-06-02 | — | binarios CHIMERE/XIOS construidos | mtime, `file`, `ldd`; **CONFIRMADO** |
| 2026-06-05 | dominio PARAGUAY | EFMAP_LAI y LU de dominio reutilizados | mtime/productos; **CONFIRMADO** |
| 2026-08-18→26 | E02–E13 | preparación de árboles WRF episódicos; generación WRF en varias fechas | mtimes de dirs/logs/SUCCESS; **CONFIRMADO**, comando manual exacto por episodio no siempre determinado |
| 2026-08-27→29 | E01/E14/E15 | creación de parfiles/launchers y comienzos CHIMERE en compute | mtimes/logs; **CONFIRMADO** |
| 2026-08-27→29 | 2019-07-19→25 | E01 completado | 7 logs/out/end; **CONFIRMADO** |
| 2026-08-29→31 | 2020-10-11→17 | E14 completado | 7 logs, retorno MPI0, final, NetCDF; **CONFIRMADO** |
| 2026-08-29→09-06 | 2020-11-20→26 | E15; recuperación lowmem de los dos últimos bloques | par lowmem/launcher recovery/logs; **CONFIRMADO** |
| 2026-08-30→09-01 | 2019-08-19→28 | E02 completado | 10 logs/out/end; **CONFIRMADO** |
| 2026-09-01→03 | 2019-09-06→12 | E03 completado con bloque solapado E04 | logs/output; atribución del 12 compartida |
| 2026-09-01 | 2019-09-12 | intento E04 terminó por OOM | log `.oom_20260901`; **CONFIRMADO** |
| 2026-09-03→06 | 2019-09-12→19 | E04 rerun/completado | 8 outputs/end/logs completos; **CONFIRMADO** |
| 2026-09-02→05 | 2019-09-27→10-03 | E05 completado | logs remotos, outputs; **CONFIRMADO** |
| 2026-09-05→07 11:58 | 2019-10-30→11-05 | E06 completado en cluster | logs y autostart; **CONFIRMADO** |
| 2026-09-06→08 | 2019-12-17→23 | E07 inició en compute, seis bloques completos y último activo | systemd/logs/outputs; **CONFIRMADO** |
| 2026-09-07 11:58 | 2019-12-28 | inicio E08 cluster | journal/systemd; **CONFIRMADO** |
| 2026-09-07→08 11:16 | 2019-12-28→30 | tres bloques E08 completos | logs/out/end; **CONFIRMADO** |
| 2026-09-08 11:16:33 | 2019-12-31→2020-01-01 | E08 falla al preparar emisurf enero dentro de EMI_2019 | journal status1 + TMP con symlink roto; **CONFIRMADO**. Mensaje exacto del log: **NO DETERMINADO** |
| 2026-09-08 15:29→15:31 | mismo bloque | creación bridge/par y reanudación E08 | mtimes + service active; **CONFIRMADO** |
| 2026-09-08 15:46 | E09 | transferencia intenta opción rsync no soportada | log 154658; **CONFIRMADO** |
| 2026-09-08 15:48 | E09 | transferencia rechaza destino no absoluto | log 154850; **CONFIRMADO** |
| 2026-09-08 16:07→16:19 aprox. | 2020-02-05→12 | transferencia E09 completa: 23/69 GiB/715.620 s | log 160720; **CONFIRMADO** |
| 2026-09-08 16:52→17:06 | E09 | par/launcher/unit/handoff preparados en compute | mtimes/status; **CONFIRMADO** |
| 2026-09-08 ~17:43 | E07 12-23; E08 12-31 | ambos procesos activos; handoff espera E07 | systemd/procesos/logs; **CONFIRMADO**, fotografía temporal |

## Cronología simulada maestra

E01 2019-07-19→26; E02 08-19→29; E03 09-06→13; E04 09-12→20; E05 09-27→10-04; E06 10-30→11-06; E07 12-17→24; E08 12-28→2020-01-04; E09 2020-02-05→12; E10 03-02→19; E11 07-27→08-03; E12 08-24→31; E13 09-02→10-05; E14 10-11→18; E15 11-20→27.

## Hechos históricos no fechables con precisión

- Compute habría tenido inicialmente sólo BC 000009–000012 y posteriormente 000001–000012: estado anterior **INFERIDO** del registro operacional aportado; no apareció log de copia ni snapshot. Estado actual 12+12 **CONFIRMADO**.
- Descarga/procesamiento exactos de GRIB 2019–2020: scripts y naming apuntan a NCEP FNL ds083.3, pero raw/log de descarga no está retenido; **NO DETERMINADO** como ejecución histórica exacta.
- Eliminación de bloques mensuales WPS y WRFOUT E14/E15: ausencia actual confirmada, autor/fecha/motivo **NO DETERMINADOS**.

