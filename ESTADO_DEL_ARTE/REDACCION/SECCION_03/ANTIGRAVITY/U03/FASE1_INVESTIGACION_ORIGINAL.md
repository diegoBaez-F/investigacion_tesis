# Fase 1 — Investigación bibliográfica independiente de las publicaciones originales (U03)

**Estado de independencia:** Documento fijado por escrito a partir del estudio íntegro —textual, visual y de inspección estática de código público— de Carlés et al. (2023, CLEI), Carlés et al. (2024, AMARU), el registro del TFG en FIUNA y los repositorios de `ProyectoRespira`, **antes** de consultar `capitulos/03_estado_del_arte.tex`, `bibliografia/referencias.bib` o `notas/segunda_revision_personal_estado_del_arte.md` (commit `ad51a1ceded6776c76a79aa72ae56f841af332af`), y sin consultar `CODEX/U03` ni registros posteriores.

---

## 0. Identidad bibliográfica, huellas, registros institucionales y alcance

### 0.1. CLEI 2023
- **Referencia verificada (PDF + Crossref DOI `10.1109/CLEI60451.2023.10346175`):** Fernanda Carlés, Carolina Recalde, Carlos Sauer, Luis Bernal y Diego Stalder (2023). *Air Quality Time Series Forecasting Using Machine Learning Algorithms*. *2023 XLIX Latin American Computer Conference (CLEI)*, La Paz, Bolivia (16–20 oct. 2023), pp. 1–9, IEEE. ISBN/copyright pie p. 1: `979-8-3503-1887-6/23$31.00 © 2023 IEEE`.
- **Ejemplar local:** `/home/dbaez/biblioteca_tesis/inteligencia_artificial/08_evaluacion_y_calidad_aire/Carles2023_CLEI.pdf` (9 págs. PDF sin numeración impresa; `1,290,695` bytes; `pdfTeX-1.40.24`, `CreationDate: Tue Jan 21 08:38:56 2025 -03` — compilación/descarga posterior con exactamente 9 págs. coincidentes con `page: 1-9` en Crossref).
- **SHA-256 verificado:** `c37fa8c9f1da9c82dbf87db4148f541fa5ed2c574b82679134b1a28bfdede181` (**coincidencia exacta**).
- **Reseña institucional TFG (`https://www.ing.una.py/FIUNA3/?p=59169`, publicada `23/11/2023`):** confirma que María Fernanda Carlés Galeano defendió el `22/11/2023` su Trabajo Final de Grado de Ingeniería Mecatrónica (FIUNA) titulado *«Ampliación de capacidades de monitoreo y alerta de la red de estaciones de calidad del aire del Laboratorio de Mecánica y Energía – FIUNA»*, con idéntico diseño experimental (18 meses, 10 estaciones, SVR vs. XGBoost, MAE `2.774`, `4.643` y `7.819` en 6, 12 y 24 h).

### 0.2. AMARU 2024
- **Referencia verificada (póster local + búsqueda web Indico):** Fernanda Carlés, Diego Stalder, Alvaro Machuca, Soledad Benítez, Carolina Recalde y Luis Bernal (2024). *Enhancing Air Quality Prediction and Public Awareness in Asunción*. Facultad de Ingeniería, Universidad Nacional de Asunción (logotipos institucionales visibles: CYTED, AMARU, Girls Code, Mozilla, FIUNA, UNA, FP-UNA; apoyo de Girls Code y Mozilla Foundation bajo el proyecto *«AI-Driven Air Quality Forecasting for Asunción, Paraguay»*, y CONACYT para la red FIUNA).
- **Ejemplar local:** `/home/dbaez/biblioteca_tesis/inteligencia_artificial/08_evaluacion_y_calidad_aire/Carles2024_AMARU.pdf` (1 pág. PDF, `2593.98 × 3401.57 pts`, `1,555,194` bytes; `XeTeX output 2025.04.30:1650`, `xdvipdfmx (20240305)`, `CreationDate: Wed Apr 30 13:50:26 2025 -03`).
- **SHA-256 verificado:** `a7deb5e2c8738ef2ede9489ef8e053c62512d82af1d9903125048de21132d802` (**coincidencia exacta**).
- **Cotejo con Indico UNA (`https://indico.una.py/event/11/contributions/137/` y PDF adjunto):**
  - La ficha HTML `https://indico.una.py/event/11/contributions/137/` no pudo descargarse directamente por error TLS (`curl (60): SSL certificate problem: certificate has expired`; limitación de acceso registrada); sus metadatos esenciales (título, 6 autores y resumen) se confirmaron vía búsqueda web indexada.
  - El PDF adjunto en Indico (`amaru_2024_poster_template_main__Copy_-4.pdf`) sí se descargó (`1,555,196` bytes, `CreationDate: Tue Jan 7 13:25:27 2025 -03`, `XeTeX output 2025.01.07:1625`), arrojando **SHA-256 distinto** (`a16531e84775aa5fa0f820abfc0d1a77c2e340455557962940ea668298648ea1`, diferencia de 2 bytes y marca temporal de compilación), pero **`diff -u` textual idéntico (cero diferencias en texto extraído)**. Por tanto, no hay identidad binaria entre ambos archivos (son dos compilaciones XeTeX del mismo código fuente en enero y abril de 2025), pero sí identidad de contenido textual verificado.
  - **Discrepancia menor de autocita:** en la Referencia `[1]` del póster AMARU 2024, al citar CLEI 2023 se omiten dos coautores (Carlos Sauer y Luis Bernal), figurando solo Carlés, Recalde y Stalder.

### 0.3. Alcance de la lectura y de la inspección estática de código
- Lectura textual completa e inspección visual de todas las páginas, tablas, ecuaciones y figuras de CLEI 2023 (págs. 1–9 PDF: Figs. 1–7, Tablas I–VI, Eqs. 1–10) y AMARU 2024 (pág. 1 PDF en 4 cuadrantes de alta resolución: Figs. 1–3, Tablas 1–2, Eq. 1).
- Inspección estática (sin ejecutar código ni deserializar modelos `.pkl`) de la organización `ProyectoRespira` en GitHub (`respira-webapp`, `data_retriever`, `respira-data`, `.github`), centrada en `data_retriever` en el commit contemporáneo **`b3540bad023b41f984cfe923112ea0a45fb5082b`** (`2024-08-20T01:03:37Z`) y la revisión posterior **`144444f3f4941f635a8c02680560d86d2e67d8a6`** (`2026-01-12T16:49:33Z`).

---

## 1. Objetivos, tareas predictivas y relación entre ambas publicaciones (§4.1)

| Dimensión | CLEI 2023 (`Carles2023_CLEI.pdf`) | AMARU 2024 (`Carles2024_AMARU.pdf`) |
|---|---|---|
| **Problema y motivación** | Ausencia de modelos de pronóstico de calidad del aire a corto plazo en Asunción ante riesgos de salud pública y quemas/tráfico (pp. 1–2). | Mejorar el pronóstico de AQI e implementar una aplicación web abierta de alerta y concientización pública en Asunción (Intro, §1–2). |
| **Objetivo** | Identificar y optimizar modelos de ML (SVR vs. XGBoost) en regresión basada en ventanas para predecir $\text{AQI}_{2.5}$ por estación (pp. 1–2). | Desarrollar modelos generalizados LightGBM con corrección higroscópica, calibración mensual y mayor ingeniería de atributos, integrados en una plataforma web/ETL operativa (§1–2). |
| **Población estudiada** | 10 estaciones urbanas/metropolitanas de la red FIUNA (Estaciones 1–10 en Fig. 1, p. 1; excluye Estación 11 Cerrito). | Red FIUNA en Gran Asunción (10 estaciones según Fig. 1 `Estacion1..Estacion10` y `src/stations_data.json` en `b3540bad`, más Estación patrón Embajada de EE. UU. para calibración y pronóstico general de Gran Asunción). |
| **Variable objetivo y naturaleza de la tarea** | **Regresión continua del subíndice $\text{AQI}_{2.5}$** (calculado desde $\text{PM}_{2.5}$ según EPA [10]), **no** concentración de $\text{PM}_{2.5}$ ni clasificación discreta. | **Regresión continua del subíndice `aqi_2_5`** (Tabla 1: `aqi_2_5 (TARGET)`), **no** concentración de $\text{PM}_{2.5}$ ni clasificación. (Las categorías de salud se derivan del AQI en la interfaz web, Fig. 2). |
| **Horizontes** | **6, 12 y 24 horas** (secuencia multisalida cada 5 min o 30 min, §II.H–III). | **6 y 12 horas** (pronósticos horarios, §2 y Tabla 2). |
| **Modelos y enfoque** | Modelos individuales por estación (**XGBoost** vs. **SVR**), optimizados sobre Estación 4 y extendidos a las 9 restantes. | Modelos **generalizados** (**LightGBM**) capaces de predecir para cualquier estación de la red (§1). |
| **Vínculo entre obras** | Fase inicial (TFG FIUNA 2023 + CLEI 2023). | Evolución explícita de la misma línea (cita CLEI 2023 como `[1]`: *«In an earlier phase of this project... Building on the findings from the previous study...»*), cambiando algoritmo, frecuencia, ventana, conjunto de datos, preprocesamiento (calibración + humedad), variables y alcance (generalizado + aplicación web Proyecto Respira / *Aireacción*). |

---

## 2. Datos observacionales (§4.2)

- **CLEI 2023 (§II.A, Fig. 1 y Tabla I, pp. 1–2):**
  - Red FIUNA (CONACYT `PINV15-658`), **10 estaciones** (Estaciones 1–10 en Fig. 1; sin Cerrito), muestreo nativo cada **5 minutos**. No identifica el modelo del sensor en el texto (remite a Pulfer et al. [5] y Recalde y Bernal [6]).
  - Período: **18 meses** por estación entre **2019 y 2020** (`1,580,842` observaciones totales; ~158.084 observaciones promedio por estación, coherente con 18 meses a 5 min = ~157.680 pasos). Por las fechas visibles en las gráficas del conjunto de prueba (meses 16–18: julio 2020 en Fig. 6 y septiembre 2020 en Figs. 5 y 7), los 18 meses corresponden aproximadamente a **abril 2019 – septiembre/octubre 2020** (inferencia acotada a las gráficas).
  - Variables (Tabla I, p. 2): `Year`, `Month`, `Day`, `Hour`, `Minute`; `PM 1`, `PM 2.5`, `PM 10` (µg/m³), `AQI 2.5`, `AQI 10` (AQI); `Temperature` (°C), `Relative Humidity` (%), `Pressure` (listada como `Pa` en Tabla I, aunque en la red FIUNA los valores están en hPa); `Day of the week` `[0–6]`, `Expected Traffic` `[1–4]`. **Meteorología proveniente de los propios nodos FIUNA** (sin viento).
- **AMARU 2024 (§1–2, Tabla 1 y Fig. 1):**
  - Misma red FIUNA (ahora explícitamente identificada con sensores ópticos **OPC-N2** en la explicación de Eq. 1), complementada con datos horarios de **AirNow** (Embajada de EE. UU. en Asunción como estación patrón para calibración mensual) y **Meteostat** (datos meteorológicos locales: `temperature`, `humidity`, `wind_speed`, `wind_dir`; en el código `b3540bad`, `src/weather_data.json` identifica el **Aeropuerto Silvio Pettirossi**, `-25.2667, -57.6333`).
  - Período declarado en el póster (§2): entrenamiento con datos históricos **desde marzo de 2020** y prueba de **abril de 2023 a abril de 2024** (no se indica número de observaciones ni número exacto de estaciones activas en 2023–2024).
  - Frecuencia: **1 hora** (remuestreo horario desde 5 min).
- **No identidad de los conjuntos:** aunque ambos trabajos parten de la red FIUNA, **no emplean el mismo conjunto de datos**: difieren en período temporal (2019–2020 vs. 2020–2024), fuente meteorológica (sensores FIUNA vs. Meteostat con viento), resolución (5/30 min vs. 1 h) y procesamiento (sin corrección/calibración documentada en CLEI 2023 vs. corrección higroscópica y calibración mensual con AirNow en AMARU 2024).

---

## 3. Preprocesamiento (§4.3)

### 3.1. CLEI 2023
- **Faltantes y atípicos (§II.A, p. 2):** *«Prior to analysis, the data was checked for missing values and obvious outliers. Based on expert consultation, it was determined that no further data cleaning was necessary.»* No se documenta imputación, eliminación de duplicados, calibración ni corrección higroscópica.
- **Remuestreo (§II.C, p. 3):** frecuencias candidatas $f \in \{5, 30, 60\}$ minutos; para contaminación y meteorología se calculó el **promedio** por intervalo (no se detalla cómo se remuestrearon variables categóricas/calendáricas ni AQI).
- **Normalización MinMax (§II.D, p. 3):** afirmación literal: *«A MinMax scaler was implemented to the entire data set, using a range of [0,1] and the following equation: $X_{\text{scaled}} = (X - X_{\min})/(X_{\max} - X_{\min})$, where $X$ is the original value of the data point, and $X_{\min}$ and $X_{\max}$ are the minimum and maximum values of the features in the data set, respectively.»*
  - **Evidencia documental:** el texto declara explícitamente el ajuste del escalador sobre **«the entire data set»** (y se presenta antes de la partición temporal en §II.F, p. 4). No existe código público de CLEI 2023 para inspeccionar llamadas `fit`/`transform`/`fit_transform`, por lo que la evidencia es estrictamente textual (y **no** se infiere ni cuantifica un impacto numérico sobre el desempeño, pues además los árboles de decisión como XGBoost son invariantes a transformaciones monótonas de las covariables, a diferencia de SVR).

### 3.2. AMARU 2024 y cotejo estático con `data_retriever`
- En el póster (§1): se documenta remuestreo a 1 h, corrección higroscópica por humedad (Eq. 1), calibración mensual contra la Embajada de EE. UU. y arquitectura Medallion (*Bronze → Silver → Gold*). **No** se documenta normalización, manejo de faltantes, criterios de atípicos ni orden de ajuste respecto de la partición de entrenamiento/prueba.
- En el código público **`data_retriever` (`b3540bad`, 2024-08-20)** (ETL operativo, **no** script de entrenamiento):
  - `src/transform/utils.py` (ll. 41–51): valida formato de `fecha`/`hora`.
  - `src/features/utils.py` (ll. 88–107): agrega a 1 h con `floor('h')` y `mean().round(2)`.
  - `src/features/utils.py` (ll. 187–204): aplica corrección por humedad regional (Meteostat) y factor de calibración mensual a `pm1`, `pm2_5` y `pm10`.
  - `src/features/aqi.py` (ll. 78–79) y `src/features/stats.py` (ll. 56–57): aplica `.ffill()` antes de calcular medias móviles de 24 h y estadísticos móviles causales.
- En la revisión posterior **`144444f3` (2026-01-12)** (no atribuible directamente a agosto de 2024): se agregan validación física en Silver (`pm > 0`, `800 < pressure < 1200`, `-10 < temp < 80`, `0 <= humidity <= 100`, `transform_fiuna_silver_validation.py` ll. 37–62), remuestreo a 5 min con interpolación lineal hasta `limit=12` (1 h, `transform_fiuna_silver_fill.py` l. 34) y `.bfill().ffill()` en `transform_fiuna_aqi_and_stats.py` (l. 89) y `predict_aqi_6_12_hours.py` (ll. 28–29).

---

## 4. Formulación matemática del problema predictivo (§4.4)

### 4.1. CLEI 2023 (§II.H y Fig. 4, p. 5)
- **Representación explícita (citando Elsayed et al., 2021 [18]):** regresión basada en ventanas para un **modelo multisalida** (*multi-output model*).
- **Examen visual de la Figura 4 (p. 5):**
  - Matriz temporal de entrada de longitud $w$ pasos (`t-w+1, ..., t`): contiene la serie objetivo $y^l_{i,t-w+1}, \dots, y^l_{i,t}$ y las covariables $x^1_{i,t-w+1}, \dots, x^M_{i,t}$.
  - Operador de aplanamiento $\phi : \mathbb{R}^{w \times (L+M)} \to \mathbb{R}^{w+M}$ (para $L = 1$ serie objetivo): **concatena los $w$ valores históricos del objetivo** $(y^l_{i,t-w+1}, \dots, y^l_{i,t})$ **y añade únicamente el vector de covariables del último instante $t$** $(x^1_{i,t}, \dots, x^M_{i,t})$ (*«Last instance covariates»*).
  - **Salida:** secuencia completa del horizonte $(y^l_{i,t+1}, y^l_{i,t+2}, \dots, y^l_{i,t+h})$ (estrategia **multisalida directa** sobre el vector futuro; nótese que ni `SVR` ni `XGBoost` estándar de 2023 sin envoltura específica son inherentemente multisalida —p. ej. `MultiOutputRegressor`— y el artículo no documenta el envoltorio de software usado).
- **Duración física vs. número de posiciones temporales (reconstrucción aritmética):**
  - $w \in \{2, 7, 15\}$ días y $h \in \{6, 12, 24\}$ horas; con $f \in \{5, 30, 60\}$ min:
    - A $f = 5\text{ min}$ (seleccionada para $h=6$ y $12\text{ h}$): $w=2\text{ d} = \mathbf{576}$ pasos; $h=6\text{ h} = \mathbf{72}$ salidas; $h=12\text{ h} = \mathbf{144}$ salidas.
    - A $f = 30\text{ min}$ (seleccionada para XGBoost $h=24\text{ h}$): $w=2\text{ d} = \mathbf{96}$ pasos; $h=24\text{ h} = \mathbf{48}$ salidas.
    - A $f = 60\text{ min}$ (candidata no seleccionada): $w=2\text{ d} = \mathbf{48}$ pasos; $h=6, 12, 24\text{ h} = 6, 12, 24$ salidas.

### 4.2. AMARU 2024 y contraste con código 2026
- El póster (§1) solo declara: *«LightGBM with a more refined 1-day regression window and 1-hour data frequency»* para horizontes horarios de 6 y 12 h, sin formulación matemática ni indicación de estrategia (directa, recursiva o multisalida).
- En el código **posterior** (`144444f3`, 2026-01-12, `predict_aqi_6_12_hours.py` ll. 6–7, 72–87 y `extract_data_for_inference.sql` ll. 52–57): la inferencia usa **`darts.models.LightGBMModel`** sobre una ventana de 24 h (`run_date - 25h` a `run_date - 1h`), invocando `model.predict(output_length, series=target_data, past_covariates=covariates_data)` con `output_length=6` y `12` (secuencia horaria multisalida). Esto documenta la implementación desplegada con modelos fechados `2024-09-26_v0.1.0`, pero **no demuestra** idéntica configuración para el experimento evaluado en el póster de agosto de 2024.

---

## 5. Variables predictoras, selección de atributos y ventanas móviles (§4.5)

### 5.1. CLEI 2023 (§II.A–B, Fig. 3 y Tabla II, pp. 2–3, 6)
- **Correlación de Spearman (Fig. 3, p. 3):** calculada «for all features in the dataset» (no se especifica si se restringió al conjunto de entrenamiento ni a una estación o a las 10 juntas). Valores exactos leídos visualmente: `AQI 2.5` (`1.000`), `AQI 10` (`0.922`), `PM 1` (`0.532`), `PM 2.5` (`0.532`), `PM 10` (`0.485`), `Year` (`-0.231`), `Temperature` (`-0.109`), `Month` (`0.083`), `Pressure` (`0.041`), `Day` (`0.034`), `Expected traffic` (`0.010`), `Day of week` (`0.010`), `Relative humidity` (`0.004`), `Hour` (`-0.003`), `Minute` (`0.000`).
- **Tres conjuntos candidatos (Tabla II, p. 6):**
  - **Set 1 (`all`, 15 variables):** `Year`, `Month`, `Day`, `Hour`, `Minute`, `AQI 2.5`, `AQI 10`, `PM 1`, `PM 2.5`, `PM 10`, `Temperature`, `Relative Humidity`, `Pressure`, `Day of Week`, `Expected Traffic`.
  - **Set 2 (`|r_s| > 0.1`, 7 variables):** `Year`, `AQI 2.5`, `AQI 10`, `PM 1`, `PM 2.5`, `PM 10`, `Temperature`.
  - **Set 3 (`|r_s| > 0.4`, 5 variables):** `AQI 2.5`, `AQI 10`, `PM 1`, `PM 2.5`, `PM 10`.
- **Disponibilidad:** las variables calendáricas y `Expected Traffic` (definida determinísticamente por franja horaria local según [11]) son conocidas anticipadamente; las mediciones de PM, AQI y meteorología FIUNA dependen de adquisición/transmisión (y, según Fig. 4, entran como último instante $t$, sin covariables futuras).

### 5.2. AMARU 2024 (Tabla 1) y código `data_retriever`
- **Tabla 1 del póster (15 variables listadas):**
  - *Pollution:* `pm2_5`, `pm10`, `pm1`, `aqi_2_5 (TARGET)`
  - *Weather:* `temperature`, `humidity`, `wind_speed`, `wind_dir` (Meteostat)
  - *Statistical:* `pm2_5_6h_max`, `pm2_5_6h_skew`, `pm2_5_6h_std`, `aqi_24h_max`, `aqi_24h_std`
  - *Time:* `hour`, `day_of_week`
- **Reconstrucción de ventanas móviles en el código contemporáneo (`b3540bad`, 2024-08-20, `src/features/stats.py` ll. 75–83):**
  - Alineación **causal (hacia atrás / trailing)** a frecuencia horaria (`floor('h')`) tras `.ffill()` en las series base:
    - Ventana de **6 horas** (`rolling(window=6, min_periods=6)`): `pm2_5_avg_6h`, `pm2_5_max_6h`, `pm2_5_skew_6h`, `pm2_5_std_6h`.
    - Ventana de **24 horas** (`rolling(window=24, min_periods=24)`): `aqi_pm2_5_max_24h`, `aqi_pm2_5_skew_24h`, `aqi_pm2_5_std_24h`.
  - En `src/transform/utils.py` (ll. 92–94), `wind_dir` se transforma a componentes cíclicas `wind_dir_cos` y `wind_dir_sin`.
  - En la revisión **posterior** (`144444f3`, 2026-01-12): `transform_fiuna_aqi_and_stats.py` (ll. 75–89) cambia a `min_periods=1` y añade `.bfill().ffill()`, y `extract_data_for_inference.sql` (ll. 9–38) incorpora además **9 variables regionales** (`pm2_5_region_*`, `aqi_region_*`, `level_region_max`), `pressure`, `aqi_pm10` y `aqi_level` (29 columnas de entrada a Darts, distintas del listado de Tabla 1 del póster de 2024).

---

## 6. Modelos y configuraciones experimentales (§4.6)

- **CLEI 2023 (§II.E, §II.I, Tabla II–III, pp. 4–6):**
  - **XGBoost** (`xgboost` Python): hiperparámetros optimizados vía Optuna [19] (búsqueda bayesiana dentro de cada iteración de búsqueda en grilla sobre $w, f, h$ y conjunto de atributos): `max_depth` `[1, 9]`, `learning_rate` `[1e-5, 1.0]` (log-uniforme), `n_estimators` `[1, 500]`, `min_child_weight` `[1, 10]`, `gamma` `[1e-5, 1.0]` (log-uniforme), `subsample` `[0.01, 1.0]` (log-uniforme), `colsample_bytree` `[0.01, 1.0]` (log-uniforme); `lambda` y `alpha` por defecto. Función objetivo teórica citada (Eqs. 1–2), sin precisar la pérdida exacta (`reg:squarederror` u otra) ni número de ensayos de Optuna ni recursos computacionales.
  - **SVR** (`scikit-learn` SVM): kernel `rbf`, `epsilon = 1`, optimizando `gamma` `[1e-8, 1.0]` y `C` `[1e-8, 100]` (ambos log-uniformes).
  - **Configuraciones seleccionadas (Tabla III, p. 6):**
    - XGBoost: $w = 2$ días en todos los horizontes; $h=6$ y $12\text{ h}$ → $f = 5\text{ min}$, **Set 3** (`|r_s| > 0.4`); $h=24\text{ h}$ → $f = 30\text{ min}$, **Set 1** (todas las variables).
    - SVR: $w = 2$ días y $f = 5\text{ min}$ en todos los horizontes; $h=6$ y $12\text{ h}$ → Set 3; $h=24\text{ h}$ → Set 1.
  - **Ajuste por estación:** la arquitectura/configuración ($w, f$, Set) y la familia ganadora (XGBoost) se fijaron sobre una estación piloto (**Estación 4**) y luego se reajustaron los hiperparámetros de XGBoost individualmente para las otras 9 estaciones (§III, pp. 6–7).
- **AMARU 2024 (§1–2):**
  - **LightGBM** [3], ventana de 1 día, frecuencia de 1 hora, **modelos generalizados** para cualquier estación de la red. No documenta función objetivo, hiperparámetros, espacio de búsqueda, librería ni recursos computacionales. (La librería `darts` solo aparece verificada en la revisión posterior de 2026 con modelos `2024-09-26_v0.1.0`).

---

## 7. Particiones temporales y selección de modelos (§4.7)

### 7.1. CLEI 2023 (§II.F, Fig. 2, §III, pp. 3–7)
- **Partición cronológica hold-out (18 meses por estación):**
  - **Entrenamiento (Train):** meses **1 a 12** (12 meses).
  - **Validación (Validation):** meses **13 a 15** (3 meses) — usada para la búsqueda en grilla ($w, f$, Set) + optimización bayesiana (Optuna) de hiperparámetros sobre la estación piloto (**Estación 4**, confirmada por Fig. 5 y coincidencia exacta de Tabla IV con Estación 4 de Tabla VI).
  - **Prueba (Test):** meses **16 a 18** (últimos 3 meses; en las gráficas abarca julio–septiembre de 2020).
- **Papel de la prueba piloto en la selección de modelo (Fig. 2, p. 3; §III, pp. 6–7):**
  - En **Validación** (Tabla III), XGBoost venció en $h=6\text{ h}$ (todas las métricas) y $h=24\text{ h}$ (MAPE y RMSE), pero **SVR venció ligeramente en $h=12\text{ h}$** en MAE (`3.425` vs `3.426`) y MAPE (`16.823%` vs `16.931%`) y en $h=24\text{ h}$ en MAE (`6.219` vs `6.272`).
  - Los seis mejores modelos (3 de XGBoost y 3 de SVR) pasaron a **Prueba** en la Estación 4 (Tabla IV), y **fue tras evaluar en el conjunto de prueba de la Estación 4 que se seleccionó XGBoost como algoritmo ganador para los tres horizontes** (*«After determining XGBoost performed better than SVR in the testing stage for every horizon, the model was selected alongside the best features, w and f for each value of h»*, p. 7; flujo explícito en Fig. 2: `Testing -> Best model for one station -> Hyperparameter tuning (for all stations)`).
- **Validación cruzada temporal de 5 pliegues (`5-fold time series split`, Tabla V, p. 7):** ejecutada solo para los mejores modelos XGBoost (presumiblemente en Estación 4, dada la proximidad de medias a Tabla IV). **No** se documentan los límites de cada pliegue, si se utilizó ventana expansiva o deslizante, si se ejecutó sobre meses 1–15 o 1–18, ni si el escalador MinMax o las ventanas de borde cruzaron fronteras de partición.

### 7.2. AMARU 2024 (§2)
- Solo especifica: *«trained with historical data since March 2020 and tested using data from April 2023 to April 2024»*. No documenta partición de validación separada, procedimiento de selección de hiperparámetros, manejo de fronteras entre entrenamiento y prueba ni validación cruzada.

---

## 8. Resultados y métricas verificadas (§4.8)

### 8.1. CLEI 2023 (Tablas III, IV, V y VI, pp. 6–8)
- **Definiciones (Eqs. 8–10, pp. 4–5):** MAE, MAPE y RMSE en unidades de **AQI** (MAPE en `%`, aunque Eq. 9 omite el factor `× 100`). **No se informa $R^2$.**
- **Estación piloto (Estación 4) — Validación (Tabla III) vs. Prueba (Tabla IV):**
  *(Nota: Tabla IV presenta la errata `h = 4` en lugar de `24` en la columna de XGBoost).*
  - **XGBoost Validación (Tabla III):** $h=6$: MAE `2.189`, MAPE `10.960%`, RMSE `3.147` | $h=12$: MAE `3.426`, MAPE `16.931%`, RMSE `4.739` | $h=24$: MAE `6.272`, MAPE `28.858%`, RMSE `8.526`.
  - **SVR Validación (Tabla III):** $h=6$: MAE `2.213`, MAPE `11.457%`, RMSE `3.687` | $h=12$: MAE `3.425`, MAPE `16.823%`, RMSE `5.393` | $h=24$: MAE `6.219`, MAPE `30.873%`, RMSE `9.267`.
  - **XGBoost Prueba (Tabla IV = Estación 4 en Tabla VI):** $h=6$: MAE `2.497`, MAPE `8.622%`, RMSE `3.719` | $h=12$: MAE `4.381`, MAPE `14.149%`, RMSE `6.291` | $h=24$: MAE `7.645`, MAPE `26.592%`, RMSE `10.002`.
  - **SVR Prueba (Tabla IV):** $h=6$: MAE `3.169`, MAPE `10.644%`, RMSE `5.346` | $h=12$: MAE `5.363`, MAPE `17.861%`, RMSE `8.900` | $h=24$: MAE `8.935`, MAPE `31.865%`, RMSE `12.788`.
  - **Discrepancia verificada entre texto y tablas (p. 7):** el texto afirma *«In the case of XGBoost, the testing results have better metrics in all cases than in the validation stage»*; sin embargo, al cotejar Tablas III y IV, **MAE y RMSE de XGBoost empeoraron en prueba respecto de validación en los tres horizontes** (`2.189→2.497`, `3.426→4.381`, `6.272→7.645` en MAE; `3.147→3.719`, `4.739→6.291`, `8.526→10.002` en RMSE), mejorando únicamente el **MAPE** (`10.960→8.622%`, `16.931→14.149%`, `28.858→26.592%`).
- **Validación cruzada 5-fold TimeSeriesSplit — XGBoost (Tabla V, p. 7):**
  - $h=6$: $\bar{x}$ MAE `2.607` ($\sigma=0.397$), MAPE `10.036%` ($\sigma=1.529$), RMSE `4.364` ($\sigma=1.632$).
  - $h=12$: $\bar{x}$ MAE `4.375` ($\sigma=0.771$), MAPE `15.769%` ($\sigma=1.806$), RMSE `6.722` ($\sigma=1.928$).
  - $h=24$: $\bar{x}$ MAE `7.569` ($\sigma=0.985$), MAPE `26.030%` ($\sigma=2.308$), RMSE `10.552` ($\sigma=2.100$).
- **Evaluación final en prueba de las 10 estaciones — XGBoost (Tabla VI, p. 8):**
  - Promedios verificados aritméticamente como media simple de las 10 estaciones:
    - **6 h:** MAE **`2.774`**, MAPE **`9.047%`**, RMSE **`4.743`** (mejor MAE/RMSE: Estación 9 `1.968`/`3.165`; peor MAE/RMSE: Estación 6 `4.295`/`7.872`; mejor MAPE: Estación 3 `6.439%`; peor MAPE: Estación 9 `14.566%`).
    - **12 h:** MAE **`4.643`**, MAPE **`14.843%`**, RMSE **`7.601`** (Estación 9: MAE `3.389`, RMSE `5.522`, MAPE `21.857%`; Estación 6: MAE `7.373`, RMSE `12.662`; Estación 3: MAPE `10.675%`).
    - **24 h:** MAE **`7.819`**, MAPE **`25.132%`**, RMSE **`11.353`** [cálculo exacto `11.3537`] (Estación 9: MAE `5.757`, RMSE `8.192`, MAPE `36.289%`; Estación 6: MAE `11.381`, RMSE `18.031`; Estación 3: MAPE `16.501%`).
  - **Ceros en Estación 9 y MAPE (Fig. 6, p. 7):** el texto explica el alto MAPE de la Estación 9 por un período de ~24 h en julio de 2020 donde `AQI 2.5` llegó a cero, escribiendo *«leading to the addition of infinity values in the error summation»*. No obstante, la Tabla VI reporta valores **finitos** (`14.566%`, `21.857%`, `36.289%`), lo que indica que el cálculo implementado filtró ceros o aplicó un piso/denominador distinto a la división literal por cero (no documentado).
  - **Episodio extremo en Estación 6 (Fig. 7, p. 8):** en septiembre de 2020 `AQI 2.5` superó `160` durante períodos prolongados, explicando los mayores MAE y RMSE de la red y motivando sugerir datos de incendios forestales.

### 8.2. AMARU 2024 (Tabla 2, Conclusiones e Introducción)
- **Tabla 2 (LightGBM, promedio sobre las estaciones de la red, prueba abr. 2023 – abr. 2024):**
  - **6 horas:** RMSE **`5.17`**, MAPE **`10.51` (%)**, MAE **`3.11`**, $R^2$ **`0.94`** (expresado en Conclusiones como *«$R^2$ scores of 94%»*).
  - **12 horas:** RMSE **`9.33`**, MAPE **`18.07` (%)**, MAE **`5.98`**, $R^2$ **`0.83`** (expresado en Conclusiones como *«83%»*).
- **Incomparabilidad directa entre CLEI 2023 y AMARU 2024:** aunque ambos pronostican `AQI 2.5` a 6 y 12 h, las métricas **no corresponden a un diseño común** (cambian simultáneamente período de prueba [2020 vs. 2023–2024], frecuencia [5 min vs. 1 h], ventana [2 d vs. 1 d], transformación de la variable objetivo [sin calibración/humedad vs. corrección higroscópica + calibración Embajada EE. UU.], modelo por estación vs. generalizado y algoritmo XGBoost vs. LightGBM). Además, ni CLEI 2023 ni AMARU 2024 incluyen una línea base de persistencia o autorregresiva local sobre el mismo conjunto.

---

## 9. Porcentajes de *accuracy* en AMARU 2024 (§4.9)

- **Afirmación literal (Introducción de AMARU 2024):** *«Using this data, we developed machine learning models predicting Air Quality Index levels in Asunción, achieving 91% accuracy for 6-hour forecasts and 86% for 12-hour forecasts.»*
- **Lo que está y no está documentado:**
  - El póster **no define** qué significa *«accuracy»*, ni especifica muestra, algoritmo (XGBoost de fase 1 vs. LightGBM de fase 2), fórmula ni tarea de clasificación.
  - En la sección de Resultados (Tabla 2) se reportan exclusivamente métricas de regresión para LightGBM (`RMSE`, `MAPE`, `MAE`, $R^2$: `10.51%` y `18.07%` de MAPE; `0.94` y `0.83` de $R^2$), y en Conclusiones se expresan los $R^2$ como **`94%` y `83%`**, **no** `91%` y `86%`.
  - No existe ninguna mención a `91%` ni `86%` en el código público de `ProyectoRespira`.
- **Cotejo aritmético (distinguiendo coincidencia numérica de procedencia demostrada):**
  - En **CLEI 2023 Tabla IV (XGBoost, Estación 4)**: $100\% - \text{MAPE}_{6\text{h}} = 100 - 8{,}622 = \mathbf{91{,}38\%} \approx 91\%$, y $100\% - \text{MAPE}_{12\text{h}} = 100 - 14{,}149 = \mathbf{85{,}85\%} \approx 86\%$.
  - En **CLEI 2023 Tabla VI (XGBoost, promedio 10 estaciones)**: $100\% - 9{,}047 = \mathbf{90{,}95\%} \approx 91\%$, y $100\% - 14{,}843 = \mathbf{85{,}16\%}$ (próximo a 85–86 %).
  - En **AMARU 2024 Tabla 2 (LightGBM)**: $100\% - 10{,}51 = 89{,}49\%$, $100\% - 18{,}07 = 81{,}93\%$; $R^2 = 94\%$ y $83\%$.
  - **Dictamen sobre §4.9:** los porcentajes `91%` y `86%` de la Introducción de AMARU 2024 carecen de definición operacional explícita; su proximidad aritmética a $100\% - \text{MAPE}$ de la fase previa (CLEI 2023) es una **hipótesis aritmética plausible pero no documentada**, y en ningún caso deben interpretarse como exactitud de clasificación de categorías AQI ni como $R^2$.

---

## 10. Corrección higroscópica (§4.10)

- **Ecuación publicada en AMARU 2024 (Eq. 1, citando Crilley et al., 2018 [2]):**
  $$\frac{m}{m_o} = 1 + \frac{\frac{\rho_w}{\rho_p}\kappa}{-1 + \frac{1}{a_w}}$$
  donde $m/m_o$ es la razón entre la medición del OPC-N2 y el instrumento de referencia, $\rho_w$ y $\rho_p$ las densidades del agua y de las partículas secas, $a_w$ la humedad ambiente (actividad de agua, $\text{HR}/100$) y $\kappa$ el parámetro regional de higroscopicidad. El póster **no especifica** valores numéricos de $\rho_w, \rho_p, \kappa$, umbral de humedad ni qué fuente de humedad utiliza.
- **Implementación verificada en `data_retriever` contemporáneo (`b3540bad`, 2024-08-20, `src/calibration_factors/utils.py` ll. 118–126 y `src/features/utils.py` ll. 194–197) — y mantenida en `144444f3` (2026-01-12):**
  ```python
  C_RH = 1 if RH < 65 else (0.0121212 * RH) + 1 if RH < 85 else (1 + ((0.2 / 1.65) / (-1 + 100 / min(RH, 90))))
  ```
  - Parámetros en el código: $\rho_w = 1$, $\rho_p = 1{,}65\ \text{g/cm}^3$, $\kappa = 0{,}2$ (comentario cita Pringle et al., 2010, ACP 10:5241–5255), saturando $a_w$ en `min(RH, 90) / 100`.
  - **Tres hallazgos críticos del código:**
    1. **Discontinuidad por tramos:** el comentario describe `65 < humidity < 85 = humidity * 0.0121212`, pero el código suma `+ 1` (`0.0121212 * x + 1`), produciendo un salto de **`1.000` (`RH=64.9%`) a `1.788` (`RH=65.0%`)**, subiendo a **`2.029` (`RH=84.9%`)** y cayendo luego a **`1.687` (`RH=85.0%`)** al entrar en la fórmula de Crilley (que alcanza `2.091` para `RH >= 90%`).
    2. **Origen de la humedad:** usa la humedad regional de **Meteostat** (Aeropuerto Silvio Pettirossi), no la humedad interna de cada nodo FIUNA.
    3. **Fracciones afectadas:** en `apply_calibration_factor` se divide **`pm1`, `pm2_5` y `pm10`** por `C_RH` (distinto de la corrección de Recalde et al., 2026, que aplicaba fórmula lineal/exponencial para $\text{HR} > 80\%$ con $R_{\text{ref}} = 40\%$ y $\alpha = 0{,}014/0{,}25$).
  - Esta corrección transforma las lecturas de PM (y por ende el AQI objetivo) **antes** del modelado, lo cual es distinto de incluir `humidity` como predictor meteorológico en Tabla 1. **Limitación:** no puede certificarse sin el código de entrenamiento si esta función exacta del ETL se usó idénticamente para generar los datos de entrenamiento/prueba de AMARU 2024.

---

## 11. Calibración y estación de referencia (§4.11)

- **Póster AMARU 2024 (§1):** declara calibraciones mensuales remotas para cada estación FIUNA usando las mediciones de la **Embajada de EE. UU. en Asunción** (vía AirNow) como estación patrón, sin detallar fórmula, ventana ni vigencia.
- **Implementación en `b3540bad` (2024-08-20, `src/calibration_factors/utils.py` ll. 170–290 y `src/features/utils.py` ll. 145–204):**
  - Estación patrón: `id=101`, `US Embassy - Asunción` (`-25.296368, -57.604671`, `src/pattern_data.json`), datos horarios de AirNow filtrando `-999`.
  - **Factor escalar mensual:** $\text{calibration\_factor} = \overline{\text{PM}_{2.5,\text{patrón}}} / \overline{\text{PM}_{2.5,\text{estación, corr. HR}}}$ calculado sobre la ventana de **1 mes previo** (`start_cal = period - 1 month`, `end_cal = period`), con requisito `len(station_data)/len(pattern_data) >= 0.6` (comparando filas crudas de 5 min frente a filas horarias de AirNow) y presencia de la primera fecha del patrón.
  - **Vigencia causal hacia adelante:** `start_usage = period + 1h`, `end_usage = start_usage - 1h + 1 month` (se aplica al **mes siguiente**). Si no existe factor para una fecha, adopta `1.0`. Se aplica multiplicativamente a `pm1`, `pm2_5` y `pm10` (`(pm / C_RH) * calibration_factor`).
  - **Reloj de cálculo y reconstrucción retrospectiva:** `backfill_calibration_factors()` recorre retrospectivamente los meses disponibles del patrón, manteniendo el desfase de 1 mes (`[m-1, m]` aplicado a `[m, m+1]`), pero **no registra fechas de recepción ni de publicación operativa** de las lecturas AirNow/FIUNA (tampoco certifica si en el entrenamiento de AMARU 2024 se aplicó exactamente este calendario hacia adelante o calibración contemporánea).
- **Cambios en la revisión posterior (`144444f3`, 2026-01-12):** la ventana de cálculo del factor se amplía de **1 mes a 3 meses** previos (`extract_data_for_calibration.sql` ll. 12, 25, 38; `transform_calibration_factors.py` l. 14), manteniéndose la vigencia hacia adelante de 1 mes (`date_start_use = date_end_cal + 1h`, `date_end_use = date_start_use + 1 month`); `triggers.yaml` define ejecución `@monthly` (`status: inactive` en esa revisión).

---

## 12. Construcción del AQI (§4.12)

- **CLEI 2023 (§II.A, p. 2 y Ref. [10]):** remite al documento técnico de la **U.S. EPA (2018/2019)** (*Technical Assistance Document for the Reporting of Daily Air Quality — the Air Quality Index*) para calcular `AQI 2.5` y `AQI 10`, pero **no documenta** si empleó promedios móviles de 24 h (causales o centrados), NowCast, truncamiento, manejo de faltantes ni cómo se generó un valor de AQI cada 5 minutos.
- **AMARU 2024 y código contemporáneo (`b3540bad`, 2024-08-20, `src/features/aqi.py` ll. 11–124):**
  - **Normativa:** puntos de corte por tramos de la **U.S. EPA 2018** para $\text{PM}_{2.5}$ (`<=12`, `<=35.4`, `<=55.4`, `<=150.4`, `<=250.4`, `<=350.4`, `>350.4` µg/m³ → niveles `1..7`) y $\text{PM}_{10}$ (`<=54`, `<=154`, ..., `>504`). *(Errata menor en código l. 19: divide por `94.4` en lugar de `150.4 - 55.5 = 94.9`, conservada en `144444f3` l. 22).*
  - **Integración temporal vs. frecuencia de actualización:** las concentraciones calibradas y corregidas por humedad se promedian a **1 hora**, se rellenan huecos con `.ffill()`, y se calcula un **promedio móvil causal de 24 horas** (`rolling(window=24, min_periods=24).mean()`) actualizado **cada hora**, redondeado a entero (`round(..., 0)`). Es decir, **el AQI se actualiza cada hora pero integra 24 horas de concentración**, lo que introduce fuerte autocorrelación de corto plazo respecto de una serie horaria cruda de $\text{PM}_{2.5}$!
  - En la revisión posterior (`144444f3`, `transform_fiuna_aqi_and_stats.py` ll. 12–13, 94–95): se impone un piso `x = 1` si `x < 1` (evitando ceros en AQI) y se cambia `min_periods=1`.
  - En la interfaz web (AMARU Fig. 2): comunica categorías en español (*Bueno 0–50*, *Moderado*, *Insalubre para sensibles 101–150*, *Insalubre*, *Muy insalubre*, *Peligroso*) con recomendaciones de salud.

---

## 13. Inventario de código público y trazabilidad experimental (§4.13)

| Repositorio | Commit / Rama | Fecha | Archivos clave inspeccionados (estáticamente) | Alcance real de la evidencia |
|---|---|---|---|---|
| `ProyectoRespira/data_retriever` | `b3540bad023b41f984cfe923112ea0a45fb5082b` | `2024-08-20` | `README.md`, `main.py`, `src/calibration_factors/utils.py` (ll. 112–313), `src/features/utils.py` (ll. 88–247), `src/features/aqi.py` (ll. 11–124), `src/features/stats.py` (ll. 64–89), `src/transform/utils.py` (ll. 76–129), `src/*_data.json` | Contemporáneo al póster AMARU 2024. Documenta **ETL operativo, calibración mensual (ventana 1 mes), corrección higroscópica por tramos, AQI causal 24 h y estadísticos móviles 6 h/24 h**. **No contiene** scripts de entrenamiento, validación, prueba ni inferencia. |
| `ProyectoRespira/data_retriever` | `144444f3f4941f635a8c02680560d86d2e67d8a6` | `2026-01-12` | `etl-pipeline/README.md`, `custom/predict_aqi_6_12_hours.py` (ll. 14–148), `data_loaders/extract_data_for_inference.sql` (ll. 1–59), `extract_data_for_calibration.sql` (ll. 1–53), `extract_fiuna_silver_to_gold.sql`, `transformers/transform_calibration_factors.py`, `transform_fiuna_aqi_and_stats.py`, `transform_fiuna_gold_frequency.py`, `transform_fiuna_silver_fill.py`, `transform_fiuna_silver_validation.py`, `pipelines/calibration_factors/triggers.yaml` | Revisión **posterior** (Mage AI + inferencia Darts `LightGBMModel` sobre binarios `2024-09-26_v0.1.0_model-6h/12h.pkl` [no deserializados]). Calibración a 3 meses, 29 covariables incluyendo 9 regionales, `min_periods=1` y `.bfill().ffill()`. **No puede presentarse como evidencia directa** de la ejecución evaluada en agosto de 2024. |
| `ProyectoRespira/respira-webapp` y `respira-data` | `main` (árbol consultado `2026-12-11`) | 2023–2026 | Listado de árbol (Django backend, Astro/React frontend, dbt/Airbyte en `respira-data`) | Plataforma de visualización/servicio y evolución posterior de ingeniería de datos; **no contienen** scripts de entrenamiento ni evaluación de CLEI 2023 ni AMARU 2024. |

**Conclusión de trazabilidad:** no existe en público el código de entrenamiento ni de evaluación que permita reproducir exactamente las métricas de CLEI 2023 (Tablas III–VI) ni de AMARU 2024 (Tabla 2). La inspección estática de `b3540bad` aclara las decisiones operativas contemporáneas de calibración, humedad, AQI y ventanas móviles del Proyecto Respira, pero deja abierta su correspondencia exacta con el conjunto de entrenamiento usado para producir las métricas del póster.

---

## 14. Contribuciones científicas y técnicas (§4.14)

1. **Pioneros en pronóstico por aprendizaje automático sobre la red FIUNA en Asunción:** establecen el primer antecedente publicado de predicción a corto plazo de calidad del aire en Paraguay (CLEI 2023, 6/12/24 h en 10 estaciones) y demuestran que modelos basados en árboles potenciados por gradiente (XGBoost y posteriormente LightGBM) capturan patrones de corto plazo mejor que SVR en el diseño evaluado.
2. **Exploración sistemática de configuración temporal y selección de atributos (CLEI 2023):** muestran empíricamente que ventanas cortas (2 días) superaron a ventanas más largas (7 y 15 días), que para 6–12 h bastó el subconjunto de calidad del aire (`|r_s| > 0.4`) mientras para 24 h aportó el conjunto completo, y documentan explícitamente la heterogeneidad entre estaciones (picos extremos $>160$ AQI en Estación 6 y vulnerabilidad del MAPE ante ceros en Estación 9).
3. **Evolución hacia un sistema generalizado, calibrado y de servicio público (AMARU 2024 / Proyecto Respira):** incorporan meteorología externa con viento (Meteostat), ingeniería de estadísticos móviles (6 h y 24 h), corrección higroscópica (Crilley et al. 2018), calibración remota mensual contra la estación de referencia de la Embajada de EE. UU. (AirNow) y una plataforma web abierta con investigación UX orientada a salud pública.
4. **Conocimientos transferibles e incertidumbres relevantes para nuestra tesis:** confirman la utilidad de covariables recientes y la necesidad crítica de (a) separar estrictamente el escalado, la selección de modelos y las ventanas respecto del conjunto de prueba, (b) distinguir pronóstico de $\text{AQI}_{2.5}$ (suavizado por medias móviles de 24 h) respecto de concentraciones horarias directas de $\text{PM}_{2.5}$, (c) evitar líneas base ausentes incorporando comparadores de persistencia/autorregresivos en el mismo diseño, y (d) explicitar calendarios de calibración y tratamiento de episodios extremos (quemas/incendios).
