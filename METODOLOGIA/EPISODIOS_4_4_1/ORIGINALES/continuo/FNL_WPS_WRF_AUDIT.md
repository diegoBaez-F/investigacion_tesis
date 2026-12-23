# Auditoría meteorológica FNL → WPS → WRF → CHIMERE

## Alcance

Caso auditado: corrida CHIMERE canónica `2024092900 → 2024093000` (24 h).

Esta auditoría es exclusivamente forense y de sólo lectura. No se ejecutaron WPS, `real.exe`, `wrf.exe`, descargas ni conversiones. La reconstrucción se basa, en este orden, en el `tmp-*` de la corrida CHIMERE, logs de ejecución, archivos NetCDF producidos, copias de configuración preservadas y timestamps. Una configuración actual sólo se acepta cuando coincide con esa evidencia.

## Resultado ejecutivo

La cadena realmente usada fue:

```text
NCEP GDAS/FNL ds083.3, 0.25°, análisis f00 cada 6 h
  2024-08-30 00 → 2024-09-16 18 (72 GRIB2)
                         +
  2024-09-17 00 → 2024-10-01 18 (60 GRIB2)
                         |
                         v
WPS 4.1
  geogrid histórico de 9 km (ejecutado una vez el 2026-06-03)
  + ungrib/metgrid iniciales
  + ungrib/metgrid de extensión (reutilizan el mismo geo_em de 9 km)
                         |
                         v
real.exe + WRF 4.3.3, corrida inicial
  2024-08-30 00 → 2024-09-16 18, restart=.false.
                         |
       wrfrst_d01_2024-09-16_18:00:00
                         |
                         v
real.exe + WRF 4.3.3, extensión continua por restart
  2024-09-16 18 → 2024-10-01 18, restart=.true.
                         |
            wrfout horarios directos
                         |
             +-----------+-----------+
             |                       |
  2024-09-28 19→09-29 18   2024-09-29 19→09-30 18
             |                       |
             +------ wrf_dates.txt --+
                  selecciona 25 instantes
                    09-29 00→09-30 00
                         |
                         v
CHIMERE v2023r3, modo WRF offline
  lectura NetCDF integrada; sin archivo meteorológico intermedio
```

## 1. Los dos `wrfout` consumidos

El `tmp-*` preservado de la corrida es:

`08_chimere_runs/tmp-paraguay_fnl_cams_gfas_f_20260615_03-32`

Su `wrf_dates.txt` asigna exactamente 25 instantes —inicio y final inclusive— a dos archivos:

| Archivo consumido | Cobertura interna | Instantes usados por CHIMERE | Tamaño | mtime |
|---|---:|---:|---:|---:|
| `06_wrf/WRF_FNL_FULL_CHIMERE_SAFE_2024092419/wrfout_d01_2024-09-28_19:00:00` | `2024-09-28 19` a `2024-09-29 18`, 24 registros horarios | `2024-09-29 00` a `18`, 19 registros | 2,232,835,262 bytes | `2026-06-11 23:35:10 -03` |
| `06_wrf/WRF_FNL_FULL_CHIMERE_SAFE_2024092419/wrfout_d01_2024-09-29_19:00:00` | `2024-09-29 19` a `2024-09-30 18`, 24 registros horarios | `2024-09-29 19` a `2024-09-30 00`, 6 registros | 2,278,847,630 bytes | `2026-06-12 01:33:44 -03` |

Ambos son hardlinks a los archivos homónimos de `06_wrf/WRF_FNL_FULL/`: coinciden inode, tamaño y mtime. El directorio `*_CHIMERE_SAFE_2024092419` es, por tanto, una vista curada de las salidas de producción, no otra simulación ni una conversión.

Metadatos comunes observados en los NetCDF/HDF5:

| Parámetro | Valor efectivo |
|---|---:|
| WRF | `V4.3.3` |
| `west_east × south_north` (masa) | `219 × 199` |
| `west_east_stag × south_north_stag` | `220 × 200` |
| `bottom_top` (masa) | `44` |
| `bottom_top_stag` | `45` |
| `soil_layers_stag` | `4` |
| `DX`, `DY` | `9000 m`, `9000 m` |
| Proyección | Lambert conformal, `MAP_PROJ=1` |
| Centro | `CEN_LAT=-23.50002`, `CEN_LON=-58.5` |
| Paralelos verdaderos | `TRUELAT1=-15`, `TRUELAT2=-30` |
| Meridiano estándar | `STAND_LON=-58.5` |
| `START_DATE` | `2024-09-16_18:00:00` |
| `SIMULATION_START_DATE` | `2024-08-30_00:00:00` |
| Frecuencia | 60 minutos |

`START_DATE` identifica la extensión; `SIMULATION_START_DATE` conserva el origen de la corrida inicial y prueba la continuidad por restart.

## 2. Corrida WRF que produjo los `wrfout`

Los archivos fueron escritos directamente por la ejecución registrada en:

- log principal: `06_wrf/WRF_FNL_FULL/rsl.out.0000`;
- supervisor: `02_logs/wrf/wrf_fnl_restart_ext_2024091618_2024100118_mpi20.nohup.log`;
- configuración: `06_wrf/WRF_FNL_FULL/namelist.input`;
- copia preservada idéntica byte a byte: `06_wrf/WRF_FNL_FULL/BACKUP_BEFORE_REAL_EXT_20260611_004322/namelist.input`.

La evidencia de ejecución muestra:

- inicio del supervisor: `2026-06-11 00:53:51 -03`;
- 20 procesos MPI, descomposición `5 × 4`;
- apertura y aceptación de `wrfrst_d01_2024-09-16_18:00:00`;
- escritura explícita de los `wrfout` de `2024-09-28 19`, `2024-09-29 19` y `2024-09-30 00`;
- final `2024-10-01 18` con `wrf: SUCCESS COMPLETE WRF`;
- cierre del supervisor: `2026-06-12 03:38:46 -03`.

No se encontró una concatenación posterior. Cada archivo contiene 24 horas consecutivas generadas por ese mismo proceso WRF.

## 3. FNL fuente

### Producto y ubicación

El producto fue NCEP GDAS/FNL Global Tropospheric Analyses and Forecast Grids, ds083.3, análisis global `f00` de 0.25°, GRIB2, cada 6 h (`00`, `06`, `12`, `18` UTC).

Ruta y nomenclatura reales:

```text
03_data_raw/fnl_ds083_3/2024/YYYYMMDD/
  gdas1.fnl0p25.YYYYMMDDHH.f00.grib2
```

Endpoint registrado por los descargadores históricos:

```text
https://data.rda.ucar.edu/d083003/YYYY/YYYYMM/
  gdas1.fnl0p25.YYYYMMDDHH.f00.grib2
```

### Archivos que sostienen la trayectoria canónica

La trayectoria WRF completa desde su cold start utilizó dos lotes:

1. `2024-08-30 00` a `2024-09-16 18`, 72 archivos. Manifest: `03_data_raw/fnl_ds083_3/MANIFEST_fnl_ds083_3_20240830_20240916.txt`.
2. `2024-09-17 00` a `2024-10-01 18`, 60 archivos. Manifest: `03_data_raw/fnl_ds083_3/MANIFEST_fnl_ds083_3_20240917_20241001.txt`.

Ambos `FAILED_*` tienen cero entradas. Son 132 archivos únicos. Para el WPS de extensión se enlazaron 61 entradas: se reutilizó además `2024-09-16 18` del primer lote y se añadieron las 60 del segundo.

Los scripts que fijaron esos lotes son:

- `01_scripts/acquisition_fnl_ds083_3/download_fnl_ds083_3_paraguay_20240830_20240916.sh`;
- `01_scripts/acquisition_fnl_ds083_3/download_fnl_ds083_3_paraguay_20240917_20241001.sh`.

Esta auditoría no ejecutó esos scripts.

## 4. WPS efectivo

### 4.1 Geogrid histórico recuperado

Sí existe evidencia histórica suficiente de la geometría de 9 km:

- `05_domain/WPS_PARAGUAY/namelist.wps`, mtime `2026-06-03 17:24:50 -03`;
- `05_domain/WPS_PARAGUAY/geogrid.log`, inicio `2026-06-03 17:24:57 -03`;
- `05_domain/WPS_PARAGUAY/geo_em.d01.nc`, mtime `2026-06-03 17:25:28 -03`.

El log de ejecución registra, no deduce, los parámetros:

| Parámetro | Valor |
|---|---:|
| `max_dom` | `1` |
| `parent_id` / `parent_grid_ratio` | `1` / `1` |
| `i_parent_start` / `j_parent_start` | `1` / `1` |
| `e_we` / `e_sn` | `220` / `200` |
| `dx` / `dy` | `9000` / `9000 m` |
| `map_proj` | `lambert` |
| `ref_lat` / `ref_lon` | `-23.5` / `-58.5` |
| `truelat1` / `truelat2` | `-15` / `-30` |
| `stand_lon` | `-58.5` |
| `geog_data_res` | `modis_landuse_20class_30s_with_lakes` |
| `geog_data_path` | `/opt/apps/chimere/data/BIGFILES2023/geog_data_v4.1` |

El `geo_em` resultante tiene 219 × 199 celdas de masa. Es el archivo al que apunta `05_domain/WPS_FNL_FULL/geo_em.d01.nc` y fue reutilizado por metgrid.

### 4.2 Ungrib y metgrid

Dependencias efectivas:

- WPS `4.1` bajo `/opt/apps/chimere/src/chimere_v2023r3/WPS4.1`;
- `Vtable` → `WPS4.1/ungrib/Variable_Tables/Vtable.GFS`;
- `METGRID.TBL` → `WPS4.1/metgrid/METGRID.TBL.ARW`;
- `GEOGRID.TBL` → `WPS4.1/geogrid/GEOGRID.TBL.ARW`.

Ejecución inicial:

- `02_logs/wps/ungrib_fnl_full_20240830_20240916.log`: `2024-08-30 00 → 2024-09-16 18`, éxito;
- `02_logs/wps/metgrid_fnl_full_20240830_20240916.log`: procesa las 72 fechas y termina correctamente.

Ejecución de extensión:

- `02_logs/wps/wps_fnl_ext_2024091618_2024100118.nohup.log`;
- hizo `link_grib`, `ungrib` y `metgrid`, pero **no ejecutó geogrid**;
- `ungrib` y `metgrid` procesaron 61 fechas, `2024-09-16 18 → 2024-10-01 18`, y ambos terminaron correctamente;
- los `met_em` de extensión conservan `DX=DY=9000`, `e_we=220`, `e_sn=200` y la Lambert del `geo_em` reutilizado.

### 4.3 Archivo de 10 km descartado

`05_domain/WPS_FNL_FULL/namelist.wps` declara actualmente `dx=dy=10000`, `e_we=219`, `e_sn=199` y paralelos verdaderos distintos. Su bloque `share` sí contiene la ventana temporal de la extensión, pero su bloque `geogrid` es posterior/inconsistente y no fue aplicado en esa ejecución, que comenzó directamente con `link_grib`.

Por ello:

- no es evidencia del grid productor;
- no representa una alternativa válida de 10 km;
- la geometría efectiva se toma del `geogrid.log`, del `namelist.wps` histórico en `WPS_PARAGUAY`, de `geo_em`, `met_em`, `namelist.input` y `wrfout`, todos concordantes a 9 km.

## 5. Configuración WRF efectiva

### 5.1 Cold start que produjo el restart

La copia `06_wrf/WRF_FNL_FULL/namelist.input.before_restart_ext_20260610_230834` registra:

- `2024-08-30 00 → 2024-09-16 18` (`17 d 18 h`);
- `restart=.false.`;
- el mismo dominio, dinámica y física que la extensión;
- `history_interval=60`, `frames_per_outfile=24`;
- `restart_interval=360`.

Los logs preservados en `06_wrf/WRF_FNL_FULL/BACKUP_BEFORE_REAL_EXT_20260611_004322/rsl.out.0000` llegan a `2024-09-16 18` y terminan con `SUCCESS COMPLETE WRF`. De esa ejecución provino:

`06_wrf/WRF_FNL_FULL/wrfrst_d01_2024-09-16_18:00:00`

Tamaño: 305,735,698 bytes; mtime: `2026-06-05 05:31:22 -03`.

### 5.2 Real y extensión por restart

`real.exe` se ejecutó con 20 procesos entre `2026-06-11 00:48:02` y `00:51:25 -03`. Produjo:

- `06_wrf/WRF_FNL_FULL/wrfinput_d01`, 61,882,749 bytes;
- `06_wrf/WRF_FNL_FULL/wrfbdy_d01`, 355,758,137 bytes.

El ejecutable fue el symlink:

`real.exe → /opt/apps/chimere/src/chimere_v2023r3/WRFV4_cpl/main/real_nO.exe`

La extensión WRF usó:

| Grupo | Configuración efectiva |
|---|---|
| Ventana | `2024-09-16 18 → 2024-10-01 18`, 15 días |
| Forzamiento lateral | `interval_seconds=21600` (6 h) |
| Salida | `history_interval=60`, `frames_per_outfile=24` |
| Restart | `.true.`, desde `wrfrst_d01_2024-09-16_18:00:00`; checkpoints cada 360 min |
| Dominio | `max_dom=1`, sin nesting; `e_we=220`, `e_sn=200`, `dx=dy=9000` |
| Vertical | `e_vert=45` interfaces, 44 niveles de masa; `p_top_requested=5000 Pa`; 34 niveles metgrid, 4 de suelo |
| Paso | `time_step=50 s` |
| MPI | `nproc_x=5`, `nproc_y=4`, 20 procesos |
| Suite | `physics_suite='CONUS'` |
| Física resuelta en runtime | `mp=8`, `cu=6`, `ra_lw=4`, `ra_sw=4`, `bl_pbl=2`, `sf_sfclay=2`, `sf_surface=2` |
| Radiación/convección/PBL | `radt=10`, `cudt=0`, `bldt=0` |
| Dinámica | `hybrid_opt=2`, `diff_opt=2`, `km_opt=4`, no hidrostático, `damp_opt=3` |
| Borde | `spec_bdy_width=5`, `specified=.true.` |

`feedback=1` está escrito, pero con `max_dom=1` no existe realimentación de un nido.

El ejecutable fue:

`wrf.exe → /opt/apps/chimere/src/chimere_v2023r3/WRFV4_cpl/main/wrf_nO.exe`

## 6. Naturaleza de la extensión

La cadena exacta es:

```text
WRF continuo, cold start
2024-08-30 00 → 2024-09-16 18
        |
        v
wrfrst_d01_2024-09-16_18:00:00
        |
        v
una única ejecución WRF restart
2024-09-16 18 → 2024-10-01 18
        |
        +-- wrfout_d01_2024-09-28_19:00:00
        +-- wrfout_d01_2024-09-29_19:00:00
```

No fueron dos corridas diarias, no hubo restart el 29 de septiembre y los archivos no fueron concatenados. El particionado a archivos de 24 registros se debe a `history_interval=60` y `frames_per_outfile=24`. Los dos `wrfout` canónicos pertenecen a la misma extensión continua.

## 7. Interfaz WRF → CHIMERE

### Selección runtime

La evidencia efectiva está preservada en el `tmp-*`, no se infiere del parámetro actual:

- `metargs-WRF`: `sd0=2024092900`, `nhours=24`, `meteo_file=wrfout_d01_*`, dominio `WRFd01`, 219 × 199;
- `prepwrf.nml`: 25 fechas y ruta al `tmp-*`;
- `wrf_dates.txt`: mapea cada hora `2024092900 → 2024093000` a uno de los dos archivos;
- `chimere.nml`: `online=0`, `meteo_type='WRF'`;
- log canónico: `02_logs/chimere/chimere_paraguay_2024092900_24h_nsconcs6_supervisor_20260615_033224.log`.

La preparación fue:

1. `chimere-meteo.sh` generó `metargs-WRF`.
2. `meteo-interf-WRF.sh` verificó los NetCDF, creó symlinks en el `tmp-*` sustituyendo `:` por `_` y llamó `wrf_dates.py`.
3. `wrf_dates.py` inspeccionó `Times` y generó `wrf_dates.txt` para los 25 instantes.
4. El módulo Fortran `src/meteo-prepwrf.F90`, compilado dentro de `chimere.e`, abrió los `wrfout` directamente durante la corrida.

No se ejecutó un conversor meteorológico independiente ni existe un `exdomout_2024092900_24_PARAGUAY.nc`. La ruta `fnmetraw/exdomout` generada en el namelist no es consumida por la rama WRF offline y el archivo no existe. El `fn_wrfinput` escrito en el namelist tampoco interviene en esta rama offline: la geometría se toma del primer `wrfout` y de `geog_PARAGUAY.nc`.

### Variables leídas

El lector integrado abre, como campos obligatorios: `ZNU`, `ZNW`, `P_TOP`, `PSFC`, `SWDOWN`, `GLW`, `Q2`, `RAINC`, `RAINNC`, `LH`, `T2`, `U10`, `V10`, `SMOIS`, `U`, `V`, `W`, `T`, `QCLOUD`, `QVAPOR`, `PH` y `PHB`.

Comprueba y usa cuando están presentes: `QICE`, `QRAIN`, `QSNOW`, `CLDFRA`, `SNOWH`, `SEAICE`, `UST`, `HFX`, `PBLH` y `TSK`. También usa `Times` y la geometría/rotación WRF (`XLAT`, `XLONG`, coseno/seno de rotación) obtenida por la capa NetCDF. La finalización exitosa de la corrida demuestra que los campos exigidos por esta rama estuvieron disponibles en los dos archivos.

### Tratamiento espacial y temporal

- Horizontal: el log dice `WRF and CHIMERE are using the same horizontal grid`; no se aplicó interpolación horizontal. Los vientos staggered se desestaggeran/rotan dentro del lector.
- Temporal: `wrf_dt=60 min`; se usa un campo por hora. La interpolación temporal del código sólo se activa para incrementos WRF mayores de 60 min. `RAINC` y `RAINNC` acumuladas se transforman en incrementos.
- Vertical: el lector conserva los 44 niveles WRF y calcula presión/altitud. Dentro de `calc_turb.F90`, CHIMERE construye las presiones de sus 15 capas `VCOORD_15_998_300`, interpola en presión las alturas de sus interfaces (`calc_hlay_w`) y luego promedia por capa (`layave`) temperatura, humedad, vientos, nubes e hidrometeoros desde el grid WRF. No existe un NetCDF verticalmente remapeado previo.

## 8. Hardcodes que bloquean una fecha 2019–2020

| Lugar | Hardcode observado | Impacto |
|---|---|---|
| Dos descargadores FNL | `di/de` de agosto–octubre 2024; `project_dir` absoluto | No aceptan un episodio arbitrario sin editar parámetros |
| WPS histórico 9 km | fechas 2024 hasta septiembre | Geometría reusable, ventana temporal no |
| `WPS_FNL_FULL/namelist.wps` | fechas de extensión 2024 y bloque geogrid incorrecto de 10 km | No puede reutilizarse como namelist integral |
| Links `GRIBFILE.*` y `met_em.*` | lote fijo `2024091618→2024100118` | Deben recrearse por ventana |
| WRF namelist inicial | fechas `2024083000→2024091618`, `run_days=17`, `run_hours=18` | Cold start fijo |
| WRF namelist extensión | fechas `2024091618→2024100118`, `run_days=15`, `restart=.true.` | Extensión fija |
| Restart WRF | `wrfrst_d01_2024-09-16_18:00:00` | No es transferible a 2019–2020 |
| Directorios WRF | `WRF_FNL_FULL` y `WRF_FNL_FULL_CHIMERE_SAFE_2024092419` | Nombre/ruta ligados a la campaña |
| Parámetro CHIMERE runtime | ruta absoluta al directorio `SAFE`, dominio `PARAGUAY`, máscara `wrfout_d01_*` | La fecha se pasa al launcher, pero la ubicación está fija |
| `prepwrf.nml` / `wrf_dates.txt` | `2024092900`, 24 h, nombres de los dos `wrfout` | Artefactos específicos del caso, deben regenerarse |
| Binarios y datos | rutas absolutas bajo `/opt/apps/chimere` y `/opt/apps/libs` | Dependencia operativa del host |

## 9. Compatibilidad conceptual con episodios 2019–2020

**Sí**, la misma cadena científica FNL → WPS → WRF → CHIMERE puede usarse para 2019–2020 sin cambiar el dominio, siempre que se construya una ventana meteorológica adecuada y se haga un cold start/spin-up coherente para cada episodio. El restart de 2024 no puede reutilizarse.

### Reutilizable tal cual

- `geo_em.d01.nc` y el dominio Lambert 9 km, si se conserva el dominio científico;
- `geog_data_path` y resolución de datos estáticos;
- WPS 4.1, `Vtable.GFS`, `GEOGRID.TBL.ARW`, `METGRID.TBL.ARW`;
- ejecutables `real_nO.exe` y `wrf_nO.exe`, tablas runtime WRF y suite física;
- código integrado CHIMERE `meteo-prepwrf.F90`, `meteo-interf-WRF.sh` y `wrf_dates.py`;
- correspondencia horizontal WRF–CHIMERE de 219 × 199 celdas, si ambos siguen usando el mismo `geo_em`.

### Requiere parametrización

- fechas y rango de los FNL;
- links `GRIBFILE`, ventanas WPS y conjunto `met_em`;
- fechas, duración, cold start/restart y política de spin-up WRF;
- directorios de trabajo y de salidas;
- fecha/duración CHIMERE y `meteo_DIR`;
- nombres de `wrfout`, `prepwrf.nml` y `wrf_dates.txt`.

### Información que aún falta para un pipeline por episodio

1. No se localizó un único script de orquestación preservado que reproduzca, de punta a punta, la secuencia exacta `link_grib → ungrib → metgrid → real MPI → wrf MPI`; los comandos y resultados están probados por logs, pero la receta está fragmentada.
2. Debe definirse para 2019–2020 la política operativa de spin-up y si cada episodio será cold start o usará un restart generado dentro de su propia ventana.
3. Debe construirse un namelist WPS parametrizable que combine la geometría histórica correcta de 9 km con fechas arbitrarias; el actual de `WPS_FNL_FULL` no sirve como receta completa.
4. Deben parametrizarse y validar las rutas absolutas, además de comprobar disponibilidad del FNL ds083.3 para todas las horas requeridas.
5. Falta conservar explícitamente el comando/entorno de lanzamiento MPI como artefacto reproducible, aunque los logs prueban `np=20`, `5 × 4` y los ejecutables usados.

## 10. Evidencia principal

- `08_chimere_runs/tmp-paraguay_fnl_cams_gfas_f_20260615_03-32/{metargs-WRF,prepwrf.nml,wrf_dates.txt,chimere-meteo.out,chimere.nml}`
- `02_logs/chimere/chimere_paraguay_2024092900_24h_nsconcs6_supervisor_20260615_033224.log`
- los dos `wrfout` bajo `06_wrf/WRF_FNL_FULL_CHIMERE_SAFE_2024092419/`
- `06_wrf/WRF_FNL_FULL/{namelist.input,rsl.out.0000,wrfrst_d01_2024-09-16_18:00:00}`
- `06_wrf/WRF_FNL_FULL/BACKUP_BEFORE_REAL_EXT_20260611_004322/`
- `06_wrf/WRF_FNL_FULL/namelist.input.before_restart_ext_20260610_230834`
- logs `02_logs/wrf/*restart_ext*`
- `05_domain/WPS_PARAGUAY/{namelist.wps,geogrid.log,geo_em.d01.nc}`
- `02_logs/wps/{ungrib_fnl_full_20240830_20240916.log,metgrid_fnl_full_20240830_20240916.log,wps_fnl_ext_2024091618_2024100118.nohup.log}`
- manifests y scripts bajo `03_data_raw/fnl_ds083_3/` y `01_scripts/acquisition_fnl_ds083_3/`
- `/opt/apps/chimere/src/chimere_v2023r3/src/{meteo-prepwrf.F90,calc_turb.F90}`
