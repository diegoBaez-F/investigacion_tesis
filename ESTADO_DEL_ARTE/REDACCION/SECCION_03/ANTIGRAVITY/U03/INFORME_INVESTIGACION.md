# Informe de investigación bibliográfica independiente — U03

## 1. Contexto, alcance e independencia

Esta investigación constituye la validación bibliográfica independiente de la unidad **U03** del capítulo 3 («Estado del arte») de la tesis de Maestría en Ciencias de la Inteligencia Artificial de la FIUNA titulada *«Caracterización de contaminantes atmosféricos y predicción horaria de material particulado fino mediante aprendizaje automático»*.

El estudio comprende dos fases ejecutadas secuencialmente para preservar la independencia analítica:

1. **Fase 1 (investigación original autónoma):** lectura textual íntegra e inspección visual de todas las páginas, figuras, tablas y ecuaciones de las dos publicaciones primarias de Carlés et al. (2023 y 2024), cotejo de metadatos institucionales e inspección estática del código público del Proyecto Respira (`ProyectoRespira/data_retriever` y repositorios asociados). Los resultados quedaron fijados previamente y sin modificaciones posteriores en [FASE1_INVESTIGACION_ORIGINAL.md](file:///home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/REDACCION/SECCION_03/ANTIGRAVITY/U03/FASE1_INVESTIGACION_ORIGINAL.md).
2. **Fase 2 (auditoría del manuscrito):** examen de todas las afirmaciones vinculadas a `carles2023eaclei` (`[98]`) y `carles2024eaamaru` (`[99]`) en el repositorio `/home/dbaez/tesis_maestria`, estrictamente en el commit de referencia `ad51a1ceded6776c76a79aa72ae56f841af332af` (`capitulos/03_estado_del_arte.tex`, `bibliografia/referencias.bib` y `notas/segunda_revision_personal_estado_del_arte.md`), recuperado mediante `git show` sin alterar el árbol de trabajo ni cambiar de rama.

**Declaración de independencia:** durante toda la investigación no se consultaron los documentos de `CODEX/U03` ni registros posteriores al commit `ad51a1ceded6776c76a79aa72ae56f841af332af` que pudieran contener conclusiones de otros agentes. No se ejecutaron entrenamientos, scripts de adquisición ni deserializaciones de modelos serializados (`.pkl`).

---

## 2. Identidad, huellas y procedencia de las fuentes examinadas

### 2.1. Publicaciones primarias

| Obra | Ejemplar local y propiedades | Huella SHA-256 verificada | Verificación institucional y diferencias |
| --- | --- | --- | --- |
| **CLEI 2023:** Fernanda Carlés, Carolina Recalde, Carlos Sauer, Luis Bernal y Diego Stalder (2023). *Air Quality Time Series Forecasting Using Machine Learning Algorithms*. 2023 XLIX Latin American Computer Conference (CLEI), pp. 1–9, IEEE. DOI: `10.1109/CLEI60451.2023.10346175`. | `/home/dbaez/biblioteca_tesis/inteligencia_artificial/08_evaluacion_y_calidad_aire/Carles2023_CLEI.pdf` · 9 pp. PDF · `1 290 695` bytes · `pdfTeX-1.40.24` (`2025-01-21`). | `c37fa8c9f1da9c82dbf87db4148f541fa5ed2c574b82679134b1a28bfdede181` (coincidencia exacta). | Metadatos confirmados vía Crossref (La Paz, Bolivia, 16–20 oct. 2023, 5 autores, pp. 1–9). No se descarga el PDF propietario de IEEE Xplore; no se afirma identidad binaria con el PDF servido por IEEE. |
| **AMARU 2024:** Fernanda Carlés, Diego Stalder, Alvaro Machuca, Soledad Benítez, Carolina Recalde y Luis Bernal (2024). *Enhancing Air Quality Prediction and Public Awareness in Asunción*. Póster, Simposio AMARU / UNA (Indico contribution 137). | `/home/dbaez/biblioteca_tesis/inteligencia_artificial/08_evaluacion_y_calidad_aire/Carles2024_AMARU.pdf` · 1 p. PDF (`2593,98 × 3401,57 pt`) · `1 555 194` bytes · `XeTeX output 2025.04.30:1650`. | `a7deb5e2c8738ef2ede9489ef8e053c62512d82af1d9903125048de21132d802` (coincidencia exacta). | El adjunto público en Indico (`amaru_2024_poster_template_main__Copy_-4.pdf`) tiene `1 555 196` bytes, marca `XeTeX output 2025.01.07:1625` y SHA-256 `a16531e84775aa5fa0f820abfc0d1a77c2e340455557962940ea668298648ea1`. El texto extraído es idéntico (`diff -u` vacío), pero **no son idénticos a nivel binario**. La página HTML `indico.una.py/event/11/contributions/137/` presentó error TLS por certificado expirado al consultarla desde la fecha del sistema (`2026-12-11`); sus metadatos se corroboraron mediante búsqueda documental. En la Ref. `[1]` del póster se omiten los coautores Carlos Sauer y Luis Bernal de CLEI 2023. |

### 2.2. Fuentes complementarias inspeccionadas estáticamente

- **Reseña institucional de TFG FIUNA** (`https://www.ing.una.py/FIUNA3/?p=59169`, 23/11/2023): confirma la defensa del Trabajo Final de Grado de Ingeniería Mecatrónica de María Fernanda Carlés Galeano (22/11/2023), bajo tutoría del Prof. Dr. Diego Stalder, con métricas coincidentes con CLEI 2023 (`MAE 2,774`, `4,643` y `7,819`).
- **Organización pública `https://github.com/ProyectoRespira`:** contiene cuatro repositorios (`respira-webapp`, `data_retriever`, `respira-data`, `.github`). **Ninguno contiene los scripts de entrenamiento, selección de hiperparámetros ni evaluación** de los artículos de 2023 o 2024.
- **`ProyectoRespira/data_retriever` en dos revisiones:**
  - *Revisión contemporánea al póster (`b3540bad023b41f984cfe923112ea0a45fb5082b`, 20-ago-2024, autor `vnbl`):* pipeline ETL en `src/` (corrección higroscópica, calibración mensual contra Embajada de EE. UU. / AirNow, cálculo de `aqi_2_5` y estadísticos móviles causales) más inicio de migración a Mage AI (`etl-pipeline/`).
  - *Revisión posterior (`144444f3f4941f635a8c02680560d86d2e67d8a6`, 12-ene-2026, autora `Fernanda Carles`):* migración completa a Mage AI, ampliación a ventana de 3 meses para factores de calibración, y bloque de inferencia `predict_aqi_6_12_hours.py` sobre modelos `Darts` LightGBM serializados del 26-sep-2024 (`2024-09-26_v0.1.0_model-6h.pkl` y `model-12h.pkl`, no descargados ni deserializados) con 29 covariables (incluidas 9 covariables regionales ausentes de la Tabla 1 de AMARU 2024).

---

## 3. Síntesis de la investigación independiente (Fase 1)

El análisis completo de los apartados 4.1–4.14 consta en [FASE1_INVESTIGACION_ORIGINAL.md](file:///home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/REDACCION/SECCION_03/ANTIGRAVITY/U03/FASE1_INVESTIGACION_ORIGINAL.md). Se sintetizan aquí los resultados clave necesarios para fundamentar la auditoría.

### 3.1. Reconstrucción de tareas predictivas y diseños experimentales

1. **CLEI 2023 (`carles2023eaclei`):**
   - **Problema y variable objetivo:** pronóstico continuo multisalida del índice de calidad del aire **`AQI 2.5`** (calculado según criterio EPA `[10]`, sin documentar el procedimiento exacto de ventana móvil de 24 h ni truncamiento en el artículo) sobre 10 estaciones urbanas de la red FIUNA (Estaciones 1–10; excluye Cerrito, Estación 11), 18 meses (2019–2020; prueba visualmente en julio–septiembre de 2020), `1 580 842` observaciones a paso nativo de 5 minutos, con variables meteorológicas locales de los propios nodos (temperatura, humedad relativa y presión etiquetada `Pa` en Tabla I, sin viento).
   - **Formulación matemática (§II.H, Fig. 4, p. 5):** transformación de ventana $\phi:\mathbb{R}^{w\times(L+M)}\to\mathbb{R}^{w+M}$ que concatena los $w$ valores históricos de la variable objetivo $(y_{i,t-w+1},\dots,y_{i,t})$ con las covariables únicamente del último instante $t$, $(x^1_{i,t},\dots,x^M_{i,t})$, para predecir el vector futuro $(y_{i,t+1},\dots,y_{i,t+h})$.
   - **Preprocesamiento y selección de atributos:** imputación de faltantes no descrita cuantitativamente más allá de limpieza/remuestreo por media (`5`, `30`, `60 min`); matriz de correlación de Spearman calculada sobre *"all features in the dataset"* sin precisar partición (§II.B, Fig. 3, pp. 2–3); **normalización MinMax declarada explícitamente sobre el conjunto de datos completo** (*"implemented to the entire data set"*, §II.D, p. 3, ubicada en la Fig. 2 antes del particionamiento, sin código disponible para inspeccionar `fit`/`transform`).
   - **Partición, selección y configuraciones adoptadas:** división cronológica por estación en entrenamiento (meses 1–12), validación (meses 13–15) y prueba (meses 16–18) (§II.F, p. 4). En la estación piloto **Estación 4** (Fig. 5, p. 7; coincidencia exacta de Tabla IV con Tabla VI Estación 4), el ajuste en validación (Tabla III, p. 6) fijó para XGBoost: **$w = 2\text{ días}$, $f = 5\text{ min}$ y conjunto 3 (`|r_s| > 0,4`, solo contaminación)** para $h = 6\text{ y }12\text{ h}$, pero **$w = 2\text{ días}$, $f = 30\text{ min}$ y conjunto 1 (todas las variables)** para $h = 24\text{ h}$ (mientras SVR conservó $f = 5\text{ min}$ en los tres horizontes). Tras comparar XGBoost y SVR **en el conjunto de prueba de la Estación 4** (Tabla IV, p. 7; Fig. 2, p. 3), se eligió XGBoost, se ejecutó sobre él una validación cruzada `TimeSeriesSplit` de 5 pliegues (Tabla V, p. 7) y se replicó esa configuración con ajuste de hiperparámetros en las 9 estaciones restantes (Tabla VI, p. 8).
   - **Resultados verificados (Tabla VI, p. 8; medias aritméticas exactas de Estaciones 1–10):**
     - $h = 6\text{ h}$ ($f = 5\text{ min}$): $\mathrm{MAE} = 2{,}774$; $\mathrm{MAPE} = 9{,}047\,\%$; $\mathrm{RMSE} = 4{,}743$.
     - $h = 12\text{ h}$ ($f = 5\text{ min}$): $\mathrm{MAE} = 4{,}643$; $\mathrm{MAPE} = 14{,}843\,\%$; $\mathrm{RMSE} = 7{,}601$.
     - $h = 24\text{ h}$ ($f = 30\text{ min}$): $\mathrm{MAE} = 7{,}819$; $\mathrm{MAPE} = 25{,}132\,\%$; $\mathrm{RMSE} = 11{,}353$ (media exacta `11,3537`).
     - No se informa $R^2$ ni referencia de persistencia o climatología sobre el mismo conjunto.
   - **Hallazgos internos notables detectados en Fase 1:** (a) el texto de §III (p. 7) afirma que XGBoost mejoró en prueba respecto de validación *"in all cases"*, pero la Tabla IV vs. Tabla III muestra empeoramiento en MAE y RMSE en los tres horizontes y mejora únicamente en MAPE; (b) la Tabla IV tiene una errata tipográfica de encabezado (`h = 4` por `24`); (c) la Estación 9 registra ~24 h de `AQI 2.5 = 0` (julio de 2020, Fig. 6 p. 7), generando singularidad teórica en MAPE aunque la Tabla VI reporte cifras finitas (`14,566 %`, `21,857 %`, `36,289 %`) sin explicitar la regla numérica aplicada; (d) la Estación 6 registra un episodio extremo prolongado (`AQI 2.5 > 160`, septiembre de 2020, Fig. 7 p. 7), motivando a los autores a proponer variables de incendios forestales.

2. **AMARU 2024 (`carles2024eaamaru`):**
   - **Naturaleza, alcance y relación con 2023:** póster de 1 página que continúa explícitamente el proyecto anterior (`[1]`) hacia una arquitectura operativa y de comunicación pública (*Proyecto Respira*: pipeline ETL horario, base de datos con arquitectura medallón, API Django REST y aplicación web interactiva con alertas y recomendaciones de salud).
   - **Configuración documentada:** **modelos generalizados multiestación con LightGBM** (`[3]`) para horizontes de **6 y 12 h**, a frecuencia **horaria (1 h)** y ventana de **1 día**, con 15 variables en Tabla 1 (contaminación `pm2_5`, `pm10`, `pm1`, `aqi_2_5` como objetivo; meteorología `temperature`, `humidity`, `wind_speed`, `wind_dir`; estadísticos móviles `pm2_5_6h_max/skew/std` y `aqi_24h_max/std`; tiempo `hour`, `day_of_week`). Entrenamiento *"with historical data since March 2020"* y prueba *"from April 2023 to April 2024"*. Incorpora corrección higroscópica según Crilley et al. (2018) `[2]` (Ec. 1, sin valores numéricos de $\rho_w, \rho_p, \kappa$) y calibración remota mensual usando la estación de la Embajada de EE. UU. como patrón.
   - **Resultados verificados (Tabla 2, p. 1; promedios por estación de la red):**
     - $h = 6\text{ h}$: $\mathrm{RMSE} = 5{,}17$; $\mathrm{MAPE} = 10{,}51$ (%); $\mathrm{MAE} = 3{,}11$; $R^2 = 0{,}94$ («94%» en Conclusiones).
     - $h = 12\text{ h}$: $\mathrm{RMSE} = 9{,}33$; $\mathrm{MAPE} = 18{,}07$ (%); $\mathrm{MAE} = 5{,}98$; $R^2 = 0{,}83$ («83%» en Conclusiones).
   - **Cuestión del 91 % y 86 % de *accuracy*:** mencionados en **`Introduction`** (no en un resumen) sin definición matemática ni identificación de muestra o modelo. No representan exactitud de clasificación ni coinciden con $R^2$ (`0,94`/`0,83`). Aunque $100\% - \text{MAPE}$ de CLEI 2023 arroja valores cercanos (`91,38 %`/`85,85 %` en la Estación 4 y `90,95 %`/`85,16 %` en el promedio de las 10 estaciones), se trata únicamente de una **coincidencia aritmética sin respaldo documental**.

### 3.2. Evidencia recuperada del código público de `ProyectoRespira/data_retriever`

- **Revisión contemporánea al póster (`b3540bad`, 20-ago-2024):**
  - *Corrección higroscópica* (`src/calibration_factors/utils.py` ll. 126–154 y `src/features/utils.py` ll. 194–222): emplea humedad relativa regional de Meteostat (Aeropuerto Silvio Pettirossi) y la aplica a `pm1`, `pm2_5` y `pm10`, con factor `C_RH` por tramos: `< 65 % → 1`; `65..85 % → 0.0121212 * x + 1` (presenta una discontinuidad de implementación de `1,0 → 1,788` en 65 % y descenso de `2,029 → 1,687` en 85 % al conservar `+ 1`); `>= 85 % → 1 + (0.2/1.65)/(-1 + 100/min(x, 90))` ($\rho_w=1, \rho_p=1{,}65, \kappa=0{,}2$, acotada a 90 %).
  - *Calibración mensual* (`src/calibration_factors/utils.py` ll. 170–290): razón escalar `pattern_mean / station_mean` frente a AirNow (`id=101`, excluyendo `-999`), calculada sobre el mes anterior `[m-1, m]` y aplicada hacia adelante al mes siguiente `[m+1h, m+1mo]` (por defecto `1,0` si falta). La regla de cobertura `len(station_data)/len(pattern_data) >= 0.6` compara conteos de filas con resoluciones distintas (5 min vs. 1 h). En el `backfill` retrospectivo se mantiene el desfase mensual, pero no se almacenan fechas de recepción ni publicación de los datos.
  - *Cálculo de `AQI 2.5` y estadísticos móviles* (`src/features/aqi.py`, `src/features/stats.py`): remuestreo horario con `.ffill()`, media móvil **causal hacia atrás** de 24 h (`rolling(24, min_periods=24).mean()`), transformación EPA por tramos (con una errata menor `/94.4` en lugar de `/94.9` en el tramo `55,5–150,4 µg/m³`) y redondeo entero; estadísticos móviles de 6 h y 24 h también **causales hacia atrás**.
- **Revisión posterior (`144444f3`, 12-ene-2026):** mantiene la misma ecuación higroscópica con discontinuidad, amplía la ventana de calibración a 3 meses (aplicada 1 mes hacia adelante; trigger `@monthly` inactivo en configuración), y ejecuta inferencia operativa con `darts.models.LightGBMModel` sobre los artefactos de septiembre de 2024 con 29 covariables, acotamiento `x < 1 → 1`, `min_periods=1`, `.bfill().ffill()` y cruce SQL `srg.date_utc = wr.date_localtime`. Esta revisión **no constituye evidencia directa** de los experimentos publicados en el póster de agosto de 2024.

### 3.3. Contribuciones científicas y técnicas originales

Ambos antecedentes aportan conocimiento valioso para el contexto paraguayo:
1. Demuestran la viabilidad de entrenar modelos de aprendizaje automático (*boosting* de árboles) sobre la red local de bajo costo FIUNA en Asunción para horizontes subdiarios (6, 12 y 24 h).
2. Documentan empíricamente la heterogeneidad espacial entre estaciones de Asunción, el efecto del horizonte sobre el conjunto de predictores relevantes (en CLEI 2023, variables de contaminación a 6–12 h frente al conjunto completo a 24 h) y la sensibilidad del desempeño tanto ante concentraciones nulas (Estación 9) como ante episodios extremos asociados a humo/alta contaminación (`AQI > 160` en Estación 6), señalando la pertinencia de incorporar información sobre incendios forestales.
3. En la etapa de 2024, avanzan hacia modelos generalizados multiestación a frecuencia horaria, incorporan meteorología externa (incluyendo viento), corrección higroscópica física para sensores ópticos OPC-N2, calibración periódica frente a un monitor de referencia oficial (Embajada de EE. UU.) y transferencia operativa hacia una plataforma abierta de información pública.

---

## 4. Auditoría del estado del arte (Fase 2)

### 4.1. Objeto auditado y correspondencia de localizadores

Se auditaron íntegramente las apariciones de `carles2023eaclei` (`[98]`) y `carles2024eaamaru` (`[99]`) en el commit `ad51a1ceded6776c76a79aa72ae56f841af332af`:

- `capitulos/03_estado_del_arte.tex`: §3.3 (líneas 61 y 63), Tabla 3.1 (`tab:ea_comparacion_pronostico`, líneas 84–85) y §3.5 (línea 139).
- `bibliografia/referencias.bib`: entradas `carles2023eaclei` (líneas 927–934) y `carles2024eaamaru` (líneas 935–940).
- Referencia de paginación: el commit `ad51a1c` no versiona un PDF compilado. En el PDF anotado de la segunda revisión personal (`main_anotado.pdf`, 203 pp., base `15dae1d`), §3.3 (Carlés et al.) correspondía a la **p. impresa 174 (PDF 175)**, la Tabla 3.1 a la p. 178 (PDF 179) y §3.5 a la p. 185 (PDF 186). En el PDF compilado al cierre de la Etapa 2 (`main.pdf`, 202 pp., anterior a la incorporación de U01 y U02 en `ad51a1c`), esos pasajes pasaron a **pp. impresas 173–174 (PDF 174–175)**, **p. 177 (PDF 178)**, **p. 184 (PDF 185)** y bibliografía en **p. 198 (PDF 199)**. Por ello, los localizadores exactos del commit auditado se registran por ruta y número de línea LaTeX/BibTeX, preservando la referencia histórica a las páginas de la revisión personal.

### 4.2. Resumen cuantitativo de los dictámenes

Se auditaron **18 afirmaciones y registros bibliográficos** (`U03-01` a `U03-18`), detallados en [AFIRMACIONES_AUDITADAS.tsv](file:///home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/REDACCION/SECCION_03/ANTIGRAVITY/U03/AFIRMACIONES_AUDITADAS.tsv):

| Categoría de dictamen | Cantidad | Identificadores |
| --- | :---: | --- |
| **Confirmada.** | 5 | `U03-01`, `U03-06`, `U03-09`, `U03-17`, `U03-18` |
| **Confirmada con necesidad de precisar su alcance.** | 9 | `U03-03`, `U03-04`, `U03-05`, `U03-08`, `U03-10`, `U03-11`, `U03-12`, `U03-15`, `U03-16` |
| **Interpretación propia sustentada.** | 1 | `U03-13` |
| **Interpretación insuficientemente sustentada.** | 1 | `U03-07` |
| **Error de atribución o contenido.** | 2 | `U03-02`, `U03-14` |
| **Pendiente por falta de evidencia.** | 0 | — *(las verificaciones externas pendientes se detallan en `DISCREPANCIAS_Y_PENDIENTES.md`)* |
| **Total** | **18** | `U03-01`–`U03-18` |

### 4.3. Principales hallazgos científicos de la auditoría

1. **Error factual de contenido en el paso temporal de 24 h de CLEI 2023 (`U03-02` y `U03-14`):** tanto §3.3 (l. 61) como la Tabla 3.1 (l. 84) atribuyen al modelo adoptado en CLEI 2023 una resolución temporal de **5 minutos** para los horizontes de 6, 12 y 24 h. Sin embargo, en la Tabla III y §III (p. 6) de CLEI 2023 consta explícitamente que para el modelo seleccionado (**XGBoost**) el paso óptimo fue **$f = 5\text{ min}$ en 6 y 12 h, pero $f = 30\text{ min}$ en 24 h** (solo SVR mantuvo 5 min a 24 h, y no fue el modelo adoptado).
2. **Error menor de localización interna en el manuscrito (`U03-02`, `U03-03`, `U03-04`, `U03-10`):**
   - En `U03-10`, se atribuye la mención del `91 %` y `86 %` de «accuracy» al «resumen» de AMARU 2024; el póster carece de sección de resumen y la cifra figura en **`Introduction`** (p. 1).
   - En `U03-02`, la cita omite `§II.F, p. 4` (donde se define la partición 12/3/3 meses).
   - En `U03-03`, se cita `fig.~6 y tabla~VI, p.~8`, cuando la **Figura 6 está en la p. 7** (p. 8 contiene la Tabla VI).
   - En `U03-04`, la singularidad por ceros en la Estación 9 solo cita `§II.G, p.~4` (ecuación del MAPE), omitiendo `§III y Fig. 6, p. 7` y `Tabla VI, p. 8`.
3. **Verificación de MinMax, selección sobre prueba y `TimeSeriesSplit` (`U03-05`, obs. `174-2` y `174-3`):** el cotejo directo confirma que el manuscrito **no confundió orden expositivo con ejecución**. CLEI 2023 declara explícitamente en §II.D (p. 3) haber aplicado el escalador MinMax *"to the entire data set"* (ubicado antes del particionamiento en la Fig. 2, p. 3), y declara en §III (p. 7) haber elegido XGBoost sobre SVR *"After determining XGBoost performed better than SVR in the testing stage for every horizon"* (Estación 4, Tablas III–IV, pp. 6–7; en validación SVR había superado levemente a XGBoost en MAE/MAPE a 12 h y MAE a 24 h). Asimismo, la CV `TimeSeriesSplit` de 5 pliegues (Tabla V, p. 7) se aplicó después de esa elección sobre el modelo escogido, por lo que no devuelve independencia a la selección piloto. No obstante, corresponde precisar que (a) el código de CLEI no es público y no existe demostración cuantitativa de cuánto alteró MinMax las métricas, y (b) los parámetros de ventana, frecuencia y selección de variables se escogieron en validación (Tabla III), decidiéndose en prueba la selección de XGBoost frente a SVR.
4. **Imprecisión conceptual sobre el año calendario y los retardos (`U03-07`, obs. `174-4`):** la cláusula «mientras que el año calendario y los retardos solo son admisibles cuando pertenecen al registro disponible y la ventana concluye en el instante de emisión» resulta insuficientemente sustentada como observación sobre CLEI 2023. Por un lado, CLEI formula explícitamente su ventana causal $[t-w+1,\dots,t]$ hasta el instante de emisión $t$ (§II.H, Fig. 4, p. 5) sin evidencia de retardos futuros; por otro, el año calendario (`Year`) es una variable determinista **conocida de antemano** en cualquier instante de emisión (su eventual dificultad es estadística —capacidad de extrapolación interanual—, no de disponibilidad causal). Además, corresponde retirarla del estado del arte por tratarse de una aclaración metodológica defensiva.
5. **Revisión de las observaciones restantes de la segunda revisión personal (`174-1` a `174-8` y p. 185):**
   - *Ausencia de $R^2$ (`174-1`, `U03-03`):* factualmente cierta, pero prescindible en prosa; CLEI 2023 reporta tres métricas de error apropiadas (MAE, MAPE, RMSE).
   - *Tono excesivamente negativo frente a un póster de 1 página (`174-5`, `U03-10`, `U03-15`):* frases como «persisten vacíos documentales que impiden [...] asumir el cuadro de prueba como evaluación prospectiva» exigen a un póster de una página el nivel de documentación de un artículo extenso, y atribuyen implícitamente una pretensión de evaluación prospectiva que el póster no formula.
   - *Corrección higroscópica (`174-6`, `U03-11`):* aunque el póster no detalla los parámetros ni la secuencia exacta para la Tabla 2, la incorporación de Crilley et al. (2018) y la calibración mensual contra la Embajada de EE. UU. constituyen aportes técnicos relevantes para nuestra propia caracterización de FIUNA (corroborados en su arquitectura general por el código ETL contemporáneo `b3540bad`, reservando las particularidades de código para los registros metodológicos internos).
   - *Calibración, estadísticos móviles y validación (`174-7`, `U03-12`):* su falta de especificación en el póster es cierta, pero no demuestra su inexistencia ni incorrección; el código ETL de agosto de 2024 implementa calibración mensual aplicada hacia adelante y estadísticos móviles causales hacia atrás. Conviene retirar la jerga interna «reloj de calibración» del estado del arte.
   - *Aislamiento de LightGBM frente a XGBoost (`174-8`, `U03-13`):* la imposibilidad de aislar el efecto del algoritmo es una inferencia lógica válida, pero los autores de 2024 nunca reclaman una comparación controlada entre LightGBM y XGBoost (incluso sus MAE/RMSE/MAPE son numéricamente mayores que los de 2023). Basta indicar sucintamente que los resultados de ambas entregas no son directamente comparables por cambiar simultáneamente período, frecuencia, procesamiento y unidad de modelado, sustituyendo «blanco» por «variable objetivo».
   - *Recurrencia en §3.5 (p. 185, `U03-16`):* en la síntesis de brechas basta establecer que los antecedentes locales sobre FIUNA se enfocaron en pronosticar $\mathrm{AQI}_{2,5}$ y no evaluaron el aporte incremental de información atmosférica sobre concentraciones horarias de $\mathrm{PM}_{2,5}$ bajo un protocolo común, evitando repetir el listado defensivo de §3.3.

---

## 5. Dictamen científico independiente y orientación editorial

El tratamiento actual de `carles2023eaclei` y `carles2024eaamaru` en el commit `ad51a1ceded6776c76a79aa72ae56f841af332af` acierta en sus cifras numéricas principales, en las entradas bibliográficas de `referencias.bib` y en identificar la falta de referencia de persistencia, la declaración explícita de MinMax global y la selección de XGBoost tras el cotejo en prueba de la Estación 4 en 2023. Sin embargo, presenta:

1. **Un error factual objetivo** (repetido en §3.3 y Tabla 3.1): atribuir resolución de 5 min a los tres horizontes de CLEI 2023, omitiendo que el modelo XGBoost seleccionado a 24 h emplea **30 min**.
2. **Cuatro imprecisiones de localización** («resumen» por `Introduction` en AMARU 2024; `Fig. 6` en p. 7 y no p. 8; omisión de `§II.F, p. 4` y de `§III, p. 7` / `Tabla VI, p. 8` en dos citas de CLEI 2023).
3. **Una cláusula insuficientemente sustentada** (`U03-07`) que mezcla el año calendario (variable determinista conocida de antemano) con retardos históricos bajo una salvedad defensiva de disponibilidad temporal.
4. **Un desequilibrio expositivo** respecto de los criterios vigentes de `AGENTS.md`: omite contribuciones centrales de ambas publicaciones (por ejemplo, el episodio extremo de la Estación 6 y la sugerencia de incorporar variables de incendios en CLEI 2023; los modelos generalizados multiestación, la calibración frente a la Embajada de EE. UU. y la aplicación web abierta en AMARU 2024) y sobrecarga el estado del arte con observaciones de detalle metodológico o reservas desproporcionadas frente a un póster de una página.

En una eventual etapa posterior de consolidación (fuera del alcance de esta investigación independiente), se recomienda corregir el error de paso temporal (5 min en 6/12 h y 30 min en 24 h), ajustar las localizaciones, retirar la cláusula defensiva sobre año calendario/retardos y la terminología interna («reloj de calibración», «blanco»), reequilibrar la exposición hacia las contribuciones de ambos trabajos y conservar en el expediente metodológico interno los detalles de código, calibración, corrección higroscópica y comportamiento de métricas ante ceros y extremos.
