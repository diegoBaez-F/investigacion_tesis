# UNIDAD 04 — Configuración física y numérica de las simulaciones WRF

**Corte:** 2026-12-08.
**Nodos:** `cluster` y `compute-0-0`.
**Ámbito:** los 15 episodios canónicos E01–E15 de `06_wrf/WRF_EPISODIC_2019_2020`.
**Carácter:** solo lectura. No se generaron figuras, no se ejecutaron simulaciones, no se modificaron datos, no se transfirieron archivos entre nodos y no se hizo commit.
**Antecedente:** continúa `UNIDAD_01.md`, `UNIDAD_02.md` y `UNIDAD_03.md`. No se repite el inventario físico, temporal ni el inventario de variables.

**Etiquetas:** **[V]** verificado directamente en esta unidad; **[D]** recuperado de documentación previa o de UNIDAD_01; **[I]** inferencia explícita.

---

## 1. Resumen ejecutivo

1. **Los 15 episodios canónicos comparten una única configuración.** Los `config/namelist.input` son idénticos en todas las secciones salvo `start_*` y `end_*`. La firma del namelist normalizado (sin líneas de fecha) es la misma en los 15 episodios **[V]**.
2. **La física resuelta es la suite CONUS de WRF V4.3.3:** Thompson (mp=8), Tiedtke modificado (cu=6), RRTMG para onda larga y corta (ra_lw=4, ra_sw=4), Mellor-Yamada-Janjic para PBL (bl_pbl=2), Monin-Obukhov-Janjić para capa superficial (sf_sfclay=2) y Noah para superficie terrestre (sf_surface=2) **[V]**.
3. **La dinámica es no hidrostática**, con coordenada vertical híbrida sigma-presión (`hybrid_opt=2`), difusión física (`diff_opt=2`), Smagorinsky horizontal (`km_opt=4`), amortiguamiento w-Rayleigh (`damp_opt=3`) y arrastre de ondas de gravedad (`gwd_opt=1`) **[V]**.
4. **El paso de tiempo es adaptativo:** `time_step=50 s`, `starting_time_step=30 s`, `max_time_step=50 s`, `min_time_step=10 s`, `target_cfl=1,2`, `target_hcfl=0,84` y `max_step_increase_pct=5` **[V]**.
5. **La salida es horaria** (`history_interval=60`, `frames_per_outfile=24`) y el forzamiento de frontera se actualiza cada **6 horas** (`interval_seconds=21600`) **[V]**.
6. **Condiciones iniciales y de frontera desde archivos:** `input_from_file=.true.`, `wrfinput_d01` con un único estado y `wrfbdy_d01` con 4 cortes por día de simulación; `spec_bdy_width=5` y `specified=.true.` **[V]**.
7. **Forzamiento meteorológico: NCEP GDAS/FNL 0.25°, análisis `f00` a 00/06/12/18 UTC**, dataset `ds083.3`, procesado con WPS 4.1. Es la misma fuente en los 15 episodios; no se usa ERA5 en la cadena canónica **[D]/[V]**.
8. **No hay diferencias de configuración física o numérica entre episodios.** Las diferencias son operativas: E12 se reconstruyó, E14/E15 residen en `/opt/data` con WPS dedicado y algunos `met_em` de E01–E13 son enlaces rotos. Ninguna de ellas cambia los esquemas, la dinámica ni la fuente de forzamiento **[V]**.

---

## 2. Método y límites

### 2.1 Operaciones realizadas

- Lectura completa de los `config/namelist.input` de los 15 episodios y comparación de todos los bloques (`&time_control`, `&domains`, `&physics`, `&fdda`, `&dynamics`, `&bdy_control`, `&grib2`, `&namelist_quilt`).
- Cálculo de una firma del namelist eliminando solo las líneas `start_*` y `end_*`. La firma resultó idéntica en los 15 episodios.
- Lectura de atributos globales del `wrfout` de un archivo representativo por episodio: 119 atributos globales. La comparación mostró diferencias solo en `START_DATE`, `SIMULATION_START_DATE`, `JULDAY` y `JULYR`.
- Lectura de cabeceras de `wrfinput_d01` y `wrfbdy_d01` para contar estados iniciales y cortes de frontera.
- Lectura del `README.namelist` de WRF V4.3.3 para traducir los códigos numéricos de física y dinámica.
- Lectura de `namelist.wps` de la cadena FNL y de los WPS dedicados E14/E15; lectura de los nombres de los GRIB2 y del encabezado de los archivos `FILE:` intermedios.
- Reutilización de la auditoría FNL documentada en `00_docs/pipeline_audit_2024/meteorology/FNL_ACQUISITION_AUDIT.md` para la identificación del dataset y su resolución.

### 2.2 Límites

- No se re-ejecutó WRF ni `real.exe`; la configuración se reconstruyó a partir de namelists y atributos de salida.
- No se verificó la validez científica de los esquemas ni se compararon sus resultados.
- No se abrieron los `met_em` de E01–E13 porque sus enlaces están rotos; para esos episodios la fuente FNL se infiere del destino de los enlaces y de la cadena documentada.
- No se estudiaron los experimentos E13 no canónicos, salvo para señalar que no deben confundirse con E13.
- No se evalúa la factibilidad de una simulación anual, por indicación expresa.

---

## 3. Configuración común

### 3.1 Control temporal

| Parámetro | Valor | Lectura |
|---|---|---|
| `run_days`, `run_hours`, `run_minutes`, `run_seconds` | 0 | la duración se define con `start_*`/`end_*` **[V]** |
| `start_*`, `end_*` | fechas del episodio | única diferencia entre namelists **[V]** |
| `interval_seconds` | 21600 | frontera cada 6 h **[V]** |
| `input_from_file` | `.true.` | entrada desde `wrfinput`/`wrfbdy` **[V]** |
| `history_interval` | 60 | salida cada 60 min **[V]** |
| `frames_per_outfile` | 24 | 24 estados por archivo diario **[V]** |
| `restart` | `.false.` | sin reinicio en la configuración nominal **[V]** |
| `restart_interval` | 1440 | 24 h si se activara **[V]** |
| `io_form_history` | 2 | NetCDF clásico **[V]** |
| `io_form_restart` | 2 | NetCDF clásico **[V]** |
| `io_form_input` | 2 | NetCDF clásico **[V]** |
| `io_form_boundary` | 2 | NetCDF clásico **[V]** |

### 3.2 Dominio y dinámica

| Parámetro | Valor | Lectura |
|---|---|---|
| `max_dom` | 1 | solo d01 **[V]** |
| `e_we`, `e_sn` | 220, 200 | malla escalonada **[V]** |
| `e_vert` | 45 | 44 niveles de masa + 1 **[V]** |
| `dx`, `dy` | 9000, 9000 | 9 km **[V]** |
| `p_top_requested` | 5000 | techo en 5.000 Pa **[V]** |
| `num_metgrid_levels` | 32 | 32 niveles de presión desde met_em **[V]** |
| `num_metgrid_soil_levels` | 4 | 4 niveles de suelo **[V]** |
| `time_step` | 50 | paso base de 50 s **[V]** |
| `use_adaptive_time_step` | `.true.` | paso adaptativo **[V]** |
| `starting_time_step` | 30 | inicio en 30 s **[V]** |
| `max_time_step` / `min_time_step` | 50 / 10 | rango adaptativo **[V]** |
| `target_cfl` / `target_hcfl` | 1,2 / 0,84 | control de estabilidad **[V]** |
| `max_step_increase_pct` | 5 | incremento máximo por paso **[V]** |
| `adaptation_domain` | 1 | adaptación en d01 **[V]** |
| `nproc_x`, `nproc_y` | 5, 4 | 20 tareas MPI **[V]** |
| `feedback` | 1 | sin anidamiento, sin efecto práctico **[V]** |
| `smooth_option` | 0 | sin suavizado **[V]** |
| `hybrid_opt` | 2 | coordenada híbrida Klemp **[V]** |
| `w_damping` | 0 | sin amortiguamiento de w **[V]** |
| `diff_opt` | 2 | difusión en forma de esfuerzos **[V]** |
| `km_opt` | 4 | Smagorinsky horizontal de primer orden **[V]** |
| `diff_6th_opt` | 0 | sin difusión de sexto orden **[V]** |
| `diff_6th_factor` | 0,12 | parámetro asociado **[V]** |
| `base_temp` | 290 | temperatura base **[V]** |
| `damp_opt` | 3 | w-Rayleigh **[V]** |
| `zdamp` | 5000 | altura de amortiguamiento **[V]** |
| `dampcoef` | 0,2 | coeficiente **[V]** |
| `khdif`, `kvdif` | 0, 0 | no usa difusión constante **[V]** |
| `non_hydrostatic` | `.true.` | dinámica no hidrostática **[V]** |
| `moist_adv_opt` | 1 | advección de humedad **[V]** |
| `scalar_adv_opt` | 1 | advección de escalares **[V]** |
| `gwd_opt` | 1 | arrastre de ondas de gravedad **[V]** |

### 3.3 Frontera

| Parámetro | Valor | Lectura |
|---|---|---|
| `spec_bdy_width` | 5 | 5 celdas de relajación/frontera **[V]** |
| `specified` | `.true.` | frontera especificada desde `wrfbdy` **[V]** |
| `&fdda` | vacío | sin asimilación ni nudging **[V]** |
| `OBS_NUDGE_OPT` | 0 | sin obs-nudging **[V]** |
| `GRID_FDDA` / `GRID_SFDDA` | 0 / 0 | sin FDDA de grilla **[V]** |

### 3.4 Física resuelta

El namelist declara `physics_suite='CONUS'` y deja los esquemas en `-1`; WRF resuelve la suite y escribe los códigos efectivos en los atributos globales del `wrfout`. La tabla siguiente usa esos códigos y el `README.namelist` de WRF V4.3.3.

| Bloque | Código | Esquema | Función |
|---|---:|---|---|
| Microfísica | `mp_physics = 8` | Thompson | microfísica de nubes y precipitación |
| Cúmulos | `cu_physics = 6` | Tiedtke modificado | convección parametrizada |
| Radiación LW | `ra_lw_physics = 4` | RRTMG | onda larga |
| Radiación SW | `ra_sw_physics = 4` | RRTMG | onda corta |
| PBL | `bl_pbl_physics = 2` | Mellor-Yamada-Janjic (MYJ) | turbulencia de capa límite |
| Capa superficial | `sf_sfclay_physics = 2` | Monin-Obukhov (Janjić) | flujos superficie-atmósfera |
| Superficie terrestre | `sf_surface_physics = 2` | Noah LSM | suelo, vegetación, nieve |
| Lago | `sf_lake_physics = 0` | sin modelo de lago | — |
| Urbano | `sf_urban_physics = 0` | sin dosel urbano | — |
| Cúmulos someros | `shcu_physics = 0` | sin esquema somero | — |
| Aerosoles interactivos | `aer_opt = 0` | sin aerosol interactivo en radiación | — |

Otros parámetros de física:

| Parámetro | Valor | Lectura |
|---|---|---|
| `radt` | 10 | radiación cada 10 min **[V]** |
| `bldt` | 0 | PBL en cada paso **[V]** |
| `cudt` | 0 | cúmulos en cada paso **[V]** |
| `icloud` | 1 | efectos de nube en radiación **[V]** |
| `num_land_cat` | 21 | 21 categorías MODIS/Noah **[V]** |
| `fractional_seaice` | 1 | hielo marino fraccional **[V]** |
| `surface_input_source` | 3 | fuente de uso/vegetación del suelo **[V]** |
| `sst_update` | 0 | SST no se actualiza durante la corrida **[V]** |
| `sf_surface_mosaic` | 0 | sin mosaico de superficie **[V]** |
| `sf_ocean_physics` | 0 | sin física oceánica **[V]** |

### 3.5 Salida e I/O

| Parámetro | Valor | Lectura |
|---|---|---|
| `nio_tasks_per_group` | 0 | sin tareas de I/O separadas **[V]** |
| `nio_groups` | 1 | un grupo de I/O **[V]** |
| `io_form_history` | 2 | NetCDF clásico **[V]** |
| Variables de salida | 218 | ver UNIDAD_03 **[V]** |

---

## 4. Condiciones iniciales y de frontera

### 4.1 Estado inicial

- Cada episodio tiene un `wrfinput_d01` con `Time=1` **[V]**. Es el estado inicial generado por `real.exe` a partir de los `met_em`.
- `input_from_file=.true.` y `SIMULATION_INITIALIZATION_TYPE="REAL-DATA CASE"` confirman que no es un caso idealizado **[V]**.
- El estado inicial comparte la grilla y la vertical del `wrfout`; su conjunto de variables no es idéntico, porque `wrfinput` contiene campos de inicialización y no la historia de salidas **[V]**.
- UNIDAD_01 documentó `real_success.log` con `real_em: SUCCESS COMPLETE REAL_EM INIT` en los episodios que conservaron insumos **[D]**. No se re-ejecutó `real.exe` en esta unidad.

### 4.2 Frontera lateral

- `wrfbdy_d01` contiene cortes cada 6 h, consistente con `interval_seconds=21600` **[V]**.
- El número de cortes es exactamente `4 × días de simulación`: 28 para un episodio de 7 días, 32 para E04 (8 días), 40 para E02 (10 días), 68 para E10 (17 días) y 132 para E13 (33 días) **[V]**.

| Ep. | Días | Cortes en `wrfbdy` | Patrón |
|---|---:|---:|---|
| E01 | 7 | 28 | 4/día |
| E02 | 10 | 40 | 4/día |
| E03 | 7 | 28 | 4/día |
| E04 | 8 | 32 | 4/día |
| E05 | 7 | 28 | 4/día |
| E06 | 7 | 28 | 4/día |
| E07 | 7 | 28 | 4/día |
| E08 | 7 | 28 | 4/día |
| E09 | 7 | 28 | 4/día |
| E10 | 17 | 68 | 4/día |
| E11 | 7 | 28 | 4/día |
| E12 | 7 | 28 | 4/día |
| E13 | 33 | 132 | 4/día |
| E14 | 7 | 28 | 4/día |
| E15 | 7 | 28 | 4/día |

**Lectura [V]:** la frontera no se actualiza cada hora; se actualiza cada 6 h y WRF interpola temporalmente entre cortes. `spec_bdy_width=5` define el ancho de la zona de frontera. No hay nudging ni FDDA.

### 4.3 Condiciones de superficie

- La superficie terrestre usa Noah LSM con 21 categorías de uso de suelo MODIS y 4 capas de suelo **[V]**.
- `sst_update=0`: la SST no se actualiza con el tiempo; proviene del estado inicial y se mantiene **[V]**.
- `fractional_seaice=1`, `sf_urban_physics=0`, `sf_lake_physics=0`: no hay modelo urbano ni de lago, y el hielo marino es fraccional **[V]**.
- El dominio es mayoritariamente continental (97,4 % de celdas de tierra en E08), con un borde oceánico al este **[V]**.

---

## 5. Fuentes de forzamiento meteorológico

### 5.1 Producto y resolución

| Elemento | Valor | Evidencia |
|---|---|---|
| Producto | NCEP GDAS/FNL 0.25° | auditoría FNL **[D]** |
| Dataset | `ds083.3` (ruta `d083003`) | auditoría FNL **[D]** |
| Tipo de análisis | `f00` (análisis, no pronóstico) | nombres de archivo y auditoría **[D]/[V]** |
| Frecuencia | 00, 06, 12 y 18 UTC | `interval_seconds=21600` y GRIB2 **[V]** |
| Resolución horizontal | 0,25° | auditoría FNL **[D]** |
| Cobertura | global; subconjunto regional para el dominio | auditoría FNL **[D]** |
| WPS | 4.1 | `met_em` E14/E15 (`METGRID V4.1`) y manifiesto **[V]/[D]** |
| Vtable | estilo GFS (`Vtable.GFS`) | documentación y `Vtable` de E14/E15 **[D]/[V]** |
| Geografía | `modis_landuse_20class_30s_with_lakes` | `namelist.wps` **[V]** |
| Niveles de met_em | 32 niveles de presión + 4 de suelo | `namelist.input` **[V]** |

El `namelist.wps` de la cadena FNL y de los WPS E14/E15 usa la misma geometría que el WRF: `map_proj='lambert'`, `ref_lat=-23.5`, `ref_lon=-58.5`, `truelat1=-15`, `truelat2=-30`, `stand_lon=-58.5`, `dx=dy=9000`, `e_we=220`, `e_sn=200` y `geog_data_res='modis_landuse_20class_30s_with_lakes'` **[V]**. Por tanto, el dominio de `met_em`, `wrfinput`, `wrfbdy` y `wrfout` es el mismo d01 de 9 km descrito en UNIDAD_02.

### 5.2 Trazabilidad por episodio

- **E01–E13:** los `met_em` son enlaces simbólicos a `/opt/apps/chimere/projects/paraguay_fire_2024/06_wrf/WRF_FNL_2019_2020/blocks/YYYYMM/wps/`. Los enlaces están rotos en el estado actual, pero el destino y la cadena documentada identifican FNL **[V]/[D]**. En E02, E04 y E06 los enlaces están en `cluster`; en E01, E03, E05 y E07, en `compute-0-0`; en E08–E13, en `cluster` (con copia de salida en `compute-0-0` cuando corresponde).
- **E14/E15:** tienen WPS dedicado en `/opt/data/chimere/paraguay_fire_2024/06_wrf/WPS_E14` y `WPS_E15`. Conservan GRIB2 `gdas1.fnl0p25.YYYYMMDDHH.f00.grib2`, archivos intermedios `FILE:` y `met_em` reales. El encabezado de `FILE:` dice `NCEP GFS Analysis` **[V]**.
- **E13 canónico:** usa la misma cadena FNL y la misma configuración que los demás episodios. No debe confundirse con los tres experimentos `WRF_E13_*`, que usan obs-nudging y/o AOD y no forman parte de los 15 episodios **[D]**.

### 5.3 Lo que no es forzamiento

- `HFX_FORCE`, `LH_FORCE`, `TSK_FORCE` y sus tendencias son campos de forzamiento ideal de columna única (SCM), no la fuente meteorológica de estas corridas **[V]**.
- `AOD_400`, `SSA_400` y `G_400` son campos de aerosol a 400 nm con descripción «from CHIMERE». No son el forzamiento meteorológico de FNL; son información de acoplamiento/diagnóstico. La configuración canónica tiene `AER_OPT=0`, es decir, sin aerosol interactivo en la radiación **[V]**.

---

## 6. Diferencias relevantes entre episodios

### 6.1 Lo que no difiere

- **Física:** mismos esquemas en los 15 episodios (Thompson, Tiedtke, RRTMG, MYJ, Janjić, Noah) **[V]**.
- **Dinámica:** misma coordenada híbrida, difusión, amortiguamiento, advección y GWD **[V]**.
- **Dominio y resolución:** mismo d01 de 9 km, 220 × 200, 44 niveles **[V]**.
- **Paso de tiempo y salida:** mismo paso adaptativo y misma salida horaria **[V]**.
- **Frontera:** mismo intervalo de 6 h y mismo ancho de 5 celdas **[V]**.
- **Forzamiento:** misma fuente FNL 0.25° y misma frecuencia **[V]/[D]**.

### 6.2 Lo que sí difiere

1. **Fechas de inicio y fin:** es la única diferencia en el namelist **[V]**.
2. **Duración y cantidad de cortes de frontera:** E10 y E13 son los episodios largos; el resto dura 7–10 días **[V]**.
3. **Procedencia operativa de los insumos:** E12 fue reconstruido; E14/E15 están en `/opt/data` con WPS dedicado; E04 conserva sus insumos en `cluster`; E02/E06 tienen sus `met_em` en `cluster` aunque su salida esté en `compute-0-0` **[V]**.
4. **Estado de los enlaces `met_em`:** en E01–E13 los enlaces a la cadena FNL están rotos en el estado actual; en E14/E15 los `met_em` son archivos reales en el WPS dedicado **[V]**.
5. **Experimentos E13 no canónicos:** no son episodios. Usan `obs_nudge_opt=1`, AOD y, en un caso, ERA5; no deben sumarse a la comparación de los 15 **[D]**.

**Conclusión [V]:** no hay diferencias de configuración física o numérica entre los 15 episodios canónicos. Las diferencias son de duración y de historia operativa de los archivos.

---

## 7. Lo comprobado, lo documentado y lo pendiente

### 7.1 Comprobado directamente

- Los 15 namelists son idénticos salvo fechas; firma normalizada común.
- Los 119 atributos globales del `wrfout` son idénticos salvo fecha.
- Suite CONUS resuelta: mp=8, cu=6, ra_lw=4, ra_sw=4, bl_pbl=2, sf_sfclay=2, sf_surface=2.
- Dinámica: `hybrid_opt=2`, `diff_opt=2`, `km_opt=4`, `damp_opt=3`, `gwd_opt=1`, no hidrostática.
- Paso adaptativo 50/30/10 s, CFL 1,2.
- `wrfinput` con `Time=1` en los 15 episodios.
- `wrfbdy` con 4 cortes por día en los 15 episodios.
- E14/E15 conservan GRIB2 FNL y `FILE:` con encabezado `NCEP GFS Analysis`.

### 7.2 Documentado o inferido

- Dataset exacto `ds083.3`, resolución 0,25° y productor NCEP: documentado en la auditoría FNL **[D]**.
- Fuente FNL de E01–E13: inferida del destino de los enlaces `met_em` y de la cadena FNL documentada, porque los enlaces están rotos **[I]/[D]**.
- Equivalencia física de E12 reconstruido con una ejecución única: no se demostró; la configuración es la misma, pero la historia de ejecución difiere **[I]**.

### 7.3 Pendiente

- Reparar o documentar los enlaces `met_em` rotos de E01–E13 si se quiere reproducir la cadena WPS/real desde el árbol actual.
- Conservar los GRIB2 FNL y los `met_em` de E14/E15 como referencia de trazabilidad; son los únicos que permiten verificar la fuente sin depender de enlaces.
- Documentar la secuencia exacta del rebuild de E12 y el namelist usado en los días 28–31.
- Si se reutilizan los acumulados de E12, separar los archivos reconstruidos de los originales.
- Resolver la falta de `met_em`/`wrfinput`/`wrfbdy` del experimento `OBSNUDGE_AOD` 15–20 antes de reutilizarlo; queda fuera de los 15 episodios.

---

## 8. Anexo: comandos de reproducción

```bash
# Comparar namelists ignorando fechas (cluster y compute)
P=/opt/apps/chimere/projects/paraguay_fire_2024/06_wrf/WRF_EPISODIC_2019_2020
for e in E01 E02 E03 E04 E05 E06 E07 E08 E09 E10 E11 E12 E13 E14 E15; do
  f=$(ls $P/${e}_*/config/namelist.input 2>/dev/null | head -1)
  [ -n "$f" ] && echo -n "$e " && \
    sed -E '/start_(year|month|day|hour)|end_(year|month|day|hour)/d' "$f" | md5sum
done

# Atributos de física y dinámica del wrfout
ncdump -h /ruta/wrfout_d01_YYYY-MM-DD_HH:MM:SS | \
  grep -E ':(MP_PHYSICS|CU_PHYSICS|RA_LW_PHYSICS|RA_SW_PHYSICS|BL_PBL_PHYSICS|SF_SFCLAY_PHYSICS|SF_SURFACE_PHYSICS|HYBRID_OPT|DIFF_OPT|KM_OPT|DAMP_OPT|GWD_OPT|DT|ADAPT_DT_START|ADAPT_DT_MAX|ADAPT_DT_MIN|OBS_NUDGE_OPT|GRID_FDDA|GRID_SFDDA)'

# Estado inicial y cortes de frontera
ncdump -h /ruta/wrfinput_d01 | grep -m1 'Time = UNLIMITED'
ncdump -h /ruta/wrfbdy_d01  | grep -m1 'Time = UNLIMITED'

# Namelist WPS de la cadena FNL
sed -n '1,60p' /opt/apps/chimere/projects/paraguay_fire_2024/06_wrf/WRF_FNL_2019_2020/config/namelist.wps

# GRIB2 y encabezado de los FILE de E14/E15 (compute-0-0)
ssh compute-0-0 'ls /opt/data/chimere/paraguay_fire_2024/06_wrf/WPS_E14 | grep -E "gdas1|FILE:" | head'
ssh compute-0-0 'f=$(ls /opt/data/chimere/paraguay_fire_2024/06_wrf/WPS_E14/FILE:* | head -1); head -c 80 "$f" | strings | head'
```

**Rutas de referencia:** las de UNIDAD_01, sección 13. E14/E15 se leen en `/opt/data/chimere/paraguay_fire_2024/06_wrf/`.
