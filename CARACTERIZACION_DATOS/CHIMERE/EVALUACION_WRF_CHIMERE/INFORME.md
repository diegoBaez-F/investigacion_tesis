# Evaluación científica sistemática de las simulaciones WRF–CHIMERE (2019–2020 y septiembre de 2024)

**Fecha:** 25 de diciembre de 2026 | **Host:** `cluster` (lectura directa en `cluster` y `compute-0-0`, sin nuevas adquisiciones ni modificaciones en `~/tesis_maestria`)  
**Alcance y reservas respetadas:**
- Separación estricta entre la campaña **`2019–2020`** (`E01`–`E15`) y el caso extremo independiente **`septiembre de 2024`**.
- **Sello experimental FIUNA (Partición 2A) respetado íntegramente:** la evaluación química `CHIMERE` vs. `FIUNA cubre_6` se ejecutó **exclusivamente sobre `E01`–`E10` (`desarrollo_completo`, `< 2020-05-01T00:00:00Z`)**, con aserción verificada (`96.423` horas-estación, `max = 2020-04-30 23:00Z`). **`E11`–`E15` (`prueba_principal`) permanecen sellados** respecto de FIUNA `PM₂,₅`.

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
- Presenta un sesgo cálido moderado (`+1,32 °C`), sobreestimación de rapidez del viento a `10 m` (`+0,56 m s⁻¹`) y una **capa límite (`PBLH`) sistemáticamente más profunda que `ERA5`** (`+343,8 m`), combinación físicamente compatible con dilución excesiva de aerosoles en superficie.

### 1.2. Campaña separada `septiembre de 2024`: correcciones `PSFC → MSLP` y rotación geográfica

Tabla completa: [02_wrf_meteo_202409_correcciones.tsv](tablas/02_wrf_meteo_202409_correcciones.tsv).

| Sitio (`2024-09`) | Variable | `n` | Sesgo | MAE | RMSE | `r` | Diagnóstico |
|---|---|---:|---:|---:|---:|---:|---|
| Asunción (`WMO 86218`) | `Presión PSFC` (ARGENCON orig.) | 720 | **−11,39** | 11,39 | **11,55** | 0,945 | Error artificial por comparar `PSFC` (`HGT=83,8 m`) con `MSLP` |
| Asunción (`WMO 86218`) | **`Presión MSLP` (corregida)** | 720 | **−1,86** | 2,00 | **2,73** | 0,944 | Elimina `9,53 hPa` de sesgo artificial; consistente con `2019–2020` |
| Asunción (`WMO 86218`) | `T2` (°C) | 720 | +3,49 | 4,03 | 5,11 | 0,897 | Sesgo cálido acentuado durante el episodio extremo seco |
| Asunción (`WMO 86218`) | `WSPD 10 m` (m s⁻¹) | 720 | +0,99 | 1,75 | 2,19 | 0,570 | Sobreestimación de ventilación (en MADES est. 2–7: `+0,75` a `+3,67 m s⁻¹`) |
| Asunción (`WMO 86218`) | `WDIR` sin rotar vs. rotada (°) | 637 | — | **37,68 vs. 37,85** | — | — | Ángulo Lambert `α = 0,378°` → impacto despreciable (`< 0,2°`) en Asunción |
| Asunción (`WMO 86218`) | `PBLH` vs. `ERA5 BLH` (m) | 720 | **+660,7** | 720,1 | 1.210,3 | 0,612 | Sesgo positivo casi doble del bienio `2019–2020` |

---

## 2. Bloque B1 — Evaluación `CHIMERE` vs. `FIUNA cubre_6` en `E01`–`E10` (`desarrollo_completo`)

Tablas: [03_chimere_fiuna_E01_E10_resumen.tsv](tablas/03_chimere_fiuna_E01_E10_resumen.tsv), [04_chimere_fiuna_estaciones_intracelda_E01_E10.tsv](tablas/04_chimere_fiuna_estaciones_intracelda_E01_E10.tsv). Figura: [fig02_chimere_pm25_E01_E10_y_202409.pdf](figuras/fig02_chimere_pm25_E01_E10_y_202409.pdf).

| Grupo (`E01`–`E10`, deduplicado) | Modo | `n` | Obs. media (P90) | Mod. media (P90) | Sesgo | MAE | RMSE | `r` (`r_col`) | `ρ` (`ρ_col`) | `lag_opt` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`nucleo_urbano_9`** | Sin 24 h inic. | 1.776 | 9,22 (18,75) | 8,61 (14,27) | −0,60 | 4,80 | 8,11 | 0,391 (0,336) | **0,508 (0,480)** | 0 h |
| **`nucleo_urbano_9`** | Ventana compl. | 1.983 | 9,01 (18,15) | 8,46 (13,94) | −0,55 | 4,72 | 7,91 | 0,385 (0,337) | 0,496 (0,479) | 0 h |
| **`Cerrito` (Est. 11)** | Sin 24 h inic. | 1.776 | 14,59 (29,42) | 6,16 (10,63) | −8,43 | 10,26 | 23,53 | 0,149 (0,142) | **0,485 (0,475)** | −2 h |

- **Magnitud, fase y sensibilidad:** excluir las primeras `24 h` apenas cambia el desempeño global. En `nucleo_urbano_9`, el sesgo medio es pequeño (`−0,60 µg m⁻³`), pero CHIMERE **comprime los extremos (`P90`: `14,27` vs. `18,75 µg m⁻³`)** y presenta episodios con buena concordancia (`E01`: `r=0,737`; `E06`: `r=0,552`; `E10`: `r=0,580`; `E03`: `ρ=0,599`) frente a otros de baja concordancia horaria (`E02`: `r=0,057`, donde HYSPLIT §5.2 mostró `92,1 %` de subsidencia). En `Cerrito`, la subestimación de picos rurales intensos produce un sesgo fuerte (`−8,43 µg m⁻³`) aun conservando concordancia ordinal (`ρ = 0,485`).
- **Error de representatividad intra-celda (`9 km`):** **cinco estaciones urbanas FIUNA (`2, 4, 5, 6, 7`) comparten la misma celda CHIMERE `(77, 119)`**, recibiendo exactamente la misma serie simulada (`media = 8,61 µg m⁻³`), mientras sus observaciones simultáneas divergen con un **rango horario mediano de `5,62 µg m⁻³` (`P90 = 20,34 µg m⁻³`, `std` mediana `2,30 µg m⁻³`)** y medias que varían entre `7,80` (`Est. 7`) y `13,74 µg m⁻³` (`Est. 6`).
- **Señal vertical (superficie vs. columna 15 niveles):** la concentración media ponderada por masa de aire en los `15` niveles (`PM25_col`) mantiene una concordancia ordinal casi idéntica a la superficie (`ρ_col = 0,480` vs. `0,508` en `nucleo_urbano_9`; `0,475` vs. `0,485` en `Cerrito`), evidenciando que la columna simulada retiene información sinóptica útil para Eje III.

---

## 3. Bloque B2 — Evaluación separada `septiembre de 2024` (`CHIMERE` vs. `MADES` y `TROPOMI`)

Tabla: [05_chimere_202409_mades_pm25.tsv](tablas/05_chimere_202409_mades_pm25.tsv).

| Ámbito (`2024-09-01..22`, `408 h` válidas) | `n` | Obs. media (P90) | Mod. media (P90) | Sesgo | MAE | RMSE | `r` | `ρ` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Región Asunción/Central (est. 1–4)** | 408 | 32,14 (71,30) | 14,22 (26,48) | **−17,92** | 21,28 | 30,78 | 0,408 | **0,647** |
| **Región CDE/Hernandarias (est. 5–7)** | 408 | 27,21 (58,22) | 9,68 (17,14) | **−17,53** | 19,05 | 26,86 | 0,482 | **0,756** |
| Rango por estación individual (est. 1–7) | 122–408 | 16,63–52,91 | 7,21–14,57 | −9,41 a −38,44 | 9,93–40,45 | 15,36–51,61 | 0,204–0,532 | 0,231–0,748 |

- **Interpretación física integrada:** en el evento extremo de septiembre de 2024, CHIMERE captura con alta fidelidad la secuencia temporal de las oleadas de humo (`ρ = 0,647` en A/C y `0,756` en CDE/Her.), pero subestima la magnitud en un `56–64 %` (`−17,9` y `−17,5 µg m⁻³`). Esta subestimación coincide coherentemente con tres factores independientes ya cuantificados: (1) el `56,8 %` de las emisiones regionales de `PM₂,₅` ocurrió fuera del dominio Lambert (§5.1); (2) WRF sobreestima `PBLH` en `+660,7 m` y el viento en `+0,99` a `+3,67 m s⁻¹` (exceso de dilución); y (3) la evaluación multiorbital `TROPOMI NO₂/CO` (`28` días, ARGENCON 2026) confirma la concordancia espacial de la pluma regional en columna bajo las reservas del operador AK.
- **Cobertura pasiva MADES `2024-09`:** en `tesis/data/mades/` existen parquets anuales `pm25_2024.parquet` para estaciones `2, 3, 5, 6, 7` (estación `1` sin parquet 2024); las series pareadas actuales cubren `408 h` válidas entre el `1` y el `22` de septiembre (con brechas instrumentales) y la eventual extensión al mes completo queda condicionada al cierre de la caracterización MADES.

---

## 4. Productos generados (`EVALUACION_WRF_CHIMERE/`)

- **Scripts:** `scripts/01_evaluar_wrf_meteorologia.py`, `scripts/02_evaluar_chimere_E01_E10_y_202409.py`, `scripts/03_generar_figuras_evaluacion.py`.
- **Tablas:** `tablas/01_wrf_meteo_E01_E15.tsv`, `tablas/02_wrf_meteo_202409_correcciones.tsv`, `tablas/03_chimere_fiuna_E01_E10_resumen.tsv`, `tablas/04_chimere_fiuna_estaciones_intracelda_E01_E10.tsv`, `tablas/05_chimere_202409_mades_pm25.tsv`.
- **Figuras (PDF + PNG 300 dpi):** `figuras/fig01_wrf_meteo_E01_E15_y_202409.*`, `figuras/fig02_chimere_pm25_E01_E10_y_202409.*`.
- **Integridad:** `SHA256SUMS.txt`.
