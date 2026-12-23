# UNIDAD 01 — Inventario físico, procedencia y productos originales conservados

**Corte:** 9 de diciembre de 2026.
**Ámbito:** datos GFAS disponibles en la infraestructura local, con foco en el árbol `/home/dbaez/pm25_ml_experiment/01_data_raw/fire_external/`, y productos derivados de la cadena emiFIRES/CHIMERE documentados en `wrf_chimere_scientific_products/inventory` y en `CARACTERIZACION_DATOS/CHIMERE/OPENCODE/`.
**Carácter:** solo lectura. No se descargaron datos, no se ejecutaron simulaciones, no se modificaron archivos originales y no se hizo commit.

**Etiquetas:** **[V]** verificado directamente en esta unidad; **[D]** recuperado de documentación o inventarios previos; **[I]** inferencia explícita.

---

## 1. Resumen ejecutivo

1. **La colección GFAS local está completa para 2019–2020:** 48 archivos GRIB mensuales, 24 meses sin interrupción, 31.433 mensajes y **9,57 GiB** (10,27 GB). **[V]**
2. Se conservan **dos colecciones separadas**: la original de **19 variables** (`gfas/`) y una complementaria de **24 variables** (`gfas_emifires_additional/`) creada para reproducir la lista de emiFIRES. **[V]**
3. La colección original está **congelada**: el script de adquisición no la sobrescribe y el complemento se escribe en un árbol distinto. **[D]**
4. **Todos los archivos pasan la validación de conteo:** el número de mensajes coincide exactamente con `días del mes × variables` (19 o 24). No hay archivos truncados ni meses faltantes. **[V]**
5. **Cada mensaje es un promedio diario** (`stepType=avg`, `stepRange=0-24`) sobre una malla regular de **310×265 celdas de 0,1°**. **[V]**
6. **El dominio efectivo** es latitud −10,15° a −36,55° y longitud −73,95° a −43,05°: cubre Sudamérica y el Atlántico adyacente, dentro del área solicitada a ADS. **[V]**
7. **Las 43 variables crudas** se reparten en 19 originales + 24 complementarias. La cadena emiFIRES usa **39** y excluye **4** (`tcfire`, `nmhcfire`, `injh`, `apb`). **[V]**
8. **El producto intermedio `EMISf` no está local:** está en el clúster, en `/opt/apps/chimere/projects/paraguay_fire_2024/04_data_processed/emifires/PARAGUAY-CAMS/`. Se conserva su inventario de 25 filas (144 días únicos, 42 especies, 219×199, 24 h). **[D]**
9. **La salida `_fem` de CHIMERE tampoco está local:** se documenta por el inventario previo y por la caracterización CHIMERE. Son 42 especies en 15 niveles, con 24 estados por día. **[D]/[V]**
10. **No se recalcularon hashes de los 9,57 GiB.** La validación se basa en tamaño, `grib_count`, secuencia temporal y cabeceras; no en comparación byte a byte. **[V]/[I]**

---

## 2. Método, criterios y límites

### 2.1 Operaciones realizadas

- Enumeración de `gfas/` y `gfas_emifires_additional/` con `find` y `stat`.
- Conteo de mensajes GRIB con `grib_count` y lectura de metadatos con `eccodes` (`shortName`, `name`, `units`, `paramId`, `dataDate`, `stepRange`, `stepType`, `gridType`, `Ni`, `Nj`, coordenadas).
- Verificación de que cada archivo tuviera `días_del_mes × variables` mensajes.
- Lectura de los scripts de adquisición y de sus registros (`gfas_2019_2020.log`, `download_2019_2020.log`).
- Lectura del paquete fuente `emiFIRES_CAMSv2023r2.tar.gz` y de sus rutinas de conversión.
- Lectura de los inventarios previos `data_products.csv`, `ancillary_variables.csv`, `chimere_variables.csv`, `netcdf_samples.csv` y `episodes.csv`.
- Contraste con `CARACTERIZACION_DATOS/CHIMERE/OPENCODE/` para la configuración efectiva de CHIMERE.

### 2.2 Criterios

- **Archivo original:** GRIB mensual descargado de ADS, sin conversión ni remuestreo.
- **Mensaje:** un campo GRIB diario para una variable, un día y una malla.
- **Colección original:** la de 19 variables, descargada primero y declarada inmutable.
- **Colección complementaria:** la de 24 variables, creada después para completar la lista de emiFIRES.
- **Producto derivado:** `EMISf` (NetCDF diario de emisiones) y `_fem` (diagnóstico 3D de CHIMERE), ambos en el clúster.
- **Etiquetas:** **[V]**, **[D]**, **[I]**.

### 2.3 Límites

- No se auditaron los valores de los 31.433 mensajes; se leyeron sus metadatos, se decodificó `pm2p5fire` en los 731 días para la tabla mensual y se muestrearon cuatro días completos para el resto de variables.
- No se calcularon hashes de 9,57 GiB; la unicidad y la integridad se basan en conteo y cabeceras.
- No se dispone localmente de los NetCDF diarios de GFAS que alimentaron emiFIRES ni de los `EMISf`/`_fem`; solo de sus inventarios y cabeceras.
- No se verificó la calidad científica de los datos ni se compararon con inventarios alternativos (GFED, FINN, etc.).
- No se modificó ni se reorganizó ningún archivo.

---

## 3. Procedencia

### 3.1 Producto

| Aspecto | Valor | Etiqueta |
|---|---|---|
| Dataset ADS | `cams-global-fire-emissions-gfas` | [D] |
| Producto | GFAS v1.2 | [D] |
| Variables | 19 originales + 24 complementarias | [V] |
| Periodo | 2019-01-01 a 2020-12-31 | [V] |
| Frecuencia | diaria (`stepRange 0-24`, `stepType avg`) | [V] |
| Formato | GRIB edición 1, centro `ecmf` | [V] |
| Malla | `regular_ll`, 310×265, 0,1° | [V] |
| Dominio solicitado | N −10,1; W −74,0; S −36,6; E −43,0 | [D] |
| Dominio efectivo | lat −10,15…−36,55; lon −73,95…−43,05 | [V] |
| Nivel | superficie (`typeOfLevel=surface`, `level=0`) | [V] |

### 3.2 Scripts y registros

| Elemento | Ruta | Papel |
|---|---|---|
| Descarga original | `09_scripts/fire/acquisition/download_gfas_2019_2020.py` | 19 variables, 24 meses, GRIB |
| Descarga complementaria | `09_scripts/fire/acquisition/download_gfas_emifires_missing.py` | 24 variables, un mes por ejecución |
| README de productos | `09_scripts/fire/acquisition/README_fire_products.md` | Dominio, variables y validación |
| Log original | `02_logs/fire_external/gfas_2019_2020.log` | Descarga 2026-08-15 |
| Log complementario | `logs/gfas_emifires_additional/download_2019_2020.log` | Descarga 2026-08-16/17 |
| Fuente emiFIRES | `Descargas/emiFIRES_CAMSv2023r2.tar.gz` | Código de la cadena GFAS→CHIMERE |

**Lectura [V]/[D]:** la colección original se descargó el 2026-08-15; la complementaria, entre el 2026-08-16 y el 2026-08-17. Ambas usan el mismo dominio y el mismo producto GFAS v1.2. La colección original está declarada como congelada en el README y el script complementario escribe en un árbol separado.

---

## 4. Inventario físico

### 4.1 Totales por colección y año

| Colección | Año | Archivos | Bytes | GiB | Mensajes | Variables | Cobertura |
|---|---:|---:|---:|---:|---:|---:|---|
| Original | 2019 | 12 | 2.249.605.230 | 2,095 | 6.935 | 19 | 2019-01-01 → 2019-12-31 |
| Original | 2020 | 12 | 2.255.768.532 | 2,101 | 6.954 | 19 | 2020-01-01 → 2020-12-31 |
| Complementaria | 2019 | 12 | 2.879.482.080 | 2,682 | 8.760 | 24 | 2019-01-01 → 2019-12-31 |
| Complementaria | 2020 | 12 | 2.887.371.072 | 2,689 | 8.784 | 24 | 2020-01-01 → 2020-12-31 |
| **Total** | **2019–2020** | **48** | **10.272.226.914** | **9,567** | **31.433** | **43** | **731 días** |

- Tamaño mínimo de archivo: **164,58 MiB** (febrero de 2019, original).
- Tamaño máximo: **233,23 MiB** (meses de 31 días, complementaria).
- Mensajes: 13.889 originales + 17.544 complementarios = **31.433**.
- Días: 365 (2019) + 366 (2020) = **731**.

### 4.2 Validación de mensajes

| Comprobación | Resultado |
|---|---|
| Archivos con `grib_count == días × variables` | **48/48** |
| Archivos con error | **0** |
| Meses faltantes | **0** |
| Secuencia mensual | 2019-01 → 2020-12, continua |
| `first_dataDate` / `last_dataDate` | coinciden con el primer y último día del mes |
| Mensajes originales | 13.889 = 731 × 19 |
| Mensajes complementarios | 17.544 = 731 × 24 |

**Lectura [V]:** la colección es físicamente completa. La prueba no detecta truncamientos ni archivos parciales. No se comprobó que los valores sean físicamente plausibles en todos los días; solo la estructura.

### 4.3 Estructura de un archivo

| Elemento | Valor |
|---|---|
| Contenedor | GRIB edición 1 |
| Centro | `ecmf` |
| `generatingProcessIdentifier` | 136 |
| `productDefinitionTemplateNumber` | 8 (promedio/accumulación temporal) |
| `dataType` | `ga` |
| `stepType` | `avg` |
| `stepRange` | `0-24` |
| Malla | `regular_ll` |
| `Ni × Nj` | 310 × 265 = 82.150 celdas |
| Resolución | 0,1° × 0,1° |
| Nivel | superficie, nivel 0 |
| Unidades de flujo | `kg m**-2 s**-1` |
| Unidades de FRP | `W m**-2` |
| Unidades de altura | `m` |
| `offire` | `dimensionless` en GRIB; valores observados 0–5,7 |

> La etiqueta `dimensionless` de `offire` es engañosa: los valores observados (máximo 5,69; media 2,0 en días de quema) indican **porcentaje**, no fracción 0–1. El producto `EMISf` lo etiqueta como `percent`. Se documenta como discrepancia de metadatos, no se corrige. **[V]/[I]**

---

## 5. Productos originales y derivados

### 5.1 Qué se conserva localmente

| Producto | Ruta | Formato | Estado |
|---|---|---|---|
| GFAS original 19 variables | `01_data_raw/fire_external/gfas/{2019,2020}/` | GRIB mensual | Completo, congelado |
| GFAS complementario 24 variables | `01_data_raw/fire_external/gfas_emifires_additional/{2019,2020}/` | GRIB mensual | Completo |
| Scripts de descarga | `09_scripts/fire/acquisition/` | Python | Conservados |
| Registros de descarga | `02_logs/` y `logs/gfas_emifires_additional/` | Texto | Conservados |
| Código emiFIRES | `Descargas/emiFIRES_CAMSv2023r2.tar.gz` | Tar GZ | Conservado |

### 5.2 Productos derivados (no locales)

| Producto | Ruta en el clúster | Formato | Inventario |
|---|---|---|---|
| `EMISf` diario | `04_data_processed/emifires/PARAGUAY-CAMS/EMISf_PARAGUAY_YYYYMMDD.nc` | NetCDF4 | 25 filas, 144 días únicos, 219×199, 24 h, 42 especies, `sources` 42.710/42.719 |
| `_fem` CHIMERE | `08_chimere_runs_2019_2020/chim_*_fem.nc` | NetCDF4 | 15 episodios, 50 variables, 219×199×15, 24 h |
| `_out` CHIMERE | `08_chimere_runs_2019_2020/chim_*_out.nc` | NetCDF4 | 144 días únicos, 141 variables |

**Lectura [D]:** los productos derivados no están en el árbol local. Su inventario procede de la base `wrf_chimere_scientific_products/inventory`, generada por un sondeo previo del clúster, y de la caracterización CHIMERE. No se volvieron a abrir los NetCDF remotos en esta unidad.

### 5.3 Tamaños de los derivados

| Producto | Archivos | Volumen | Etiqueta |
|---|---:|---:|---|
| `EMISf` (todas las filas del inventario, con duplicados de nodo) | 278 | ≈56,06 GB | [D] |
| `EMISf` único (144 días) | 144 | ≈29,04 GB | [D] |
| `_fem` (snapshot, E13 con 25 días) | 136 | ≈357,9 GB | [D] |
| `_fem` final estimado (E13 con 33 días) | 144 | ≈378,8 GB | [D]/[I] |
| `_out` | 144 | ≈1.599 GB | [D] |

> El `EMISf` es el producto que realmente consume CHIMERE. La colección GRIB local es la materia prima reconstruida; no se debe confundir con los NetCDF diarios que usó emiFIRES en el clúster.

---

## 6. Qué falta y qué no puede afirmarse

| Vacío | Consecuencia |
|---|---|
| No están locales los NetCDF diarios de GFAS que alimentaron emiFIRES | No se puede reproducir byte a byte el `EMISf` desde el GRIB local; solo se puede reproducir la cadena documentada. |
| No están locales los `EMISf` ni los `_fem` | La verificación de valores y de la vertical se apoya en inventarios y cabeceras previas. |
| No hay hashes de los 9,57 GiB | La integridad se basa en `grib_count`, tamaño y secuencia, no en SHA-256. |
| No se auditó la calidad física | No se sabe si hay valores anómalos, sesgos o detecciones falsas. |
| No se resolvió la diferencia de `sources` 42.710 vs 42.719 | Puede afectar al número de celdas con fuego y a la masa total. |

---

## 7. Síntesis

La infraestructura local conserva una **base GFAS 2019–2020 completa y verificable**: 48 GRIB mensuales, 9,57 GiB, 31.433 mensajes, 43 variables, malla 0,1° y promedio diario. La colección original de 19 variables está separada de la complementaria de 24 variables, y ambas respetan el dominio sudamericano. Los productos `EMISf` y `_fem` existen en el clúster y se documentan a partir de inventarios previos; no están locales. La cadena de transformación se estudia en la UNIDAD 04.
