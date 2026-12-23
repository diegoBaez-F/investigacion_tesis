# MADES — Inventario consolidado de disponibilidad observacional

**Corte:** 9 de diciembre de 2026.
**Ámbito:** red de calidad del aire del MADES (Paraguay), fuentes locales de `ADQUISICION_DATOS/MADES/` y `CARACTERIZACION_DATOS/MADES/`, más la adquisición controlada recién concluida.
**Carácter:** solo lectura y verificación. No se realizaron descargas nuevas, no se modificaron datos originales y no se hizo commit.

## Documentos

| Documento | Contenido |
|---|---|
| [`UNIDAD_01.md`](UNIDAD_01.md) | Antecedentes, fuentes, herramientas de verificación y método |
| [`UNIDAD_02.md`](UNIDAD_02.md) | Inventario consolidado: histórico + adquisición controlada |
| [`UNIDAD_03.md`](UNIDAD_03.md) | Cobertura nueva, solapamientos e integridad verificada |
| [`UNIDAD_04.md`](UNIDAD_04.md) | Vacíos de información, limitaciones y prioridades |
| [`PLAN_ADQUISICION/`](PLAN_ADQUISICION/README.md) | Plan de culminación: pendientes por estación/parámetro, olas P1–P3, estimaciones y JSON de descarga |

## Resumen en una tabla

| Métrica | Histórico | Adquisición controlada | Total local |
|---|---:|---:|---:|
| Archivos Parquet | 200 | 1.295 | 1.495 |
| Filas | 10.058.700 | 4.080.736 | 14.139.436 |
| Pares con datos locales | 93 | 99 | 160 |
| Estaciones con datos | 10 | 4 | 10 |
| Tamaño aparente | ≈98,8 MiB | ≈71,9 MiB | ≈170,7 MiB |
| Tamaño en disco | ≈106 MiB | ≈254 MiB | ≈360 MiB |

> Los 160 pares locales descuentan 32 pares compartidos entre histórico y controlada. El total de pares **declarados** es 274: 263 del catálogo actual más 11 de la estación archivada 4. De los 263 del catálogo, 114 no tienen copia local.

## Hallazgos principales

1. **La adquisición controlada está completa y verificada:** 1.295/1.295 tareas `completed`, 0 errores, 0 marcas nulas, 0 duplicados de marca y coincidencia exacta entre filas del Parquet y filas de las páginas crudas.
2. **La cobertura nueva es 2026:** por primera vez hay serie mensual del 1 de enero al 5 de diciembre de 2026 para las estaciones 1, 8, 9 y 10, con 33 parámetros y 3.964.677 registros brutos de 2026 (192 de ellos duplican una tarea de control de un solo día).
3. **El solapamiento con el histórico es exacto:** la re-descarga controlada de diciembre de 2025 reproduce fila a fila, marca a marca y valor a valor los Parquet históricos de esas cuatro estaciones (41.559 filas).
4. **Quedan 114 pares del catálogo sin ninguna copia local**, concentrados en las estaciones 2, 3, 5, 6 y 7 (gases secundarios, fracciones de PM, índices, ruido e interiores).
5. **No hay datos MADES locales de 2019–2020.** 2021 y 2022 existen solo como libros XLS legados de un canal genérico (`MADES_PARAGUAY`), sin identificación instrumental plena; 2023 combina XLS anual y Parquet desde fines de noviembre.
6. **2026 es un año exclusivamente asunceno:** las estaciones 2 (Costanera Oizom), 3 (Villa Elisa) y 5–7 (Itaipú) no tienen adquisición 2026, y la estación 4 (Campus UNA) está fuera del catálogo actual.

## Plan de culminación

El plan de descarga está en [`PLAN_ADQUISICION/`](PLAN_ADQUISICION/README.md). Resumen: **257 pares y 3.397 tareas pendientes**, con **18,3 millones de filas** y **184.422 solicitudes** estimadas, organizadas en tres olas: P1 (completar series existentes, ≈1,2 días), P2 (pares nuevos con conteo público, ≈2,3 días) y P3 (exploratorio sin conteo público, ≈4,9 días como cota superior). No se ha ejecutado ninguna descarga.

> Las cifras de filas y pares se calcularon con las herramientas existentes `mades_download.py status` y `verify`, y se contrastaron con las tablas de los expedientes previos. Los detalles y las etiquetas `[V]`/`[D]`/`[I]` están en cada unidad.
