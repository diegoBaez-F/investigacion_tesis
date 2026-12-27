# Evaluación científica sistemática de las simulaciones WRF–CHIMERE (2019–2020 y septiembre de 2024)

**Evaluación original:** 25 de diciembre de 2026 · **Revisión MADES:** 26 de diciembre de 2026 · **Mínimo de registros por hora:** 27 de diciembre de 2026 | **Host:** `cluster` (lectura directa en `cluster` y `compute-0-0`, sin nuevas adquisiciones ni modificaciones en el manuscrito de `~/tesis_maestria`)  
**Alcance y reservas respetadas:**
- Separación estricta entre la campaña **`2019–2020`** (`E01`–`E15`) y el caso extremo independiente **`septiembre de 2024`**.
- **Sello experimental FIUNA (Partición 2A) respetado íntegramente:** la evaluación química `CHIMERE` vs. `FIUNA cubre_6` se ejecutó **exclusivamente sobre `E01`–`E10` (`desarrollo_completo`, `< 2020-05-01T00:00:00Z`)**, con aserción verificada (`96.423` horas-estación, `max = 2020-04-30 23:00Z`). **`E11`–`E15` (`prueba_principal`) permanecen sellados** respecto de FIUNA `PM₂,₅`. El diagnóstico interno de procesos (`_fem`, `_out` 3D e `IBC`) incluye `E13` únicamente sobre campos simulados y bordes, sin cruzar con observaciones FIUNA.
- **Correcciones metodológicas consolidadas:** (1) operador horario §4.5.4 (ec. 4.11) estricto, excluyendo los `99` estados terminales sin par consecutivo `t + 1 h`; (2) desfases temporales calculados por desplazamiento de tiempo UTC calendario dentro de cada episodio contiguo; (3) masa y concentración media columnar integradas mediante espesores hidrostáticos reales $\Delta z_k$ (verificados al `1,2 %` contra `hlay` de `end.*.nc`); y (4) emparejamiento horario de MADES en septiembre de 2024 según las marcas declaradas convertidas a UTC. Se retiró la reasignación de offset y la compensación de −5 h. Los valores de la versión anterior se preservan en el commit e02a1cb.

---

## 1. Bloque A — Verificación meteorológica homogénea (`WRF 4.3.3`)

### 1.1. Campaña `2019–2020` (`E01`–`E15`, Asunción WMO 86218 vs. `DINAC/Meteostat` y `PBLH` vs. `ERA5`)

Tabla completa por episodio: [01_wrf_meteo_E01_E15.tsv](tablas/01_wrf_meteo_E01_E15.tsv). Figura: [fig01_wrf_meteo_E01_E15_y_202409.pdf](figuras/fig01_wrf_meteo_E01_E15_y_202409.pdf).

| Subconjunto (deduplicado en `2019-09-12`) | Horas | `T2` sesgo / RMSE / `r` (°C) | `MSLP` sesgo / RMSE / `r` (hPa) | `WSPD` sesgo / RMSE / `r` (m s⁻¹) | `WDIR` MAE rot. / raw (°) | `PBLH` vs. `ERA5` sesgo / RMSE / `r` (m) |
|---|---:|---|---|---|---|---|
| **`E01`–`E10` (`desarrollo`)** | 1.992 | +1,51 / 3,15 / 0,932 | −1,51 / 2,05 / 0,964 | +0,64 / 2,05 / 0,579 | 34,0 / 33,8 | +315,6 / 721,5 / 0,747 |
| **`E11`–`E15` (`prueba`)** | 1.464 | +1,07 / 3,02 / 0,932 | −1,75 / 2,15 / 0,971 | +0,45 / 1,79 / 0,744 | 32,0 / 31,8 | +382,1 / 785,4 / 0,759 |
| **`TOTAL E01–E15`** | **3.456** | **+1,32 / 3,10 / 0,932** | **−1,61 / 2,09 / 0,967** | **+0,56 / 1,94 / 0,659** | **33,1 / 32,9** | **+343,8 / 749,3 / 0,749** |

- WRF reproduce con elevada fidelidad la evolución sinóptica de temperatura (`r = 0,932`) y presión (`r = 0,967`), con comportamiento homogéneo entre `E01`–`E10` y `E11`–`E15`.
- Presenta un sesgo cálido moderado (`+1,32 °C`), mayor rapidez del viento a `10 m` (`+0,56 m s⁻¹`) y una altura de capa límite (`PBLH`) sistemáticamente superior a `ERA5` (`+343,8 m`, comparación diagnóstica inter-modelo). Esta combinación resulta compatible con una mayor dilución vertical y horizontal en superficie, aunque su contribución cuantitativa al sesgo de `PM₂,₅` no puede aislarse sin experimentos de sensibilidad controlados.

### 1.2. Campaña separada `septiembre de 2024`: correcciones `PSFC → MSLP` y rotación geográfica

Tabla completa: [02_wrf_meteo_202409_correcciones.tsv](tablas/02_wrf_meteo_202409_correcciones.tsv).

| Sitio (`2024-09`) | Variable | `n` | Sesgo | MAE | RMSE | `r` | Diagnóstico |
|---|---|---:|---:|---:|---:|---:|---|
| Asunción (`WMO 86218`) | `Presión PSFC` (ARGENCON orig.) | 720 | **−11,39** | 11,39 | **11,55** | 0,945 | Diferencia artificial por comparar `PSFC` (`HGT=83,8 m`) con `MSLP` |
| Asunción (`WMO 86218`) | **`Presión MSLP` (corregida)** | 720 | **−1,86** | 2,00 | **2,73** | 0,944 | Elimina `9,53 hPa` de error por referencia altimétrica; consistente con `2019–2020` |
| Asunción (`WMO 86218`) | `T2` (°C) | 720 | +3,49 | 4,03 | 5,11 | 0,897 | Sesgo cálido acentuado durante el episodio seco |
| Asunción (`WMO 86218`) | `WSPD 10 m` (m s⁻¹) | 720 | +0,99 | 1,75 | 2,19 | 0,570 | Mayor rapidez simulada (en MADES est. 2–7 con UTC declarado: +0,77 a +3,67 m s⁻¹, r = 0,275–0,549, MAE angular 36,5–87,1°) |
| Asunción (`WMO 86218`) | `WDIR` sin rotar vs. rotada (°) | 637 | — | **37,68 vs. 37,85** | — | — | Ángulo Lambert `α = 0,378°` → impacto despreciable (`< 0,2°`) en Asunción |
| Asunción (`WMO 86218`) | `PBLH` vs. `ERA5 BLH` (m) | 720 | **+660,7** | 720,1 | 1.210,3 | 0,612 | Diferencia positiva inter-modelo cercana al doble del bienio `2019–2020` |

---

## 2. Bloque B1 — Evaluación `CHIMERE` vs. `FIUNA cubre_6` en `E01`–`E10` (`desarrollo_completo`)

Tablas: [03_chimere_fiuna_E01_E10_resumen.tsv](tablas/03_chimere_fiuna_E01_E10_resumen.tsv), [04_chimere_fiuna_estaciones_intracelda_E01_E10.tsv](tablas/04_chimere_fiuna_estaciones_intracelda_E01_E10.tsv). Figura: [fig02_chimere_pm25_E01_E10_y_202409.pdf](figuras/fig02_chimere_pm25_E01_E10_y_202409.pdf).

| Grupo (`E01`–`E10`, deduplicado) | Modo | `n` | Obs. media (P90) | Mod. media (P90) | Sesgo | MAE | RMSE | `r` (`r_col`) | `ρ` (`ρ_col`) | `M_col` (mg m⁻²) | `lag_opt` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`nucleo_urbano_9`** | Sin 24 h inic. | 1.776 | 9,22 (18,75) | 8,61 (14,27) | −0,60 | 4,80 | 8,11 | 0,391 (0,242) | **0,508 (0,324)** | 33,73 | 0 h |
| **`nucleo_urbano_9`** | Ventana compl. | 1.983 | 9,01 (18,15) | 8,46 (13,94) | −0,55 | 4,72 | 7,91 | 0,385 (0,250) | 0,496 (0,342) | 31,63 | 0 h |
| **`Cerrito` (Est. 11)** | Sin 24 h inic. | 1.776 | 14,59 (29,42) | 6,16 (10,63) | −8,43 | 10,26 | 23,53 | 0,149 (0,110) | **0,485 (0,349)** | 33,08 | −2 h |

- **Magnitud, fase y sensibilidad:** la exclusión de las primeras `24 h` apenas modifica el desempeño global. En `nucleo_urbano_9`, el sesgo medio es moderado (`−0,60 µg m⁻³`), pero CHIMERE comprime la cola superior (`P90`: `14,27` vs. `18,75 µg m⁻³`), con episodios de concordancia moderada a alta (`E01`: `r=0,737`; `E06`: `r=0,552`; `E10`: `r=0,580`; `E03`: `ρ=0,599`) frente a otros de baja concordancia lineal horaria (`E02`: `r=0,057`). En `Cerrito` (`Est. 11`), la subestimación de picos rurales intensos produce un sesgo marcado (`−8,43 µg m⁻³`), aunque conserva concordancia ordinal (`ρ = 0,485`). El desfase horario óptimo en `nucleo_urbano_9` (calculado estrictamente sobre desplazamientos UTC calendario dentro de episodios contiguos) es `0 h`.
- **Error de representatividad intra-celda (`9 km`):** **cinco estaciones urbanas FIUNA (`2, 4, 5, 6, 7`) comparten la misma celda CHIMERE `(77, 119)`**, recibiendo idéntica serie simulada (`media = 8,61 µg m⁻³`), mientras sus observaciones simultáneas presentan un **rango horario mediano de `5,62 µg m⁻³` (`P90 = 20,34 µg m⁻³`, `std` mediana `2,30 µg m⁻³`)** y medias entre `7,80` (`Est. 7`) y `13,74 µg m⁻³` (`Est. 6`). En `fig02(b)`, `Est. 1*` (`Campus UNA`) se señala aparte por su asimetría temporal (solo `E08` parcial, `E09` y `E10`, `n = 597 h`, frente a `n = 1.776 h` en `Est. 2`–`Est. 11`).
- **Superficie frente a masa columnar verdadera (`M_col`):** al integrar correctamente la columna mediante espesores hidrostáticos $\Delta z_k$, la correlación entre masa columnar total y `PM₂,₅` superficial observada resulta claramente inferior a la de la capa superficial (`ρ_col = 0,324` vs. `0,508` en `nucleo_urbano_9`; `0,349` vs. `0,485` en `Cerrito`), reflejando el desacoplamiento vertical entre aerosoles en superficie y carga troposférica en altura.

---

## 3. Bloque B2 — Evaluación separada `septiembre de 2024` (`CHIMERE` vs. `MADES` y `TROPOMI`)

Los pares por estación y ambas ventanas constan en la [tabla 05](tablas/05_chimere_202409_mades_pm25.tsv). La [tabla 08](tablas/08_pm25_cobertura_utc_202409.tsv) distingue cobertura de observaciones, horas con salida de modelo recuperada y pares válidos. Se conservó el operador espacial y la marca UTC de las concentraciones modeladas archivadas. La evaluación toma su intersección con los nuevos agregados de las observaciones. Las fechas efectivas llegan al 22 de septiembre en esa intersección. El mes completo de observaciones no equivale a un mes completo de pares.

En estaciones 2–7, el script 05 lee el índice tipado de los Parquet como zona explícita, convierte su representación a UTC y agrega en intervalos izquierdos. Los valores observados del CSV previo coinciden con el agregado así calculado una hora antes de la marca de ese CSV. El cotejo abarcó sus 2.230 pares de estas seis estaciones. Esa diferencia verifica la procedencia de los valores y no se aplica como corrección del nuevo producto. En la estación 1, el libro horario carece de offset. Por decisión del autor, sus marcas se mantienen como hora civil de Paraguay (America/Asuncion, UTC−4 en septiembre de 2024), asignación que reproduce sus 122 pares previos. La validación del reloj físico queda abierta.

| Ventana y ámbito | Cobertura UTC (mes-día) | Horas | Media obs. (P90) | Media mod. (P90) | Sesgo | MAE | RMSE | Pearson | Spearman |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Soporte completo · Asunción y Central | 09-01 04:00 a 09-22 05:00 | 406 | 32,09 (70,25) | 14,22 (26,53) | −17,87 | 21,19 | 30,78 | 0,409 | 0,658 |
| Soporte completo · Ciudad del Este y Hernandarias | 09-01 04:00 a 09-22 05:00 | 406 | 27,18 (58,24) | 9,70 (17,15) | −17,48 | 19,05 | 27,01 | 0,465 | 0,750 |
| 1–16 de septiembre · Asunción y Central | 09-01 04:00 a 09-16 23:00 | 299 | 37,08 (74,89) | 16,57 (29,80) | −20,51 | 24,74 | 34,35 | 0,384 | 0,709 |
| 1–16 de septiembre · Ciudad del Este y Hernandarias | 09-01 04:00 a 09-16 23:00 | 299 | 34,19 (61,32) | 11,16 (19,12) | −23,02 | 24,42 | 31,26 | 0,402 | 0,740 |

Con 406 horas por polo, CHIMERE mantiene la secuencia relativa de una parte sustancial de la variabilidad. Spearman es 0,658 en Asunción y Central y 0,750 en Alto Paraná, frente a 0,735 y 0,738 en la evaluación compensada. Las medias simuladas son entre 56 y 64 % menores que las observadas. La subestimación de magnitud persiste. Las explicaciones físicas planteadas requieren evidencia adicional para atribuir la contribución de bordes, inyección, mezcla, viento y representatividad espacial. La comparación TROPOMI conserva su soporte y operador.

Los [pares PM₂,₅](productos/202409/pm25_pares), el [producto observado horario](productos/202409/mades_pm25_observado_horario_202409.csv) y los [pares de viento](productos/202409/viento_pares) son los productos vigentes de esta revisión. Se incluyen la [figura diagnóstica regional](figuras/fig02_chimere_pm25_E01_E10_y_202409.pdf) y la [figura regional para la ventana ARGENCON](figuras/fig07_pm25_regional_timeseries_combined.pdf). Las exportaciones originales ARGENCON permanecen como registro histórico.

### Mínimo de registros por hora en MADES

La estación 1 entrega PM₂,₅ horario y no se filtra. Las estaciones 2–7 registran PM₂,₅ y viento cada cinco minutos, y se exigen al menos seis registros por hora (en viento, pares simultáneos de rapidez y dirección). La [tabla 09](tablas/09_mades_minimo_registros_202409.tsv) compara mínimos de 1 (sin filtro), 6 y 9.

| Estación | Pares PM₂,₅: 1 / 6 / 9 | Horas de viento: 1 / 6 / 9 |
|---|---:|---:|
| 1 | 122 / 122 / 122 | sin viento |
| 2 | 205 / 205 / 204 | 225 / 224 / 223 |
| 3 | 391 / 391 / 391 | 435 / 396 / 395 |
| 4 | 407 / 406 / 406 | 507 / 506 / 506 |
| 5 | 407 / 406 / 406 | 470 / 470 / 470 |
| 6 | 407 / 406 / 406 | 472 / 471 / 471 |
| 7 | 407 / 406 / 406 | 507 / 506 / 506 |

El mínimo de seis retira de PM₂,₅ la hora del 22 de septiembre a las 06:00 UTC, con cinco registros, en las estaciones 4–7. Las métricas regionales cambian como máximo 0,04 µg m⁻³ en medias, sesgo, MAE y RMSE de la ventana 1–22; la subventana 1–16 no cambia. Con nueve, las métricas regionales son iguales a la precisión informada. En viento, la mayor pérdida con seis ocurre en la estación 3 (39 de 435 horas, 9 %): su correlación pasa de 0,428 a 0,404, el MAE de 1,77 a 1,81 m s⁻¹ y el error angular de 44,3° a 43,8°. Pasar de seis a nueve modifica menos de 0,01 m s⁻¹, 0,002 en r y 0,1° de error angular.

**Particularidad de la estación 3.** Sus doce valores de viento entre `h:05` y `h+1:00` son idénticos en el 97 % de los bloques completos, por lo que se comporta como un valor horario repetido y fechado al final del intervalo. Las 39 horas excluidas contienen solo la marca en punto. La agregación vigente, en `[h:00, h+1:00)`, combina una marca del bloque anterior con once del siguiente. Agrupar en `(h:00, h+1:00]` da r = 0,405 y MAE = 1,81 m s⁻¹, frente a 0,404 y 1,81; no se cambió la agregación.

---

## 4. Diagnóstico físico vertical (`_fem`, `_out` 3D) y condiciones químicas de borde (`IBC`)

Tablas completas: [06_chimere_vertical_inyeccion_y_columna.tsv](tablas/06_chimere_vertical_inyeccion_y_columna.tsv), [07_chimere_bordes_quimicos_ibc.tsv](tablas/07_chimere_bordes_quimicos_ibc.tsv). Figura: [fig03_chimere_vertical_y_bordes.pdf](figuras/fig03_chimere_vertical_y_bordes.pdf). Analizado sobre `E01`–`E10` (`desarrollo`) y `E13` (campos internos, sin observaciones FIUNA).

| Episodio (muestra representativa) | `_fem` `0–450 m` (%) | `_fem` `>1.200 m` (%) | `_fem` `z_inj` media (m) | GFAS `mami` (m) | `_out` `M_col` (mg m⁻²) | `_out` `C₁/C_col` (med.) | `_out` masa en PBLH (%) | `_out` masa `>1,2 km` (%) | `CO` borde N (ppb, `std` diaria) | `BC+OC` fino N (µg m⁻³ ref.) | Emisión GFAS externa (%) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`E01`** (jul. 2019) | 77,6 | 1,2 | 309,0 | 1.450,7 | 14,67 | 3,15 | 22,1 | 73,6 | 185,5 (0,00) | 0,55 | 51,8 |
| **`E03`** (sep. 2019) | 59,9 | 9,0 | 498,5 | 1.895,4 | 60,16 | 2,40 | 33,7 | 73,4 | 384,2 (0,00) | 1,35 | 46,6 |
| **`E04`** (sep. 2019) | 61,7 | 9,6 | 497,0 | 2.293,3 | 36,91 | 2,76 | 19,1 | 76,2 | 384,2 (0,00) | 1,35 | 55,3 |
| **`E08`** (dic.–ene.) | 71,7 | 2,3 | 353,8 | 1.403,8 | 15,03 | 4,02 | 20,2 | 74,8 | 138,8 (3,94) | 0,31 | 27,0 |
| **`E10`** (mar. 2020) | 65,9 | 5,6 | 422,3 | 1.789,8 | 41,65 | 1,94 | 19,6 | 80,9 | 120,1 (0,00) | 0,29 | 13,6 |
| **`E13`** (sep.–oct. 2020, sin FIUNA) | 61,9 | 9,4 | 495,7 | 1.769,1 | 48,59 | 2,18 | 21,9 | 76,3 | 365,2 (50,50) | 1,26 | 48,4 |

- **Perfil vertical de inyección `_fem` frente a `mami`/`apt` de GFAS:** en todos los episodios evaluados, CHIMERE distribuye el **`59,9–77,6 %`** de la emisión fina de incendios (`OCAR_fin + BCAR_fin + PPM_fin`) por debajo de `450 m AGL` (`3,1–4,1 %` en la capa superficial `0–18 m`, `21,2–31,1 %` entre `450` y `1.200 m`, `1,2–9,5 %` entre `1.200` y `2.900 m` y `≤ 0,2 %` por encima de `2.900 m`). La altura media ponderada por flujo en `_fem` (`309–499 m AGL`) es marcadamente inferior a la altura `mami` ponderada por masa de GFAS (`1.404–2.293 m`, calculada sobre el `29,6 %` de celdas con altura definida), lo que documenta una fuerte diferencia entre la inyección efectiva implementada en el modelo y los topes de pluma diagnósticos de GFAS.
- **Estructura vertical de `PM₂,₅` en `_out` (`15` niveles, Asunción):** la capa superficial (`0–18 m`) representa únicamente el **`0,46–0,85 %`** de la masa columnar total (`12,95–60,16 mg m⁻²`), y la capa límite simulada (`pblh` media `857–1.463 m`) concentra el **`19,1–33,7 %`**, mientras que el **`66,7–80,9 %`** de la masa columnar reside por encima de `1.200 m AGL` (nótese que ambas fracciones en `fig03(b)` no son mutuamente excluyentes: se solapan en las horas con `pblh > 1.200 m`, pudiendo sumar `>100 %`). La razón mediana superficie/media columnar (`C₁ / C_col`) varía entre `1,94` (`E10`) y `4,14` (`E07`), documentando variaciones sustanciales del reparto vertical simulado entre episodios.
- **Condiciones químicas de borde (`IBC`, `LMDz4-INCA3`):** la desviación estándar diaria intra-mes de `CO` en el borde norte es **exactamente `0,00 ppb`** en todos los episodios contenidos en un solo mes (`E01`, `E02`, `E03`, `E04`, `E07`, `E09`, `E10`), variando únicamente al cruzar un cambio de mes calendario (`E05`, `E06`, `E08`, `E13`). Aunque los bordes incorporan un gradiente estacional norte–sur (`CO_north = 317–384 ppb` frente a `CO_south = 99–110 ppb` en agosto–octubre, con `BC+OC` fino de referencia de `1,05–1,35 µg m⁻³`), su carácter estrictamente climatológico mensual impide representar los pulsos episódicos diarios procedentes de la fracción de emisiones externas al dominio (`46,6–55,3 %` en `E03`, `E04` y `E13`).

---

## 5. Productos consolidados (`EVALUACION_WRF_CHIMERE/`)

- **Scripts:** `scripts/01_evaluar_wrf_meteorologia.py`, `scripts/02_evaluar_chimere_E01_E10_y_202409.py`, `scripts/03_generar_figuras_evaluacion.py`, `scripts/04_diagnostico_vertical_y_bordes_chimere.py`, `scripts/05_regenerar_pm25_mades_202409.py`, `scripts/06_sensibilidad_minimo_mades_202409.py`.
- **Tablas (9 `.tsv`):** `01_wrf_meteo_E01_E15.tsv`, `02_wrf_meteo_202409_correcciones.tsv`, `03_chimere_fiuna_E01_E10_resumen.tsv`, `04_chimere_fiuna_estaciones_intracelda_E01_E10.tsv`, `05_chimere_202409_mades_pm25.tsv`, `06_chimere_vertical_inyeccion_y_columna.tsv`, `07_chimere_bordes_quimicos_ibc.tsv`, `08_pm25_cobertura_utc_202409.tsv`, `09_mades_minimo_registros_202409.tsv`.
- **Figuras (PDF + PNG 300 dpi):** `fig01_wrf_meteo_E01_E15_y_202409.*`, `fig02_chimere_pm25_E01_E10_y_202409.*`, `fig03_chimere_vertical_y_bordes.*`.
- **Integridad:** `SHA256SUMS.txt`.


## Reproducción exclusiva de septiembre de 2024

Ejecutar con el entorno local env_asu el script 05, los scripts 01 y 02 con la opción `--only-202409` y el script 03 con `--only-fig02`. El script 06 reproduce la comparación de mínimos. Esta secuencia evita acceder a FIUNA reservado y deja intactos los productos de los episodios de 2019–2020. La opción del script 03 genera también la figura para la ventana ARGENCON a partir de las series regionales de este expediente, con brechas abiertas.

El nuevo viento MADES–WRF comprende 224–506 pares horarios por estación, con sesgos de rapidez entre +0,77 y +3,67 m s⁻¹ y MAE angular entre 36,49° y 87,11° en horas sin calma. En el cotejo de procedencia, anterior al filtro y sobre 2.573 pares de viento comunes, la magnitud observada es idéntica a la archivada una hora después. UTC se obtiene del índice original, sin trasladar la columna modelada ni compensar el error con −5 h. Las horas WMO 86218 ajenas a MADES se comprobaron idénticas en la tabla.
