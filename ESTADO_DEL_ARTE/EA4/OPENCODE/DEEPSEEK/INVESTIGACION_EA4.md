# Investigación EA4 — Predicción estadística e inteligencia artificial aplicada a la calidad del aire

**Línea:** EA4 (predicción estadística y aprendizaje automático; antecedentes aplicados y comparabilidad).
**Fecha de cierre de esta versión:** 6 de diciembre de 2026.
**Alcance:** revisión bibliográfica de estudios que *predicen* concentraciones o índices de calidad del aire con métodos estadísticos, de aprendizaje automático o de aprendizaje profundo. Se prioriza Paraguay y Sudamérica; se examina con especial detalle la línea Carlés 2023/2024 por sus problemas de admisibilidad temporal, protocolo de comparación y documentación. La integración física/CTM–ML queda reservada a EA5 y no se desarrolla aquí. No se repiten los marcos teóricos C1–C7 ni los antecedentes ya cubiertos en EA1–EA3; C1–C7 se usan como criterios de lectura, no como contenido a repetir.

---

## 1. Resumen ejecutivo

1. **El antecedente paraguayo directo tiene errores de procedimiento demostrados y deficiencias documentales, pero no toda diferencia es fuga.** Carlés (2023) reporta MAE de 2,774 / 4,643 / 7,819 para 6 / 12 / 24 h. El artículo declara normalizar con el conjunto completo, seleccionar variables con todo el periodo y usar el test para comparar modelos antes de fijar la configuración que se aplica al resto de las estaciones; estos son errores de admisibilidad al corte (C2) y de protocolo de comparación (C3). En cambio, el año es un predictor conocido en el origen y los retardos del objetivo hasta \(t\) son historia legítima: no constituyen fuga por sí mismos. Su uso plantea riesgos de estacionariedad/transportabilidad (C1) y de especificación de la ventana, no una violación temporal automática. Carlés (2024) incorpora un modelo multiestación y una corrección de humedad, pero deja sin documentar la definición de «accuracy», la fecha de corte y la construcción de sus features; la corrección de humedad plantea un riesgo de definición del target y comparabilidad, y la calibración mensual de sensores un riesgo de información posterior al origen. Ninguno es un error demostrado con la evidencia disponible. La comparación 2023 vs. 2024 está confundida por cambios simultáneos y no permite atribuir el cambio a una mejora metodológica.
2. **Sudamérica ofrece un corpus pequeño pero metodológicamente informativo.** En el corpus recuperado, Perú (Hoyos 2021; Montalvo 2022; Mamani 2026) y Chile (Peralta 2022; Peña-Ancavil 2026) concentran los mejores ejemplos: validación cronológica, referencias explícitas y, en Mamani, validación externa en otra ciudad. Argentina (Aira 2026) aporta el protocolo causal más completo de la región. Brasil (Godoy 2021) aporta análisis estadístico exploratorio, no pronóstico.
3. **En los estudios recuperados se repiten tres patrones:** (i) los modelos profundos superan a las referencias triviales por márgenes pequeños y sensibles al horizonte; (ii) los benchmarks multirregión muestran que el desempeño se degrada donde la contaminación es peor; (iii) la evaluación agregada oculta los episodios extremos, que son el objeto de interés sanitario.
4. **La fuga de información no se limita al escalado, pero no todo preprocesamiento es fuga.** Milli (2026), en un caso de PM2,5 horario de Pekín, muestra que el suavizado de la serie objetivo cambia el MAE entre 5 % y 93 %, y que la eliminación estadística de atípicos lo cambia hasta 35 %; evaluar contra la serie preprocesada reduce el MAE reportado entre 4 % y 55 % **sin fuga de test**. Ese fenómeno es **optimismo por definición del target de evaluación**, no fuga de información. En ese conjunto, siete modelos competitivos quedaron a < 2 % entre sí y a 0,1–1,9 % de la persistencia.
5. **Implicación para la tesis:** cualquier comparación con Carlés debe reconstruir el protocolo, no solo citar métricas. Se requiere: ajuste de transformaciones solo con train, selección de features solo con train, test intocado hasta el informe final, referencia de persistencia/climatología, validación temporal bloqueada, horizonte y agregación explícitos, y métricas contra observaciones sin preprocesar. Los retardos del objetivo hasta el origen son admisibles; el año debe justificarse como tendencia o régimen transportable, no como sustituto de información no disponible.

---

## 2. Método de esta revisión

- **Fuentes primarias:** PDFs recuperados de editoriales, repositorios institucionales y arXiv/Europe PMC. Cada ejemplar se verificó con `pdfinfo`, se extrajo texto con `pdftotext -layout`, se calculó SHA-256 y se contrastó contra los 77 PDFs de la biblioteca IA para descartar duplicados.
- **Cobertura:** búsquedas en OpenAlex/Crossref por «PM2.5 forecasting Paraguay/South America», «air quality forecasting machine learning», «graph neural network PM2.5», «time series foundation models air quality» y «data leakage time series forecasting». Se recuperaron 12 PDFs nuevos y se reutilizó el ejemplar preexistente de Recalde et al. (2026) en `medicion_atmosferica/Recalde2026.pdf`, ya estudiado en EA1–EA2.
- **Criterio de inclusión:** estudios que producen una predicción cuantitativa de un contaminante o índice, con un protocolo de evaluación identificable. Se excluyeron revisiones generales y trabajos puramente descriptivos, salvo que aportaran una lección metodológica (Godoy 2021; Milli 2026).
- **Criterios de lectura C1–C7:** C1 aporta la distinción entre dependencia, estacionalidad y cambio de régimen (estacionariedad como hipótesis); C2, el origen, la información disponible al corte, la pérdida y la calibración; C3, las referencias explícitas, la validación temporal y la separación entre riesgo empírico y poblacional; C4, el alcance de los métodos tabulares y ensambles; C5, la dependencia secuencial y la atención; C6, la transferencia y los modelos fundacionales; C7, la integración física, que se reserva a EA5. Las afirmaciones de esta revisión se limitan a la evidencia recuperada y no se extrapolan a toda la literatura.
- **Trazabilidad:** `REGISTRO_FUENTES_EA4.tsv`, con referencia, DOI/identificador, versión, procedencia, ruta en biblioteca, páginas, SHA-256, estado y localizadores.

---

## 3. Antecedentes inmediatos: Carlés 2023 y Carlés 2024

### 3.1 Carlés et al. (2023), CLEI

**Referencia.** Carlés, F.; Recalde, C.; Sauer, C.; Bernal, L.; Stalder, D. (2023). *Air Quality Time Series Forecasting Using Machine Learning Algorithms.* CLEI 2023. DOI 10.1109/CLEI60451.2023.10346175. 9 pp.

**Diseño.** Predicción de AQI2.5 en 10 estaciones de la red FIUNA (Asunción), 18 meses (2019–2020). Regresión por ventanas con `w ∈ {2, 7, 15}` días, `f ∈ {5, 30, 60}` min y `h ∈ {6, 12, 24}` h. SVR y XGBoost, con búsqueda en rejilla y optimización bayesiana. Partición por estación: meses 1–12 train, 13–15 validación, 16–18 test. Métricas reportadas: MAE, MAPE y RMSE (el artículo no reporta R²).

**Resultado reportado.** XGBoost supera a SVR en la estación piloto del primer experimento. MAE medio de la red en test: **2,774 / 4,643 / 7,819** para 6 / 12 / 24 h; MAPE: **9,047 / 14,843 / 25,132 %**. La validación cruzada de 5 pliegues, ejecutada después de seleccionar el modelo con el test, arroja MAE medios de **2,607 / 4,375 / 7,569**, ligeramente mejores que el test.

**Auditoría de admisibilidad, protocolo y documentación (C1–C3).**

| # | Aspecto | Qué dice el artículo | Clasificación | Consecuencia |
|---|---|---|---|---|
| F1 | Escalado `MinMax` con todo el dataset | «A MinMax scaler was implemented to the entire data set» | **Error de procedimiento demostrado** (C2) | Los parámetros de transformación no son admisibles al corte; el efecto numérico no se cuantifica y suele ser pequeño, pero invalida la reproducción estricta |
| F2 | Selección de variables con todo el periodo | La matriz de Spearman se calculó «for all features in the dataset»; umbrales \|rs\|>0,1 y >0,4 | **Error de procedimiento demostrado** (C2) | La selección usa información fuera de train; el efecto sobre MAE/MAPE no está cuantificado |
| F3 | `Year` como predictor | Figura en los conjuntos 1 y 2 de features; el año es conocido en el origen | **No es fuga**; riesgo C1/C3 | Puede actuar como indicador de régimen o tendencia con solo dos años; su transportabilidad fuera de 2019–2020 no está justificada. No es una violación temporal por sí misma |
| F4 | AQI2.5 como feature y como target | El target es AQI2.5 y la ventana concatena valores del target con features externas | **No es fuga si son retardos ≤ \(t\)**; deficiencia documental si no se explicita | La historia del objetivo es un predictor legítimo (autorregresión). Solo el target contemporáneo o futuro, o una ventana que incluya \(t+h\), constituiría fuga. La composición exacta de la ventana no se documenta |
| F5 | Uso del test para fijar la configuración | «The best six trained models went through testing»; luego «the best overall model, features, and time parameters … were later used … for all other stations» | **Error de protocolo demostrado** (C3) | El test de la estación piloto se usa para comparar y elegir el modelo, las features y la ventana; esa configuración se aplica luego a las demás estaciones y sus métricas se agregan con las de la estación que sirvió para elegir. Las métricas de red no son externas respecto de la selección |
| F6 | CV ligeramente mejor que test | CV 2,607/4,375/7,569 frente a test 2,774/4,643/7,819; la CV se ejecuta sobre «the best XGBoost models» | **Observación, no error demostrado** | La diferencia es pequeña y puede reflejar el cambio de periodo; la CV es posterior a la selección y no constituye una validación independiente. No prueba por sí sola selección sobre test |
| F7 | Sin referencia trivial | No hay persistencia ni climatología | **Deficiencia metodológica** (C3) | No se puede dimensionar la ganancia frente a la última lectura o la media histórica |
| F8 | MAPE en la estación 9 | El texto reconoce ceros en AQI2.5 y «addition of infinity values»; la Tabla V reporta 14,566 % para la estación 9 y lo incluye en el promedio de red | **Deficiencia documental / inconsistencia** | El tratamiento de los términos indefinidos no está documentado; afecta la lectura del MAPE, no la del MAE/RMSE |
| F9 | Comparación con MAPE de otros estudios | El artículo compara valores y advierte diferencias de estaciones y datasets | **Limitación de comparabilidad** (C2/C3) | No es un error; impide leer las diferencias como una mejora entre modelos o regiones |
| F10 | Diagnóstico de sobreajuste | SVR empeora en test y se interpreta como sobreajuste; XGBoost mejora y se interpreta como generalización | **Inferencia no identificada** (C1/C3) | Validación y test son periodos distintos; la diferencia entre ambos no aísla sobreajuste de cambio de régimen |

**Lectura.** Los errores de procedimiento F1, F2 y F5, junto con la ausencia de referencia F7, impiden usar las métricas de Carlés (2023) como *benchmark* externo y obligan a reconstruir el protocolo antes de cualquier comparación. No demuestran que el modelo carezca de valor predictivo. El año (F3) y los retardos del objetivo (F4) son admisibles en el origen; lo que debe documentarse y justificarse es su estructura temporal y su transportabilidad. La CV (F6) no es una validación independiente si se ejecuta después de seleccionar con el test.

### 3.2 Carlés et al. (2024), AMARU

**Referencia.** Carlés, F.; Stalder, D.; Machuca, A.; Benítez, S.; Recalde, C.; Bernal, L. (2024). *Enhancing Air Quality Prediction and Public Awareness in Asunción.* Póster, AMARU/UNA (Indico contribution 137). 1 p.

**Diseño.** LightGBM con ventana de 1 día y frecuencia horaria. Modelo multiestación generalizado. Añade meteorología y features estadísticos: `pm2_5_6h_max`, `pm2_5_6h_skew`, `pm2_5_6h_std`, `aqi_24h_max`, `aqi_24h_std`. Entrenamiento «desde marzo de 2020»; test abril 2023–abril 2024. Reporta RMSE **5,17 / 9,33**, MAPE **10,51 / 18,07 %**, MAE **3,11 / 5,98**, R² **0,94 / 0,83** para 6 / 12 h.

**Riesgos, deficiencias y consistencia documental (C2/C3).**

| # | Aspecto | Qué dice el póster | Clasificación | Consecuencia |
|---|---|---|---|---|
| G1 | «Accuracy» frente a R² | El resumen afirma 91 %/86 % de «accuracy»; la conclusión reporta R² 0,94/0,83 | **Deficiencia documental / inconsistencia de reporte** | No se define «accuracy»; no es legítimo equipararla a R² ni convertir 0,94 en 94 % de aciertos. Son métricas distintas y el póster no permite saber cuál se usó |
| G2 | Corrección de humedad | Aplica la corrección κ de Crilley et al. (2018), ausente en 2023 | **Riesgo metodológico (C2/C7), no error demostrado** | Si los coeficientes son fijos de literatura y se aplican por igual, la corrección es defendible; si el AQI objetivo se calcula sobre PM2,5 corregida, cambia el target y rompe comparabilidad; si solo se corrige la entrada, es una transformación de features. Si los coeficientes se ajustan con todo el periodo, hay uso de información fuera de train. El póster no lo especifica |
| G3 | Calibración mensual de sensores | «Monthly remote sensor calibrations for each station, using measurements from the US Embassy in Asunción as a pattern station» | **Riesgo metodológico (C2)** | Si la calibración de cada mes usa solo datos anteriores al origen, es admisible; si incorpora el mes completo o datos posteriores, introduce información contemporánea o futura en las lecturas. No se documenta el reloj de calibración |
| G4 | Features estadísticos sin ventana documentada | `*_6h_*`, `*_24h_*` sin especificar si son centrados o *trailing* | **Riesgo metodológico + deficiencia documental (C2)** | Una ventana *trailing* es admisible; una centrada usa futuro. No se puede decidir con el texto disponible |
| G5 | Periodo de entrenamiento difuso | «Desde marzo 2020» sin fecha de corte ni tratamiento de la validación | **Deficiencia documental (C2/C3)** | No se puede reconstruir el split ni verificar que la selección preceda al test |
| G6 | Ausencia de validación separada | No se documenta un conjunto de validación distinto del test | **Riesgo de protocolo (C3)** | Si la configuración se eligió con el test, las métricas no son externas; el póster no permite confirmarlo |

**Lectura.** Con la evidencia disponible no hay un error numérico demostrado en Carlés (2024): hay una inconsistencia de reporte (G1), riesgos que dependen de información no publicada (G2–G4, G6) y deficiencias documentales (G5). El MAE mayor que en 2023 (3,11/5,98 frente a 2,774/4,643) es compatible con un test distinto —otro periodo, corrección de humedad, agregación y modelo multiestación—; no permite concluir mejora ni retroceso. La afirmación de «progreso» requiere aislar esos cambios, lo que el póster no hace.

### 3.3 Comparabilidad 2023 vs. 2024

| Dimensión | Carlés 2023 | Carlés 2024 | ¿Comparable? |
|---|---|---|---|
| Algoritmo | SVR / XGBoost | LightGBM | No |
| Target | AQI2.5 | AQI2.5; el póster aplica corrección de humedad a PM2,5, pero no explicita si el target AQI se calcula sobre la serie corregida | No |
| Features | PM, AQI, meteo, tráfico; `Year` | Contaminantes (`pm1`, `pm2_5`, `pm10`; `aqi_2_5` como target), meteo, estadísticos y tiempo | No |
| Ventana / frecuencia | 2–15 días / 5–60 min | 1 día / 1 h | No |
| Split | 12 train / 3 val / 3 test (meses) | «desde 2020» / abr 2023–abr 2024 | No |
| Unidad | Por estación | Multiestación generalizado | No |
| Métrica principal | MAE, MAPE, RMSE | RMSE, MAPE, MAE, R² | Parcial |
| Baselines | Ninguno | Ninguno | No |

**Conclusión.** La comparación no permite identificar una mejora atribuible al cambio metodológico: algoritmo, target, features, frecuencia, split y unidad de análisis cambian a la vez. Por C3, una mejora frente a la lectura anterior no aísla el aporte de una covariable o de una decisión de diseño si también cambian la clase, el reajuste o el régimen de información. Lo que sí puede sostenerse es que 2024 incorpora dos decisiones potencialmente correctas (corrección de humedad y modelo multiestación) y varios riesgos o vacíos de documentación (calibración de sensores, features temporales, métrica). Para la tesis, **2023 y 2024 deben citarse como antecedentes locales, no como benchmarks**.

### 3.4 Protocolo mínimo que se desprende de la auditoría

1. Ajustar imputación, escalado, selección de features y calibración **solo con train**; congelarlos antes del test.
2. Permitir **retardos del objetivo hasta el origen** (\(y_{t}, y_{t-1}, \ldots\)); prohibir el target contemporáneo o futuro y toda ventana que incluya \(t+h\). El `Year` es admisible si se justifica como tendencia o régimen transportable; si solo separa dos años, tratarlo como indicador de régimen y discutir su validez fuera del periodo.
3. Separar **validación** (selección) de **test** (informe); un solo uso del test. No presentar una CV ejecutada después de seleccionar con test como validación independiente.
4. Reportar **persistencia** y **climatología estacional** como referencias obligatorias (C3).
5. Validación temporal bloqueada o *walk-forward* con recalibración causal.
6. Métricas contra observaciones **sin preprocesar**; declarar si el target de evaluación es la observación original o un producto corregido. MAE/RMSE como principales; MAPE solo si no hay ceros y con denominador documentado.
7. Declarar horizonte, agregación temporal y unidad espacial; no comparar MAPE entre estudios con targets distintos.
8. Documentar ventanas de features estadísticos (*trailing*, no centradas), fechas de corte y reloj de calibración.
9. Distinguir explícitamente **error de procedimiento**, **riesgo no verificable con la información publicada** y **deficiencia documental**; no convertir una diferencia de métrica en prueba de fuga ni una violación de procedimiento en un efecto cuantificado.

---

## 4. Corpus sudamericano

### 4.1 Paraguay

**Recalde, C.; Bernal, L.; Rincón, A.; Stalder, D. (2026).** *Air quality dataset of particulate matter PM2.5 & PM10 from the monitoring network in Asuncion metropolitan area, Paraguay.* Data in Brief 66:112752. DOI 10.1016/j.dib.2026.112752. 16 pp.

- **Contenido:** descriptor de datos de 11 estaciones de bajo costo (Libelium Smart Environment Pro con OPC–N2): 10 en el área metropolitana de Asunción (seis en la región metropolitana, cuatro en el centro de Asunción, e incluye la estación del campus de la UNA en San Lorenzo), más una en Cerrito (Chaco). Periodo abril 2019–diciembre 2021, muestreo cada 5 min y transmisión cada 30 min. Documenta datos crudos, intermedios y analizados, interpolación lineal de huecos ≤ 3 h, corrección de humedad (> 80 %) y variables meteorológicas.
- **Disponibilidad:** datos en Mendeley Data, DOI 10.17632/7zxs93dv42.1.
- **Limitaciones declaradas:** no generalizable a todo el país; sensores calibrados de fábrica sin certificación INTN; la corrección de humedad usa una referencia del área central de Asunción y limita la precisión por estación.
- **Estado:** ejemplar preexistente en `medicion_atmosferica/Recalde2026.pdf` (16 pp.; SHA-256 `37eaca842f37d6d3d0e48fbbeaf4366df2ec89ffc48d6868223fbc8778b43678`), ya estudiado en EA1–EA2. Se reutiliza aquí para disponibilidad y limitaciones de datos, no para métricas de modelo.
- **Uso:** citar para disponibilidad, cobertura y calidad de datos; para la discusión de vacíos/continuidad de la red, no para resultados de pronóstico.

En el corpus recuperado no se identificaron otros estudios paraguayos de *pronóstico* cuantitativo con evaluación fuera de muestra además de Carlés 2023/2024. Esa ausencia es una limitación de esta búsqueda y no permite afirmar que no exista toda la producción nacional.

### 4.2 Perú

**Hoyos Cordova, C.; Niño Lopez Portocarrero, M.; Salas, R.; Torres, R.; Canas Rodrigues, P.; López-Gonzales, J. L. (2021).** *Air quality assessment and pollution forecasting using artificial neural networks in Metropolitan Lima-Peru.* Scientific Reports 11:24232. DOI 10.1038/s41598-021-03650-9. 19 pp.

- **Target:** PM10; 5 estaciones (ATE, CDM, CRB, HCH, SMP); pronóstico **1 h adelante**.
- **Modelos:** MLP y LSTM; dos esquemas: Hold-Out (últimos 60 días) y Blocked Nested Cross-Validation (BNCV) con ventana deslizante y reentrenamiento incremental.
- **Resultados:** el desempeño es bueno en estaciones de contaminación baja/media (p. ej. SMP MAE 9,7–10,4; CRB 6,3–6,6) y malo en estaciones críticas (ATE MAE 26,8–27,6; HCH 41,5–44,6, según modelo y esquema). El RMSE supera ampliamente al MAE por valores extremos. Al filtrar la componente irregular, el MAE cae a 1,3–4,6 con LSTM (1,6–6,6 con MLP) y el Spearman sube a ≈0,96–0,99: **el componente irregular es la parte que más dificulta la predicción**.
- **Lección:** separar señal regular de episodios; reportar métricas por estación; no agregar estaciones críticas con limpias. El propio artículo concluye que el LSTM con BNCV se adapta mejor a episodios críticos, pero la mejora es modesta.

**Montalvo, L.; Fosca, D.; Paredes, D.; Abarca, M.; Saito, C.; Villanueva, E. (2022).** *An Air Quality Monitoring and Forecasting System for Lima City With Low-Cost Sensors and Artificial Intelligence Models.* Frontiers in Sustainable Cities 4:849762. DOI 10.3389/frsc.2022.849762. 15 pp.

- **Target:** CO, NO2 y PM2,5; red de sensores de bajo costo; pronóstico a **6 h**.
- **Modelos:** CNN, LSTM, GRU; predicción espacial IDW y kriging ordinario (OK); baseline de persistencia.
- **Resultados (RMSE 6 h):** PM2,5 LSTM 13,62 vs. persistencia 15,74; NO2 LSTM 11,63 vs. 15,99; CO CNN 364,46 vs. 500,55. La persistencia es difícil de superar en las primeras horas; la ventaja de los modelos profundos se hace clara desde ~4 h.
- **Lección:** en redes de bajo costo, la arquitectura aporta poco frente a persistencia en el corto plazo; el valor está en el horizonte medio y en la cobertura espacial. Útil para justificar la inclusión de persistencia y de validación espacial.

**Mamani-Suclla, P.; Villavicencio-Siu, S.; Arroyo-Paz, A. (2026).** *PM2.5/PM10 Forecasting System with Benchmarking of 44 Machine Learning Algorithms and Ensemble Learning Approaches.* Sensors 26(13):4315. DOI 10.3390/s26134315. 44 pp.

- **Target:** PM2,5 y PM10; Arequipa; red IoT de 4 nodos, resolución **10 min**; horizonte **t+1** (10 min).
- **Diseño:** split temporal 70/15/15 (train/validación/test), `TimeSeriesSplit` con k=5, 44 algoritmos, stacking con Ridge. Reporta MAE, RMSE, R², MAPE y tiempo.
- **Resultados:** Stacking Ridge K-Fold: PM2,5 RMSE **1,98**, R² **0,9019**; PM10 RMSE **3,01**, R² **0,9170**. Modelos lineales y estadísticos clásicos con R² bajo o negativo.
- **Validación externa:** al aplicar el modelo a un dataset de Ciudad de México —sin reentrenamiento ni adaptación de dominio—, el R² cae a **0,5535** (y el stacking sin K-Fold a valores negativos). En el corpus recuperado, es uno de los pocos trabajos sudamericanos que reporta explícitamente la caída de generalización.
- **Lección:** un benchmark amplio y un R² alto en t+1 no implican transferibilidad. El horizonte de 10 min es un *nowcast* (corto plazo inmediato), no un pronóstico de alerta con horizonte de 6–24 h, y no es directamente comparable con ellos. Aun así, es el ejemplo regional más completo de benchmark amplio y validación externa en el corpus recuperado.

### 4.3 Chile

**Peralta, B.; Sepúlveda, T.; Nicolis, O.; Caro, L. (2022).** *Space-Time Prediction of PM2.5 Concentrations in Santiago de Chile Using LSTM Networks.* Applied Sciences 12(22):11317. DOI 10.3390/app122211317. 24 pp.

- **Target:** PM2,5 en 11 estaciones SINCA; entrada: PM2,5, PM10, NO2, temperatura, viento, humedad, hora y coordenadas.
- **Diseño:** train 2012, test 2013; predicción **espacio-temporal** dejando fuera la estación objetivo (sus datos se enmascaran), con 7 estaciones cercanas o las 11.
- **Modelos:** regresión lineal, FFN, LSTM, GRU, LSTM apilada (LSTM-4); referencia simple basada en la media de las últimas observaciones (el último valor a 1 h; la media de los últimos 24 valores a 24 h).
- **Resultados:** 1 h, 7 estaciones: R² medio **0,741**, RMSE 9,85, MAE 4,40 (LSTM-4). Con 11 estaciones: R² **0,657**, RMSE 10,93. A 24 h el R² cae a **0,38**. La referencia de media móvil es muy débil (R² ≈ 0,002 en 7 estaciones; −0,501 en 11 a 1 h).
- **Lección:** la predicción espacial sin historia de la estación objetivo impone una tarea más exigente que la autorregresión pura; las estaciones lejanas degradan el modelo. La referencia elegida es una media de las últimas observaciones (no persistencia pura ni climatología) y resulta demasiado débil, sobre todo a 24 h; falta una referencia de persistencia real. Reporta código en GitHub.

**Peña-Ancavil, E.; Angulo, C.; Puebla, P.; Contreras, C.; Da-Costa-Vellozo, V. (2026).** *PM2.5 Forecasting in an Urban Environment: A Multi-Horizon Comparison of Statistical and Deep Learning Models in Santiago, Chile.* LACCEI 2026. DOI 10.18687/LACCEI2026.1.1.2736. 9 pp.

- **Target:** PM2,5 diario; serie 2010–2025; univariada.
- **Diseño:** train 2010–2023, validación 2024, test 2025; *walk-forward* con ventana expansiva para ARIMA/SARIMA; LSTM entrenada por horizonte y evaluada en ventanas deslizantes sin reentrenamiento completo. Horizontes **1, 7, 14, 21 y 28 días**.
- **Modelos:** Seasonal Naive semanal, ARIMA, SARIMA, LSTM.
- **Resultados (RMSE / R²):** LSTM 7,61/0,754 (1 d) → 12,98/0,284 (28 d); ARIMA 7,78/0,743 → 13,33/0,245; SARIMA 7,82/0,740 → 13,37/0,240; Seasonal Naive 14,24/0,138 → 16,13/−0,106.
- **Lección:** el LSTM gana por márgenes pequeños a horizontes cortos y pierde capacidad explicativa rápido; la referencia ingenua es claramente peor, pero **ningún modelo reproduce por completo los máximos locales abruptos**. Es un ejemplo regional de comparación multi-horizonte con partición cronológica explícita, aunque la diferencia operativa entre LSTM y ARIMA es mínima (ΔRMSE ≈ 0,17–0,35).

### 4.4 Argentina

**Aira, J. (2026).** *When Does Model Complexity Pay? Multi-Horizon NO₂ Forecasting in the Sparse Monitoring Network of the City of Buenos Aires.* Preprint Research Square. DOI 10.21203/rs.3.rs-10657454/v1. 28 pp.

- **Target:** NO2 en 3 estaciones oficiales de CABA; 2019–2025; horizontes **24, 48 y 72 h**.
- **Diseño:** protocolo causal explícito: 2025 reservado para inferencia primaria; validación cruzada bloqueada de 8 pliegues; test temporal; corrección HAC/Newey–West y Diebold–Mariano; *bootstrap* de bloques; conformal prediction.
- **Modelos:** persistencia (y variante semanal), SARIMA, SARIMAX, Ridge, Random Forest, XGBoost, LSTM/GRU; ablaciones de meteorología y satélite TROPOMI.
- **Resultados:** XGBoost supera a SARIMA solo a 24 h (RMSE **7,03 vs. 7,39 ppb**; ΔRMSE −0,36; p = 0,004). A 48 y 72 h no hay diferencia detectable. El satélite no aporta una mejora medible **en la ingestión evaluada** (columna troposférica cruda con retardo), no en toda forma de usar teledetección. La cobertura de los intervalos conformales cae al **40,2 %** en el estrato >35 ppb, justo donde importa. La ventaja de XGBoost es pequeña y dependiente del año en los *hold-outs* anuales expandidos (Ridge gana en 2020, 2023 y marginalmente 2021).
- **Lección:** es el protocolo causal más explícito del corpus regional: declara y aplica prevención de fuga, separa validación de test, incluye referencias, prueba significancia y reporta resultados negativos. Debe citarse como referencia de protocolo, no de arquitectura.

### 4.5 Brasil y Colombia

**Godoy, A. R. L.; Silva, A. E. A.; Bueno, M. C. (2021).** *Application of machine learning algorithms to PM2.5 concentration analysis in the state of São Paulo, Brazil.* Revista Brasileira de Ciências Ambientais 56(1). DOI 10.5327/Z21769478782. 14 pp.

- 21 estaciones CETESB, 2017–2019; medias mensuales; **K-medoids** y **reglas de asociación** con meteorología. No es un modelo de pronóstico: identifica clústeres urbano/industrial, ciclo estacional y asociaciones con temperatura, humedad y viento.
- **Uso:** antecedente de análisis estadístico regional y de estructura espacial; no comparable en métricas de pronóstico.

**López-Restrepo, S. et al. (2020).** *Forecasting PM10 and PM2.5 in the Aburrá Valley (Medellín, Colombia) via EnKF based data assimilation.* Atmospheric Environment. DOI 10.1016/j.atmosenv.2020.117507.

- Asimilación de datos con filtro de Kalman por conjuntos. Se registra como antecedente regional de predicción con componente físico; **su desarrollo corresponde a EA5**, no se usa aquí para comparar ML puro. PDF no recuperado (la descarga devolvió HTML, no un PDF).

---

## 5. Corpus internacional de referencia

### 5.1 Estadística clásica, ensembles y benchmarks

**Mamani et al. (2026)** ya cubre el benchmark amplio de 44 algoritmos y la validación externa (ver §4.2). En ese estudio, el stacking con Ridge y los modelos de boosting dominan en datos tabulares de sensores de bajo costo; el stacking con K-Fold fue el mejor en el conjunto local, pero perdió gran parte de su R² al aplicarse a otra ciudad. El resultado no autoriza a suponer transferibilidad geográfica.

**Bharadwaj, R.; Gupta, M.; Arjunan, P. (2026).** *Air Quality Arena: A Large-Scale Multi-Region Ground Monitoring Dataset and Benchmark for Air Quality Forecasting with Time-Series Foundation Models.* ICML 2026 Workshop FM4SD; arXiv:2607.19381v1. 20 pp.

- **Datos:** 6 redes oficiales (EE. UU., India, China, Reino Unido, México, Francia/Alemania), 7 países, 4 continentes, 6 contaminantes, jul 2022–jun 2025, >14.000 series estación-contaminante.
- **Benchmark:** 11 TSFM y 6 baselines clásicos; evaluación zero-shot para TSFM y ajuste supervisado por red/contaminante para los baselines.
- **Resultados (MASE normalizado por Seasonal Naive):** VisionTS++ **0,7785**, TiRex 0,7825, TimesFM-2.5 0,7831, Moirai-2 0,7916, Chronos-2 0,7929; PatchTST 0,8300; AutoETS 0,8949; LightGBM 0,9268; Seasonal Naive 1,0000; Kairos 1,0121 (peor que el ingenuo).
- **Hallazgos:** en el agregado del benchmark, los TSFM zero-shot superan a los baselines clásicos; el material particulado es más predecible que NO2/CO, y SO2/O3 son los más difíciles. En la red india CPCB —la más contaminada— DLinear y PatchTST **no superan** a Seasonal Naive, lo que indica dificultad intrínseca, no solo cambio de dominio.
- **Lección:** Bharadwaj et al. advierten que un benchmark limitado a redes europeas o estadounidenses parecería funcionar bien y quedaría sin validar justo donde la contaminación es peor; la evaluación debe incluir redes contaminadas y múltiples contaminantes. En el agregado del benchmark, los TSFM son una alternativa real, pero su ventaja depende del contaminante y de la red.

### 5.2 Arquitecturas secuenciales, atención y grafos

**Wang, S.; Li, Y.; Zhang, J.; Meng, Q.; Meng, L.; Gao, F. (2020).** *PM2.5-GNN: A Domain Knowledge Enhanced Graph Neural Network For PM2.5 Forecasting.* SIGSPATIAL '20. DOI 10.1145/3397536.3422208. 11 pp.

- **Datos:** 184 ciudades de China (KnowAir), 2015–2018; predicción a **72 h** con meteorología futura.
- **Modelo:** grafo dirigido con conocimiento de dominio (dirección del viento, montañas) y módulo temporal de largo alcance.
- **Resultados (RMSE / MAE):** a 24 h 20,16/15,91; 48 h 32,11/25,68; 72 h 44,36/36,32. Supera a MLP, LSTM, GRU, GC-LSTM y nodesFC-GRU en casi todas las métricas; el texto señala sobreajuste en nodesFC-GRU.
- **Lección:** el conocimiento físico (transporte por viento) mejora la GNN; pero el error crece fuerte con el horizonte y el benchmark es una sola región. El código y el dataset KnowAir están disponibles.

**Chabalala, V. et al. (2026).** *Spatiotemporal Graph Neural Networks for PM2.5 Concentration Forecasting.* Air 2026, 4(1), 2. DOI 10.3390/air4010002. 20 pp.

- **Datos:** Suiza (8 estaciones NABEL con datos suficientes, 2016–2021) y Gauteng, Sudáfrica (8 estaciones, 2016–2022); ST-GNN con índices hiperespectrales de teledetección.
- **Resultados:** Suiza RMSE 1,4660 → 1,4591 y MAE 1,1147 → 1,1053 al añadir índices espectrales; Gauteng RMSE 6,3486 → 6,2319 y MAE 4,4891 → 4,4066. La mejora es **marginal**. A 1 día, el conjunto sin índices es levemente mejor; con índices mejora desde 2 días.
- **Lección:** la teledetección puede aportar a horizontes medios, pero el efecto es pequeño y dependiente de la región. El caso sudafricano es un antecedente relevante para redes dispersas de países del Sur Global.

### 5.3 Modelos fundacionales de series temporales

**Bharadwaj et al. (2026)** es el benchmark principal (ver §5.1). Aporta evidencia de que los TSFM zero-shot son competitivos y a veces superiores a modelos ajustados, pero también de que:
- la ventaja se concentra en contaminantes «fáciles» (PM, CO, NO2);
- en redes de alta contaminación el rendimiento cae;
- los modelos multimodales (VisionTS++, que convierte la serie en imagen) lideran;
- los autores atribuyen el mal rendimiento de Kairos a que está optimizado para contextos más largos que las 168 h usadas en el benchmark.

### 5.4 Evaluación orientada a decisiones, preprocesamiento y fuga de información

**Berlinghieri, R.; Burt, D. R.; Giani, P.; Fiore, A.; Broderick, T. (2026).** *Are Hourly PM2.5 Forecasts Sufficiently Accurate to Plan Your Day? Individual Decision Making in the Face of Increasing Wildfire Smoke.* Bulletin of the American Meteorological Society. DOI 10.1175/bams-d-24-0291.1; arXiv:2409.05866v2. 20 pp.

- **Diseño:** evalúa 6 pronósticos operativos (HRRR-Smoke, CAMS, GEOS-CF, NAQFC, HAQES ensemble y Aurora AI) en EE. UU. contiguo durante la temporada de incendios 2023.
- **Aporte:** métricas orientadas a decisiones individuales (¿salir? ¿a qué hora?), no solo MAE/RMSE agregados. Introduce una evaluación de «mejor hora» y penaliza los errores en episodios.
- **Resultados:** ningún pronóstico es uniformemente mejor; varios aportan información parcial sobre el momento, pero fallan en magnitud y duración de los picos. El ensemble y el modelo de IA son competitivos, no dominantes. Código y datos públicos.
- **Lección:** la métrica agregada oculta lo que importa; hay que evaluar por estratos de concentración y por decisión. Es el contrapunto internacional a la obsesión por RMSE medio.

**Milli, M. (2026).** *Data Preprocessing and Evaluation Pitfalls in Multivariate Time Series Forecasting.* Journal of Naval Sciences and Engineering 22(2). DOI 10.56850/jnse.2053286. 23 pp.

- **Diseño:** PM2,5 horario de Pekín; 5 etapas de preprocesamiento (imputación, detección de anomalías, encoding, normalización, suavizado), 10 modelos (LR, RF, XGBoost, LSTM, GRU, ARIMAX, Prophet, kNN, etc.), 17 configuraciones; parámetros aprendidos solo con 2010–2013 y test 2014 con información causal.
- **Resultados:** el suavizado **aumenta** el MAE de todos los modelos entre 5 % y 93 %; la eliminación estadística de atípicos hasta 35 %; evaluar contra la serie preprocesada reduce el MAE reportado entre 4 % y 55 % **sin fuga de test**. Siete modelos competitivos quedan a < 2 % entre sí y a 0,1–1,9 % de la persistencia (11,96 µg/m³; los mejores, 11,73–11,94).
- **Lección:** el preprocesamiento y el target de evaluación pueden producir un optimismo del mismo orden que la fuga clásica. Es una referencia metodológica directamente aplicable a la auditoría de Carlés, sobre todo para distinguir fuga de información de cambio del target evaluado.

---

## 6. Tabla comparativa de estudios

| Estudio | Ciudad / red | Target | Modelos | Horizonte | Validación | Baselines | Resultado clave | Datos |
|---|---|---|---|---|---|---|---|---|
| Carlés 2023 | Asunción, 10 est. FIUNA | AQI2.5 | SVR, XGBoost | 6/12/24 h | 12/3/3 meses por estación | Ninguno | MAE 2,77/4,64/7,82; errores de procedimiento (escalado, selección, test reutilizado); sin referencia trivial | No público |
| Carlés 2024 | Asunción, multiestación | AQI2.5; corrección de humedad de PM2,5 | LightGBM | 6/12 h | «desde 2020» / abr 2023–abr 2024 | Ninguno | MAE 3,11/5,98; R² 0,94/0,83 | No público |
| Recalde 2026 | Asunción y Chaco, 11 est. | PM2,5/PM10 | — (dataset) | — | — | — | Descriptor de datos | Público (Mendeley) |
| Hoyos 2021 | Lima, 5 est. | PM10 | MLP, LSTM | 1 h | Hold-Out + BNCV | Ninguno explícito | MAE 6,5–41,5 según estación; irregular no predecible | No público |
| Montalvo 2022 | Lima, bajo costo | CO, NO2, PM2,5 | CNN, LSTM, GRU | 6 h | 80/20 + LOOC espacial | Persistencia | PM2,5 RMSE 13,62 vs 15,74 | Parcial |
| Mamani 2026 | Arequipa, IoT 4 nodos | PM2,5, PM10 | 44 algoritmos + stacking | t+1 (10 min) | 70/15/15 temporal + TS-CV k=5 | Modelos clásicos | R² 0,90 local; 0,55 en México | Parcial |
| Peralta 2022 | Santiago, 11 est. | PM2,5 | LR, FFN, LSTM, GRU, LSTM-4 | 1 h, 24 h | 2012 train / 2013 test | Media de últimas observaciones | R² 0,741 (7 est.) / 0,657 (11); 0,38 a 24 h | Público (OneDrive/GitHub) |
| Peña-Ancavil 2026 | Santiago, 1 est. | PM2,5 diario | Seasonal Naive, ARIMA, SARIMA, LSTM | 1–28 d | 2010–2023 / 2024 / 2025 | Seasonal Naive | RMSE 7,61→12,98; R² 0,754→0,284 | Datos públicos (SINCA) |
| Aira 2026 | Buenos Aires, 3 est. | NO2 | Persistencia, SARIMA(X), Ridge, RF, XGBoost, LSTM/GRU | 24/48/72 h | CV bloqueada + 2025 test | Persistencia | XGBoost 7,03 vs SARIMA 7,39 a 24 h; nada a 48–72 h | Público |
| Godoy 2021 | São Paulo, 21 est. | PM2,5 mensual | K-medoids, reglas | — | — | — | Clústeres y asociaciones | CETESB |
| Wang 2020 | China, 184 ciudades | PM2,5 | PM2.5-GNN + 5 baselines | 72 h | Train/val/test temporal | MLP, LSTM, GRU, GC-LSTM, nodesFC-GRU | RMSE 20,16 / 32,11 / 44,36 | KnowAir público |
| Chabalala 2026 | Suiza y Gauteng | PM2,5 | ST-GNN | 1–7 d | Train/val/test | Con/sin índices espectrales | RMSE 1,46 / 6,23; mejora marginal | Datos públicos (MODIS/redes) |
| Bharadwaj 2026 | 7 países, 6 redes | 6 contaminantes | 11 TSFM + 6 baselines | corto plazo | Benchmark zero-shot/supervisado | Seasonal Naive, AutoETS, LightGBM, etc. | VisionTS++ MASE 0,7785 | Público |
| Berlinghieri 2026 | EE. UU. (CONUS) | PM2,5 | 6 pronósticos operativos | horario | Temporada 2023 | Entre modelos | Ninguno domina; fallan picos | Público |
| Milli 2026 | Pekín | PM2,5 | 10 modelos | 1 h | 2010–2013 / 2014 causal | Persistencia | Preprocesamiento > elección de modelo | Público |

---

## 7. Contradicciones y resultados negativos

1. **Complejidad vs. beneficio.** Aira (2026) encuentra ventaja de XGBoost solo a 24 h y ninguna a 48–72 h; Peña-Ancavil (2026) encuentra LSTM apenas por encima de ARIMA/SARIMA; Bharadwaj (2026) halla TSFM superiores en el agregado pero con excepciones (Kairos peor que Seasonal Naive); Wang (2020) mejora con GNN pero con error creciente. **En el corpus recuperado no hay evidencia de que la arquitectura más compleja sea sistemáticamente mejor.**
2. **La referencia importa.** Peralta (2022) usa una media de las últimas observaciones demasiado débil; Montalvo (2022) usa persistencia y la ventaja de los modelos profundos se hace clara desde ~4 h; Milli (2026) muestra que siete modelos competitivos quedan a <2 % entre sí y a 0,1–1,9 % de persistencia. **Sin persistencia o climatología no puede dimensionarse la ganancia de un modelo.**
3. **Generalización geográfica.** Mamani (2026) pasa de R² 0,90 en Arequipa a 0,55 en Ciudad de México; Bharadwaj (2026) muestra que las redes más contaminadas son las más difíciles y que un benchmark europeo o estadounidense parecería funcionar bien sin validar esos casos. **En los casos recuperados, la transferibilidad no está demostrada.**
4. **Episodios extremos.** Hoyos (2021), Peña-Ancavil (2026), Berlinghieri (2026) y Aira (2026) coinciden en que los modelos siguen la tendencia media pero no reproducen por completo los picos; las métricas agregadas los ocultan y la cobertura de intervalos cae justo en esos estratos. La afirmación se limita a los episodios y estaciones analizados en esos trabajos.
5. **Preprocesamiento y target.** Milli (2026) muestra que suavizar o limpiar atípicos puede empeorar el pronóstico real y, si se evalúa contra la serie limpia, **parecer** mejor sin fuga de test. Es un riesgo análogo al que debe verificarse en Carlés 2023/2024, sobre todo si el AQI de 2024 se calcula sobre PM2,5 corregida por humedad; no es un error demostrado en esos artículos.
6. **Métricas.** MAPE con ceros (Carlés 2023), «accuracy» sin definición (Carlés 2024) y comparaciones de MAPE entre datasets distintos son problemas de reporte. El R² negativo (Mamani 2026; Peña-Ancavil 2026) no es un error: es un resultado válido que indica desempeño peor que la media de referencia. En el corpus recuperado no se observa un estándar regional único de reporte.

---

## 8. Brechas y agenda para la tesis

1. **Espacio paraguayo.** En la evidencia recuperada no se identificó un estudio paraguayo de pronóstico de PM2,5 con protocolo causal completo, referencias y test intocado. La tesis puede aportar evidencia en ese espacio, sin afirmar que el vacío sea absoluto.
2. **Reproducibilidad.** Entre los estudios recuperados, Aira (2026), Peralta (2022), Wang (2020), Bharadwaj (2026) y Berlinghieri (2026) declaran código y/o datos públicos; Montalvo (2022) y Mamani (2026) publican datos parciales. En el resto no se pudo verificar que el pipeline sea reconstruible con la información publicada. La tesis debería publicar pipeline, splits y hashes.
3. **Evaluación.** Adoptar el protocolo de §3.4 y reportar por estratos de concentración, no solo medias. Incluir persistencia y climatología; usar MAE/RMSE contra observaciones sin preprocesar; documentar MAPE o omitirlo.
4. **Horizontes.** La comparación 6/12/24 h de Carlés es razonable para alerta; el horizonte t+1 de 10 min (Mamani) corresponde a *nowcast* (corto plazo inmediato) y no es directamente comparable con 6–24 h. La tesis debería fijar horizontes operativos y justificarlos.
5. **Transferencia.** La caída R² 0,90 → 0,55 (Mamani) sugiere que la validación externa es necesaria si se pretende generalizar. Para Asunción, la comparación con otras redes sudamericanas debe ser explícitamente cualitativa.
6. **Modelos fundacionales.** Los TSFM son una línea viable y barata de evaluar como referencia adicional, pero no sustituyen la validación local. En el corpus recuperado no se identificó un experimento zero-shot equivalente para Asunción; evaluarlo sería un aporte local de bajo costo, sin presumir novedad internacional.
7. **Física.** La integración CTM–ML, la asimilación y el transporte atmosférico quedan para EA5; EA4 solo debe dejar identificados los cruces (p. ej., Wang 2020 usa viento; López-Restrepo 2020 usa EnKF).

---

## 9. Referencias citadas

- Aira, J. (2026). *When Does Model Complexity Pay? Multi-Horizon NO₂ Forecasting in the Sparse Monitoring Network of the City of Buenos Aires.* Research Square. DOI 10.21203/rs.3.rs-10657454/v1.
- Berlinghieri, R.; Burt, D. R.; Giani, P.; Fiore, A.; Broderick, T. (2026). *Are Hourly PM2.5 Forecasts Sufficiently Accurate to Plan Your Day?* BAMS. DOI 10.1175/bams-d-24-0291.1.
- Bharadwaj, R.; Gupta, M.; Arjunan, P. (2026). *Air Quality Arena.* ICML 2026 Workshop FM4SD; arXiv:2607.19381.
- Carlés, F.; Recalde, C.; Sauer, C.; Bernal, L.; Stalder, D. (2023). *Air Quality Time Series Forecasting Using Machine Learning Algorithms.* CLEI 2023. DOI 10.1109/CLEI60451.2023.10346175.
- Carlés, F.; Stalder, D.; Machuca, A.; Benítez, S.; Recalde, C.; Bernal, L. (2024). *Enhancing Air Quality Prediction and Public Awareness in Asunción.* AMARU/UNA.
- Chabalala, V. et al. (2026). *Spatiotemporal Graph Neural Networks for PM2.5 Concentration Forecasting.* Air 2026, 4(1), 2. DOI 10.3390/air4010002.
- Godoy, A. R. L.; Silva, A. E. A.; Bueno, M. C. (2021). *Application of machine learning algorithms to PM2.5 concentration analysis in the state of São Paulo, Brazil.* RBCIAMB 56(1). DOI 10.5327/Z21769478782.
- Hoyos Cordova, C. et al. (2021). *Air quality assessment and pollution forecasting using artificial neural networks in Metropolitan Lima-Peru.* Scientific Reports 11:24232. DOI 10.1038/s41598-021-03650-9.
- López-Restrepo, S. et al. (2020). *Forecasting PM10 and PM2.5 in the Aburrá Valley (Medellín, Colombia) via EnKF based data assimilation.* Atmospheric Environment. DOI 10.1016/j.atmosenv.2020.117507.
- Mamani-Suclla, P.; Villavicencio-Siu, S.; Arroyo-Paz, A. (2026). *PM2.5/PM10 Forecasting System with Benchmarking of 44 Machine Learning Algorithms and Ensemble Learning Approaches.* Sensors 26(13):4315. DOI 10.3390/s26134315.
- Milli, M. (2026). *Data Preprocessing and Evaluation Pitfalls in Multivariate Time Series Forecasting.* JNSE 22(2). DOI 10.56850/jnse.2053286.
- Montalvo, L. et al. (2022). *An Air Quality Monitoring and Forecasting System for Lima City With Low-Cost Sensors and Artificial Intelligence Models.* Frontiers in Sustainable Cities 4:849762. DOI 10.3389/frsc.2022.849762.
- Peña-Ancavil, E. et al. (2026). *PM2.5 Forecasting in an Urban Environment: A Multi-Horizon Comparison of Statistical and Deep Learning Models in Santiago, Chile.* LACCEI 2026. DOI 10.18687/LACCEI2026.1.1.2736.
- Peralta, B.; Sepúlveda, T.; Nicolis, O.; Caro, L. (2022). *Space-Time Prediction of PM2.5 Concentrations in Santiago de Chile Using LSTM Networks.* Applied Sciences 12(22):11317. DOI 10.3390/app122211317.
- Recalde, C.; Bernal, L.; Rincón, A.; Stalder, D. (2026). *Air quality dataset of particulate matter PM2.5 & PM10 from the monitoring network in Asuncion metropolitan area, Paraguay.* Data in Brief 66:112752. DOI 10.1016/j.dib.2026.112752.
- Wang, S.; Li, Y.; Zhang, J.; Meng, Q.; Meng, L.; Gao, F. (2020). *PM2.5-GNN: A Domain Knowledge Enhanced Graph Neural Network For PM2.5 Forecasting.* SIGSPATIAL '20. DOI 10.1145/3397536.3422208.

---

## 10. Estado de la evidencia y límites de esta revisión

- **Cobertura:** no es una revisión sistemática exhaustiva; es una recuperación dirigida y verificada. Se priorizaron fuentes con PDF accesible y protocolo identificable. Las afirmaciones sobre ausencia de literatura se limitan al corpus recuperado.
- **Fuentes no recuperadas:** López-Restrepo et al. (2020) se registra por metadata y se reserva para EA5; su PDF no se recuperó (el archivo descargado era una página HTML, no un PDF). Sasse et al. (2025) se intentó recuperar y no se recuperó; se usó Milli (2026) como referencia metodológica sobre preprocesamiento y fuga. Recalde et al. (2026) **sí está disponible**: el ejemplar preexistente está en `medicion_atmosferica/Recalde2026.pdf` y se usó para disponibilidad y limitaciones de datos, no para métricas de modelo.
- **Sesgo de publicación:** los estudios con resultados negativos están subrepresentados; Aira (2026), Bharadwaj (2026) y Milli (2026) son valiosos precisamente porque los reportan.
- **Verificación:** los 12 PDFs nuevos archivados se validaron con `pdfinfo`, se les calculó SHA-256 y se comprobó que no duplican los 77 ejemplares previos de la biblioteca IA. El ejemplar de Recalde ya existía y se verificó por separado (16 pp.; SHA-256 `37eaca842f37d6d3d0e48fbbeaf4366df2ec89ffc48d6868223fbc8778b43678`).

---

## 11. Registro de correcciones de interpretación

Esta versión corrige la lectura científica de la versión anterior. El detalle before/after y la base C1–C7 están en `CORRECCIONES_EA4.md`. Resumen:

1. **Predictores históricos vs. fuga.** El `Year` y los retardos del objetivo hasta \(t\) se reclasificaron como predictores admisibles en el origen, con riesgos C1/C3 de estacionariedad, régimen y transportabilidad. No son fuga por sí mismos. Solo el target contemporáneo o futuro, o una ventana que incluya \(t+h\), constituye fuga.
2. **Errores, riesgos y deficiencias.** En Carlés 2023 se distinguen errores de procedimiento demostrados (F1 escalado con todo el dataset, F2 selección con todo el periodo, F5 test usado para seleccionar) de una observación no concluyente (F6 CV) y de deficiencias documentales (F7, F8). En Carlés 2024 se distingue una inconsistencia de reporte (G1), riesgos no verificables (G2–G4, G6) y deficiencias documentales (G5).
3. **CV.** Una CV de 5 pliegues ejecutada después de seleccionar con el test no es una validación independiente; que sea ligeramente mejor que el test no prueba por sí solo fuga ni selección sobre test.
4. **«Accuracy» y R².** No son intercambiables. El 91 %/86 % de Carlés 2024 no se puede convertir en R² 0,94/0,83 ni en porcentaje de aciertos sin definición explícita. Un R² negativo es un resultado válido, no un error de reporte.
5. **Nowcasting.** El t+1 de 10 min de Mamani (2026) es un *nowcast* y no es directamente comparable con horizontes de 6–24 h; eso limita la comparación, no invalida el estudio.
6. **Evaluación contra observaciones preprocesadas.** Milli (2026) muestra que evaluar contra la serie suavizada o limpiada abarata la tarea sin fuga de test. En Carlés 2024, si el AQI se calcula sobre PM2,5 corregida por humedad, el target evaluado es un producto corregido; es un problema C2 de definición del target y comparabilidad, no una fuga demostrada.
7. **Generalizaciones.** Las afirmaciones sobre el vacío paraguayo, la ausencia de estándares, la supremacía de arquitecturas y la reproducibilidad se limitaron al corpus recuperado.
8. **EA4-03.** Recalde et al. (2026) no es una fuente sin PDF: el ejemplar existe en `medicion_atmosferica/Recalde2026.pdf`, tiene 16 pp., SHA-256 verificado y fue estudiado en EA1–EA2. Se corrigió el registro y el uso en el informe.
