# Caracterización satelital de incendios y emisiones (`FIRMS/VIIRS` y `GFAS v1.2`)

**Fecha:** 23 de diciembre de 2026 | **Host:** `cluster` | **Soporte común:** malla regular $0{,}1^\circ$ ($306 \times 263 = 80.478$ celdas, centros lon $-73{,}75^\circ\dots-43{,}25^\circ$, lat $-10{,}25^\circ\dots-36{,}45^\circ$), enmascarada a superficie continental con Copernicus LC100 2019 (`clase != 200`): **`cont_comun` = 64.841 celdas (`80,57%`)** y subdominio interior Lambert real **`wrf_chimere` = 30.707 celdas (`38,16%` de la malla; `47,36%` de `cont_comun`)**. Integración de GFAS con área esférica exacta $A_c = R_T^2 \Delta\lambda(\sin\phi_N - \sin\phi_S)$.

---

## 1. Detecciones y FRP de `FIRMS/VIIRS` S-NPP (`2019–2025`)

Población: `type == 0` y `FRP > 0` (`firms_viirs_snpp_curated.parquet`, `version=2`, `satellite=N`, `0` duplicados). Los **36 días sin filas** (`2022`: 15 d; `2023`: 2 d; `2024`: 19 d) corresponden a cobertura indeterminada (3 recibos CSV vacíos y 21 días sin registros en bloques no vacíos; `0` bloques faltantes) y se excluyen del denominador de medias diarias (`n_dias_validos = 2.521/2.557`).

| Dominio / corte | Periodo | Días vál. (indet.) | Detecciones | FRP med. / P90 (MW) | $S_V$ media diaria (MW) |
|---|---|---:|---:|---:|---:|
| `cont_comun` | 2019 | 365 (0) | 1.288.624 | 5,66 / 25,18 | 43.141,3 |
| `cont_comun` | 2020 | 366 (0) | 1.790.517 | 6,03 / 27,39 | 62.521,2 |
| `cont_comun` | 2021 | 365 (0) | 1.253.419 | 5,78 / 27,28 | 44.156,1 |
| `cont_comun` | 2022 | 350 (15) | 1.227.715 | 5,66 / 24,49 | 40.830,4 |
| `cont_comun` | 2023 | 363 (2) | 1.043.912 | 5,80 / 24,24 | 33.753,4 |
| `cont_comun` | 2024 | 347 (19) | 1.939.326 | 5,18 / 26,10 | 68.141,1 |
| `cont_comun` | 2025 | 365 (0) | 713.749 | 5,35 / 21,73 | 20.615,5 |
| **`cont_comun` (total)** | **2019–2025** | **2.521 (36)** | **9.257.262** | **5,64 / 25,59** | **44.608,9** |
| `cont_comun` (`conf in {n,h}`) | 2019–2025 | 2.521 (36) | 8.496.986 (91,8%) | 5,52 / 24,23 | 38.128,5 (85,5%) |
| **`wrf_chimere` (total)** | **2019–2025** | **2.521 (36)** | **5.157.258 (55,7%)** | **5,49 / 25,12** | **24.589,0 (55,1%)** |
| `wrf_chimere` (`conf in {n,h}`) | 2019–2025 | 2.521 (36) | 4.741.926 (91,9%) | 5,39 / 23,74 | 21.030,8 (85,5%) |

- Estacionalidad pronunciada (agosto–octubre) y fuerte variabilidad interanual: **2024** y **2020** son los máximos de la serie ($S_V$ media diaria $>62\times 10^3\text{ MW}$), frente al mínimo de **2025** ($20{,}6\times 10^3\text{ MW}$). El filtro `confidence in {n,h}` conserva $>91\%$ de detecciones y $>85\%$ de $S_V$ sin alterar la estructura estacional.

---

## 2. Emisiones y alturas de inyección `GFAS v1.2` (`2019–2020`)

Colección base (19 variables GRIB, 731 días completos, `0%` faltantes). Alturas `apt`, `mami` e `injh` verificadas como **sobre la superficie (m AGL)**; `offire` excluida por su semántica de diagnóstico interno $>1$.

| Dominio | Periodo | $\mathrm{PM}_{2,5}$ (kt) | CO (kt) | BC (kt) | OC (kt) | $\mathrm{NO}_x$ (kt) | $P_G$ media (MW) | Celdas act. (%) | CO/$\mathrm{PM}_{2,5}$ | BC/OC | `mami` med./pond. (m) | `apt` med./pond. (m) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `cont_comun` | 2019 | 1.976,0 | 23.048,3 | 153,9 | 1.153,0 | 686,1 | 12.388,9 | 0,767 | 11,66 | 0,1335 | 1.273 / 1.852 | 2.055 / 2.846 |
| `cont_comun` | 2020 | 2.318,7 | 26.765,3 | 179,7 | 1.386,7 | 814,0 | 14.822,1 | 0,762 | 11,54 | 0,1296 | 1.000 / 1.621 | 1.727 / 2.416 |
| **`cont_comun`** | **2019–2020** | **4.294,7** | **49.813,6** | **333,6** | **2.539,8** | **1.500,1** | **13.607,2** | **0,765** | **11,60** | **0,1314** | **1.139 / 1.732** | **1.900 / 2.622** |
| `wrf_chimere` | 2019 | 1.065,9 | 12.457,3 | 86,0 | 655,0 | 393,3 | 7.345,7 | 0,881 | 11,69 | 0,1312 | 946 / 1.622 | 1.793 / 2.777 |
| `wrf_chimere` | 2020 | 1.360,1 | 15.880,2 | 110,8 | 851,3 | 511,5 | 9.592,3 | 0,986 | 11,68 | 0,1301 | 864 / 1.491 | 1.636 / 2.297 |
| **`wrf_chimere`** | **2019–2020** | **2.426,0** | **28.337,5** | **196,8** | **1.506,3** | **904,8** | **8.470,6** | **0,933** | **11,68** | **0,1306** | **900 / 1.550** | **1.700 / 2.514** |

- El interior `wrf_chimere` concentra **`56,5%`** de la emisión total de $\mathrm{PM}_{2,5}$ (`43,5%` ocurre fuera del dominio simulado, relevante para condiciones de borde).
- Cobertura condicional de alturas (`altura > 0` dado `pm2p5fire > 0`): **`29,6%`** en `cont_comun` (`25,9%` en `wrf_chimere`). Las alturas ponderadas por masa de $\mathrm{PM}_{2,5}$ superan sistemáticamente en ~550–800 m a las medianas por celda (`mami`: 1.732 vs. 1.139 m; `apt`: 2.622 vs. 1.900 m; `injh`: 1.745 vs. 1.306 m), reflejando que las emisiones más intensas se asocian a inyección más profunda.

---

## 3. Contraste `FIRMS/VIIRS` vs. `GFAS v1.2` (`2019–2020`)

| Dominio | Par | Escala | $n$ | `%` ceros V / G | Jaccard act. / P90 | Pearson $r$ (todos / pos.) | Spearman $\rho$ (todos / pos.) |
|---|---|---|---:|---:|---:|---:|---:|
| `cont_comun` | $S_V$ vs. $P_G$ | Celda-día ($0{,}1^\circ$) | 47.398.771 | 98,47 / 99,24 | 0,240 / 0,240 | 0,515 / 0,548 | 0,407 / 0,590 |
| `cont_comun` | $S_V$ vs. $P_G$ | Diario regional (731 d) | 731 | 0,0 / 0,0 | 1,000 / 0,701 | 0,906 / 0,906 | 0,962 / 0,962 |
| `cont_comun` | $S_V$ vs. $P_G$ | Diario (anomalía mes cal.) | 731 | — | — | **0,780** | **0,818** |
| `cont_comun` | $S_V$ vs. $P_G$ | Bloques 7 d (no solap.) | 104 | 0,0 / 0,0 | 1,000 / 1,000 | 0,966 / 0,966 | 0,987 / 0,987 |
| `cont_comun` | $S_V$ vs. $P_G$ | Mensual (24 m) | 24 | 0,0 / 0,0 | 1,000 / 0,500 | 0,985 / 0,985 | 0,992 / 0,992 |
| `cont_comun` | $S_V$ vs. $\mathrm{PM}_{2,5}$ | Diario (731 d / anom.) | 731 | 0,0 / 0,0 | 1,000 / 0,701 | 0,903 / **0,769** | 0,958 / **0,799** |
| `wrf_chimere` | $S_V$ vs. $P_G$ | Celda-día ($0{,}1^\circ$) | 22.446.817 | 98,06 / 99,07 | 0,252 / 0,252 | 0,526 / 0,562 | 0,427 / 0,600 |
| `wrf_chimere` | $S_V$ vs. $P_G$ | Diario regional (731 d) | 731 | 0,0 / 0,0 | 1,000 / 0,644 | 0,846 / 0,846 | 0,933 / 0,933 |
| `wrf_chimere` | $S_V$ vs. $P_G$ | Diario (anomalía mes cal.) | 731 | — | — | **0,733** | **0,859** |
| `wrf_chimere` | $S_V$ vs. $P_G$ | Bloques 7 d / Mensual | 104 / 24 | 0,0 / 0,0 | 0,833 / 1,000 (P90) | 0,949 / 0,980 | 0,978 / 0,988 |

- En escala **celda-día ($0{,}1^\circ$)** la concordancia es moderada ($r \approx 0{,}52$, Jaccard `0,24–0,25`) debido a diferencias de resolución, paso orbital (VIIRS 375 m vs. asimilación MODIS diaria) y exceso de ceros (`>98%`). Al agregar espacialmente a escala regional diaria, la concordancia asciende a $r=0{,}906$, $\rho=0{,}962$ y **permanece robusta al remover la estacionalidad mensual** ($r=0{,}780$, $\rho=0{,}818$ en `cont_comun`; $\rho=0{,}859$ en `wrf_chimere`).

---

## 4. Episodios históricos `E01`–`E15` (`2019–2020`) y caso septiembre de 2024

Verificación de equivalencia numérica `cams_gfas_20240901..12.nc` vs. `daily/gfas_20240901..12_full_confirmed.grib`: **error relativo máximo $5{,}96\times 10^{-8}$** (precisión `float32`) en `pm2p5fire`, `cofire`, `frpfire`, `apt` y `mami`. En VIIRS, `2024-09-26` no tiene registros (`29/30` días válidos).

| Episodio (destacados y rangos) | Fechas (días) | $\mathrm{PM}_{2,5}$ cont. (kt) | Pico diario (kt/d) | `%` en `wrf_chimere` | $P_G$ / $S_V$ cont. (MW) | `mami` / `apt` pond. (m AGL) |
|---|---|---:|---:|---:|---:|---:|
| E03\* (sep. 2019) | 2019-09-06..12 (7) | 241,0 | 53,9 | 53,4% | 78.333 / 285.452 | 1.895 / 3.013 |
| E04\* (sep. 2019) | 2019-09-12..19 (8) | 279,6 | 59,5 | 44,7% | 77.433 / 286.289 | 2.293 / 3.242 |
| E13 (sep.–oct. 2020) | 2020-09-02..10-04 (33) | 750,7 | 59,2 | 51,6% | 53.351 / 266.744 | 1.769 / 2.506 |
| Resto E01–E15 (mín–máx) | 7–17 d | 5,3 (E08) – 135,7 (E02) | 1,6 – 30,4 | 48,2% – 86,4% | 1.799 – 44.021 / 4.725 – 174.236 | 1.333 – 1.937 / 1.966 – 3.098 |
| **`2024-09` (caso separado)** | **2024-09-01..30 (30)** | **1.403,4** | **101,3** | **43,2%** | **94.637 / 312.728** | **1.856 / 2.735** |

*\* E03 y E04 comparten el día nominal `2019-09-12`.*

- **`2024-09`** casi duplica la masa emitida de `E13` (`1.403,4` vs. `750,7 kt` de $\mathrm{PM}_{2,5}$; pico diario `101,3` vs. `59,5 kt/d` en `E04`) y presenta la menor fracción interior (`43,2%` dentro de `wrf_chimere`), evidenciando un aporte extrarregional superior a la mitad de la emisión continental del dominio común.

---

## 5. Productos generados (`CARACTERIZACION_INCENDIOS_FIRMS_GFAS/`)

- **Scripts:** `scripts/01_calcular_tablas.py`, `scripts/02_generar_figuras.py`.
- **Tablas:** `tablas/01_firms_mensual_anual_2019_2025.tsv`, `tablas/02_gfas_mensual_anual_2019_2020.tsv`, `tablas/03_contraste_firms_gfas_2019_2020.tsv`, `tablas/04_episodios_E01_E15_y_202409.tsv`.
- **Figuras (PDF + PNG 300 dpi):** `figuras/fig01_firms_gfas_estacionalidad_y_mapa.*`, `figuras/fig02_contraste_firms_gfas.*`, `figuras/fig03_episodios_E01_E15_y_202409.*`.
- **Integridad:** `SHA256SUMS.txt` y copia en `/tmp/RESUMEN_INCENDIOS.md`.
