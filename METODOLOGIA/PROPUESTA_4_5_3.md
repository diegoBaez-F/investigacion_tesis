# Propuesta de §4.5.3. Inventarios de emisiones y condiciones químicas

**20 de diciembre de 2026.** Propuesta metodológica para la subsección §4.5.3 de la tesis (emisiones, mecanismos químicos, aerosoles y condiciones iniciales y de contorno de CHIMERE), elaborada exclusivamente con archivos locales y dejada lista para auditoría independiente y dictamen posterior. Distingue de manera explícita entre **(a) acreditado en septiembre de 2024**, **(b) documentado en el expediente histórico (2019–2020)** y **(c) pendiente** por ausencia de `09_chimere_config`, scripts de preparación de emisiones y registros de ejecución en el respaldo disponible.

---

## 1. Trazabilidad de fuentes y alcance real del respaldo

### 1.1. Fuentes locales examinadas

| Fuente local | Alcance verificado |
|---|---|
| `/tmp/wrf_audit/cfg/compute-0-0/paraguay_fire_2024_sep2024/08_chimere_runs/chimere.par.paraguay_fnl_cams_gfas_1.sh` | *Parfile* efectivo auto-generado por `./chimere.sh` (108 líneas, 2898 B, `2026-06-11 14:04:35`), derivado de `.../09_chimere_config/chimere.par.paraguay_fnl_cams_gfas`. |
| `/tmp/wrf_audit/cfg/compute-0-0/paraguay_fire_2024_sep2024/08_chimere_runs/chimere.par.paraguay_fnl_cams_gfas.safe_wrf_2024092419_1.sh` | Segundo *parfile* efectivo auto-generado (108 líneas, 2942 B, `2026-06-15 20:01:16`), derivado de `.../09_chimere_config/chimere.par.paraguay_fnl_cams_gfas.safe_wrf_2024092419`. |
| `/tmp/wrf_audit/cfg/compute-0-0/paraguay_fire_2024_sep2024/removed_start_manifest_20260923.txt` | Manifiesto de 39 archivos `*_start.nc` eliminados (3578 B, `2026-09-23 21:26:57`), con tamaños y marcas de tiempo de generación entre `2026-06-05` y `2026-06-15`. |
| `/tmp/wrf_audit/cfg/compute-0-0/paraguay_fire_2024_sep2024/08_chimere_runs/WPS/namelist.wps` | Presente (41 líneas, 1109 B, `2026-06-15 20:01:02`); cubre la ventana final `2024-09-30_21:00:00` a `2024-09-30_23:00:00` (`e_we=220`, `e_sn=200`, `dx=dy=9000`, `map_proj='lambert'`, `ref_lat=-23.5`, `ref_lon=-58.5`, `truelat1=-23.5`, `truelat2=-23.5`, `stand_lon=-58.5`). |
| `/tmp/wrf_audit/cfg/compute-0-0/paraguay_fire_2024_sep2024/08_chimere_runs/IBC/*.list` | 81 archivos de lista: 38 `BOUN_CONCS.*.list` (260–262 B cada uno) y 43 `INI_CONCS.*.list` (4 archivos de 0 B en `2024090100_*` y 39 archivos de 105–106 B). |
| `/tmp/wrf_audit/indice_directo_cluster.txt` | Inventario directo de Drive para `cluster`: **147 archivos** (85 `wrfout` en `WRF_EPISODIC_2019_2020/` de E08–E13 y 62 NetCDF CHIMERE `_out.nc`/`_dep.nc` de `08_chimere_runs_2019_2020/`). Sin configuraciones ni archivos de sep2024. |
| `/tmp/wrf_audit/indice_directo_compute-0-0.txt` | Inventario directo de Drive para `compute-0-0`: **782 archivos** (`paraguay_fire_2024/06_wrf`: 126; `paraguay_fire_2024/08_chimere_runs_2019_2020`: 226; `paraguay_fire_2024_sep2024/06_wrf`: 33; `paraguay_fire_2024_sep2024/08_chimere_runs`: 396; `removed_start_manifest_20260923.txt`: 1). |
| `/tmp/wrf_audit/indice_directo_pruebas.txt` | Inventario directo de Drive para `pruebas`: **1 archivo** (`prueba_rclone.txt`, 37 B). |
| `/tmp/wrf_audit/INDICE_EVIDENCIAS_4_5_3.md` | Mapa temático y referencias locales previas (§1); sus conteos FUSE parciales quedan sustituidos por los inventarios directos anteriores. |
| `/home/dbaez/chimere-analysys/PIPELINE_CIENTIFICO_WRF_CHIMERE.md` | Expediente histórico de 2019–2020 (§§8–13, 15, 19 y 21), basado en `09_chimere_config/chimere.par.paraguay_fnl_cams_gfas_2019_2020`, scripts, cabeceras y código fuente CHIMERE v2023r3. |
| `/home/dbaez/tesis_maestria/capitulos/03_metodologia.tex` y `ESTADO_TESIS.md` | Continuidad editorial con §§4.5.1–4.5.2 (HEAD `9cd8028`) y estado vigente de la memoria. |
| `/home/dbaez/investigacion_tesis/METODOLOGIA/PROPUESTA_4_5_2.md` y `CONSOLIDACION_4_5_2.md` | Referencia de estilo, citas y delimitación de pendientes en §4.5.2. |

### 1.2. Diferencia exacta entre ambos *parfiles* efectivos de septiembre de 2024

Los dos archivos `*.sh` de `08_chimere_runs/` contienen exactamente 108 líneas cada uno y coinciden en **101 líneas** (todas las opciones de dominio, emisiones, química, aerosoles, deposición, contornos químicos, integración y advección). Difieren exclusivamente en **7 líneas** operativas y de entrada meteorológica:

| Línea | Clave | `chimere.par.paraguay_fnl_cams_gfas_1.sh` (`2026-06-11`) | `chimere.par.paraguay_fnl_cams_gfas.safe_wrf_2024092419_1.sh` (`2026-06-15`) |
|---:|---|---|---|
| L1 | Origen declarado | `.../09_chimere_config/chimere.par.paraguay_fnl_cams_gfas` | `.../09_chimere_config/chimere.par.paraguay_fnl_cams_gfas.safe_wrf_2024092419` |
| L11 | `nproc_chimere` | `'18'` | `'24'` |
| L13 | `nproc_xios` | `'2'` | `'4'` |
| L20 | `nsconcs` | `6` | `2` |
| L21 | `nsdepos` | `24` | `2` |
| L22 | `accurmet` | `'low'` | `'full'` |
| L40 | `meteo_DIR` | `.../06_wrf/WRF_FNL_FULL` | `.../06_wrf/WRF_FNL_FULL_CHIMERE_SAFE_2024092419` |

### 1.3. Alcance real y ausencias del respaldo

El respaldo directo de Drive preserva salidas NetCDF (`_out.nc`, `_dep.nc`, y en sep2024 también `_aem.nc`, `_fem.nc` y `IBC/*.nc-*`), los dos *parfiles* auto-generados de sep2024, `WPS/namelist.wps`, `IBC/*.list` y `removed_start_manifest_20260923.txt`. **No contiene** `09_chimere_config/` (ni los *parfiles* originales de 2019–2020 ni los de 2024), scripts de descarga o preprocesamiento de emisiones (`emiSURF`, `emiFIRES`, `prepare_gfas`, `chimere-bound.sh`), archivos de entrada de emisiones (`EMI_2024`, `EMISf`), tablas de `CHEMPREP` (`FAMILIES`, `SPECIES`, `AEROORG.nc`), mapas estáticos (`EFMAP_LAI`, `LANDCOVER`), archivos XML de XIOS, `chimere.nml` ni logs de ejecución. En consecuencia, toda trazabilidad de preprocesamiento, especiación interna, versión exacta de inventarios y logs de terminación permanece acotada a lo acreditado en el expediente histórico (2019–2020) o marcada como pendiente para sep2024.

---

## 2. Matriz de parámetros verificados vs. históricos vs. pendientes

*(Abreviaturas de archivo en esta matriz: **P24a** = `chimere.par.paraguay_fnl_cams_gfas_1.sh`; **P24b** = `chimere.par.paraguay_fnl_cams_gfas.safe_wrf_2024092419_1.sh`; **PIPE** = `PIPELINE_CIENTIFICO_WRF_CHIMERE.md`; **IDC** = `indice_directo_compute-0-0.txt`; **RSM** = `removed_start_manifest_20260923.txt`.)*

### 2.1. Emisiones antropogénicas

| Parámetro / aspecto | (a) Acreditado en sep2024 | (b) Documentado en histórico (2019–2020) | (c) Pendiente (ausencia de config/scripts/logs) |
|---|---|---|---|
| Activación superficial y fuentes puntuales | **P24a/P24b**: `asurfemis='1'`, `apointemis='0'`. **IDC**: 38 archivos `*_aem.nc`. | **PIPE §8, §13**: `asurfemis=1`, `apointemis=0`; producto `EMIS.PARAGUAY.MM.<weekday>.s.nc` (29 especies, 9 sectores, 7 niveles EMEP). | — |
| Directorio e inventario fuente | **P24a/P24b**: `emissdir='/opt/apps/chimere/projects/paraguay_fire_2024/04_data_processed/emisurf/PARAGUAY-CAMS/EMI_2024'`. | **PIPE §8.1–8.3**: CAMS-GLOB-ANT v6.2 (ECCAD/AERIS, 0,1°, mensual), 7 especies activas (`bc, co, nh3, nmvocs, nox, oc, so2`; `ch4` excluido). | Confirmar versión exacta de CAMS-GLOB-ANT y año de referencia contenido en `EMI_2024` (la ruta indica `PARAGUAY-CAMS/EMI_2024`, pero no se conservan archivos ni logs de `emiSURF` de 2024). |
| Preprocesador, agregación y perfiles | Ruta `emisurf/PARAGUAY-CAMS/EMI_2024` en **P24a/P24b**; presencia de `*_aem.nc` en **IDC**. | **PIPE §8.2**: `emiSURF_v2023r2` (`makesubCAMS.e`, `source2chimere.e`, `AGGREGATION.melchior.carb1.nop.CAMS`, `sectoremis.e`), `HOURLY-FACS.nc` (Menut 2012, 7 días × 24 h), perfil vertical EMEP de 7 niveles (20–1106 m), sin proxies locales. | Recuperar parfiles/scripts de `emiSURF`, tabla de agregación, perfiles temporales y verificación de especies/niveles en `EMI_2024` de sep2024. |

### 2.2. Emisiones biogénicas y fuentes naturales locales

| Parámetro / aspecto | (a) Acreditado en sep2024 | (b) Documentado en histórico (2019–2020) | (c) Pendiente |
|---|---|---|---|
| Emisiones biogénicas (MEGAN) | **P24a/P24b**: **`iusebemis='0'`** (desactivadas); rutas nominales declaradas `ilai='MOD'`, `megan_data='${bigfilesdir}/MEGAN'`. **IDC**: **0 archivos `*_bem.nc`** en `sep2024`. | **PIPE §11.1, §13**: **`iusebemis=1`** (activas en línea vía `worker_bio.F90`), MEGAN v2.1 (`EF_V2.10` + `LAI2013` remapeados a `EFMAP_LAI_PARAGUAY_MOD.nc`), 14 especies biogénicas. | Confirmar con el investigador y los registros de `09_chimere_config` si `iusebemis='0'` fue intencional en sep2024 y verificar su estado en cada episodio E01–E15; procedencia *upstream* de `MEGAN2023` sigue indeterminada. |
| Polvo mineral local | **P24a/P24b**: **`iusedust='0'`** (desactivado); parámetros nominales presentes `icuth='1'`, `ifluxv='2'`, `ifecan='1'`, `landcover_dir='${bigfilesdir}/LANDCOVER'`. **IDC**: **0 archivos `*_dem.nc`** en `sep2024`. | **PIPE §11.2–11.3, §13**: **`iusedust=1`** (activo vía `worker_dust.F90`, `ifluxv=2` Alfaro–Gomes/Menut, `icuth=1` Shao–Lu, `ifecan=1` humedad, `LUusgs_z0_erod_PARAGUAY.nc`, 10 bins `DUST`). | Confirmar si `iusedust='0'` en sep2024 fue decisión operativa y verificar episodio por episodio en 2019–2020; procedencia *upstream* de `LANDCOVER` sigue indeterminada. |
| DMS, sal marina, polen y rayos | **P24a/P24b**: `iusedms='0'`, `iusesalt='0'`, `ilinox='0'`, `ip_ragweed='0'`, `ip_birch='0'`, `ip_grass='0'`, `ip_alder='0'`, `ip_olive='0'`, `ipolresus='0'`. | **PIPE §12.2, §13**: DMS, sal marina, polen y rayos inactivos (`=0`). | — |

### 2.3. Quema de biomasa (fuegos)

| Parámetro / aspecto | (a) Acreditado en sep2024 | (b) Documentado en histórico (2019–2020) | (c) Pendiente |
|---|---|---|---|
| Activación y directorio | **P24a/P24b**: `iuse_firemis='1'`, `fire_emissdir='/opt/apps/chimere/projects/paraguay_fire_2024/04_data_processed/emifires/PARAGUAY-CAMS'`. **IDC**: 38 archivos `*_fem.nc`. | **PIPE §9.1–9.2, §13**: `iuse_firemis=1`, CAMS GFAS v1.2 (ADS, 0,1°, diario, 39 campos) → `emiFIRES_CAMSv2023r2` → `EMISf_PARAGUAY_YYYYMMDD.nc` disperso (42 campos, 24 h). | Confirmar archivos diarios GFAS v1.2, versión exacta de `emiFIRES-CAMS` y campos efectivos en `04_data_processed/emifires/PARAGUAY-CAMS` para sep2024. |
| Perfil temporal diurno | No consta en **P24a/P24b** (se define en `emiFIRES`). | **PIPE §9.2**: `sectoremis_cams.F90` aplica perfil gaussiano en hora solar local (`diurn_w=0,2`, `diurn_t0=13,5 h`, `sigma=2 h`) incondicionalmente bajo `timefreq=1`, pese a `diurn=0` en el *parfile* de `emiFIRES`. | Verificar *parfile* de `emiFIRES` y revisión de `sectoremis_cams.F90` usada en sep2024. |
| Perfil vertical y acoplamientos del fuego | **P24a/P24b**: `ifirevprof='1'`, **`ifire2dust='0'`**, `ifire2lai='0'`, `ifire2drydep='0'`. | **PIPE §9.3, §13**: `ifirevprof=1` (perfil tipo Veira 2015 con altura máxima entre climatológica y Sofiev/FRP en `kernel_fires.F90`), **`ifire2dust=1`** (levantamiento local de polvo por fuego en `worker_dust.F90`), `ifire2lai=0`, `ifire2drydep=0`. | Confirmar coherencia de `ifire2dust='0'` con `iusedust='0'` en sep2024 y verificar la rama efectiva de `kernel_fires.F90` en 2024. |

### 2.4. Mecanismo químico, aerosoles y remoción

| Parámetro / aspecto | (a) Acreditado en sep2024 | (b) Documentado en histórico (2019–2020) | (c) Pendiente |
|---|---|---|---|
| Mecanismo gaseoso | **P24a/P24b**: `mecachim='2'`, `imakechemprep='1'`, `istopchemprep='0'`, `sgmodel='0'`. | **PIPE §12.1, §13**: `mecachim=2` (`melchior2`), 189 especies activas (59 gases/semivolátiles + 13 componentes × 10 bins), 276 reacciones, fotólisis Fast-JX, química heterogénea y oxidación acuosa de $\mathrm{SO}_2$. | Recuperar tablas `CHEMPREP` (`SPECIES`, `FAMILIES`, logs) de sep2024 para confirmar identidad exacta del conjunto compilado. |
| Aerosol seccional y SOA | **P24a/P24b**: `aero='1'`, `nbins='10'`, `dmin='0.01'`, `dmax='40.0'`, `iforcut='1'`, `carb='1'`, `soatyp='med'`, `AODPerSpecies='.false.'`. | **PIPE §12.1–12.2, §13**: mismos valores; 13 componentes (`BCAR, DUST, OCAR, PPM, AnA1D, AnBmP, BiA1D, BiBmP, ISOPA1, H2SO4, HNO3, NH3, WATER`), ISORROPIA II, `AEROORG.nc`; cortes observados en `0,0100 ... 2,5; 5; 10; 40 µm`. | Confirmar `AEROORG.nc` y límites de *bins* en las salidas `_out.nc` de sep2024; procedencia *upstream* de `AEROORG` indeterminada. |
| Familias `PM25` y `PM10` | No explicitadas en **P24a/P24b** (se definen en `CHEMPREP`/`FAMILIES`). | **PIPE §12.2**: `PM25` suma 12 componentes secos en *bins* 1–7 (≤ 2,5 µm) y `PM10` en *bins* 1–9 (≤ 10 µm), excluyendo `WATER` y el *bin* 10 (10–40 µm). | Confirmar `FAMILIES` y variables diagnósticas presentes en los `*_out.nc` de sep2024 (su uso operativo corresponde a §4.5.4). |
| Deposición, resuspensión e integración | **P24a/P24b**: `iadrydep='2'`, `resusp='1'`, `dtphys=20`, `dtchem='20'`, `ngs='2'`, `nsu='3'`, `irs='1'`, `iadv='2'`, `iadvv='1'`, `imethod='0'`, `splitcfl='1'`, `cflmax='.8'`, `ideepconv='1'`, `urbancorr='0'`. **IDC**: 39 archivos `*_dep.nc`. | **PIPE §13**: mismos valores (`iadrydep=2` Zhang, deposición húmeda, `resusp=1` Loosmore, advección Van Leer, BDF2/*two-step*, CFL 0,8). | Verificar en logs de sep2024 la confirmación de deposición húmeda y paso efectivo de escritura (`nsdepos=24` en **P24a** vs. `nsdepos=2` en **P24b**). |

### 2.5. Condiciones iniciales, condiciones de contorno, reinicios y segmentación temporal

| Parámetro / aspecto | (a) Acreditado en sep2024 | (b) Documentado en histórico (2019–2020) | (c) Pendiente |
|---|---|---|---|
| Activación y techo | **P24a/P24b**: `iusebound='1'`, `iuseini='1'`, `nest_topconc='1'`, `bcdir='${bigfilesdir}'` (`bigfilesdir='/opt/apps/chimere/testcases/TestCasev2023r3/INPUTS'`). | **PIPE §10.1, §13**: mismos parámetros (`iusebound=1`, `iuseini=1`, `nest_topconc=1`). | — |
| Climatologías globales (BC/IC) | **P24a/P24b**: `bcgas='LMDz4_INCA3_96x95x19_v2013c'` (`bcgasdt='1'`), `bcaer='LMDz4_INCA3_96x95x19_v2013c'` (`bcaerdt='1'`), `bcdust='GOCART'` (`bcdustdt='1'`). | **PIPE §10.1–10.2**: mismas climatologías mensuales (`gasmet_000001..12.nc`), interpoladas por `prep_bc.e` a 15 capas (4 lados + techo). | Procedencia *upstream* de LMDz4-INCA3 y GOCART sigue indeterminada; verificar en logs de `prep_bc` los meses enlazados en sep2024. |
| Insumos en `IBC/*.list` y `IBC/*.nc-*` | **IBC/*.list** (81 archivos): 38 `BOUN_CONCS.*.list` (cada uno referencia 2 archivos: `.nc-gas` y `.nc-aer`, todos presentes en **IDC** como 38+38 archivos) y 43 `INI_CONCS.*.list` (4 de 0 B en `2024090100_*` y 39 de 105–106 B que apuntan a `end.*.nc`). **IDC**: 38+38 `INI_CONCS.*.nc-gas`/`.nc-aer` (84,5 MB y 471,8 MB). | **PIPE §10.2, §15**: `-restart no` usa `INI_CONCS`; `-restart yes` restaura `end.*.nc` del bloque previo (con `nsconcs=6`, tiempos 0/6/12/18/24 h) y requiere `BOUN_CONCS` en todos los bloques. | Aclarar por qué se generaron `INI_CONCS.*.nc-gas`/`.nc-aer` en bloques reiniciados y verificar en logs los argumentos `-restart` efectivos en cada segmento de sep2024. |
| Reinicios, frecuencia y segmentación temporal | **P24a**: `nsconcs=6`, `accurmet='low'`. **P24b**: `nsconcs=2`, `accurmet='full'`. **IDC**: 39 `*_out.nc` en sep2024 (24 bloques de 24 h + pruebas iniciales `2024090100_1` y `_336` + días partidos en 03, 04, 05, 06, 19, 25, 27 y 30 de septiembre); solo 1 `end.*.nc` real (`end.2024093000_23`, 18,01 GB) y 5 `.rclonelink` en `08_chimere_runs/`. | **PIPE §15**: bloques diarios encadenados de 24 h; bajo `accurmet=low` (`iwmet=1`), `end.*.nc` omite `wet_density` y `dry_to_wet`, que se reinician a valores por defecto (`2000 kg m⁻³` y `1`) en el primer paso. | Verificar continuidad horaria real, calentamiento químico y regla de ensamblaje final del mes completo de septiembre de 2024 a partir de bloques partidos/solapados. |

---

## 3. Inconsistencias, riesgos y huecos para la auditoría independiente

1. **Divergencia de fuentes naturales entre sep2024 y 2019–2020 (impacto sobre «configuración única»):** ambos *parfiles* efectivos de sep2024 acreditan `iusebemis='0'`, `iusedust='0'` e `ifire2dust='0'` (respaldado por la ausencia total de `*_bem.nc` y `*_dem.nc` en `indice_directo_compute-0-0.txt`), mientras que el expediente histórico de 2019–2020 documenta `iusebemis=1`, `iusedust=1` e `ifire2dust=1`. La diferencia implica que septiembre de 2024 omitió emisiones biogénicas en línea (y por tanto precursores biogénicos locales de SOA/$\mathrm{O}_3$) y polvo mineral local/acoplado al fuego, reteniendo únicamente polvo mineral por frontera (`bcdust='GOCART'`).
2. **Cuatro listas `INI_CONCS.2024090100_*.list` de 0 bytes y corridas iniciales abortadas:** en `IBC/` existen cuatro archivos `INI_CONCS` vacíos (`2024090100_1`, `_24`, `_336` y `_360`, todos de 0 B y fechados `2026-06-05`) sin ningún `BOUN_CONCS.2024090100_*.list` correspondiente. Al mismo tiempo, `indice_directo_compute-0-0.txt` y `removed_start_manifest_20260923.txt` registran salidas para `2024090100_1` (`_out.nc` 868 950 B, `_start.nc` 871 266 B a las `10:28`) y `2024090100_336` (`_out.nc` 2,05 GB, `_start.nc` 871 268 B a las `10:44`) antes del bloque diario completo `2024090100_24` (`_out.nc` 2,93 GB, `_start.nc` 122,79 MB a las `19:17`). Queda por auditar qué archivos de condiciones iniciales/de contorno consumió efectivamente `2024090100_24`.
3. **Ausencia de salidas del 3 de septiembre (`2024090300_24`):** en `IBC/` constan `BOUN_CONCS.2024090300_24` e `INI_CONCS.2024090300_24`, y en `08_chimere_runs/` figura `end.2024090300_24_paraguay_fnl_cams_gfas.nc.rclonelink` (`2026-06-06 14:15:12`), pero **no existen** `chim_*_2024090300_24_out.nc` (ni `_aem/_fem/_dep/_start`) en `indice_directo_compute-0-0.txt` ni en `removed_start_manifest_20260923.txt`; solo se conserva la cola de 4 horas `2024090320_4` (`_out.nc` 488 MB, `14:07:58`).
4. **Ventanas partidas, solapadas y referencias circulares en `INI_CONCS.*.list`:**
   - **Días partidos con bloque truncado + continuación:** 4 de septiembre (`2024090400_24` [488 MB] + `2024090404_20` [2,44 GB]), 5 de septiembre (`2024090500_24` [245 MB] + `2024090502_22` [2,68 GB]), 6 de septiembre (`2024090600_24` [1,46 GB] + `2024090612_12` [1,46 GB]), 19 de septiembre (`2024091900_24` [732 MB] + `2024091906_18` [2,19 GB]) y 27 de septiembre (`2024092700_18` [2,19 GB] + `2024092718_6` [732 MB], coexistiendo en `IBC/` con `2024092700_24` sin `_out.nc`).
   - **Solapamientos temporales explícitos:** el 25 de septiembre coexisten `2024092500_24` (2,68 GB, `_dep.nc` incompleto de 725 640 B) y `2024092518_6` (732 MB), solapando 18–22 UTC; el 30 de septiembre coexisten `2024093000_23` (2,56 GB, `_dep.nc` de 725 640 B) y `2024093021_2` (478 MB), solapando 21–23 UTC y cerrando a las 23:00 UTC del 30 de septiembre (en `IBC/` figura además `INI_CONCS.2024093000_24.list` sin `BOUN_CONCS` ni `_out.nc`).
   - **Autorreferencia en `INI_CONCS.*.list`:** en los diez segmentos no estándar (`2024090320_4`, `0404_20`, `0502_22`, `0612_12`, `1906_18`, `2518_6`, `2700_18`, `2718_6`, `3000_23`, `3021_2`), la lista `INI_CONCS.<ventana>.list` apunta al archivo `end.<ventana>_paraguay_fnl_cams_gfas.nc` con su propio identificador de ventana (en lugar del bloque anterior), mientras que existen 5 enlaces simbólicos `.rclonelink` (`end.2024090300_24`, `0400_24`, `0500_24`, `0502_22`, `0612_12`), lo que sugiere intervención operativa de enlace de reinicios que no puede verificarse sin scripts y logs.
5. **Cambio de `WRF_FNL_FULL` a `WRF_FNL_FULL_CHIMERE_SAFE_2024092419` y relación con `removed_start_manifest_20260923.txt`:** los 36 bloques regulares/partidos de `2024090100_24` a `2024093000_23` en `removed_start_manifest_20260923.txt` tienen un tamaño uniforme de `122 789 202 B` (compatible con `accurmet='low'` de **P24a**), mientras que el último segmento `2024093021_2` (`2026-06-15 20:41:34`) salta a `239 770 925 B` (compatible con `accurmet='full'` de **P24b**, generado el `2026-06-15 20:01:16`, y con `WPS/namelist.wps` de `2026-06-15 20:01:02` para `2024-09-30_21:00:00` a `23:00:00`). Además, en `paraguay_fire_2024_sep2024/06_wrf` los `wrfout` cambian su hora de corte de `00:00:00` a `19:00:00` el 16 de septiembre. Sin logs de ejecución, no es posible acreditar si `safe_wrf_2024092419` intervino únicamente en `2024093021_2` o también en bloques previos.
6. **Hallazgo colateral en `WPS/namelist.wps` y tamaño de `_out.nc`:** `WPS/namelist.wps` de sep2024 registra `truelat1 = -23.5, truelat2 = -23.5` (frente a `-15.0` y `-30.0` documentados en 2019–2020 y consignados en §4.5.1), y los archivos diarios `_out.nc` de sep2024 miden ~2,93 GB frente a ~11,0–11,3 GB en 2019–2020. Ambas diferencias quedan consignadas para verificación directa al recuperar los nodos, sin modificar §§4.5.1–4.5.2.

---

## 4. Propuesta de redacción académica para §4.5.3

*(En continuidad editorial con §4.5.2 en `capitulos/03_metodologia.tex`: prosa directa, sin identificadores de configuración, scripts ni códigos internos; únicamente claves ya existentes en `bibliografia/referencias.bib` [`menut2021c7`, `cams2022gfas`, `baezrincon2026argencon`]; sin ecuaciones ni figuras nuevas.)*

### Inventarios de emisiones y condiciones químicas

Las emisiones antropogénicas se incorporaron a partir del inventario global mensual CAMS-GLOB-ANT v6.2, con resolución espacial de 0,1°, remapeado sobre la malla regional de 9 km, especiado hacia el mecanismo químico y desagregado temporalmente mediante perfiles mensuales, semanales y horarios genéricos, sin indicadores locales de tráfico, población o actividad agrícola. En la campaña histórica de 2019–2020 se verificó la distribución vertical de estas emisiones sobre siete capas superficiales estándar hasta aproximadamente 1,1 km de altura, sin un inventario independiente de fuentes puntuales elevadas; la misma rama de emisiones superficiales permaneció activa en septiembre de 2024 [baezrincon2026argencon].

Las emisiones por quema de biomasa proceden del inventario diario CAMS GFAS v1.2, de 0,1° de resolución espacial, basado en la potencia radiativa del fuego observada satelitalmente [cams2022gfas]. Los campos diarios se remapearon al dominio regional, se especiaron en compuestos gaseosos y particulados carbonáceos y se modularon a resolución horaria para su consumo por CHIMERE. Durante la integración, el modelo distribuyó verticalmente las emisiones de incendios mediante un esquema de inyección en pluma en línea dependiente de la altura estimada de elevación [baezrincon2026argencon].

Las fuentes naturales locales presentaron una diferencia de configuración entre campañas. En las reconstrucciones históricas de 2019–2020 se activaron en línea las emisiones biogénicas mediante MEGAN (a partir de factores de emisión, índice de área foliar, temperatura superficial y radiación solar de WRF) y las emisiones locales de polvo mineral acopladas a la actividad de incendios. En contraste, en la campaña de septiembre de 2024 permanecieron desactivadas tanto las emisiones biogénicas como la emisión local de polvo mineral y su acoplamiento con el fuego, concentrando las fuentes locales en los aportes antropogénicos y de quema de biomasa. En ambas campañas se mantuvieron desactivadas las emisiones de sal marina, sulfuro de dimetilo, polen y óxidos de nitrógeno por descargas eléctricas.

La química en fase gaseosa se resolvió mediante el mecanismo reducido MELCHIOR2 acoplado a un módulo seccional de aerosoles químicamente interactivo [menut2021c7]. La distribución granulométrica se discretizó en diez intervalos entre 0,01 y 40 µm con cortes forzados en 2,5 y 10 µm, incorporando carbono elemental y orgánico, material particulado primario, polvo mineral, especies inorgánicas en equilibrio termodinámico, agua del aerosol y aerosoles orgánicos secundarios bajo un esquema de oxidación intermedia de un paso. La remoción atmosférica incluyó la deposición seca de aerosoles según la formulación de Zhang, el lavado húmedo y la resuspensión superficial según la formulación de Loosmore. La Tabla~\ref{tab:configuracion_quimica_emisiones} sintetiza la configuración química y de emisiones empleada en las simulaciones, con indicación expresa de las fuentes naturales activadas únicamente en 2019–2020 [baezrincon2026argencon].

Las condiciones de contorno laterales y en el límite superior del dominio se prescribieron a partir de climatologías mensuales globales interpoladas horizontal y verticalmente a las quince capas de CHIMERE: LMDz4-INCA para gases y aerosoles no minerales, y GOCART para polvo mineral. El estado químico inicial en arranques en frío se obtuvo mediante la interpolación tridimensional de dichas climatologías —como en la inicialización de septiembre de 2024 a las 00:00 UTC del 1 de septiembre [baezrincon2026argencon]—, mientras que entre bloques consecutivos de un mismo período la continuidad química se mantuvo mediante archivos de reinicio del modelo. La definición de los diagnósticos extraídos de $\mathrm{PM}_{2,5}$ y $\mathrm{PM}_{10}$ y los operadores de comparación con estaciones y observaciones satelitales se detallan en §4.5.4.

**Tabla propuesta. Configuración de emisiones, química, aerosoles y condiciones de contorno en CHIMERE.**
*(Etiqueta sugerida: `tab:configuracion_quimica_emisiones`; numeración automática como Tabla 4.6.)*

| Componente | Configuración aplicada |
|---|---|
| Emisiones antropogénicas | CAMS-GLOB-ANT v6.2 (0,1°, mensual), remapeo a 9 km, especiación MELCHIOR2 y perfiles temporales genéricos (sin fuentes puntuales independientes) |
| Quema de biomasa | CAMS GFAS v1.2 (0,1°, diario), especiación, modulación horaria e inyección vertical de pluma en línea [cams2022gfas] |
| Fuentes naturales locales | Biogénicas MEGAN y polvo mineral local acoplado al fuego activos en 2019–2020; desactivados en septiembre de 2024. Sal marina, DMS, polen y rayos inactivos en ambas campañas |
| Química gaseosa | Mecanismo reducido MELCHIOR2 con fotólisis en línea |
| Aerosoles | Esquema seccional interactivo en 10 intervalos (0,01–40 µm; cortes en 2,5 y 10 µm), especies carbonáceas, equilibrio inorgánico y aerosoles orgánicos secundarios de un paso |
| Remoción y resuspensión | Deposición seca de aerosoles (Zhang), lavado húmedo y resuspensión superficial (Loosmore) |
| Condiciones iniciales y de contorno | Climatologías mensuales globales LMDz4-INCA (gases y aerosoles no minerales) y GOCART (polvo mineral), con encadenamiento de reinicios entre bloques |

*Nota propuesta:* Configuración de las simulaciones químicas de 2019–2020 y septiembre de 2024 (véase también [baezrincon2026argencon]). Si se autoriza añadir una clave primaria adicional en `bibliografia/referencias.bib` durante la consolidación, la candidata prioritaria es Soulie et al. (2024) para CAMS-GLOB-ANT v6.2. Elaboración propia.

---

## 5. Comprobaciones pendientes al recuperar acceso a `cluster` y `compute-0-0`

1. **Recuperar `09_chimere_config/` y scripts/logs de preparación de emisiones de 2024:** confirmar año de referencia y archivos exactos de `EMI_2024` (CAMS-GLOB-ANT v6.2), archivos diarios GFAS v1.2, versiones exactas de `emiSURF` y `emiFIRES-CAMS`, perfil diurno efectivo (`diurn` en `sectoremis_cams.F90`) y motivo operativo de `iusebemis='0'`, `iusedust='0'` e `ifire2dust='0'` en sep2024.
2. **Reconstruir la cadena de ejecución y reinicios de septiembre de 2024:** inspeccionar logs de corrida para aclarar las listas `INI_CONCS.2024090100_*` de 0 bytes, la ausencia de `2024090300_24_out.nc` en el respaldo, las autorreferencias en `INI_CONCS.*.list` de los diez bloques partidos, los solapamientos del 25 y 30 de septiembre, la regla de ensamblaje mensual y el punto exacto de cambio hacia `WRF_FNL_FULL_CHIMERE_SAFE_2024092419`.
3. **Verificar tablas `CHEMPREP` y encabezados NetCDF de sep2024:** confirmar `SPECIES`, `FAMILIES` (`PM25`/`PM10`), límites de *bins*, variables XIOS y causa de la diferencia de tamaño de `_out.nc` (~2,93 GB en sep2024 frente a ~11,1 GB en 2019–2020), así como el alcance de `truelat1=truelat2=-23.5` en `WPS/namelist.wps`.
4. **Verificar inicialización química y calentamiento por episodio (E01–E15):** comprobar en los *parfiles* y logs de los quince episodios históricos cuáles arrancaron desde `INI_CONCS` y cuáles encadenaron `end.*.nc`, la uniformidad de `iusebemis=1`/`iusedust=1`/`ifire2dust=1` en todos los episodios y si existieron horas de calentamiento excluidas.
5. **Documentar procedencia *upstream* de insumos estáticos:** si existen registros en los nodos, recuperar origen y reformateo de `LMDz4-INCA3`, `GOCART`, `MEGAN2023`, `LANDCOVER` y `AEROORG.nc`.
