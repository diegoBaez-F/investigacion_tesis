# Unidad 01 — Inventario técnico y viabilidad del entorno Colab para el archivo WRF-CHIMERE

**Tesis:** maestría en inteligencia artificial aplicada a la contaminación atmosférica
**Fecha de ejecución:** 2026-12-10 (UTC, según reloj del entorno)
**Raíz científica (solo lectura, no modificada):** `/content/drive/MyDrive/WRF_CHIMERE_ARCHIVO/`
**Directorio de trabajo:** `/content/investigacion_tesis/INFRAESTRUCTURA/COLAB/OPENCODE/MUSE_EMBER/`
**Productos:** este informe (`UNIDAD_01.md`), `inventario_archivos.tsv` (931 líneas: cabecera + 930 archivos),
`resumen_inventario.txt`, `muestra_netcdf.txt` y los scripts `01_inventario.py` y `02_muestra_netcdf_y_benchmark.py`.

> Convención de evidencia usada en todo el documento:
> **[Directo]** = comprobación ejecutada y registrada en los archivos de salida.
> **[Inferido]** = conclusión razonada a partir de la evidencia, no verificada bit a bit.
> **[Pendiente]** = cuestión que requiere trabajo adicional y **no** debe darse por resuelta.

---

## 1. Resumen ejecutivo

**[Directo]** El archivo contiene **930 archivos, 2 459 817 056 784 bytes (2,237 TiB)** en tres nodos de procedencia
(`compute-0-0`: 782 archivos / 1 788,8 GiB; `cluster`: 147 / 502,1 GiB; `pruebas`: 1 / despreciable).
El volumen está dominado por las salidas CHIMERE `_out.nc` (183 archivos, 1 571,2 GiB, ≈70 % del total)
y por `wrfout` de WRF (244 archivos, 499,6 GiB).

**[Directo]** Ignorando el nodo, hay **880 rutas únicas (2,135 TiB)**: 50 archivos están duplicados como rutas
espejo entre `cluster` y `compute-0-0` (episodios WRF E09, E11 y E13), con **idéntico nombre y tamaño exacto**.
No se calcularon hashes (por alcance), así que la identidad binaria **no** está probada.

**[Directo]** La muestra NetCDF (7 archivos) se leyó correctamente con `h5py`/`xarray(h5netcdf)` en modo perezoso:
todos son **NetCDF-4/HDF5** (magic `89 48 44 46` = `\x89HDF`), con metadatos, dimensiones, variables
y coordenadas temporales legibles, incluido un `wrfout` regular de 2,34 GB cuyo metadato se abrió en
0,007–0,004 s sin descargar el archivo completo.

**[Directo]** El entorno es **CPU-only, 2 vCPU, 12,7 GiB de RAM** visibles (13 286 932 kB), sin GPU
(`COLAB_IMAGE_TYPE=cpu`, `nvidia-smi` inexistente), Python 3.13.18, sin paquete `netCDF4` pero con
`h5py 3.14.0`, `xarray 2025.12.0`, `h5netcdf 1.8.3`, `numpy 2.4.6`, `pandas 2.2.3` y `dask 2026.11.0` ya instalados.

**[Directo]** Benchmark de lectura desde Drive (FUSE): copia secuencial Drive→local del `.nc-gas` más pequeño
(22,3 MB) a **≈136–146 MB/s** en dos mediciones. El disco local efímero de Colab tiene ~106 GiB libres
(`df`: 108G total), es decir **[Inferido]** menos del 5 % del archivo científico: **no cabe copiarlo entero**;
hay que trabajar por streaming/cortes o con subconjuntos por episodio.

**Conclusión de viabilidad [Inferido]:** el entorno Colab CPU es apto para inventario, control de calidad de
metadatos y análisis por cortes/episodios sobre pocas variables, pero **no** para cargar el corpus completo
(2,2 TiB), ni para reejecutar WRF/CHIMERE, ni para entrenamiento intensivo sin estrategias de submuestreo
y lectura perezosa (sección 7).

---

## 2. Métodos

### 2.1 Inventario (script `01_inventario.py`)
- Recorrido recursivo con `os.walk` **solo sobre metadatos del sistema de archivos** (`stat`: tamaño y mtime).
  No se abrió el contenido NetCDF en esta fase y **no se calculó ningún hash**.
- Cada fila del TSV contiene: `ruta_relativa`, `nodo_procedencia`, `proyecto`, `componente`, `episodio`,
  `episodio_rango_fechas`, `nombre`, `tipo_archivo`, `tamano_bytes`, `tamano_GiB`,
  `fecha_modificacion_utc` y `fecha_extraida_del_nombre`.
- Clasificación por patrones de nombre (prefijo/sufijo): `WRF_wrfout`, `CHIMERE_out` (`_out.nc`),
  `CHIMERE_dep` (`_dep.nc`), `CHIMERE_aem/_fem`, `CHIMERE_nc-gas/_nc-aer` (fronteras/iniciales IBC),
  `CHIMERE_end_nc`, `lista_texto` (`.list`), `puntero_rclone_no_dato` (`.nc.rclonelink`),
  `configuracion`, `texto`, `otro/.sh`.
- Duplicados potenciales: agrupación por (nombre, tamaño) y por ruta relativa ignorando el nodo.
  **Sin asumir identidad binaria** — un mismo nombre+tamaño es candidato, no prueba.
- Cobertura temporal aparente: fechas extraídas de los **nombres** de archivo (no del contenido),
  cruzadas después con la coordenada `Times`/`time` de la muestra NetCDF.
- Reproducción:

  ```bash
  cd INFRAESTRUCTURA/COLAB/OPENCODE/MUSE_EMBER
  python3 01_inventario.py        # regenera inventario_archivos.tsv y resumen_inventario.txt
  ```

### 2.2 Muestra NetCDF y benchmark (script `02_muestra_netcdf_y_benchmark.py`)
- Selección determinista: el archivo más pequeño de cada familia (`.nc-gas`, `.nc-aer`, `_dep.nc`,
  `wrfout`) + dos representativos 2019-07-19 (`_dep`/`_out` de 24 h) + un `wrfout` regular E01.
  Total: 7 archivos descritos.
- Lectura con `h5py` (NetCDF-4/HDF5): apertura perezosa, lista de variables/dims/tipos/atributos,
  coordenada temporal (`Times`/`time` primero/último) y **un corte máximo de 5×5×1** de una variable.
  Contraste con `xarray` (`engine="h5netcdf"`, `decode_cf=False`, sin cargar datos).
- Benchmark: copia del `.nc-gas` más pequeño (22,3 MB) de Drive a `/tmp` local (borrada al terminar),
  lectura completa de **una** variable 3D en Drive y en local (frío y segunda pasada con caché).
  No se hizo ninguna descarga masiva: el único archivo copiado fue ese (22 MB).
- Recursos: `os.cpu_count`, `/proc/meminfo`, `shutil.disk_usage`, variables `COLAB_*`, presencia de
  `nvidia-smi` y versiones de paquetes. **No se accedió a credenciales ni se instaló ningún paquete.**

---

## 3. Inventario: estructura, nodos, tipos y tamaños

### 3.1 Árbol de procedencia **[Directo]**

```text
WRF_CHIMERE_ARCHIVO/
├── pruebas/                                          (1 archivo de prueba rclone, 37 bytes)
├── compute-0-0/
│   ├── paraguay_fire_2024/
│   │   ├── 06_wrf/WRF_EPISODIC_2019_2020/            episodios WRF E01–E15 (126 wrfout)
│   │   └── 08_chimere_runs_2019_2020/               226 archivos CHIMERE (113 dep + 113 out)
│   └── paraguay_fire_2024_sep2024/
│       ├── 06_wrf/WRF_FNL_FULL_CHIMERE_SAFE_2024092419/   33 wrfout (2024-08-30..09-30)
│       └── 08_chimere_runs/                         396 archivos (IBC/ 233, WPS/ 1, raíz 162)
└── cluster/
    └── paraguay_fire_2024/
        ├── 06_wrf/WRF_EPISODIC_2019_2020/            85 wrfout (E08, E09, E10, E11, E12, E13)
        └── 08_chimere_runs_2019_2020/               62 archivos CHIMERE (31 dep + 31 out)
```

### 3.2 Volumen por nodo y por proyecto/componente **[Directo]**

| Nodo / proyecto / componente | Archivos | Volumen |
|---|---:|---:|
| `compute-0-0` / `paraguay_fire_2024` / `06_wrf` | 126 | 254,18 GiB |
| `compute-0-0` / `paraguay_fire_2024` / `08_chimere_runs_2019_2020` | 226 | 1 188,88 GiB |
| `compute-0-0` / `paraguay_fire_2024_sep2024` / `06_wrf` | 33 | 70,61 GiB |
| `compute-0-0` / `paraguay_fire_2024_sep2024` / `08_chimere_runs` (+IBC+WPS) | 396 | 275,15 GiB |
| `cluster` / `paraguay_fire_2024` / `06_wrf` | 85 | 174,83 GiB |
| `cluster` / `paraguay_fire_2024` / `08_chimere_runs_2019_2020` | 62 | 327,24 GiB |
| `pruebas` | 1 | 37 bytes |
| **Total** | **930** | **2 459 817 056 784 B = 2 290,9 GiB = 2,237 TiB** |

### 3.3 Volumen por tipo de archivo **[Directo]**

| Tipo (patrón de nombre) | Archivos | Volumen | Tamaño típico |
|---|---:|---:|---|
| `CHIMERE_out` (`*_out.nc`) | 183 | 1 571,18 GiB | ≈11 GB (≈10,9–11,2 GB en 2019–2020) |
| `WRF_wrfout` (`wrfout_d01_*`) | 244 | 499,62 GiB | ≈2,1–2,6 GB; colas de episodio ≈0,09–0,10 GB |
| `CHIMERE_fem` (`*_fem.nc`, sep-2024) | 38 | 72,24 GiB | — |
| `CHIMERE_nc-aer` (`BOUN/INI_CONCS…nc-aer`) | 76 | 48,38 GiB | 0,12–1,01 GB |
| `CHIMERE_aem` (`*_aem.nc`, sep-2024) | 38 | 44,72 GiB | — |
| `CHIMERE_dep` (`*_dep.nc`) | 183 | 29,33 GiB | ≈0,17–0,22 GB (salvo anomalías, §6) |
| `CHIMERE_end_nc` (`end.*.nc`) | 1 | 16,77 GiB | 18,0 GB (18 010 770 452 B) |
| `CHIMERE_nc-gas` (`BOUN/INI_CONCS…nc-gas`) | 76 | 8,64 GiB | 0,022–0,28 GB |
| `lista_texto` (`.list`) | 81 | 14 078 B | 0–~105 B |
| `texto`, `.sh`, `configuracion`, `puntero_rclone_no_dato` | 10 | ~8,7 KB | punteros de 42–43 B (**no son datos**) |

**[Directo]** No se encontraron `wrfinput`, `wrfbdy` ni rejillas intermedias WPS/W​RF: el archivo solo contiene
**salidas** WRF (`wrfout`) y productos CHIMERE derivados, no los insumos necesarios para relanzar simulaciones.
**[Inferido]** `_aem/_fem` son flujos/emisiones CHIMERE (aerosol/gas) y `end.*.nc` un estado final para
encadenar corridas; `[Pendiente]` confirmarlo leyendo sus metadatos (no incluidos en la muestra por tamaño).

### 3.4 Años y episodios **[Directo, por nombres de archivo/ruta]**

| Bloque | Detector | Cobertura aparente |
|---|---|---|
| WRF episódico 2019–2020, `compute-0-0` | E01–E07, E14, E15 | 2019-07-19 … 2020-11-27 (días sueltos por episodio) |
| WRF episódico 2019–2020, `cluster` | E08, E09, E10, E11, E12, E13 | 2019-12-28 … 2020-10-05 |
| CHIMERE 2019–2020 (ambos nodos) | `_out/_dep` diarios | 144 fechas únicas 2019-07-19 … 2020-11-26 |
| WRF sep-2024 | 33 `wrfout` consecutivos | 2024-08-30 … 2024-09-30 (32 fechas únicas) |
| CHIMERE sep-2024 | `_out/_dep/_aem/_fem` + IBC `.nc-gas/.nc-aer` | 2024-09-01 … 2024-09-30 (último `Times` 2024-09-30 23:00) |

Episodios WRF (fechas únicas sin duplicar nodos): E01 2019-07-19→26 (8), E02 2019-08-19→29 (11),
E03 2019-09-06→13 (8), E04 2019-09-12→20 (9), E05 2019-09-27→10-04 (8), E06 2019-10-30→11-06 (8),
E07 2019-12-17→24 (8), E08 2019-12-28→2020-01-04 (8), E09 2020-02-05→12 (8), E10 2020-03-02→19 (18),
E11 2020-07-27→08-03 (8), E12 2020-08-24→31 (8 + 1 `.partial`), E13 2020-09-02→10-05 (34),
E14 2020-10-11→18 (8), E15 2020-11-20→27 (8). Total WRF 2019–2020: **158 fechas únicas**.

---

## 4. Duplicados potenciales (sin hashes)

**[Directo]** Dos criterios independientes, ambos sin abrir contenido:

1. **Mismo nombre + mismo tamaño exacto:** 50 grupos, 100 archivos. Todos son pares espejo
   `cluster/…` ↔ `compute-0-0/…` con igual ruta relativa y tamaño: E09 (8), E11 (8) y E13 (34).
2. **Misma ruta relativa ignorando el nodo:** los mismos 50 grupos (880 rutas únicas de 930).

**[Directo]** No hay ningún caso de mismo (nombre, tamaño) con rutas relativas distintas
(`nombre+tamano` con >1 ruta sin nodo = 0). Sí hay 38 tamaños >0 compartidos por **nombres distintos**,
patrón esperable en salidas de rejilla fija (p. ej. familias `_aem/_fem` de igual geometría) — **[Inferido]**,
no son duplicados: son productos distintos con dimensiones idénticas.

**[Inferido, no probado]** Los 50 pares espejo son probablemente copias byte a byte (misma ruta, mismo tamaño).
**[Pendiente]** Confirmarlo exigiría hashes o lectura comparada; por alcance no se hizo. Mientras tanto,
toda cifra de “volumen científico útil” debe calcularse **sin nodo** (880 rutas, 2,135 TiB) y ningún análisis
debe contar dos veces E09/E11/E13.

**Anomalías detectadas en el inventario [Directo]:**
- `…/E12_20200824_20200831/run/wrfout_d01_2020-08-28_00:00:00.partial` (1 394 155 717 B): transferencia
  incompleta junto al `wrfout` válido del mismo día. Debe excluirse de cualquier análisis.
- 5 punteros `.nc.rclonelink` (42–43 B): referencias rclone, no datos. Hay 4 archivos `.list` de 0 bytes.
- `removed_start_manifest_20260923.txt` junto a scripts CHIMERE sep-2024 con mtime de 2026: fecha de nombre
  aparentemente futura/anómala (2026-09-23). **[Pendiente]** revisar su `history` interno antes de usarla.

---

## 5. Cobertura temporal aparente WRF ↔ CHIMERE

**[Directo, por nombres + coordenada `Times` de la muestra]**

- **WRF episódico:** 158 días únicos, 2019-07-19 … 2020-11-27, en ventanas episódicas discontinuas
  (13 huecos entre episodios CHIMERE/WRF de 3 a 131 días; el mayor: 2020-03-18 → 2020-07-27).
- **CHIMERE 2019–2020:** 144 días únicos 2019-07-19 … 2020-11-26. **[Directo]** Es exactamente el conjunto
  de días WRF 2019–2020 **menos el último día de cada uno de los 14 episodios con CHIMERE**
  (2019-07-26, 2019-08-29, 2019-09-20, 2019-10-04, 2019-11-06, 2019-12-24, 2020-01-04, 2020-02-12,
  2020-03-19, 2020-08-03, 2020-08-31, 2020-10-05, 2020-10-18, 2020-11-27). Ningún día CHIMERE carece de WRF.
  **[Inferido]** Esos 14 `wrfout` finales son colas cortas de cierre (la muestra E11 tiene `Times` de
  1 solo instante y 89,4 MB frente a ≈2,3 GB/día completo), por lo que CHIMERE trabaja sobre días completos.
- **Solape entre episodios [Directo]:** E03 y E04 comparten 2019-09-12 y 2019-09-13.
  **[Pendiente]** Determinar si son corridas alternativas del mismo periodo (no mezclar sin criterio).
- **Sep-2024:** WRF cubre 2024-08-30 … 2024-09-30 (32 días); CHIMERE `_out/_dep/_aem/_fem` arranca el
  2024-09-01 y losIBC `.nc-gas/.nc-aer` llegan a 2024-09-30 21:00–23:00. **[Inferido]** 2024-08-30/31 serían
  el *spin-up* meteorológico previo a la química. **[Pendiente]** Verificarlo en `history`/namelists.

> La cobertura “real” (instantes dentro de cada archivo) solo está verificada en la muestra de 7 archivos (§6);
> para el resto es **aparente** (nombre de archivo). Extenderla a los 930 exige leer `Times` de cada uno,
> viable con apertura perezosa pero no ejecutado en esta unidad.

---

## 6. Muestra NetCDF: metadatos, dimensiones, variables y tiempo

**[Directo]** Detalle completo (próximas líneas de `muestra_netcdf.txt`) y síntesis:

| Muestra | Tamaño | Vars. (h5py/xarray) | Rejilla / tiempo verificado |
|---|---:|---:|---|
| CHIMERE `.nc-gas` mínimo `BOUN_CONCS.2024093021_2…nc-gas` | 22 321 615 B | 92 / 84 | `Time=3`; `lat/lon [199,219]`; `Times` 2024-09-30_21:00 → 23:00. Especies gas (CO, NO2, O3, SO2,…) `[3,15,199/219]` ppb |
| CHIMERE `.nc-aer` mínimo `BOUN_CONCS.2024093021_2…nc-aer` | 122 303 258 B | 462 | Idem `Time=3`, 90 especies aerosol `p01…p03…` `[3,15,199/219]` ppb |
| CHIMERE `_dep` mínimo `…2024090100_1_dep.nc` | 713 678 B | 121 | **Anómalo: `Times`/`time_*` con dimensión 0** → archivo vacío (0 instantes) pese a tener estructura. Excluir hasta diagnosticar |
| CHIMERE `_dep` 2019-07-19 24 h | 207 678 271 B | 123 | `time_* [4]` (intervalo 6 h), `CF-1.6`, XIOS, CHIMERE v2023r3 |
| CHIMERE `_out` 2019-07-19 24 h | 10 968 749 096 B | 144 | `time_* [24]` hourly; `NO2/O3/SO2 [24,15,199,219]` ppb vol; `PM25/PM10 (+ant/bio) [24,15,199,219]` µg/m³ |
| WRF `wrfout` mínimo (cola E11) | 89 387 424 B | 228 | `Times [1,19]` = un solo instante 2020-08-03_00:00 |
| WRF `wrfout` regular E01 2019-07-19 | 2 338 005 618 B | 228 | `Times [24,19]` 2019-07-19_00:00 → 23:00; DX=DY=9000 m; rejilla 199×219 (dim. declarada 220×200); 45 niveles η; `T/P/U/V/W/QVAPOR [24,44/45,199,219]`, `T2/U10/V10/RAINNC/XLAT/XLONG [24,199,219]` |

- **Formato [Directo]:** los 7 archivos son NetCDF-4/HDF5 (`_NCProperties` netcdf 4.8.1 WRF / 4.9.2 IBC,
  hdf5 1.10.7). WRF se autodenomina `OUTPUT FROM WRF V4.3.3 MODEL`. Por tanto `h5py` y `xarray+h5netcdf`
  funcionan **sin instalar `netCDF4`** (ausente en la imagen).
- **Tiempo [Directo]:** WRF usa `Times` carácter `AAAA-MM-DD_HH:MM:SS` y `XTIME` en minutos;
  CHIMERE `_out/_dep` usa `time_instant/time_centered/time_counter` CF “seconds since 1900-01-01”
  (+ `Times` numérico en XIOS); los IBC usan `Times` carácter `AAAA-MM-DD_HH:MM:SS`.
  **[Pendiente]** Unificar convenciones al decodificar con CF en unidades posteriores.
- **Geografía [Directo]:** malla común 199 (sur–norte) × 219 (oeste–este), 15 niveles CHIMERE
  (`bottom_top [15]`), 44 suficientes WRF + 1 superficie. `XLAT/XLONG` por instante en WRF; `lat/lon`
  estáticos en CHIMERE.
- Aperturas de metadatos/cortes 5×5: entre 0,001 s y ~1 s según archivo y caché (ver §7);
  en todos los casos **sin descargar el archivo completo** (lectura perezosa HDF5 sobre FUSE).

**[Pendiente]** No se verificó: (a) que los 923 archivos no muestreados abran igual (solo se asume por familia);
(b) calidad de datos/valores extremos (solo se leyó un corte 5×5 y una variable completa del benchmark);
(c) los archivos `_aem/_fem/end` sep-2024; (d) la causa del `_dep` vacío y del `.partial` E12.

---

## 7. Recursos computacionales y rendimiento de lectura

### 7.1 Entorno **[Directo]**
- Colab CPU: `COLAB_IMAGE_TYPE=cpu`, `COLAB_GPU=` vacío, sin `nvidia-smi` → **sin GPU utilizable en esta sesión**.
- 2 vCPU (`os.cpu_count()=2`), RAM total 13 286 932 kB (≈12,7 GiB; disponible ~11 GiB al inicio),
  Python 3.13.18, Linux x86_64. Disco efímero local: 108G totales, ~101–106 GiB libres.
- Paquetes ya presentes (no se instaló nada): `xarray 2025.12.0`, `h5netcdf 1.8.3`, `h5py 3.14.0`,
  `numpy 2.4.6`, `pandas 2.2.3`, `dask 2026.11.0`. Ausente: paquete `netCDF4` y CLI `ncdump`.
- Montaje Drive: FUSE de solo lectura efectiva para esta unidad (no se escribió nada en la raíz científica).

### 7.2 Benchmark **[Directo]** (`muestra_netcdf.txt` §3, archivo de 22,3 MB)
| Operación | Resultado |
|---|---|
| Copia secuencial Drive → `/tmp` local | 22 321 615 B en 0,15–0,16 s → **≈136–146 MB/s** (2 mediciones) |
| Lectura completa variable `C2H4_top [3,199,219]` (1,05 MB) en Drive | 0,0036 s → ~292 MB/s lógicos* |
| Misma lectura en local (1ª / 2ª pasada) | 0,0007–0,0008 s → ~1 360–1 490 MB/s lógicos* |
| Apertura `xarray` (metadatos, `.nc-gas`) | 1,8–2,8 s |

\* Los MB/s “lógicos” de una variable pequeña están dominados por latencia/caché, no por ancho de banda;
la cifra representativa de red es la de **copia secuencial: ≈140 MB/s**. Extrapolando **[Inferido]**:
descargar un `wrfout` de 2,3 GB llevaría ~17 s y un `_out.nc` de 11 GB ~80 s, **solo si** Drive mantiene
ese ritmo de forma sostenida (no medido para archivos grandes). La caché FUSE hace las relecturas mucho
más rápidas (las aperturas cayeron de ~0,4–1,0 s en frío a ~0,01 s en caliente): **[Inferido]**conviene
leer cada archivo una sola vez por pasada y evitar aperturas repetidas “en frío”.

---

## 8. Limitaciones del entorno para investigaciones posteriores

1. **Espacio local (106 GiB libres) ≪ corpus (2 135 TiB únicos / 2,24 TiB con espejos).**
   **[Directo]** Imposible materializar el archivo; todo trabajo debe ser por streaming, cortes HDF5
   o subconjuntos por episodio/variable. Una sola familia `CHIMERE_out` (1,53 TiB útiles) ya excede el disco en >14×.
2. **Memoria RAM (~12 GiB) y 2 vCPU, sin GPU.** Un `_out.nc` diario tiene 144 variables `[24,15,199,219]`
   float32 (~15 MB/variable, ~2 GB si se cargara todo): hay que mantener `xarray` perezoso/`dask` con chunks
   pequeños. **[Inferido]** Entrenamientos ML serios deberán pre-agregar (medias, perfiles, salidas PM/O3)
   en pasadas sucesivas, no cargar el corpus.
3. **Naturaleza efímera de Colab:** el disco local se pierde al cerrar la sesión; los resultados intermedios
   deben escribirse en el área de trabajo persistente y ser **regenerables** con los scripts
   (de ahí el TSV y los `.txt` de esta unidad). Las sesiones gratuitas además tienen límites de tiempo/uso
   **[Inferido/pendiente de confirmar en la cuenta concreta]** no verificados aquí.
4. **Rendimiento y fiabilidad de FUSE/Drive:** ~140 MB/s secuenciales medidos en un archivo pequeño;
   **[Pendiente]** throughput sostenido, lecturas aleatorias HDF5 en archivos de 11 GB y comportamiento
   con muchos archivos abiertos en paralelo (riesgo de *throttling*/cuotas de Drive). No abrir cientos de
   datasets a la vez.
5. **Solo salidas, sin forzar:** no hay `namelist`, entradas WRF/WPS ni ejecutables; no se puede
   reproducir ni extender ninguna simulación desde este archivo. La IA deberá ser **post-proceso/extracción
   de patrones** sobre salidas existentes, salvo que se recupere la configuración en otra unidad.
6. **Software:** falta `netCDF4`/`ncdump`; `h5py`+`h5netcdf` cubren NetCDF-4/HDF5 (todo lo muestreado),
   pero **[Pendiente]** un hipotético NetCDF-3 clásico no muestreado requeriría `scipy.io.netcdf_file`
   o instalar el motor. Instalar paquetes en Colab es posible pero efímero: debe documentarse en cada script.
7. **Integridad no verificada:** sin hashes no se puede descartar corrupción silenciosa ni afirmar que los
   50 espejos sean idénticos; hay al menos 1 `.partial`, 1 `_dep` vacío y 5 punteros rclone que contaminarían
   un pipeline ingenuo. **[Pendiente]** definir un QC mínimo (apertura + `Times` no vacío + tamaño razonable).
8. **Tamaño de los productos extremos:** `_out.nc` ≈11 GB/día y `end.*.nc` ≈18 GB hacen inviable cualquier
   enfoque “descargar y abrir en xarray” por día completo sin filtrar variables/tiempos/niveles **antes** de leer.

---

## 9. Comprobaciones directas, inferencias y pendientes (síntesis)

| Afirmación | Estado |
|---|---|
| 930 archivos, 2,237 TiB; reparto por nodo/tipo/episodio | **[Directo]** TSV + `resumen_inventario.txt` |
| 880 rutas únicas sin nodo; 50 pares espejo nombre+tamaño idénticos E09/E11/E13 | **[Directo]** (identidad binaria **[Pendiente]**) |
| Cobertura WRF 2019-07-19…2020-11-27 y 2024-08-30…09-30; CHIMERE 2019-07-19…2020-11-26 y 2024-09-01…09-30 | **[Directo aparente]** por nombres, corroborada en muestra §6 |
| CHIMERE omite el último día (cola) de cada episodio WRF 2019–2020 | **[Directo]** por conjuntos de fechas; causa **[Inferido]** |
| Metadatos/dims/vars/tiempo legibles en 7 archivos NetCDF-4/HDF5 (WRF y CHIMERE) | **[Directo]** `muestra_netcdf.txt` |
| `_dep` mínimo vacío (dim. temporal 0); `.partial` E12; punteros rclone no-dato | **[Directo]** muestra + inventario |
| Recursos: 2 vCPU, ~12,7 GiB RAM, sin GPU, disco local ~106 GiB | **[Directo]** §7.1 |
| Copia Drive→local ≈140 MB/s (archivo pequeño) | **[Directo]** 2 mediciones |
| Espejos = copias byte a byte; `_aem/_fem` = emisiones; cola WRF = *spin-up*/cierre; aug-30/31 2024 = *spin-up* | **[Inferido]** |
| Identidad binaria de espejos; integridad de los 923 archivos no muestreados; calidad de valores; solape E03/E04; causa `_dep` vacío y manifest 2026; throughput sostenido en archivos grandes; límites de sesión Colab de la cuenta | **[Pendiente]** unidades siguientes |

---

## 10. Reproducibilidad y alcance respetado

```bash
cd /content/investigacion_tesis/INFRAESTRUCTURA/COLAB/OPENCODE/MUSE_EMBER
python3 01_inventario.py                        # → inventario_archivos.tsv, resumen_inventario.txt
python3 02_muestra_netcdf_y_benchmark.py        # → muestra_netcdf.txt (la copia temporal de 22 MB se borra sola)
```

- **No se modificó** ningún archivo de `/content/drive/MyDrive/WRF_CHIMERE_ARCHIVO/` (solo lecturas `stat`/HDF5
  y una copia de lectura de 22 MB a `/tmp`, ya eliminada).
- **No** se descargaron datos masivamente, **no** se ejecutaron simulaciones, **no** se instalaron paquetes,
  **no** se accedió a credenciales y **no** se hizo commit ni publicación alguna.
- Salidas generadas en esta unidad: `UNIDAD_01.md`, `inventario_archivos.tsv`, `resumen_inventario.txt`,
  `muestra_netcdf.txt`, `01_inventario.py`, `02_muestra_netcdf_y_benchmark.py`.

**Recomendación para la Unidad 02 [Inferido]:** QC masivo perezoso (solo `Times`/dims de los 880 únicos),
focalizado en depurar `.partial`, el `_dep` vacío y la equivalencia/extensión por episodio antes de cualquier
extracción de variables para IA.
