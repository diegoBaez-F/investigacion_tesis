# Caracterización física atmosférica (H1): incendios, transporte, capa límite y acoplamiento con PM₂,₅ en `desarrollo_completo`

**Fecha:** 23 de diciembre de 2026  
**Host:** `cluster` (`Ubuntu 22.04.5 LTS`, `OMP_NUM_THREADS=8`, entorno `env_asu` Python `3.11.14`)  
**Alcance y sello experimental:** análisis puramente físico y descriptivo (sin modelos de aprendizaje automático, sin `PyroTrack`, sin reutilización de `EXP01`–`EXP05`, `EXP_FIRE01`, `EXP_B4` ni `anteproyecto`). Todos los cruces y percentiles con `PM₂,₅` (`cubre_6`) se ejecutaron **exclusivamente sobre `desarrollo_completo` (`2019-04-01T00:00:00Z` a `2020-05-01T00:00:00Z`)**, con filtrado directo en PyArrow y aserción verificada `max(inicio_utc) < 2020-05-01T00:00:00Z` y `max(fin_utc) <= 2020-05-01T00:00:00Z`. No se accedió a `prueba_principal` (`>= 2020-05-01`) ni a `2021`.

---

## 1. Verificación de insumos, soportes y salvedades críticas

1. **FIUNA `cubre_6` en `desarrollo_completo`:** reconstruido directamente desde `fiuna_intermedio_propio_v1/D/Estacion{1..11}.parquet` (ya que `fiuna_horario_exploratorio_v1/horario/` reside en Debian y no en `cluster`) aplicando la regla exacta de `construir_fiuna_horario.py` ($\ge 6$ lecturas finitas de 5 min por hora UTC) con filtro PyArrow estricto `< 2020-05-01T00:00:00Z`. El soporte verificado coincide exactamente al nivel de una hora con el informe oficial de §4.3.6: **`96.423` horas-estación `cubre_6`** (`93.523` en `nucleo_10` y `2.900` en `Estacion1`, activa desde `2020-01-01T03:00:00Z`).
   - Grupos espaciales reportados: **`nucleo_urbano_9`** (`Estacion2`–`Estacion10`, mediana horaria con $\ge 5$ estaciones válidas, 13 meses completos, `n = 9.346 h`), **`urbano_10`** (`Estacion1`–`Estacion10`, `n = 9.346 h`) y **`Cerrito`** (`Estacion11`, fondo rural, `n = 9.194 h`).
2. **FIRMS/VIIRS S-NPP (`firms_viirs_snpp_curated.parquet`, sin PyroTrack):** `9.428.253` registros (`2019-01-01 03:28Z` a `2025-12-31 19:01Z`), `0` duplicados exactos, `9.288.186` (`98,514 %`) de vegetación (`type == 0`), `4.137.892` dentro de `1000 km` de Asunción (`-25,30, -57,63`). Solo `36` de `2.557` días calendario presentan cero detecciones `type == 0`. **Salvedad de latencia:** conserva únicamente `acq_date`/`acq_time` (hora de paso orbital), sin marca de recepción o publicación ex ante.
3. **GFAS v1.2 (`01_data_raw/fire_external/gfas/{2019,2020}/`):** `24` archivos GRIB mensuales decodificados en modo solo lectura con `eccodes` (`731` días completos de `2019-01-01` a `2020-12-31`, malla regular `0,1° × 0,1°`, promedio diario `0–24 h`). Producto de asimilación diario retrospectivo, no horario ni ex ante.
4. **HYSPLIT (`hysplit_asu_48h.parquet`):** tres alturas iniciales (`100`, `500` y `1000 m AGL`), `49` pasos horarios (`0` a `-48 h`). **Salvedad de cobertura:** `2020`, `2021`, `2024` y `2025` tienen cobertura del `100,0 %`, `2019` tiene `99,45 %` (`8.712/8.760 h`, faltan `2019-01-01` y `2019-01-02`), y **`2022` y `2023` presentan `0,0 %` (`0` horas)** en este archivo. En `desarrollo_completo` (`9.504 h`), la cobertura es del `100,0 %`. Forzado con análisis retrospectivo `GDAS1` (no disponible ex ante).
5. **ERA5 y DINAC/Meteostat — salvedad crítica sobre precipitación:**
   - Los archivos locales `/home/dbaez/tesis/data/era5/raw/surface/era5_surface_*.nc` (`2019–2020`, punto más cercano `-25,25, -57,75`) contienen `u10`, `v10`, `sp`, `t2m` y `blh`, pero **no contienen `tp` (precipitación total) ni `d2m` (punto de rocío)**. Asimismo, `era5_blh_asu_hourly.parquet` cubre `2019–2021` y `2023–2025` (**`2022` ausente**).
   - En `dinac_meteostat_asu_hourly.parquet`, `precipitation_mm` presenta **`99,99 %` de valores faltantes** (`n = 2` horas no nulas de `17.544` en `2019–2020` y **`n = 1`** de `9.504` en `desarrollo_completo`). En consecuencia, **el efecto de remoción húmeda (precipitación horaria) no es evaluable con los insumos locales actuales** y requiere adquisición de `ERA5 tp` o pluviometría DINAC verificada antes de abordar H-C7-04.
   - Para temperatura, viento y presión (`n = 17.544` pares comunes en `2019–2020`, `0 %` faltantes en Meteostat), la concordancia `ERA5` vs. `DINAC/Meteostat` es alta en temperatura (`r = 0,975`, sesgo `-0,37 °C`, `MAE = 1,13 °C`) y presión (`r = 0,989`, sesgo `-8,75 hPa`, compatible con presión en superficie orográfica ERA5 frente a presión a nivel del mar en Meteostat), y moderada en velocidad del viento (`r = 0,710`, `ρ = 0,714`, sesgo `+0,21 m s⁻¹`, `MAE = 1,21 m s⁻¹`).

---

## 2. Bloque 1 — Estacionalidad, distribución espacial y coherencia `FIRMS` vs. `GFAS`

Tablas: [01_firms_auditoria.tsv](tablas/01_firms_auditoria.tsv), [01_firms_diario_anillos_2019_2025.tsv](tablas/01_firms_diario_anillos_2019_2025.tsv), [01_firms_mensual_anillos_2019_2025.tsv](tablas/01_firms_mensual_anillos_2019_2025.tsv), [01_firms_sectores_anillos.tsv](tablas/01_firms_sectores_anillos.tsv), [01_gfas_diario_anillos_2019_2020.tsv](tablas/01_gfas_diario_anillos_2019_2020.tsv), [01_correlacion_firms_gfas.tsv](tablas/01_correlacion_firms_gfas.tsv). Figura: [fig01_estacionalidad_firms_gfas.pdf](figuras/fig01_estacionalidad_firms_gfas.pdf).

- **Asimetría espacial (sectores fuente):** dentro de `1000 km` de Asunción, el sector **Norte (`N`)** domina de forma abrumadora la potencia radiativa acumulada: solo el anillo **`N` `500–1000 km`** (Pantanal, Mato Grosso do Sul, oriente boliviano y norte del Chaco) aporta **`33,77 %`** de la FRP total en `2019–2025`, **`34,84 %`** en `2019–2020` y **`42,21 %`** en `desarrollo_completo`. Sumando todos los anillos (`0–1000 km`), el sector `N` concentra `40,76 %` (`2019–2025`) y `48,57 %` (`desarrollo_completo`) de la FRP regional, seguido de `NO` (`11,11 %` en `2019–2025`), `O` (`11,77 %`) y `SO`/`S` (`10,38 %` / `10,31 %`). Los focos locales (`0–100 km`, todos los sectores) representan apenas **`3,36 %`** de la FRP total de `0–1000 km` en `2019–2025`.
- **Coherencia temporal `FIRMS` (detección orbital discreta) vs. `GFAS v1.2` (flujo diario asimilado):**

| Período | Escala | Anillo | Par comparado | `n` días | Pearson `r` | Spearman `ρ` |
|---|---|---|---|---:|---:|---:|
| `2019–2020` | Diario | `0–1000 km` | `FIRMS FRP` vs. `GFAS pm2p5fire` | 731 | `0,8239` | `0,9274` |
| `2019–2020` | Diario | `0–1000 km` | `FIRMS FRP` vs. `GFAS frpfire` | 731 | `0,8210` | `0,9286` |
| `2019–2020` | Acum. 7 d | `0–1000 km` | `FIRMS FRP` vs. `GFAS pm2p5fire` | 725 | `0,9525` | `0,9753` |
| `2019–2020` | Diario | `0–100 km` | `FIRMS FRP` vs. `GFAS pm2p5fire` | 731 | `0,6454` | `0,8338` |
| `desarrollo_completo` | Diario | `0–1000 km` | `FIRMS FRP` vs. `GFAS pm2p5fire` | 396 | `0,9394` | `0,9267` |
| `desarrollo_completo` | Acum. 7 d | `0–1000 km` | `FIRMS FRP` vs. `GFAS pm2p5fire` | 390 | `0,9871` | `0,9712` |

Las discrepancias lineales diarias en anillos pequeños (`0–100 km`, `r = 0,645` vs. `ρ = 0,834`) reflejan la diferencia física entre muestreos orbitales instantáneos discretos (`VIIRS` S-NPP, sensibles a nubosidad y hora de pasada) y el flujo diario suavizado y asimilado por `GFAS` sobre celdas de `0,1°`; al integrar en `7` días la concordancia supera `0,95` en todos los anillos.

---

## 3. Bloque 2 — Regímenes de transporte (`HYSPLIT` 48 h, 100 / 500 / 1000 m AGL)

Tablas: [02_hysplit_cobertura_anual.tsv](tablas/02_hysplit_cobertura_anual.tsv), [02_hysplit_sectores_alturas.tsv](tablas/02_hysplit_sectores_alturas.tsv), [02_hysplit_resumen_distancias_vertical.tsv](tablas/02_hysplit_resumen_distancias_vertical.tsv), [02_hysplit_perfil_vertical_48h.tsv](tablas/02_hysplit_perfil_vertical_48h.tsv), [02_hysplit_cizalladura_alturas.tsv](tablas/02_hysplit_cizalladura_alturas.tsv). Figura: [fig02_regimenes_hysplit_alturas.pdf](figuras/fig02_regimenes_hysplit_alturas.pdf).

| Período / Estación | Altura inicial | `n` horas | Long. 48 h P50 (km) | Dist. neta 48 h P50 (km) | Sinuosidad P50 | Altura a `-48 h` P50 [IQR] (m AGL) | Subsidencia (`Δz > +200 m`) | Ascenso (`Δz < -200 m`) |
|---|---:|---:|---:|---:|---:|---|---:|---:|
| `2019–2025` anual | `100 m` | 43.800 | `875,6` | `718,6` | `1,169` | `382,7` [`63,3–1043,6`] | `54,74 %` | `0,00 %` |
| `2019–2025` anual | `500 m` | 43.800 | `1068,1` | `840,3` | `1,205` | `1047,5` [`382,6–1899,5`] | `62,41 %` | `21,47 %` |
| `2019–2025` anual | `1000 m` | 43.800 | `1067,3` | `853,7` | `1,185` | `1570,0` [`655,7–2502,6`] | `60,17 %` | `28,94 %` |
| `2019–2025` Jul–Oct | `500 m` | 14.760 | `1169,1` | `902,9` | `1,240` | `1208,8` [`462,5–2111,5`] | `66,75 %` | `18,47 %` |
| `2019–2020` anual | `500 m` | 17.496 | `1102,8` | `859,4` | `1,212` | `1086,2` [`434,2–1942,9`] | `64,42 %` | `19,26 %` |
| `desarrollo_completo` | `500 m` | 9.504 | `1094,5` | `854,3` | `1,206` | `1086,3` [`429,3–1967,9`] | `63,93 %` | `19,22 %` |

- **Corredores y estacionalidad:** en la estación seca/de quema (`Jul–Oct`), las trayectorias recorren ~`16 %` más distancia en 48 h (`1169` vs. `1010 km` a `500 m`), presentan mayor subsidencia (`66,8 %` vs. `60,2 %`) y muestran un giro sistemático con la altura hacia el cuadrante **N–NO** (flujo en chorro de capas bajas sudamericano). `2019–2020` y `desarrollo_completo` reproducen estrechamente la climatología disponible (`2019–2021, 2024–2025`).
- **Cizalladura vertical entre niveles:** la divergencia angular entre `100 m` y `1000 m` alcanza una mediana de **`23,5°`** (`P90 = 90,3°`) a `-24 h` y **`25,9°`** (`P90 = 110,3°`) a `-48 h`, con **`25,45 %`** (`-24 h`) y **`31,21 %`** (`-48 h`) de las horas divergiendo más de `45°` (`27,25 %` y `33,20 %` en `2019–2020`). Entre `100 m` y `500 m` divergen `> 45°` el `9,65 %` (`-24 h`) y `16,25 %` (`-48 h`).

---

## 4. Bloque 3 — Exposición física `HYSPLIT × FIRMS` y contexto meteorológico

Tablas: [03_exposicion_hysplit_firms_resumen.tsv](tablas/03_exposicion_hysplit_firms_resumen.tsv), [03_contraste_era5_dinac.tsv](tablas/03_contraste_era5_dinac.tsv), [03_meteo_ciclo_diurno_semestral_2019_2020.tsv](tablas/03_meteo_ciclo_diurno_semestral_2019_2020.tsv), [03_era5_blh_mensual_2019_2025_sin2022.tsv](tablas/03_era5_blh_mensual_2019_2025_sin2022.tsv).

- **Convención causal `[-24 h, 0]` vs. centrada `±12 h`:** ambas convenciones muestran elevada coherencia ordinal en todas las alturas y radios (`Spearman ρ = 0,897–0,935` en `2019–2020` y `0,916–0,940` en `desarrollo_completo`), con percentiles P90 prácticamente equivalentes (p. ej., `500 m`, `r = 100 km` en `desarrollo_completo`: `39.996 MW` causal vs. `38.455 MW` centrada).
- **Distribución por antigüedad de ruta (`desarrollo_completo`, `r = 100 km`, causal):** la contribución de FRP a lo largo de la retrotrayectoria de `500 m` se reparte en `43,7 %` (`0–12 h`), `27,0 %` (`12–24 h`) y `29,3 %` (`24–48 h`); a `1000 m`, la fracción de larga distancia (`12–48 h`) asciende al `59,4 %`.

---

## 5. Bloque 4 — Acoplamiento con `PM₂,₅` (`cubre_6`), regímenes y episodios en `desarrollo_completo`

Tablas: [04_acoplamiento_spearman_desarrollo.tsv](tablas/04_acoplamiento_spearman_desarrollo.tsv), [04_pm25_por_sector_hysplit_desarrollo.tsv](tablas/04_pm25_por_sector_hysplit_desarrollo.tsv), [04_regimenes_fisicos_desarrollo.tsv](tablas/04_regimenes_fisicos_desarrollo.tsv), [04_fichas_episodios_E01_E10_desarrollo.tsv](tablas/04_fichas_episodios_E01_E10_desarrollo.tsv). Figuras: [fig03_acoplamiento_pm25_fisica_desarrollo.pdf](figuras/fig03_acoplamiento_pm25_fisica_desarrollo.pdf), [fig04_regimenes_y_episodios_desarrollo.pdf](figuras/fig04_regimenes_y_episodios_desarrollo.pdf).

### 5.1. Asociaciones descriptivas (Spearman `ρ` en `desarrollo_completo`)

| Variable física | `nucleo_urbano_9` horario (`n=9346`) | `nucleo_urbano_9` anomalía `hora×sem` | `nucleo_urbano_9` diario (`n=390`) | `Cerrito` anomalía (`n=9194`) | `Cerrito` diario (`n=384`) |
|---|---:|---:|---:|---:|---:|
| `ERA5 BLH (m)` | **`-0,5069`** | **`-0,2725`** | **`-0,4182`** | `-0,1262` | `-0,3246` |
| `DINAC viento (m s⁻¹)` | `-0,3367` | `-0,2620` | `-0,2833` | `-0,0940` | `-0,2251` |
| `ERA5 viento 10 m (m s⁻¹)` | `-0,2197` | `-0,2426` | `-0,1833` | `-0,1205` | `-0,1755` |
| `FIUNA HR mediana (%)` | `+0,0744` | `-0,0875` | `-0,1259` | `-0,0546` | `-0,0563` |
| `FIRMS FRP 24h (0–100 km)` | `+0,1254` | `+0,1737` | `+0,1451` | `+0,1492` | `+0,1332` |
| `FIRMS FRP 24h (0–1000 km)` | `+0,2235` | `+0,2563` | `+0,2695` | `+0,2454` | `+0,2513` |
| `GFAS PM₂,₅ diario (0–1000 km)` | — | — | `+0,2090` | — | `+0,2253` |
| `HYSPLIT 100 m × FIRMS (c24, r100)` | `+0,2397` | `+0,2868` | `+0,2939` | `+0,2790` | `+0,2987` |
| `HYSPLIT 500 m × FIRMS (c24, r100)` | `+0,2739` | **`+0,3144`** | **`+0,3420`** | **`+0,2964`** | **`+0,3391`** |
| `HYSPLIT 500 m × FIRMS (c24, 12–24 h)` | **`+0,2982`** | **`+0,3263`** | — | `+0,2897` | — |
| `HYSPLIT 1000 m × FIRMS (c24, r100)` | `+0,2664` | `+0,2992` | `+0,3310` | `+0,2947` | `+0,3305` |
| `HYSPLIT 500 m × FIRMS (±12 h, r100)` | `+0,2585` | `+0,3037` | `+0,3299` | `+0,2836` | `+0,3148` |

*(Los resultados en `urbano_10` son casi idénticos a `nucleo_urbano_9`, con diferencias `≤ 0,01` en todas las variables).*

- **Contraste núcleo urbano vs. `Cerrito`:** la modulación sinóptica de anomalías por `BLH` y viento superficial es más del doble de intensa en `nucleo_urbano_9` (`ρ_anom = -0,273` y `-0,262`) que en `Cerrito` (`-0,126` y `-0,094`), compatible con el mayor peso de emisiones locales atrapadas en la capa límite urbana; en cambio, la respuesta a la exposición `HYSPLIT × FIRMS` es comparable en ambos dominios (`+0,314` vs. `+0,296` a `500 m`), reflejando el carácter regional del transporte de humo.
- **Contraste direccional (`500 m`, `-24 h`):** los sectores **NO** (`P90 = 21,34 µg m⁻³` en urbano-9 y `55,28 µg m⁻³` en `Cerrito`, anomalía mediana `+0,96` y `+1,40`) y **N** (`P90 = 19,04` / `24,34`) presentan las mayores concentraciones; el sector **S** (irrupciones frontales con `BLH` mediana `550 m`) presenta los valores más limpios (`P50 = 4,76 µg m⁻³`, anomalía `-0,82`).

### 5.2. Cuatro regímenes físicos y casos de fuego intenso sin pico superficial

Sobre las horas con `PM₂,₅ ≥ P90` en `desarrollo_completo` (`P90 = 16,22 µg m⁻³`, `n = 935 h` en `nucleo_urbano_9`; `P90 = 25,30 µg m⁻³`, `n = 920 h` en `Cerrito`), cruzando exposición `HYSPLIT 500 m × FIRMS` (`> P75`) frente a baja ventilación (`BLH × v₁₀ ≤ P25`):

- **(a) Solo fuego/ruta conectada:** `17,75 %` (`nucleo_urbano_9`) / `20,43 %` (`Cerrito`).
- **(b) Solo baja ventilación / acumulación (sin señal fuerte de fuego):** **`40,75 %`** (`nucleo_urbano_9`) / **`37,17 %`** (`Cerrito`).
- **(c) Ambos concurrentes (fuego/ruta + baja ventilación):** `17,75 %` (`nucleo_urbano_9`) / `11,96 %` (`Cerrito`).
- **Otro (sin ninguno de los dos umbrales):** `23,74 %` (`nucleo_urbano_9`) / `30,43 %` (`Cerrito`).
- **Ascensos rápidos:** el **`79,44 %`** de los ascensos `Δ6h ≥ P95` (`+14,61 µg m⁻³`) y el **`72,44 %`** de `Δ1h ≥ P95` (`+5,04 µg m⁻³`) en `nucleo_urbano_9` coinciden con fuego/ruta alta o baja ventilación (`70,22 %` y `65,00 %` en `Cerrito`).
- **(d) Fuego/ruta intensa (`≥ P90`) SIN pico superficial (`PM₂,₅ < P75`):** ocurre en el **`55,29 %`** de las horas de exposición intensa en `nucleo_urbano_9` (`517` horas) y **`56,85 %`** en `Cerrito` (`523` horas). La diferencia física más clara frente a las horas de fuego intenso **con** pico superficial (`PM₂,₅ ≥ P90`) reside en la mezcla y ventilación: **`BLH` mediana de `601,5 m` vs. `231,2 m`** y viento de `3,99` vs. `2,76 m s⁻¹` en `nucleo_urbano_9` (`646,4` vs. `301,6 m` en `Cerrito`). Esto indica que la conectividad horizontal trayectoria–fuego es condición insuficiente para producir un pico superficial sin una capa límite favorable a la acumulación o mezcla descendente.

### 5.3. Episodios `E01`–`E10` (íntegros en `desarrollo_completo`; `E11`–`E15` excluidos por sello `prueba_principal`)

Todos los episodios `E01`–`E10` (`2019-07-19` a `2020-03-19`) caen íntegramente dentro de `desarrollo_completo`; `E11`–`E15` (`2020-07-27` a `2020-11-27`) pertenecen a `prueba_principal` y no fueron cruzados con `PM₂,₅`. Entre `E01`–`E10` se observan cuatro perfiles físicos bien diferenciados:
- **Humo regional intenso + baja ventilación (`E02`, `E04`, `E10`):** máximos urbanos de `93,9`, `44,7` y `75,4 µg m⁻³` (`Cerrito` hasta `300,0`, `156,5` y `174,8 µg m⁻³`), combinando alta exposición `HYSPLIT 500 m × FIRMS` (`max 252k–560k MW`) con `BLH P10` muy baja (`73–103 m`).
- **Actividad ígnea muy alta con fuerte ventilación (`E03`, `E06`):** `E03` registra el mayor flujo `GFAS` de `desarrollo_completo` (`15.154 t/día`) y `E06` el mayor pico de exposición en ruta (`620.718 MW`), pero con `BLH` mediana elevada (`543` y `476 m`) y vientos fuertes (`4,93` y `4,51 m s⁻¹`), manteniendo medianas urbanas moderadas (`9,0` y `5,4 µg m⁻³`).
- **Episodios invernales/de transición con fuego moderado (`E01`, `E05`):** picos urbanos de `49,8` y `42,1 µg m⁻³`.
- **Episodios estivales sin fuego regional fuerte (`E07`, `E08`, `E09`):** `GFAS < 800 t/día`, medianas urbanas `3,3–3,8 µg m⁻³` (con un pico nocturno aislado en `E08`, `BLH P10 = 31,6 m`, compatible con estancamiento nocturno/pirotecnia de fin de año).

---

## 6. Implicaciones verificables para el diseño posterior de IA (H2 / H3)

1. **Señales físicas con señal empírica observable en `desarrollo_completo`:**
   - **Ventilación y capa límite (`BLH` + viento):** es el modulador individual más fuerte de las excedencias horarias (`40,75 %` solo baja ventilación + `17,75 %` concurrente con fuego = `58,5 %` de todas las horas `≥ P90` en urbano-9) y el factor decisivo que separa los casos de fuego en ruta **con** pico superficial (`BLH = 231 m`) de los casos **sin** pico (`BLH = 602 m`). En H2, cualquier modelo predictivo deberá incorporar meteorología de ventilación **genuinamente pronosticada** (no reanálisis `ERA5` retrospectivo sin latencia) o evaluar explícitamente el alcance condicionado.
   - **Transporte `HYSPLIT × FIRMS` aporta señal incremental real sobre `FIRMS` radial y `GFAS`:** cruzar focos con retrotrayectorias eleva la correlación sobre anomalías de `+0,256` (`FIRMS` radial) a `+0,314` (`500 m` causal total) y **`+0,326`** en la banda **`12–24 h`**, con ventaja consistente de `500 m AGL` sobre `100 m` y `1000 m`. Además, la interacción **fuego–ruta × ventilación** es no lineal y esencial: la exposición a fuego sin ventilación baja falla en explicar más de la mitad (`55,3 %`) de las horas de alta exposición.
2. **Señales débiles, redundantes o no disponibles:**
   - **`FIRMS` vs. `GFAS`:** en escalas de varios días (`7 d`), `FIRMS FRP` y `GFAS pm2p5fire` son altamente colineales (`ρ > 0,97`), y en escala diaria `FIRMS` radial (`ρ = +0,270`) y `HYSPLIT × FIRMS` (`ρ = +0,342`) superan a `GFAS` diario (`+0,209`). `GFAS` mantiene su valor principal como insumo de `WRF–CHIMERE` (H3), no como predictor tabular independiente redundante en H2.
   - **Longitud de trayectoria y `Δz` aislados:** sin cruzar con focos, `path_len_48h_km` (`ρ_anom = -0,118` a `500 m`) y `dz_48h_m` (`+0,040`) muestran asociación débil por sí solos.
   - **Precipitación horaria (H-C7-04):** **no evaluable con los datos locales actuales** (`99,99 %` faltante en `DINAC/Meteostat` y ausente `tp` en `era5_surface_*.nc`). Debe resolverse antes de incluir remoción húmeda en H2/H3.
3. **Diferencias de régimen y sitio que condicionan la arquitectura de H2:**
   - `nucleo_urbano_9` y `Cerrito` responden igual al humo regional (`HYSPLIT × FIRMS`), pero de forma muy distinta a `BLH`/viento local (`ρ_anom = -0,273` vs. `-0,126`). Los modelos compartidos deben incluir identidad/tipología de estación e interacciones con meteorología.
   - La fuerte cizalladura vertical (`25 %` de horas con divergencia `> 45°` entre `100 m` y `1000 m`) sugiere contrastar `500 m` frente a un resumen multi-nivel (`100`/`500`/`1000 m`) al diseñar predictores de transporte.
4. **Límites de disponibilidad ex ante y brechas sin resolver:**
   - Tanto `ERA5` como `HYSPLIT/GDAS1` son productos retrospectivos; usarlos en `t` en un modelo de pronóstico constituye **predictibilidad condicionada / diagnóstico**, no pronóstico operativo ex ante. Para H2 estrictamente ex ante se requiere o bien restringirse a variables observadas en `t` + `FIRMS` con latencia explícita conservadora (p. ej. `≥ 3–6 h`), o bien incorporar salidas de pronóstico meteorológico (`GFS`/pronóstico `WRF`) archivadas por ciclo de emisión.
   - Queda sin resolver la brecha `2022–2023` en `HYSPLIT` y `2022` en `ERA5 BLH` (no afecta al período `2019–2020` de 2A, pero sí a eventuales análisis continuos `2021–2024`).
