# UNIDAD 01 — Inventario físico de simulaciones WRF y episodios simulados

**Corte:** 2026-12-08 19:28 -03 (22:28 UTC).
**Nodos inspeccionados:** `cluster` (acceso y coordinación) y `compute-0-0` (datos de simulación).
**Ámbito:** árbol `06_wrf` del proyecto `paraguay_fire_2024`. No se inventariaron aquí salidas CHIMERE, emisiones, condiciones de borde ni datos crudos.
**Carácter:** operaciones de solo lectura. No se transfirieron archivos, no se ejecutaron simulaciones, no se modificaron datos y no se hizo commit.

---

## 1. Resumen ejecutivo

1. **Los quince episodios E01–E15 tienen salida WRF disponible en el conjunto de los dos nodos.** No hay episodio sin `wrfout` cuando se considera la unión de nodos y la ruta `/opt/data` de `compute-0-0`.
2. Hay **160 salidas diarias únicas** (`wrfout_d01_*`, una por día) y **215 archivos `wrfout` físicos** (214 completos + 1 `.partial`). La diferencia son copias y artefactos: 50 copias entre nodos, 4 copias internas de E12 y 1 archivo `.partial` de E12.
3. La distribución no es única: `cluster` conserva salidas de E08, E09, E10, E11, E12 y E13; `compute-0-0` conserva E01–E07, E09, E11, E13, E14 y E15. **E09, E11 y E13 están duplicados en ambos nodos** (nombre y tamaño idénticos; no se verificó byte a byte).
4. **E14 y E15 sí existen.** Están en `compute-0-0`, bajo `/opt/data/chimere/paraguay_fire_2024/...`, y el directorio `run` de `/opt/apps/...` es un enlace simbólico que resuelve allí. La afirmación previa de «wrfout no retenido» es un falso negativo por no haber seguido el enlace.
5. Se identificaron **tres experimentos E13 adicionales**, del 15 al 18/20 de septiembre de 2020, bajo `06_wrf/WRF_E13_*`: `ERA5_OBSNUDGE_AOD`, `OBSNUDGE` y `OBSNUDGE_AOD`. Suman 44.2 GB y **no son episodios canónicos** de `episodes.csv`.
6. **Dominio único d01:** todos los `wrfout` inventariados son `d01`; no se encontró ningún `d02`. La cabecera de tres muestras confirma WRF V4.3.3, `DX=DY=9000 m`, malla escalonada 220×200 (219×199 celdas de masa) y 44 niveles.
7. **Volumen físico de episodios: 487.9 GB** (`du -sb`, bytes decimales). Descontando copias entre nodos y duplicados internos, el volumen lógico es **≈368.9 GB**, que incluye 1.4 GB de un `.partial` de E12. Los experimentos E13 suman 44.2 GB y las cadenas FNL 110.4 GB; el total de `06_wrf` es **≈642.4 GB físicos**.
8. **Duplicados físicos principales:** E09/E11/E13 entre nodos (50 archivos, 111.9 GB) y E12 entre `run/` y `rebuild/` (4 archivos, 7.07 GB), más el `.partial` de E12 (1.39 GB).
9. **E12 no es una ejecución limpia:** el `rsl.error.0000` original termina el 2020-08-28 14:05 sin `SUCCESS COMPLETE WRF`; los días 28–31 se completaron después y quedaron copiados en `rebuild/`. Hoy hay 8 días únicos (24–31), no 5.
10. **Configuración y registros:** hay `namelist.input` para todos los episodios en al menos un nodo, pero los directorios `logs/` están vacíos; los `rsl.error.*` están dentro de `run/` cuando se conservaron. No hay marcador `SUCCESS` en E12. Los metadatos de los experimentos E13 declaran ejecución WRF completa, pero uno está marcado `BLOCKED_NONPHYSICAL_Q2`.

---

## 2. Método, criterios y límites

### 2.1 Operaciones realizadas

- Enumeración con `find` sobre `06_wrf` en cada nodo, sin seguir enlaces simbólicos (`-type f`, `-type l`, `-xtype l`).
- Conteo por familia: `wrfout_d0*`, `wrfrst_d0*`, `wrfinput_d0*`, `wrfbdy_d0*`, `met_em*`, `namelist.input`, `rsl.*`, `real_success.log`, `*.partial`.
- Tamaños por archivo con `%s` y volumen de directorio con `du -sb`. Para evitar doble conteo de enlaces duros se contó por `dispositivo:inodo`; en la práctica no se observaron enlaces duros entre episodios.
- Resolución de enlaces con `readlink` y `readlink -f`; comprobación de destino con `test -e`/`find -xtype l`.
- Cabeceras NetCDF de **tres muestras** (E08 en `cluster`, un experimento E13 en `cluster` y E14 en `compute-0-0`) con `netCDF4`: solo atributos globales y dimensiones, sin leer variables.
- Lectura de texto de `namelist.input`, `rsl.error.0000`, `real_success.log`, JSON de estado de los experimentos y documentación previa.
- Comparación de copias entre nodos por **nombre de archivo + tamaño**, no por hash completo.

### 2.2 Criterios

- **Archivo físico:** archivo regular presente en el nodo. Un enlace simbólico no se cuenta como archivo hasta resolver su destino.
- **Salida única:** combinación `episodio + timestamp` del nombre `wrfout_d01_YYYY-MM-DD_HH:MM:SS`. Una copia en otro nodo o en `rebuild/` no crea una salida nueva.
- **Volumen físico:** `du -sb` del directorio del episodio, incluyendo restarts, entradas, registros y artefactos.
- **Volumen de salida:** suma de tamaños de los `wrfout_d01_*` físicos; incluye duplicados y, en E12, el `.partial`, porque su nombre también empieza por `wrfout`.
- **Etiquetas:** **[V]** verificado directamente en esta unidad; **[D]** recuperado de documentación previa; **[I]** inferencia explícita, no comprobada.

### 2.3 Límites

- No se verificó la validez científica ni la continuidad horaria interna de cada NetCDF; solo nombres, existencia, tamaño y cabeceras de muestra.
- No se calcularon hashes de archivos grandes. La igualdad E09/E11/E13 se basa en nombre y tamaño.
- La fecha de modificación (`mtime`) se usa como indicio de producción o copia, no como fecha científica de simulación.
- No se estudiaron los valores de las variables, la calidad del pronóstico ni la aptitud para CHIMERE.
- **No se evalúa aquí la factibilidad de una simulación anual**, por indicación expresa.

---

## 3. Infraestructura y topología

| Elemento | `cluster` | `compute-0-0` |
|---|---|---|
| Sistema de archivos de la ruta del proyecto | `/dev/sda3`, ext4, montado en `/` | `/dev/sda3`, ext4, montado en `/` |
| ¿Almacenamiento compartido? | No | No |
| Misma ruta nominal | `/opt/apps/chimere/projects/paraguay_fire_2024` | igual |
| Inodo del directorio del proyecto | 155398121 | 152377100 |
| Uso del sistema de archivos al corte | 5.5 T, 3.7 T usados, 1.5 T libres (72 %) | 5.5 T, 4.8 T usados, 439 G libres (92 %) |
| Ruta adicional relevante | — | `/opt/data/chimere/paraguay_fire_2024` (mismo `/dev/sda3`) |

**Conclusión [V]:** no hay un montaje compartido bajo la ruta del proyecto. Las rutas idénticas en ambos nodos son copias locales distintas; por tanto, un archivo presente en los dos nodos ocupa espacio dos veces. La única excepción de acceso es el enlace `run` de E14/E15 en `compute-0-0`, que apunta a `/opt/data` dentro del mismo nodo.

> El alto uso de `compute-0-0` (92 %, 439 GiB libres) es un riesgo operativo para nuevas transferencias. No se modificó ni liberó nada.

---

## 4. Familias WRF encontradas

| Familia | Ruta raíz | Nodo(s) | Contenido | Papel | Estado |
|---|---|---|---|---|---|
| Episodios canónicos | `06_wrf/WRF_EPISODIC_2019_2020/E##_*` | ambos | E01–E15, con `run/`, `config/`, `logs/`, a veces `rebuild/` y `recovery/` | Simulaciones episódicas 2019–2020 | Inventariado |
| Experimentos E13 | `06_wrf/WRF_E13_*` | `cluster` | Tres configuraciones sobre 2020-09-15 a 09-18/20 | Sensibilidad meteorológica (obs-nudging y AOD) | Inventariado, fuera de `episodes.csv` |
| Cadena FNL 2019–2020 | `06_wrf/WRF_FNL_2019_2020` | `cluster` | Bloques WPS/WRF de una cadena larga; solo 6 `wrfout` de enero de 2019 | Intento de cadena continua | Incompleto; 2 925 enlaces rotos |
| Cadena FNL FULL | `06_wrf/WRF_FNL_FULL` | `cluster` (y un archivo en `compute`) | 33 `wrfout` de 2024-08-30 a 2024-09-30 en `BACKUP_BEFORE_REAL_EXT_...` | Prueba/extensión de 2024, no episodio 2019–2020 | Fuera del alcance episódico |

**Conteo global [V]:** 1 650 archivos regulares en `06_wrf` (1 035 de episodios, 386 de experimentos, 229 de FNL), además de varios miles de enlaces simbólicos, en su mayoría estáticos.

---

## 5. Episodios: periodos y cobertura

Periodos nominales de `06_wrf/WRF_EPISODIC_2019_2020/config/episodes.csv` (fin exclusivo). La cobertura real se obtuvo de los nombres `wrfout_d01_*`; el archivo del extremo final contiene un solo tiempo, como es habitual.

| Ep. | Periodo nominal UTC | Cobertura `wrfout` observada | Días únicos | Nodo(s) con salida | GB de salida física | Estado de inventario |
|---|---|---|---|---:|---|---:|---|
| E01 | 2019-07-19 → 07-26 | 2019-07-19 00 → 07-26 00 | 8 | N | 17.16 | Completo |
| E02 | 2019-08-19 → 08-29 | 2019-08-19 00 → 08-29 00 | 11 | N | 22.96 | Completo |
| E03 | 2019-09-06 → 09-13 | 2019-09-06 00 → 09-13 00 | 8 | N | 17.03 | Completo; solapa 09-12 con E04 |
| E04 | 2019-09-12 → 09-20 | 2019-09-12 00 → 09-20 00 | 9 | N | 18.82 | Completo; solapa 09-12 con E03 |
| E05 | 2019-09-27 → 10-04 | 2019-09-27 00 → 10-04 00 | 8 | N | 16.53 | Completo |
| E06 | 2019-10-30 → 11-06 | 2019-10-30 00 → 11-06 00 | 8 | N | 17.41 | Completo |
| E07 | 2019-12-17 → 12-24 | 2019-12-17 00 → 12-24 00 | 8 | N | 17.53 | Completo |
| E08 | 2019-12-28 → 2020-01-04 | 2019-12-28 00 → 2020-01-04 00 | 8 | C | 17.75 | Completo |
| E09 | 2020-02-05 → 02-12 | 2020-02-05 00 → 02-12 00 | 8 | C + N | 17.88 × 2 | Completo; copia en ambos nodos |
| E10 | 2020-03-02 → 03-19 | 2020-03-02 00 → 03-19 00 | 18 | C | 40.48 | Completo |
| E11 | 2020-07-27 → 08-03 | 2020-07-27 00 → 08-03 00 | 8 | C + N | 16.03 × 2 | Completo; copia en ambos nodos |
| E12 | 2020-08-24 → 08-31 | 2020-08-24 00 → 08-31 00 | 8 | C | 24.64 | Completo tras rebuild; 12 completos + 1 `.partial` |
| E13 | 2020-09-02 → 10-05 | 2020-09-02 00 → 10-05 00 | 34 | C + N | 78.01 × 2 | Completo; copia en ambos nodos |
| E14 | 2020-10-11 → 10-18 | 2020-10-11 00 → 10-18 00 | 8 | N (`/opt/data`) | 17.17 | Completo; acceso por enlace `run` |
| E15 | 2020-11-20 → 11-27 | 2020-11-20 00 → 11-27 00 | 8 | N (`/opt/data`) | 16.38 | Completo; acceso por enlace `run` |

**Totales [V]:** 15 episodios, 160 salidas diarias únicas, 215 archivos `wrfout` físicos, 467.7 GB de salida física (incluye duplicados y el `.partial`). Descontando 111.9 GB de copias E09/E11/E13 y 7.07 GB de copias de E12, quedan **348.7 GB de salida lógica**, de los cuales 1.39 GB son el `.partial` de E12 (**347.3 GB de productos únicos**).

### 5.1 Verificación de los extremos

- Los quince periodos observados coinciden con `episodes.csv` **[V]**.
- Los archivos del extremo final (p. ej. E08 `2020-01-04`, E12 `2020-08-31`, experimento ERA5 `2020-09-18`) tienen `Time=1` **[V]**. No son archivos truncados: son el último registro del tramo.
- E03 y E04 comparten el timestamp `2019-09-12 00`, pero sus archivos tienen tamaños distintos (2.464 vs 2.408 GB) y pertenecen a simulaciones distintas **[V]**. No son el mismo archivo duplicado.

---

## 6. Inventario físico detallado por nodo

Abreviaturas: `out` = `wrfout_d01_*`; `rst` = `wrfrst_d01_*`; `in/bdy` = `wrfinput_d01` / `wrfbdy_d01`; `nml` = `namelist.input`; `rsl` = `rsl.error.*`; `GB` = `du -sb` en bytes decimales.

### 6.1 `cluster`

| Ep. | out | rst | in/bdy | nml | rsl | Archivos regulares | Enlaces (rotos) | GB totales | GB de `out` | Observación |
|---|---:|---:|---|---:|---:|---:|---|---:|---:|---|
| E02 | 0 | 0 | 0/0 | 0 | 0 | 0 | 143 (42) | 0.0 | 0.0 | Esqueleto de enlaces; sin datos regulares |
| E03 | 0 | 1 | 1/1 | 1 | 40 | 47 | 131 (29) | 0.5 | 0.0 | Insumos y logs; salida en N |
| E04 | 0 | 1 | 1/1 | 1 | 40 | 47 | 135 (33) | 0.6 | 0.0 | Insumos y logs; salida en N |
| E06 | 0 | 0 | 0/0 | 0 | 0 | 0 | 131 (30) | 0.0 | 0.0 | Esqueleto de enlaces; sin datos regulares |
| E07 | 0 | 1 | 1/1 | 1 | 40 | 47 | 131 (29) | 0.5 | 0.0 | Insumos y logs; salida en N |
| E08 | 8 | 1 | 1/1 | 1 | 40 | 55 | 131 (29) | 18.3 | 17.8 | Completo |
| E09 | 8 | 1 | 1/1 | 1 | 40 | 55 | 131 (29) | 18.4 | 17.9 | Completo; copia también en N |
| E10 | 18 | 1 | 1/1 | 1 | 40 | 65 | 171 (69) | 41.3 | 40.5 | Completo |
| E11 | 8 | 1 | 1/1 | 1 | 40 | 55 | 131 (29) | 16.5 | 16.0 | Completo; copia también en N |
| E12 | 13 | 1 | 1/1 | 1 | 40 | 66 | 131 (29) | 32.1 | 24.6 | 8 días únicos; 12 completos + `.partial`; 4 copias y 6 intermedios en `rebuild/` |
| E13 | 34 | 1 | 1/1 | 1 | 40 | 81 | 235 (133) | 79.2 | 78.0 | Completo; copia también en N |

### 6.2 `compute-0-0` (`/opt/apps`)

| Ep. | out | rst | in/bdy | nml | rsl | Archivos regulares | Enlaces (rotos) | GB totales | GB de `out` | Observación |
|---|---:|---:|---|---:|---:|---:|---|---:|---:|---|
| E01 | 8 | 2 | 1/1 | 1 | 40 | 56 | 131 (130) | 18.0 | 17.2 | Completo |
| E02 | 11 | 2 | 1/1 | 1 | 40 | 59 | 0 (0) | 23.8 | 23.0 | Completo; sin enlaces |
| E03 | 8 | 2 | 1/1 | 0 | 40 | 55 | 131 (131) | 17.9 | 17.0 | Salida completa; `nml` en C |
| E04 | 9 | 0 | 0/0 | 0 | 0 | 9 | 0 (0) | 18.8 | 18.8 | Solo `wrfout`; insumos en C |
| E05 | 8 | 2 | 1/1 | 1 | 40 | 56 | 131 (130) | 17.4 | 16.5 | Completo |
| E06 | 8 | 2 | 1/1 | 1 | 40 | 56 | 0 (0) | 18.3 | 17.4 | Completo; sin enlaces |
| E07 | 8 | 2 | 1/1 | 1 | 40 | 56 | 131 (130) | 18.4 | 17.5 | Completo |
| E09 | 8 | 0 | 0/0 | 0 | 0 | 8 | 0 (0) | 17.9 | 17.9 | Copia de salida; insumos en C |
| E11 | 8 | 0 | 0/0 | 0 | 0 | 8 | 0 (0) | 16.0 | 16.0 | Copia de salida; insumos en C |
| E13 | 34 | 0 | 0/0 | 0 | 0 | 34 | 0 (0) | 78.0 | 78.0 | Copia de salida; insumos en C |
| E14 | 0* | 0* | 0*/0* | 0* | 0* | 0* | 1 (0) | 0.0* | 0.0* | `run` es enlace a `/opt/data`; ver 6.3 |
| E15 | 0* | 0* | 0*/0* | 0* | 0* | 0* | 1 (0) | 0.0* | 0.0* | `run` es enlace a `/opt/data`; ver 6.3 |

\* El conteo directo no sigue el enlace. Los valores reales del destino están en 6.3.

### 6.3 `compute-0-0` (`/opt/data`, destino de E14/E15)

| Ep. | out | rst | in/bdy | nml | rsl | Archivos regulares | Enlaces (rotos) | GB totales | GB de `out` | Observación |
|---|---:|---:|---|---:|---:|---:|---|---:|---:|---|
| E14 | 8 | 2 | 1/1 | 1 | 40 | 60 | 119 (2) | 18.40 | 17.17 | Completo; `real_success.log` presente |
| E15 | 8 | 2 | 1/1 | 1 | 40 | 60 | 118 (1) | 17.61 | 16.38 | Completo; `real_success.log` presente |

**Interpretación [V]:** la distribución es funcional pero frágil. `cluster` y `compute-0-0` no son réplicas: cada uno conserva partes distintas. E14/E15 dependen de un enlace cuyo destino está fuera del árbol `06_wrf` de `/opt/apps`; si se mueve o se pierde `/opt/data`, los episodios vuelven a parecer ausentes. E02 y E06 en `cluster` son esqueletos de enlaces sin archivos regulares.

---

## 7. Experimentos E13 (no canónicos)

| Experimento | Periodo | out | rst | in/bdy | `met_em` reales | Entrada AOD | `du -sb` (GB) | Estado declarado |
|---|---|---:|---:|---|---:|---|---:|---|
| `WRF_E13_ERA5_OBSNUDGE_AOD_20200915_20200918` | 2020-09-15 → 09-18 | 4 | 3 | 1/1 | 73 | `wrfaod_d01` es enlace al AOD del experimento 15–20 | 15.64 | WRF completo (rc=0); validación `BLOCKED_NONPHYSICAL_Q2` |
| `WRF_E13_OBSNUDGE_20200915_20200920` | 2020-09-15 → 09-20 | 6 | 5 | 1/1 | 21 | No | 14.73 | `SUCCESS COMPLETE WRF` en `rsl`; sin JSON de validación global |
| `WRF_E13_OBSNUDGE_AOD_20200915_20200920` | 2020-09-15 → 09-20 | 6 | 5 | 0/0 | 0 | `wrfaod_d01` real, 15 088 025 B, preparado desde MERRA-2 | 13.79 | `SUCCESS COMPLETE WRF` en `rsl`; `run_preparation.json` dice «NOT_EXECUTED» pese a que existen salidas y logs |

Notas [V]:

- Los tres usan `max_dom=1`, `e_we=220`, `e_sn=200`, `dx=dy=9000`, `obs_nudge_opt=1`. Los AOD añaden `auxinput15_inname='wrfaod_d<domain>'` y `io_form_auxinput15=2`.
- El experimento `ERA5_OBSNUDGE_AOD` tiene 4 `wrfout`, con el último (`2020-09-18`) de 98 MB y `Time=1`; no es un archivo truncado.
- El experimento `OBSNUDGE_AOD` no conserva `met_em`, `wrfinput` ni `wrfbdy` en su árbol, aunque el manifiesto de preparación los declaraba accesibles. **No es reproducible desde este árbol sin recuperar esas entradas.**
- El estado `BLOCKED_NONPHYSICAL_Q2` del primer experimento no invalida el inventario físico: el WRF terminó con retorno 0, pero su validación interna detectó humedad específica negativa. Se registra como estado, no se reinterpreta aquí.

Estos experimentos **no deben sumarse a los 15 episodios** ni tratarse como réplicas de E13: comparten fechas, pero sus archivos tienen tamaños distintos y configuraciones distintas.

---

## 8. Dominio, versión y estructura de los archivos

Verificado en cabeceras de muestra **[V]**:

| Atributo | Valor |
|---|---|
| Modelo | `OUTPUT FROM WRF V4.3.3 MODEL` |
| Dominio | `GRID_ID=1`, `PARENT_ID=0`; solo `d01` |
| Resolución | `DX=DY=9000.0 m` |
| Malla escalonada | `WEST-EAST_GRID_DIMENSION=220`, `SOUTH-NORTH_GRID_DIMENSION=200` |
| Celdas de masa | `west_east=219`, `south_north=199` |
| Niveles | `BOTTOM-TOP_GRID_DIMENSION=45`; `bottom_top=44` |
| Frecuencia | `Time=24` en archivos diarios; `Time=1` en el extremo final |
| `namelist` | `max_dom=1`, `e_we=220`, `e_sn=200`, `dx=dy=9000`, `num_metgrid_levels=32` (34 en FNL FULL) |

Muestras abiertas: E08 (`cluster`), `WRF_E13_OBSNUDGE_AOD_20200915_20200920` (`cluster`) y E14 (`compute-0-0`, `/opt/data`). Las tres coinciden. No se abrieron los 270 `wrfout`; la uniformidad se infiere de los `namelist` y de los nombres, no de una comprobación individual **[I]**.

No se encontró ningún archivo `wrfout_d02_*`, `wrfinput_d02` ni `wrfbdy_d02` en los árboles inventariados **[V]**. El dominio operativo es, por tanto, solo el d01 de 9 km.

---

## 9. Configuración y registros de ejecución

### 9.1 Disponibilidad

| Ep. | `namelist.input` | `rsl.error.0000` con `SUCCESS COMPLETE WRF` | `real_success.log` | `logs/` | Observación |
|---|---|---|---|---|---|
| E01 | N | N sí (1) | N sí | N vacío | C no conserva el episodio |
| E02 | N | N sí (1) | N sí | N vacío | C: `config/` vacío y esqueleto |
| E03 | C | C sí (1); N sí (1) | C y N sí | C y N vacíos | N sin `namelist` |
| E04 | C | C sí (1) | C sí | C vacío | N solo salida |
| E05 | N | N sí (1) | N sí | N vacío | — |
| E06 | N | N sí (1) | N sí | N vacío | C: `config/` vacío y esqueleto |
| E07 | C y N | C sí (1); N sí (1) | C y N sí | C y N vacíos | — |
| E08 | C | C sí (1) | C sí | C vacío | — |
| E09 | C | C sí (1) | C sí | C vacío | N solo salida |
| E10 | C | C sí (1) | C sí | C vacío | — |
| E11 | C | C sí (1) | C sí | C vacío | N solo salida |
| E12 | C | **C no (0)** | C sí | C vacío | `rsl` original termina el 08-28 14:05; rebuild posterior |
| E13 | C | C sí (1) | C sí | C vacío | N solo salida |
| E14 | N (`/opt/data`) | N sí (1) | N sí | N vacío | Config en `/opt/data/.../config` |
| E15 | N (`/opt/data`) | N sí (1) | N sí | N vacío | Config en `/opt/data/.../config` |

### 9.2 Lectura de los registros

- **Los directorios `logs/` están vacíos en todos los episodios canónicos [V].** No contienen marcadores `SUCCESS`.
- Los `rsl.error.*` se conservaron dentro de `run/` en los episodios indicados; hay 40 archivos por episodio cuando están presentes.
- `real_success.log` contiene el mensaje `real_em: SUCCESS COMPLETE REAL_EM INIT`; certifica la etapa `real`, no la integración WRF completa.
- El `rsl.error.0000` de E12 no contiene `SUCCESS COMPLETE WRF` y su última línea es del `2020-08-28 14:05:40`. Los `wrfout` 29–31 tienen `mtime` del 2026-09-14, posteriores al intento original. La recuperación se hizo con `rebuild/`, no con una ejecución única limpia.
- No hay un registro WRF por episodio en `02_logs/`: los únicos logs de WRF en esa carpeta corresponden a las cadenas FNL de 2024 (`wrf_fnl_full_*`, `wrf_fnl_restart_ext_*`) y a la prueba WPS de 2024. El `02_logs/wrf_2019_2020_pipeline.log` es un registro de la cadena WPS/FNL, no de los episodios.

---

## 10. Duplicados, solapamientos y archivos faltantes

### 10.1 Duplicados y copias

| Caso | Archivos | Volumen | Evidencia | Clasificación |
|---|---:|---:|---|---|
| E09 en `cluster` y `compute-0-0` | 8 + 8 | 17.88 GB por copia | Nombre y tamaño idénticos en ambos nodos | Copia física en discos locales distintos |
| E11 en `cluster` y `compute-0-0` | 8 + 8 | 16.03 GB por copia | Ídem | Copia física |
| E13 en `cluster` y `compute-0-0` | 34 + 34 | 78.01 GB por copia | Ídem | Copia física |
| E12 `run/` vs `rebuild/` | 4 duplicados | 7.07 GB | Mismo timestamp y tamaño: 08-28, 08-29, 08-30, 08-31 | Duplicado interno |
| E12 `.partial` | 1 | 1.39 GB | `wrfout_d01_2020-08-28_00:00:00.partial` | Artefacto de intento fallido |
| E03 vs E04, 2019-09-12 | 2 archivos distintos | 2.464 / 2.408 GB | Mismo timestamp, tamaños distintos | Solapamiento de simulaciones, no duplicado |
| E13 canónico vs experimentos, 09-15 a 09-20 | 3 configuraciones | — | Tamaños distintos por timestamp | Simulaciones distintas, no duplicados |
| E14/E15: enlace `run` + destino `/opt/data` | 0 duplicados | — | Un solo destino; el enlace no ocupa datos | No duplicar |

**Total de copias entre nodos:** 50 archivos, 111.92 GB. **Duplicado interno E12:** 4 archivos, 7.07 GB. **Artefacto:** 1 archivo, 1.39 GB.

Además de las 4 copias, `E12/rebuild/` conserva **6 archivos intermedios** `28_00.nc`, `28_01_23.nc`, `29_00.nc`, `29_01_23.nc`, `30_00.nc` y `30_01_23.nc` (≈6.97 GB) usados para ensamblar los días 28–31. No son `wrfout` diarios ni duplicados de `run/`, pero sí forman parte de los 32.1 GB de E12 y deben distinguirse de la salida utilizable.

No se comprobó igualdad byte a byte de las copias E09/E11/E13. La coincidencia de nombre y tamaño es fuerte pero no concluyente; un hash completo queda pendiente y no se hizo por costo de lectura.

### 10.2 Faltantes y dependencias rotas

1. **No falta ninguna salida diaria de E01–E15** en la unión de nodos **[V]**. Los 160 días nominales están cubiertos.
2. **Insumos y configuración no están replicados:** E04, E09, E11 y E13 tienen la salida en `compute-0-0` pero los insumos/restarts/configuración en `cluster`; E04 en `compute-0-0` es solo `wrfout`. E03 sí conserva insumos y restarts en `compute-0-0`, pero su `namelist.input` solo está en `cluster`. La pérdida de un nodo rompería la reproducibilidad aunque sobreviva la salida.
3. **E14/E15 dependen de `/opt/data`.** El enlace `run` de `/opt/apps` resuelve, pero el destino está fuera del árbol principal. No están duplicados.
4. **E13 `OBSNUDGE_AOD` 15–20 no conserva `met_em`, `wrfinput` ni `wrfbdy`.** Sí conserva `wrfout`, restarts, `wrfaod_d01` y logs.
5. **E12 conserva un `.partial` de 1.39 GB** que no debe contarse como día completo. El día 08-28 válido es el archivo sin `.partial`.
6. **`WRF_FNL_2019_2020` está incompleto:** 6 `wrfout` de enero de 2019, 2 925 enlaces rotos y un registro `WRF_GATE_FAIL` (`wrf_exit=1`, `success_marker=missing`). No es un episodio ni una cadena utilizable tal como está.
7. **Enlaces estáticos rotos:** hay cientos de enlaces a tablas y archivos auxiliares en los árboles migrados (E02/E03/E04/E06/E07 en `cluster`; E01/E03/E05/E07 en `compute-0-0`). No afectan a los `wrfout` existentes, pero impiden re-ejecutar WRF desde esos árboles sin reparar las dependencias.

---

## 11. Contradicciones con la documentación previa

| Documento previo | Afirmación previa | Estado actual [V] | Lectura |
|---|---|---|---|
| `MATRIZ_EPISODIOS_CHIMERE.md` (2026-09-08) | E14: «WRFOUT ya no está en ruta observada» | E14 tiene 8 `wrfout` en `/opt/data/.../E14.../run` | Falso negativo por no seguir el enlace `run`; no es una simulación nueva |
| `AUDITORIA_COMPLETA...` (2026-09-08) | E14/E15 no reproducibles desde el filesystem actual | E14/E15 completos en `/opt/data`, con `real_success.log`, `rsl` y configuración | El destino estaba fuera de la ruta inspeccionada |
| `MATRIZ_EPISODIOS_CHIMERE.md` | E12: «sólo 5 wrfout + partial», estado parcial | 8 días únicos (24–31); 13 archivos `wrfout` (12 completos + 1 `.partial`), 4 copias en `rebuild/` | Cambio de estado o de criterio de conteo; el `run` original no terminó limpio |
| `INVENTORY.md` (2026-09-21) | 126 `wrfout` en `compute-0-0` y 84 en `cluster` | 89 `wrfout` episódicos en `cluster`, 110 en `/opt/apps` de `compute-0-0` y 16 en `/opt/data` para E14/E15 (total 215) | Las cifras no son directamente comparables: el estado de E12 y el tratamiento de `rebuild/` y `.partial` no son homogéneos entre inventarios, y hubo migraciones. El total actual supera al previo en 5 archivos físicos; esta unidad no reconstruye la cronología completa. Los listados `E01_MOVE_*` y los logs de transferencia documentan movimientos, no fechas |
| `DICCIONARIO_RUTAS...` | `WRF_EPISODIC` en ambos nodos, ~279 GB C / ~141 GB N | 207.4 GB C / 245.0 GB N (`du -sb`), más 36.0 GB en `/opt/data` | Cifras de septiembre; no son el estado actual |

No se atribuye el cambio de distribución a una única causa. La evidencia disponible son los listados `E01_MOVE_*.lst`, el log `upload_wrfout_after_10.log` y la presencia actual de E01 en `compute-0-0`. La cronología exacta de cada migración no se reconstruyó en esta unidad.

---

## 12. Balance de la Unidad 1

### 12.1 Lo comprobado

- E01–E15 existen como simulaciones WRF con cobertura diaria completa en la unión de nodos.
- El dominio es único d01 de 9 km, 220×200 escalonado, 44 niveles, WRF V4.3.3.
- Los volúmenes y conteos por episodio y nodo están medidos con `du -sb` y `find`.
- E14/E15 están en `/opt/data` y se acceden por enlace; no faltan.
- E09/E11/E13 están duplicados entre nodos; E12 tiene duplicados internos y un `.partial`.
- E12 no tiene una ejecución única limpia; los días 28–31 se completaron después.
- Los `logs/` por episodio están vacíos; los `rsl` están en `run/` cuando se conservaron.

### 12.2 Lo que no se puede afirmar todavía

- Que las copias E09/E11/E13 sean idénticas byte a byte (solo nombre y tamaño).
- Que todos los `wrfout` tengan continuidad horaria interna y variables válidas; solo se abrieron tres cabeceras.
- Que E12 sea científica y operativamente equivalente a una ejecución única; la evidencia muestra un rebuild.
- Que los experimentos E13 sean aptos para análisis: uno está `BLOCKED_NONPHYSICAL_Q2` y otro no conserva todas sus entradas.
- La fecha real de producción de cada archivo a partir de `mtime`; las copias pueden preservar o alterar fechas.

### 12.3 Cuestiones pendientes (dentro de la Unidad 1)

1. Calcular hashes completos o muestreados de E09/E11/E13 si se decide consolidar una copia única.
2. Reconstruir la secuencia exacta del rebuild de E12 (qué ejecución produjo 28–31 y con qué `namelist`).
3. Decidir si los experimentos E13 se conservan como línea propia o se archivan; no son episodios canónicos.
4. Resolver la falta de `met_em`/`wrfinput`/`wrfbdy` del experimento `OBSNUDGE_AOD` 15–20 antes de reutilizarlo.
5. Reparar o documentar los enlaces estáticos rotos si se quiere re-ejecutar WRF en los nodos migrados.
6. Vigilar el 92 % de uso de `compute-0-0` antes de cualquier transferencia nueva.

**Fuera de alcance:** factibilidad de una simulación anual, evaluación científica de las salidas, asimilación, análisis de episodios y cualquier modificación de datos.

---

## 13. Anexo: rutas y comandos de reproducción

### 13.1 Rutas canónicas

```text
# Episodios
/opt/apps/chimere/projects/paraguay_fire_2024/06_wrf/WRF_EPISODIC_2019_2020/E##_YYYYMMDD_YYYYMMDD/

# Experimentos E13
/opt/apps/chimere/projects/paraguay_fire_2024/06_wrf/WRF_E13_*/
/opt/apps/chimere/projects/paraguay_fire_2024/06_wrf/WRF_E13_ERA5_OBSNUDGE_AOD_20200915_20200918/
/opt/apps/chimere/projects/paraguay_fire_2024/06_wrf/WRF_E13_OBSNUDGE_20200915_20200920/
/opt/apps/chimere/projects/paraguay_fire_2024/06_wrf/WRF_E13_OBSNUDGE_AOD_20200915_20200920/

# E14/E15 (compute-0-0)
/opt/data/chimere/paraguay_fire_2024/06_wrf/WRF_EPISODIC_2019_2020/E14_20201011_20201018/
/opt/data/chimere/paraguay_fire_2024/06_wrf/WRF_EPISODIC_2019_2020/E15_20201120_20201127/

# Cadenas FNL
/opt/apps/chimere/projects/paraguay_fire_2024/06_wrf/WRF_FNL_2019_2020/
/opt/apps/chimere/projects/paraguay_fire_2024/06_wrf/WRF_FNL_FULL/
```

### 13.2 Comandos de reproducción (solo lectura)

```bash
P=/opt/apps/chimere/projects/paraguay_fire_2024/06_wrf

# Conteo y volumen por episodio
find $P/WRF_EPISODIC_2019_2020/E* -type f -name 'wrfout_d01_*' -printf '%p\t%s\n'
du -sb $P/WRF_EPISODIC_2019_2020/E*

# Enlaces y rotos
find $P/WRF_EPISODIC_2019_2020/E* -type l | wc -l
find $P/WRF_EPISODIC_2019_2020/E* -xtype l | wc -l

# Destino de E14/E15 en compute-0-0
ssh compute-0-0 'readlink -f /opt/apps/chimere/projects/paraguay_fire_2024/06_wrf/WRF_EPISODIC_2019_2020/E14_20201011_20201018/run'

# Cabecera mínima de una muestra (sin leer variables)
python - <<'PY'
from netCDF4 import Dataset
f='/opt/apps/chimere/projects/paraguay_fire_2024/06_wrf/WRF_EPISODIC_2019_2020/E08_20191228_20200104/run/wrfout_d01_2019-12-28_00:00:00'
d=Dataset(f)
for a in ['TITLE','DX','DY','WEST-EAST_GRID_DIMENSION','SOUTH-NORTH_GRID_DIMENSION','BOTTOM-TOP_GRID_DIMENSION']:
    print(a, getattr(d,a,None))
print('Time', len(d.dimensions['Time']))
d.close()
PY
```

### 13.3 Archivos de apoyo consultados

- `00_docs/MATRIZ_EPISODIOS_CHIMERE.md`
- `00_docs/DICCIONARIO_RUTAS_Y_ARCHIVOS.md`
- `00_docs/MATRIZ_DEPENDENCIAS_CLUSTER_COMPUTE.md`
- `00_docs/AUDITORIA_COMPLETA_WRF_CHIMERE_2019_2020.md`
- `00_docs/CRONOLOGIA_PIPELINE_WRF_CHIMERE.md`
- `/home/dbaez/wrf_chimere_scientific_products/docs/INVENTORY.md`
- `06_wrf/WRF_EPISODIC_2019_2020/config/episodes.csv`
- `E01_MOVE_DIRS.lst`, `E01_MOVE_FILES.lst`, `E01_MOVE_PENDING.lst`, `E01_MOVE_ALL.relative.lst`
- `02_logs/wrf_2019_2020_pipeline.log`, `02_logs/wrf/*`, `02_logs/wps/*`
- JSON de estado de `WRF_E13_*`
