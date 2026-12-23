# GFAS — Caracterización de datos y su incorporación en CHIMERE

**Corte:** 9 de diciembre de 2026.
**Ámbito:** GFAS v1.2 2019–2020 disponible en la infraestructura local, cadena emiFIRES y emisiones de fuego de los episodios CHIMERE E01–E15.
**Carácter:** solo lectura. No se descargaron datos, no se ejecutaron simulaciones, no se modificaron datos originales y no se hizo commit.

**Etiquetas:** **[V]** verificado directamente; **[D]** documentación o inventario previo; **[I]** inferencia.

---

## Documentos

| Documento | Contenido |
|---|---|
| [`UNIDAD_01.md`](UNIDAD_01.md) | Inventario físico, procedencia y productos originales conservados |
| [`UNIDAD_02.md`](UNIDAD_02.md) | Cobertura espacial/temporal, resolución y estructura de archivos |
| [`UNIDAD_03.md`](UNIDAD_03.md) | Variables, especies, unidades, FRP y alturas de inyección |
| [`UNIDAD_04.md`](UNIDAD_04.md) | Procesamiento GFAS → emiFIRES → `EMISf` → CHIMERE y trazabilidad E01–E15 |

## Tablas

| Archivo | Contenido |
|---|---|
| [`tablas/inventario_gfas_grib.tsv`](tablas/inventario_gfas_grib.tsv) | 48 archivos GRIB: tamaño, mensajes, variables, fechas, estado |
| [`tablas/variables_gfas_grib.tsv`](tablas/variables_gfas_grib.tsv) | 43 variables crudas: nombre, unidad, `paramId`, uso, muestra 2019-01-01 |
| [`tablas/variables_emisf_fem.tsv`](tablas/variables_emisf_fem.tsv) | 42 especies + 7 diagnósticos: masa molar, reactividad, unidades |
| [`tablas/mapeo_gfas_emisf.tsv`](tablas/mapeo_gfas_emisf.tsv) | Mapeo GFAS → especies CHIMERE, coeficientes y exclusiones |
| [`tablas/episodios_e01_e15.tsv`](tablas/episodios_e01_e15.tsv) | Cobertura de `EMISf`/`_fem` por episodio |
| [`tablas/inventario_emisf.tsv`](tablas/inventario_emisf.tsv) | 25 filas de inventario `EMISf` por nodo/episodio |
| [`tablas/inventario_fem.tsv`](tablas/inventario_fem.tsv) | 15 filas de inventario `_fem` por episodio |
| [`tablas/actividad_mensual_pm25.tsv`](tablas/actividad_mensual_pm25.tsv) | Días con PM2,5 > 0, celdas positivas y máximos por mes |

---

## Resumen en una tabla

| Concepto | Valor |
|---|---:|
| Archivos GRIB | 48 |
| Colecciones | 19 variables + 24 variables |
| Periodo | 2019-01-01 → 2020-12-31 |
| Días | 731 |
| Mensajes | 31.433 |
| Tamaño | 9,57 GiB (10,27 GB) |
| Malla | 310 × 265, 0,1° |
| Variables crudas | 43 |
| Variables usadas por emiFIRES | 39 |
| Variables excluidas | 4 |
| Especies `EMISf`/`_fem` | 42 |
| Días `EMISf`/`_fem` | 144 |
| Episodios | E01–E15 |

---

## Hallazgos principales

1. **La colección GFAS local está completa y validada:** 48 GRIB, 24 meses, 31.433 mensajes, 0 archivos con conteo incorrecto. **[V]**
2. **La colección original de 19 variables está congelada**; la complementaria de 24 variables se conserva aparte para reproducir la lista de emiFIRES. **[V]/[D]**
3. **GFAS es diario, no horario:** cada mensaje es un promedio `0–24 h`; emiFIRES lo replica a 24 horas y aplica un perfil diurno. **[V]**
4. **La resolución cruda es 0,1° (310×265);** la emisión CHIMERE es 219×199×15, ≈9 km Lambert. **[V]/[D]**
5. **39 de las 43 variables se usan.** `tcfire`, `nmhcfire`, `injh` y `apb` no entran en `EMISf`. **[V]**
6. **La FRP no escala las emisiones:** se usa para derivar `relsurf`/`cumburntarea`. **[V]**
7. **Solo `apt` y `mami` llegan como alturas al `EMISf`;** `injh` y `apb` se descartan. **[V]**
8. **CHIMERE verticaliza con `ifirevprof=1`** y escribe `_fem` en 15 niveles; los diagnósticos de altura no se conservan. **[V]/[D]**
9. **E01–E15 comparten el mismo esquema de fuego;** solo cambian fechas, meteorología y emisiones antropogénicas. **[V]**
10. **Hay discrepancias documentadas:** versión `v2022` vs código `v2023r2`, `sources` 42.710 vs 42.719, `offire` `dimensionless`/`percent`, FRP 50 vs 10 W m⁻² y `diurn=0` no leído. **[V]/[I]**

---

## Método

- Lectura de los 48 GRIB con `grib_count` y `eccodes`: tamaño, mensajes, variables, fechas, malla y unidades.
- Verificación de `mensajes == días_del_mes × variables` en cada archivo.
- Lectura de los scripts de adquisición y de sus logs.
- Lectura del código fuente `emiFIRES_CAMSv2023r2`: `readCAMSfiresCDF.F90`, `src2chimere4fires.F90`, `sectoremis_cams.F90`, `AGGREGATION_melchior` y `CAMS_specieslist.txt`.
- Lectura de los inventarios y cabeceras de `EMISf`/`_fem` en `wrf_chimere_scientific_products/inventory`.
- Contraste con `CARACTERIZACION_DATOS/CHIMERE/OPENCODE/` para la configuración efectiva de CHIMERE.
- Muestras de actividad en cuatro días (2019-08-19, 2019-09-12, 2020-09-02, 2020-09-15) y barrido mensual de `pm2p5fire` en los 731 días.

---

## Límites

- No se auditaron los valores de los 31.433 mensajes; se leyeron sus metadatos, se decodificó `pm2p5fire` en los 731 días y se muestrearon cuatro días completos para el resto de variables.
- No se calcularon hashes de 9,57 GiB; la integridad se basa en conteo, tamaño y secuencia.
- No están locales los NetCDF diarios de GFAS que alimentaron emiFIRES ni los `EMISf`/`_fem`.
- No se verificó la versión exacta del código que generó el producto `v2022`.
- No se resolvió la diferencia de 9 `sources` ni la forma exacta del perfil vertical.
- No se evaluó la calidad científica de GFAS ni se comparó con GFED/FINN.
- No se descargó, simuló, modificó ni commiteó nada.

---

## Conclusión

GFAS 2019–2020 está completo y es utilizable en la infraestructura local. La cadena documentada convierte un producto diario de 0,1° en emisiones horarias de 42 especies sobre la malla CHIMERE, con agregación química y verticalización. La mayor incertidumbre no está en la disponibilidad de GFAS, sino en la reproducibilidad exacta del `EMISf` (entrada NetCDF original, versión del código y diferencia de `sources`).
