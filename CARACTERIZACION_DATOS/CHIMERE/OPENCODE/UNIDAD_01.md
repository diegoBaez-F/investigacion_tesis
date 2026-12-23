# UNIDAD 01 — Inventario físico de las simulaciones CHIMERE y episodios disponibles

**Corte:** 2026-12-09.
**Nodos inspeccionados:** `cluster` (acceso y coordinación) y `compute-0-0` (ejecución y datos).
**Ámbito:** árbol `08_chimere_runs_2019_2020` del proyecto `paraguay_fire_2024`, con sus configuraciones (`09_chimere_config`), registros (`02_logs/chimere`) y entradas IBC. No se inventariaron aquí las salidas WRF ni los datos crudos, que se tratan en la caracterización WRF.
**Carácter:** operaciones de solo lectura sobre los datos de simulación. No se ejecutaron simulaciones, no se modificaron datos originales, no se transfirieron datos de simulación entre nodos (solo se copiaron archivos de configuración de texto y cabeceras a un área temporal local para compararlos) y no se hizo commit.

**Etiquetas:** **[V]** verificado directamente en esta unidad; **[D]** recuperado de documentación previa; **[I]** inferencia explícita, no comprobada de forma independiente.

---

## 1. Resumen ejecutivo

1. **Los quince episodios E01–E15 tienen salida CHIMERE horaria disponible en la unión de los dos nodos.** No hay episodio canónico sin archivo `_out.nc` legible.
2. Hay **144 archivos diarios `_out.nc` únicos** y **3 456 estados horarios únicos**. Por atribución episódica hay **145 días** y **3 480 estados**, porque E03 y E04 comparten el archivo del `2019-09-12` **[V]**.
3. La cobertura nominal de cada episodio se cumple exactamente: cada archivo diario contiene 24 estados, de `D 01:00` a `D+1 00:00`, y la concatenación de archivos no deja huecos ni duplica horas **[V]**.
4. **La distribución por nodo no es única ni redundante.** `cluster` conserva E08, E10 y E12 (31 archivos `out`); `compute-0-0` conserva E01–E07, E09, E11, E13, E14 y E15 (113 archivos `out`). Solo tres episodios (E08, E10, E12) están exclusivamente en `cluster` **[V]**.
5. El volumen físico de salida `_out.nc` es **≈1 599 GB** (cluster 345.1 GB, compute 1 254.0 GB). El total del directorio de ejecución es **≈2 131 GB** (cluster 551.2 GB, compute 1 580.0 GB), que incluye emisiones auxiliares, IBC, WPS, configuraciones, registros y directorios temporales **[V]**.
6. Cada día de salida tiene **cinco familias auxiliares**: `aem` (emisiones antropogénicas), `bem` (biogénicas), `dem` (polvo), `dep` (deposición) y `fem` (emisiones de fuego). Hay 144 conjuntos únicos, con la misma salvedad de E03/E04 **[V]**.
7. **E13 es el episodio más largo y el mejor documentado instrumentalmente:** 33 días, 792 estados, 366 GB de salida, y una cadena de reinicio diario con 9 archivos `_start` y 10 archivos `end` **[V]**.
8. Los archivos `_start` no son series temporales: son **instantáneas 3D sin eje de tiempo** (variables con dimensiones `(bottom_top, y, x)`), útiles como condición de reinicio **[V]**.
9. Los archivos `end` sí tienen eje temporal, con **5 registros cada 6 horas** (`00, 06, 12, 18, 24`), e incluyen **193 especies internas** y el campo `hlay` de altura de capas **[V]**.
10. **Hay asimetrías de residencia entre entradas y salidas:** E02, E05 y E06 tienen su IBC solo en `cluster`, aunque su salida está en `compute-0-0`. Esto no implica pérdida de resultados, pero sí una dependencia de nodo para reproducir esas corridas **[V]**.
11. Los registros de ejecución están repartidos y **no todos los días tienen el marcador `End of CHIMERE simulation`**; sin embargo, los archivos `_out.nc` correspondientes existen, abren y contienen 24 estados. El marcador ausente se interpreta como registro incompleto o reinicio, no como ausencia de producto **[V]/[I]**.
12. La documentación previa `MATRIZ_EPISODIOS_CHIMERE.md` (fechada 2026-09-08) está desactualizada: afirmaba que E09–E13 no se habían ejecutado. La inspección directa muestra salida para E09, E10, E11, E12 y E13 **[V]**. Se prioriza la verificación directa.

---

## 2. Método, criterios y límites

### 2.1 Operaciones realizadas

- Enumeración de archivos con `find`/`ls` sobre `08_chimere_runs_2019_2020`, `09_chimere_config`, `02_logs/chimere` y `IBC` en ambos nodos.
- Conteo por prefijo y sufijo (`_out`, `_aem`, `_bem`, `_dem`, `_dep`, `_fem`, `_start`, `end.`) y suma de tamaños con `stat`/`du`.
- Apertura de **cabeceras NetCDF** (`ncdump -h`) de una muestra por familia y por episodio, y de cabeceras de las cinco auxiliares y de los archivos `start`/`end`.
- Lectura selectiva de vectores pequeños (`Times`, `a_vcoord`, `b_vcoord`, `cut_off_diameters`, `mmd`, `wavelength`, `nav_lat`, `nav_lon`, `HGT_M`) mediante `ctypes` y `nc_get_vara`, sin cargar campos 3D completos.
- Lectura de los archivos de parámetros `chimere.par.paraguay_fnl_cams_gfas_E##_*` y de los scripts autogenerados `*_1.sh`, normalizando rutas y fechas.
- Lectura de los registros `chimere_E##_YYYYMMDD00_24h.log` y de los `.oom_*.log` cuando existen.
- Comparación de configuraciones por diferencias textuales y de cabeceras por conjuntos de variables, dimensiones, tipos y atributos globales.

### 2.2 Criterios

- **Archivo de salida único:** combinación `episodio + timestamp` del nombre `chim_paraguay_fnl_cams_gfas_YYYYMMDD00_24_out.nc`. Una copia en otro nodo no crea un producto nuevo.
- **Día de salida:** cada archivo diario cubre 24 horas, desde `D 01:00` hasta `D+1 00:00`. El día nominal `D` aporta 24 estados, no 25.
- **Estado horario:** cada registro temporal de un `_out.nc`. Los archivos diarios tienen `time_counter=24`; los `dep` tienen 4 por día (6 horas); los `end` tienen 5 por día (6 horas); los `start` no tienen eje temporal.
- **Volumen físico:** suma de tamaños de archivos regulares; `du -sb` para directorios. Bytes decimales (1 GB = 10⁹ B).
- **Etiquetas:** **[V]** verificado; **[D]** documentación previa; **[I]** inferencia.

### 2.3 Límites

- No se verificó la calidad científica de los campos ni se calcularon métricas de error.
- No se leyeron campos 3D completos de los 144 archivos; la uniformidad estructural se comprobó en muestras y en las cabeceras, y se infiere para el resto **[I]**.
- No se calcularon hashes de archivos de ~11 GB; la unicidad se basa en nombre, fecha y tamaño.
- No se evaluó la aptitud de los episodios para entrenar un predictor ni la factibilidad de una simulación anual, por indicación expresa.
- La fecha de modificación (`mtime`) se usa como indicio operativo, no como fecha científica de simulación.

---

## 3. Infraestructura y topología

| Elemento | `cluster` | `compute-0-0` |
|---|---|---|
| Sistema de archivos del proyecto | `/dev/sda3`, ext4, montado en `/` | `/dev/sda3`, ext4, montado en `/` |
| ¿Almacenamiento compartido? | No | No |
| Ruta nominal del proyecto | `/opt/apps/chimere/projects/paraguay_fire_2024` | igual |
| Directorio de ejecución | `08_chimere_runs_2019_2020` | igual |
| Uso del sistema de archivos al corte | 5.5 T, 3.7 T usados, 1.5 T libres (72 %) | 5.5 T, 4.8 T usados, 439 G libres (92 %) |
| Volumen de `08_chimere_runs_2019_2020` | ≈551.2 GB | ≈1 580.0 GB |
| Volumen de `_out.nc` | 345.1 GB | 1 254.0 GB |
| Ruta adicional relevante | — | `/opt/data/chimere/paraguay_fire_2024` (mismo `/dev/sda3`) |

**Conclusión [V]:** no hay un montaje compartido bajo la ruta del proyecto. Las rutas idénticas en ambos nodos son copias locales distintas. Un mismo archivo lógico presente en los dos nodos ocuparía espacio dos veces; en CHIMERE esto ocurre poco, porque la salida de cada episodio reside en un solo nodo.

> `compute-0-0` está al 92 % de uso (439 GiB libres). Es un riesgo operativo para nuevas transferencias o reinicios. No se modificó ni liberó nada.

---

## 4. Familias de archivos encontradas

| Familia | Patrón | Contenido | Frecuencia | Papel |
|---|---|---|---|---|
| Salida principal | `chim_paraguay_fnl_cams_gfas_YYYYMMDD00_24_out.nc` | Concentraciones y diagnósticos | 24 estados/día (1 h) | Producto científico principal |
| Emisiones antropogénicas | `..._aem.nc` | 26 especies, 3D | 24/día (1 h) | Diagnóstico de emisiones CAMS |
| Emisiones biogénicas | `..._bem.nc` | 14 especies, 2D | 24/día (1 h) | Diagnóstico MEGAN |
| Emisiones de polvo | `..._dem.nc` | `DUST`, `eDUST` (10 bins), 2D | 24/día (1 h) | Diagnóstico GOCART |
| Deposición | `..._dep.nc` | Velocidades y flujos secos/húmedos | 4/día (6 h) | Diagnóstico de deposición |
| Emisiones de fuego | `..._fem.nc` | 42 especies, 3D | 24/día (1 h) | Diagnóstico GFAS |
| Reinicio | `..._start.nc` | Instantánea 3D sin tiempo | 1 por reinicio | Condición inicial de un tramo |
| Fin de tramo | `end.YYYYMMDD00_24_paraguay_fnl_cams_gfas.nc` | 193 especies internas + `hlay` | 5/día (6 h) | Restart/auditoría del estado interno |
| Condiciones de borde | `IBC/BOUN_CONCS.*`, `IBC/INI_CONCS.*` | gas, aer, dust por día | 1 conjunto/día | Entradas LMDz4-INCA3 + GOCART |
| Configuración | `09_chimere_config/chimere.par...E##` | Parámetros físicos y numéricos | 1 por episodio | Configuración reproducible |
| Registros | `02_logs/chimere/E##_*/chimere_*.log` | Traza de ejecución | 1 por día corrido | Auditoría operativa |

**Convención de nombres [V]:** `chim_paraguay_fnl_cams_gfas_<YYYYMMDD>00_24_<sufijo>.nc`. El campo `<YYYYMMDD>00` es la **fecha de inicio** del tramo diario, no la fecha media ni la final. El sufijo `_24` indica 24 horas de simulación.

---

## 5. Episodios: periodo, cobertura y volumen

Periodos nominales (fin exclusivo) y cobertura observada de `_out.nc`. El volumen es la suma de los archivos `out` atribuidos al episodio; en E03/E04 incluye una vez el archivo compartido en cada fila, por lo que la suma de la columna excede el volumen físico en ≈11 GB.

| Ep. | Periodo nominal | Archivos `out` | Estados | Nodo(s) | GB `out` | `start` | `end` | Registros |
|---|---|---:|---:|---|---:|---:|---:|---:|
| E01 | 2019-07-19 → 07-26 | 7 | 168 | compute | 77.4 | 0 | 0 | 8 (C) |
| E02 | 2019-08-19 → 08-29 | 10 | 240 | compute | 110.3 | 0 | 1 | 10 (C) |
| E03 | 2019-09-06 → 09-13 | 7 | 168 | compute | 77.7 | 0 | 0 | 6 (N) |
| E04 | 2019-09-12 → 09-20 | 8 | 192 | compute | 88.6 | 0 | 0 | 9 (N) |
| E05 | 2019-09-27 → 10-04 | 7 | 168 | compute | 77.6 | 0 | 0 | 7 (N) + 1 (C) |
| E06 | 2019-10-30 → 11-06 | 7 | 168 | compute | 78.3 | 0 | 1 | 8 (C) |
| E07 | 2019-12-17 → 12-24 | 7 | 168 | compute | 78.2 | 0 | 0 | 7 (N) |
| E08 | 2019-12-28 → 2020-01-04 | 7 | 168 | cluster | 78.5 | 0 | 1 | 7 (C) |
| E09 | 2020-02-05 → 02-12 | 7 | 168 | compute | 78.6 | 0 | 0 | 7 (N) |
| E10 | 2020-03-02 → 03-19 | 17 | 408 | cluster | 189.3 | 3 | 3 | 18 (C) |
| E11 | 2020-07-27 → 08-03 | 7 | 168 | compute | 77.0 | 0 | 0 | 7 (N) |
| E12 | 2020-08-24 → 08-31 | 7 | 168 | cluster | 77.3 | 7 | 7 | 8 (C) |
| E13 | 2020-09-02 → 10-05 | 33 | 792 | compute | 366.0 | 9 | 10 | 33 (N) |
| E14 | 2020-10-11 → 10-18 | 7 | 168 | compute | 77.9 | 0 | 0 | 7 (N) |
| E15 | 2020-11-20 → 11-27 | 7 | 168 | compute | 77.4 | 1 | 0 | 7 (N) |

**Totales [V]:** 145 días atribuidos, **144 archivos únicos**, **3 456 estados horarios únicos**, **3 480 estados atribuidos**. Volumen físico único de `_out.nc`: **≈1 599 GB** (cluster 345.1 + compute 1 254.0). Volumen atribuido por episodio (el archivo compartido se cuenta en E03 y en E04): **≈1 610 GB**.

### 5.1 Verificación de la cobertura

- El primer archivo de cada episodio empieza en `D 01:00`; el último termina en `D_fin 00:00` **[V]**.
- Cada archivo intermedio encadena sin hueco: `D 24:00` = `D+1 00:00`, y el siguiente archivo empieza en `D+1 01:00` **[V]**.
- El número de estados por episodio es exactamente `24 × días` **[V]**.
- E02 tiene 10 días (no 8) y E10 tiene 17 días (no 18) según los archivos presentes; sus periodos nominales son 10 y 17 días, respectivamente, porque el extremo final es exclusivo **[V]**.

### 5.2 El archivo compartido E03/E04

El archivo `chim_paraguay_fnl_cams_gfas_2019091200_24_out.nc` es el último de E03 y el primero de E04. Existe **una sola vez** en `compute-0-0` (≈11.0 GB) **[V]**. Consecuencias:

- No es un archivo duplicado: es el mismo intervalo `2019-09-12 01:00 → 2019-09-13 00:00` reclamado por dos episodios solapados.
- La atribución episódica duplica su tamaño, pero no su existencia física.
- Su procedencia exacta (¿lo escribió E03 o E04?) no puede resolverse solo por el nombre; los registros de primer día de ambos episodios no contienen el marcador final. Se documenta como **archivo compartido, procedencia operativa ambigua [I]**.
- Para análisis por episodio, debe decidirse explícitamente si el día 2019-09-12 se asigna a E03, a E04 o a ambos con una regla declarada.

---

## 6. Inventario por nodo

### 6.1 `cluster`

| Ep. | `out` | `aem` | `bem` | `dem` | `dep` | `fem` | `start` | `end` | GB `out` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| E08 | 7 | 7 | 7 | 7 | 7 | 7 | 0 | 1 | 78.5 |
| E10 | 17 | 17 | 17 | 17 | 17 | 17 | 3 | 3 | 189.3 |
| E12 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 77.3 |
| **Total** | **31** | **31** | **31** | **31** | **31** | **31** | **10** | **13** | **345.1** |

> El total de `end` en `cluster` es 13: además de los 11 de E08/E10/E12, conserva `end.2019082800` (E02) y `end.2019110500` (E06), cuyos `_out.nc` están en `compute-0-0`. Se listan aparte para no duplicar la fila del episodio.

### 6.2 `compute-0-0`

| Ep. | `out` | `aem` | `bem` | `dem` | `dep` | `fem` | `start` | `end` | GB `out` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| E01 | 7 | 7 | 7 | 7 | 7 | 7 | 0 | 0 | 77.4 |
| E02 | 10 | 10 | 10 | 10 | 10 | 10 | 0 | 0 | 110.3 |
| E03 | 7 | 7 | 7 | 7 | 7 | 7 | 0 | 0 | 77.7 |
| E04 | 7* | 7* | 7* | 7* | 7* | 7* | 0 | 0 | 77.5* |
| E05 | 7 | 7 | 7 | 7 | 7 | 7 | 0 | 0 | 77.6 |
| E06 | 7 | 7 | 7 | 7 | 7 | 7 | 0 | 0 | 78.3 |
| E07 | 7 | 7 | 7 | 7 | 7 | 7 | 0 | 0 | 78.2 |
| E09 | 7 | 7 | 7 | 7 | 7 | 7 | 0 | 0 | 78.6 |
| E11 | 7 | 7 | 7 | 7 | 7 | 7 | 0 | 0 | 77.0 |
| E13 | 33 | 33 | 33 | 33 | 33 | 33 | 9 | 10 | 366.0 |
| E14 | 7 | 7 | 7 | 7 | 7 | 7 | 0 | 0 | 77.9 |
| E15 | 7 | 7 | 7 | 7 | 7 | 7 | 1 | 0 | 77.4 |
| **Total** | **113** | **113** | **113** | **113** | **113** | **113** | **10** | **10** | **1 254.0** |

\* E04 comparte con E03 el archivo `2019091200` (~11.0 GB). El conteo y el volumen de la fila E04 son los **físicos propios** (7 archivos, 77.5 GB); su atribución episódica es de 8 días y 88.6 GB, porque incluye el archivo compartido que ya está contado en E03. La suma física de la columna es 1 254.0 GB y la atribuida es 1 265.0 GB.

### 6.3 Directorios de entrada y soporte

| Directorio | `cluster` | `compute-0-0` | Contenido |
|---|---|---|---|
| `IBC/` | ≈102.8 GB, 442 archivos (220 `BOUN` + 222 `INI`) | ≈166.3 GB, 712 archivos (356 + 356) | Condiciones iniciales y de borde por día |
| `WPS/` | presente | presente | Salidas WPS/met_em para el dominio |
| `ERA5_E13_*` | ausente | presente | Entradas ERA5 del experimento E13 |
| `tmp-paraguay_*` | múltiples | múltiples | Directorios temporales de XIOS/CHIMERE |

**Cobertura IBC [V]:** 144 días de IBC, coincidentes con los 144 días de salida. Cada día tiene un conjunto `BOUN_CONCS` (borde) y `INI_CONCS` (inicial), con tres archivos (`.nc-gas`, `.nc-aer`, `.nc-dust`) más una lista.

**Asimetría de residencia [V]:** la IBC de E02, E05 y E06 está solo en `cluster`, mientras que su salida está en `compute-0-0`. La de E08, E10 y E12 (salida en `cluster`) también está en `cluster`. La de E01, E03, E04, E07, E09, E11, E13, E14 y E15 está en `compute-0-0`. Para reproducir E02/E05/E06 desde `compute-0-0` habría que recuperar su IBC de `cluster`; no se hizo ninguna transferencia.

---

## 7. Convención temporal y frecuencia de salida

| Familia | Eje temporal | Registros por día | Horas cubiertas | Observación |
|---|---|---|---|---|
| `_out` | `time_counter` | 24 | `01, 02, …, 23, 24 (= D+1 00)` | Salida científica horaria |
| `_aem`, `_bem`, `_dem`, `_fem` | `time_counter` | 24 | igual que `_out` | Diagnóstico horario |
| `_dep` | `time_counter` | 4 | `06, 12, 18, 24` | Deposición cada 6 h |
| `_start` | sin eje | 1 instantánea | — | Reinicio |
| `end.` | `Time` | 5 | `00, 06, 12, 18, 24` | Estado interno cada 6 h |

**Frecuencia efectiva [V]:** la salida principal es horaria porque el archivo XIOS `file_def_chimere.xml` declara `output_freq="1h"` para `_out` y las auxiliares horarias. El parámetro `nsconcs=6` **no** controla esa frecuencia: es la frecuencia interna de guardado de concentraciones para reinicio/`end`. La deposición usa `nsdepos=6`, coherente con sus 4 registros diarios.

> Esta distinción es importante para Unit 2: no debe confundirse `nsconcs=6` con «salida cada 6 horas». La salida pública es horaria; los estados internos de 6 h son otra cosa.

---

## 8. Configuraciones y registros

### 8.1 Disponibilidad de configuración

Hay un archivo `chimere.par.paraguay_fnl_cams_gfas_E##_*` por episodio en al menos un nodo, más un archivo genérico `..._2019_2020` usado por E01 **[V]**. Casos especiales:

- **E08:** dos configuraciones, `E08_2019` (emisiones 2019) y `E08_2020` (emisiones 2020), más `E08_bridge`. Los registros muestran que el tramo 2019-12-28 a 2019-12-30 usó `E08_2019`, el 2019-12-31 usó `E08_bridge`, y del 2020-01-01 al 2020-01-03 usó `E08_2020` **[V]**. La diferencia relevante es el directorio de emisiones antropogénicas (`EMI_2019` vs `EMI_2020`).
- **E13:** la configuración vigente usa `nproc_chimere=30` y `nproc_xios=3`; una versión anterior (`...before_30chim_3xios_...`) usaba 18 y 2 **[V]**. Es un cambio de recursos, no de física.
- **E15:** existe una variante `_lowmem` con los mismos parámetros científicos y distinto reparto de memoria **[V]**.

### 8.2 Disponibilidad de registros

| Ep. | Nodo con registros | N.º de logs | Marcador final | Observación |
|---|---|---:|---|---|
| E01 | cluster | 8 | falta en `2019071801` | Salida completa |
| E02 | cluster | 10 | presente | — |
| E03 | compute | 6 | falta en `2019090600` | Salida completa |
| E04 | compute | 9 | falta en `2019091200`; OOM en `2019091300` | Salida completa; hubo reintento |
| E05 | compute (7) + cluster (1) | 8 | falta en cluster `2019092700` | Salida completa |
| E06 | cluster | 8 | falta en `2019103000` | Salida completa |
| E07 | compute | 7 | presente | — |
| E08 | cluster | 7 | presente | Cadena con configs 2019/2020 |
| E09 | compute | 7 | presente | — |
| E10 | cluster | 18 | falta en `2020030101` | Salida completa; 17 días |
| E11 | compute | 7 | presente | — |
| E12 | cluster | 8 | presente | Reinicio diario |
| E13 | compute | 33 | falta en `2020090200` y `2020092500` | Cadena larga con reinicios |
| E14 | compute | 7 | presente | — |
| E15 | compute | 7 | presente | — |

**Interpretación [I]:** la ausencia del marcador no invalida el producto. En los casos revisados, el `_out.nc` correspondiente existe, abre correctamente y tiene 24 estados. El marcador puede faltar por cierre abrupto, reinicio, o por truncamiento del propio log. Se reporta como limitación de trazabilidad, no como pérdida de datos.

### 8.3 Registro OOM de E04

Existe `chimere_E04_2019091300_24h.oom_20260901.log`, un intento fallido por memoria del 2026-09-01, y un `chimere_E04_2019091300_24h.log` posterior (2026-09-03) que sí terminó. El archivo `2019091300_24_out.nc` fue escrito el 2026-09-03 18:06, después del reintento **[V]**. Es un caso documentado de recuperación operativa, no de dato faltante.

---

## 9. Diferencias estructurales entre archivos

| Familia | Variables | Dimensiones espaciales | Eje temporal | Conclusión |
|---|---:|---|---|---|
| `_out` | 141 | 219 × 199 × 15 (+ 10 bins, 5 λ, 13 aero) | 24/día | Producto principal, estructura idéntica en los 15 episodios |
| `_start` | 134 | 219 × 199 × 15 | sin eje | Instantánea de reinicio |
| `end.` | 202 | 219 × 199 × 15 | 5/día | Estado interno con 193 especies |
| `_aem` | 34 | 219 × 199 × 15 | 24/día | 26 especies emitidas |
| `_bem` | 21 | 219 × 199 | 24/día | 14 especies, 2D |
| `_dem` | 13 | 219 × 199 (+ 10 bins) | 24/día | `DUST` + `eDUST` |
| `_dep` | 120 | 219 × 199 × 15 (+ 10 bins) | 4/día | Deposición seca/húmeda |
| `_fem` | 50 | 219 × 199 × 15 | 24/día | 42 especies de fuego |

**Uniformidad [V]:** las cabeceras `_out` de una muestra de los 15 episodios (E01, E02, E03, E05, E06, E07, E08, E09, E11, E13, E14, E15 y las tres de `cluster`) tienen el **mismo conjunto y orden de variables**, las mismas dimensiones, tipos y unidades, y los mismos atributos globales científicos (`CHIMERE_version`, `Physical_timestep`, `Chemical_timestep`, `Labchem`). Solo cambian `name`, `uuid`, `timeStamp` y la longitud temporal **[V]**. La uniformidad de los 144 archivos se infiere de esta muestra y de la plantilla XIOS común **[I]**.

---

## 10. Disponibilidad efectiva y riesgos

### 10.1 Qué está disponible y dónde

- **E08, E10, E12:** solo en `cluster`. Si se analiza desde `compute-0-0`, no están.
- **E01–E07, E09, E11, E13, E14, E15:** solo en `compute-0-0`. Si se analiza desde `cluster`, no están.
- **E03/E04:** comparten un archivo. Cualquier análisis que sume ambos episodios debe deduplicar.
- **IBC de E02/E05/E06:** solo en `cluster`, aunque la salida esté en `compute-0-0`.
- **`start`/`end`:** no son sistemáticos. E13 es el único con cadena completa de reinicio; E12 tiene reinicio diario; E10 tiene tres `start`/`end`; E15 tiene un `start`; los demás no tienen.

### 10.2 Riesgos

1. **Dependencia de nodo:** no hay espejo. Perder un nodo elimina episodios completos.
2. **Uso de disco de `compute-0-0` (92 %):** riesgo para reinicios o para copiar IBC faltante.
3. **Archivo compartido E03/E04:** riesgo de doble conteo en estadísticas y de atribución ambigua.
4. **Logs incompletos:** la trazabilidad de algunos días depende del `_out.nc`, no del log.
5. **Directorio temporal:** hay muchos `tmp-paraguay_*`; no se limpiaron. No deben confundirse con productos.

---

## 11. Síntesis de hallazgos

1. **Cobertura completa:** 15/15 episodios con salida horaria legible; 144 archivos únicos; 3 456 estados.
2. **Convención temporal crítica:** los archivos diarios van de `D 01:00` a `D+1 00:00`, no de `00:00` a `23:00`. El emparejamiento con WRF (que sí usa `00:00–23:00`) requiere desplazamiento.
3. **Distribución no redundante:** cada episodio vive en un nodo; no hay copia de respaldo de la salida CHIMERE.
4. **Frecuencias distintas por familia:** `out`/aux horarias, `dep` y `end` cada 6 h, `start` instantáneo.
5. **E13 es el caso rico:** 33 días, 792 estados, reinicio diario y el mayor volumen (366 GB).
6. **E10 es el segundo caso largo:** 17 días, 408 estados, con tres reinicios.
7. **E03/E04 comparten un día físico:** no son 15 conjuntos independientes de 144 días; son 145 días atribuidos sobre 144 archivos.
8. **Configuraciones casi idénticas:** las diferencias reales entre episodios son la fecha, el directorio de emisiones (2019 vs 2020), el reparto de procesos en E13 y la cadena de reinicio. No se encontraron cambios de mecanismo, resolución o dominio entre episodios **[V]**.
9. **La documentación previa está desactualizada:** la matriz de 2026-09-08 no refleja E09–E13 ejecutados. La fuente válida es este inventario directo.

---

## 12. Limitaciones del inventario

- No se abrieron los 144 `_out.nc` completos; se verificaron cabeceras de muestra y la estructura temporal de una muestra amplia.
- No se calculó un hash de los archivos grandes; la unicidad se basa en nombre, fecha y tamaño.
- No se determinó con certeza la procedencia del archivo compartido E03/E04.
- No se auditaron los valores físicos ni la continuidad de masa/energía.
- No se evaluó la aptitud de los datos para un objetivo predictivo concreto.
- No se estudiaron los experimentos WRF E13 de sensibilidad, que son meteorología y no CHIMERE.
- No se limpiaron directorios temporales ni se liberó espacio.
- No se hizo ninguna transferencia entre nodos, simulación, modificación de datos originales ni commit.
