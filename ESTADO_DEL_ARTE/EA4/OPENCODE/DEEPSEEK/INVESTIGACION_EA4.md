# Investigación EA4 — Predicción estadística e inteligencia artificial aplicada a la calidad del aire

**Línea:** EA4 (predicción estadística y aprendizaje automático; antecedentes aplicados y comparabilidad).
**Fecha de cierre de esta versión:** 6 de diciembre de 2026.
**Alcance:** revisión bibliográfica de estudios que *predicen* concentraciones o índices de calidad del aire con métodos estadísticos, de aprendizaje automático o de aprendizaje profundo. Se prioriza Paraguay y Sudamérica; se examina con especial detalle la línea Carlés 2023/2024 por sus problemas de fuga de información y de comparabilidad. La integración física/CTM–ML queda reservada a EA5 y no se desarrolla aquí. No se repiten los marcos teóricos C1–C7 ni los antecedentes ya cubiertos en EA1–EA3.

---

## 1. Resumen ejecutivo

1. **El antecedente paraguayo directo es débil en validez interna.** Carlés (2023) reporta MAE de 2,774 / 4,643 / 7,819 para 6 / 12 / 24 h, pero normaliza con el conjunto completo, selecciona variables con todo el periodo, usa el año como predictor, reutiliza el test para elegir configuración y no compara contra persistencia. Carlés (2024) mejora el diseño (modelo multiestación, corrección de humedad), pero introduce dos riesgos temporales —corrección de humedad y recalibración mensual remota contra la embajada de EE. UU.— y reporta métricas internamente inconsistentes (91 %/86 % de «accuracy» frente a R² 0,94/0,83). La comparación 2023 vs. 2024 no es válida como progreso metodológico.
2. **Sudamérica ofrece un corpus pequeño pero metodológicamente informativo.** Perú (Hoyos 2021; Montalvo 2022; Mamani 2026) y Chile (Peralta 2022; Peña-Ancavil 2026) concentran los mejores ejemplos: validación cronológica, baselines explícitos y, en Mamani, validación externa en otra ciudad. Argentina (Aira 2026) aporta el mejor protocolo causal de la región. Brasil (Godoy 2021) aporta análisis estadístico exploratorio, no pronóstico.
3. **La literatura internacional muestra tres patrones consistentes:** (i) los modelos profundos solo superan a baselines triviales por márgenes pequeños y sensibles al horizonte; (ii) los benchmarks multirregión revelan que el desempeño se degrada justo donde la contaminación es peor; (iii) la evaluación agregada oculta los episodios extremos, que son el objeto de interés sanitario.
4. **La fuga de información no se limita al escalado.** Milli (2026) demuestra que el preprocesamiento que modifica la serie objetivo (suavizado, eliminación de atípicos) cambia el MAE entre 5 % y 93 %, y que evaluar contra la serie preprocesada reduce el MAE reportado entre 4 % y 55 % sin fuga de test. En PM2,5 horario, la diferencia entre modelos competitivos fue < 2 %. Es decir: **el protocolo de preprocesamiento y evaluación pesa más que la elección de modelo**.
5. **Implicación para la tesis:** cualquier comparación con Carlés debe reconstruir el protocolo, no solo citar métricas. Se requiere: ajuste de transformaciones solo con train, selección de features solo con train, test intocado hasta el informe final, baseline de persistencia/climatología, validación temporal bloqueada, horizonte y agregación explícitos, y métricas contra observaciones sin preprocesar.

---

## 2. Método de esta revisión

- **Fuentes primarias:** PDFs recuperados de editoriales, repositorios institucionales y arXiv/Europe PMC. Cada ejemplar se verificó con `pdfinfo`, se extrajo texto con `pdftotext -layout`, se calculó SHA-256 y se contrastó contra los 77 PDFs de la biblioteca IA para descartar duplicados.
- **Cobertura:** búsquedas en OpenAlex/Crossref por «PM2.5 forecasting Paraguay/South America», «air quality forecasting machine learning», «graph neural network PM2.5», «time series foundation models air quality» y «data leakage time series forecasting». Se recuperaron 12 PDFs válidos y 1 fuente paraguaya sin PDF accesible (Recalde et al., 2026).
- **Criterio de inclusión:** estudios que producen una predicción cuantitativa de un contaminante o índice, con un protocolo de evaluación identificable. Se excluyeron revisiones generales y trabajos puramente descriptivos, salvo que aportaran una lección metodológica (Godoy 2021; Milli 2026).
- **Trazabilidad:** `REGISTRO_FUENTES_EA4.tsv`, con referencia, DOI/identificador, versión, procedencia, ruta en biblioteca, páginas, SHA-256, estado y localizadores.

---

## 3. Antecedentes inmediatos: Carlés 2023 y Carlés 2024

### 3.1 Carlés et al. (2023), CLEI

**Referencia.** Carlés, F.; Recalde, C.; Sauer, C.; Bernal, L.; Stalder, D. (2023). *Air Quality Time Series Forecasting Using Machine Learning Algorithms.* CLEI 2023. DOI 10.1109/CLEI60451.2023.10346175. 9 pp.

**Diseño.** Predicción de AQI2.5 en 10 estaciones de la red FIUNA (Asunción), 18 meses (2019–2020). Regresión por ventanas con `w ∈ {2, 7, 15}` días, `f ∈ {5, 30, 60}` min y `h ∈ {6, 12, 24}` h. SVR y XGBoost, con búsqueda en rejilla y optimización bayesiana. Partición por estación: meses 1–12 train, 13–15 validación, 16–18 test. Métricas: MAE, MAPE, R², RMSE.

**Resultado reportado.** XGBoost supera a SVR. MAE medio en test: **2,774 / 4,643 / 7,819** para 6 / 12 / 24 h; MAPE: **9,047 / 14,843 / 25,132 %**. La validación cruzada temporal de 5 pliegues arroja MAE medios de **2,607 / 4,375 / 7,569**, *mejores* que el test.

**Auditoría de fuga de información y validez.**

| # | Problema | Evidencia en el artículo | Efecto esperado |
|---|---|---|---|
| F1 | Escalado ajustado con todo el dataset | El `MinMaxScaler` se ajusta antes de partir; los parámetros incorporan test | Fuga leve pero real; infla la estabilidad aparente |
| F2 | Selección de variables con todo el periodo | Spearman con umbrales \|rs\|>0,1 y >0,4 calculado sobre el conjunto completo | Fuga de información del futuro al pasado |
| F3 | `Year` como predictor | El año entra como variable de entrada | Aprende tendencias/periodos que no existen en operación |
| F4 | AQI2.5 como feature y como target | El mismo índice aparece en ambos lados | Autopredicción parcial; no es un pronóstico honesto |
| F5 | Test reutilizado para seleccionar | Se elige entre seis configuraciones y se evalúan las 10 estaciones sobre el mismo test | Sesgo de selección; el test deja de ser externo |
| F6 | CV mejor que test | 2,607/4,375/7,569 (CV) < 2,774/4,643/7,819 (test) | Patrón compatible con selección sobre test o con cambio de régimen |
| F7 | Sin baseline trivial | No hay persistencia ni climatología | No se puede saber si el modelo aporta algo |
| F8 | MAPE inválido | Estación 9 con ceros; MAPE no definido y aun así reportado | Métrica engañosa |
| F9 | Comparación cruzada de MAPE | Se compara con estudios de otros datasets/targets | Incomparabilidad |

**Lectura.** El artículo es útil como *punto de partida local* y como inventario de features (PM, AQI, meteorología, tráfico), pero sus números no deben usarse como referencia de desempeño. La combinación F1–F5 basta para invalidar la comparación con modelos externos. La lección transferible es negativa: **un pipeline con fuga puede producir MAE bajos y CV «estable» sin capacidad predictiva real**.

### 3.2 Carlés et al. (2024), AMARU

**Referencia.** Carlés, F.; Stalder, D.; Machuca, A.; Benítez, S.; Recalde, C.; Bernal, L. (2024). *Enhancing Air Quality Prediction and Public Awareness in Asunción.* Póster, AMARU/UNA (Indico contribution 137). 1 p.

**Diseño.** LightGBM con ventana de 1 día y frecuencia horaria. Modelo multiestación generalizado. Añade meteorología y features estadísticos: `pm2_5_6h_max`, `pm2_5_6h_skew`, `pm2_5_6h_std`, `aqi_24h_max`, `aqi_24h_std`. Entrenamiento «desde marzo de 2020»; test abril 2023–abril 2024. Reporta RMSE **5,17 / 9,33**, MAPE **10,51 / 18,07 %**, MAE **3,11 / 5,98**, R² **0,94 / 0,83** para 6 / 12 h.

**Inconsistencias y riesgos.**

| # | Problema | Evidencia | Efecto |
|---|---|---|---|
| G1 | Métrica indefinida | El resumen afirma 91 %/86 % de «accuracy»; la conclusión reporta R² 0,94/0,83 | No se sabe qué se está midiendo |
| G2 | Corrección de humedad | Aplica la corrección κ de Crilley et al. (2018), ausente en 2023 | Cambia el target y rompe comparabilidad |
| G3 | Recalibración remota mensual | Calibración contra la embajada de EE. UU. como «pattern station» | Si usa datos posteriores al origen, es fuga temporal |
| G4 | Features estadísticos sin ventana documentada | `*_6h_*`, `*_24h_*` sin especificar si son centrados o trailing | Si son centrados, usan futuro |
| G5 | Periodo de entrenamiento difuso | «Desde marzo 2020» sin fecha de corte explícita | No se puede reconstruir el split |
| G6 | Test solapado con selección | No se documenta un conjunto de validación separado | Riesgo de selección sobre test |

**Lectura.** El modelo 2024 es más maduro en ingeniería (multiestación, corrección de humedad, app), pero **no demuestra progreso científico frente a 2023**: cambia algoritmo, features, frecuencia, periodo y target. El MAE sube (3,11/5,98 frente a 2,774/4,643), lo que es compatible con un test más difícil y más honesto, no con un retroceso. Sin el protocolo completo, la comparación es indeterminada.

### 3.3 Comparabilidad 2023 vs. 2024

| Dimensión | Carlés 2023 | Carlés 2024 | ¿Comparable? |
|---|---|---|---|
| Algoritmo | SVR / XGBoost | LightGBM | No |
| Target | AQI2.5 | AQI (¿2.5?) con corrección de humedad | No |
| Features | PM, AQI, meteo, tráfico; `Year` | Meteo + estadísticos + ¿contaminantes? | No |
| Ventana / frecuencia | 2–15 días / 5–60 min | 1 día / 1 h | No |
| Split | 12 train / 3 val / 3 test (meses) | «desde 2020» / abr 2023–abr 2024 | No |
| Unidad | Por estación | Multiestación generalizado | No |
| Métrica principal | MAE, MAPE | RMSE, MAPE, MAE, R² | Parcial |
| Baselines | Ninguno | Ninguno | No |

**Conclusión.** La afirmación de mejora entre 2023 y 2024 no está sostenida. Lo que sí puede sostenerse es que 2024 incorpora dos decisiones potencialmente correctas (corrección de humedad y modelo multiestación) y dos riesgos nuevos (recalibración y features temporales no documentados). Para la tesis, **2023 y 2024 deben citarse como antecedentes locales, no como benchmarks**.

### 3.4 Protocolo mínimo que se desprende de la auditoría

1. Ajustar imputación, escalado, selección de features y calibración **solo con train**; congelarlos antes del test.
2. Prohibir el target y sus derivados como features; prohibir `Year` salvo que se justifique como tendencia causal.
3. Separar **validación** (selección) de **test** (informe); un solo uso del test.
4. Reportar **persistencia** y **climatología estacional** como baselines obligatorios.
5. Validación temporal bloqueada o *walk-forward* con recalibración causal.
6. Métricas contra observaciones **sin preprocesar**; MAE/RMSE como principales, MAPE solo si no hay ceros y con denominador documentado.
7. Declarar horizonte, agregación temporal y unidad espacial; no comparar MAPE entre estudios con targets distintos.
8. Documentar ventanas de features estadísticos (trailing, no centradas) y fechas de corte.

---

## 4. Corpus sudamericano

### 4.1 Paraguay

**Recalde, C.; Bernal, L.; Rincón, A.; Stalder, D. (2026).** *Air quality dataset of particulate matter PM2.5 & PM10 from the monitoring network in Asuncion metropolitan area, Paraguay.* Data in Brief. DOI 10.1016/j.dib.2026.112752.

- Descriptor de datos de la red metropolitana de Asunción; documenta PM2,5 y PM10, cobertura y limitaciones. Es el antecedente natural para justificar disponibilidad y calidad de datos en la tesis.
- **Estado:** PDF no recuperado (ScienceDirect/Europe PMC bloquearon la descarga). Se registra metadata y se deja constancia; no se usa para cifras.
- **Uso:** citar para disponibilidad de datos y para la discusión de vacíos/continuidad de la red; no para resultados de modelo.

No se localizaron otros estudios paraguayos de *pronóstico* cuantitativo con evaluación fuera de muestra además de Carlés 2023/2024. Esto confirma el vacío que justifica la tesis.

### 4.2 Perú

**Hoyos Cordova, C.; Niño Lopez Portocarrero, M.; Salas, R.; Torres, R.; Canas Rodrigues, P.; López-Gonzales, J. L. (2021).** *Air quality assessment and pollution forecasting using artificial neural networks in Metropolitan Lima-Peru.* Scientific Reports 11:24232. DOI 10.1038/s41598-021-03650-9. 19 pp.

- **Target:** PM10; 5 estaciones (ATE, CDM, CRB, HCH, SMP); pronóstico **1 h adelante**.
- **Modelos:** MLP y LSTM; dos esquemas: Hold-Out (últimos 60 días) y Blocked Nested Cross-Validation (BNCV) con ventana deslizante y reentrenamiento incremental.
- **Resultados:** el desempeño es bueno en estaciones de contaminación baja/media (p. ej. SMP MAE ≈ 10,1; CRB ≈ 6,5) y malo en estaciones críticas (ATE MAE ≈ 27,5; HCH ≈ 41,5). El RMSE duplica el MAE por valores extremos. Al filtrar la componente irregular, el MAE cae a 1,3–4,3 con LSTM (1,6–6,4 con MLP) y el Spearman sube a ≈0,97–0,99: **el componente irregular es lo que no se puede predecir**.
- **Lección:** separar señal regular de episodios; reportar métricas por estación; no agregar estaciones críticas con limpias. El propio artículo concluye que el LSTM con BNCV se adapta mejor a episodios críticos, pero la mejora es modesta.

**Montalvo, L.; Fosca, D.; Paredes, D.; Abarca, M.; Saito, C.; Villanueva, E. (2022).** *An Air Quality Monitoring and Forecasting System for Lima City With Low-Cost Sensors and Artificial Intelligence Models.* Frontiers in Sustainable Cities 4:849762. DOI 10.3389/frsc.2022.849762. 15 pp.

- **Target:** CO, NO2 y PM2,5; red de sensores de bajo costo; pronóstico a **6 h**.
- **Modelos:** CNN, LSTM, GRU; predicción espacial IDW y kriging ordinario (OK); baseline de persistencia.
- **Resultados (RMSE 6 h):** PM2,5 LSTM 13,62 vs. persistencia 15,74; NO2 LSTM 11,63 vs. 15,99; CO CNN 364,46 vs. 500,55. La persistencia es un baseline exigente en 1–3 h; la ventaja profunda aparece desde ~4 h.
- **Lección:** en redes de bajo costo, la arquitectura aporta poco frente a persistencia en el corto plazo; el valor está en el horizonte medio y en la cobertura espacial. Útil para justificar la inclusión de persistencia y de validación espacial.

**Mamani-Suclla, P.; Villavicencio-Siu, S.; Arroyo-Paz, A. (2026).** *PM2.5/PM10 Forecasting System with Benchmarking of 44 Machine Learning Algorithms and Ensemble Learning Approaches.* Sensors 26(13):4315. DOI 10.3390/s26134315. 44 pp.

- **Target:** PM2,5 y PM10; Arequipa; red IoT de 4 nodos, resolución **10 min**; horizonte **t+1** (10 min).
- **Diseño:** split temporal 70/30, `TimeSeriesSplit` con k=5, 44 algoritmos, stacking con Ridge. Reporta MAE, RMSE, R², MAPE y tiempo.
- **Resultados:** Stacking Ridge K-Fold: PM2,5 RMSE **1,98**, R² **0,9019**; PM10 RMSE **3,01**, R² **0,9170**. Modelos lineales y estadísticos clásicos con R² bajo o negativo.
- **Validación externa:** al aplicar el modelo a un dataset de Ciudad de México, el R² cae a **0,554** (y el stacking sin K-Fold a valores negativos). Es uno de los pocos trabajos sudamericanos que reporta explícitamente la caída de generalización.
- **Lección:** un benchmark amplio y un R² alto en t+1 no implican transferibilidad. El horizonte de 10 min es un *nowcast*, no un pronóstico operativo; no debe compararse con horizontes de 6–24 h. Aun así, es el mejor ejemplo regional de benchmarking reproducible y de validación externa.

### 4.3 Chile

**Peralta, B.; Sepúlveda, T.; Nicolis, O.; Caro, L. (2022).** *Space-Time Prediction of PM2.5 Concentrations in Santiago de Chile Using LSTM Networks.* Applied Sciences 12(22):11317. DOI 10.3390/app122211317. 24 pp.

- **Target:** PM2,5 en 11 estaciones SINCA; entrada: PM2,5, PM10, NO2, temperatura, viento, humedad, hora y coordenadas.
- **Diseño:** train 2012, test 2013; predicción **espacio-temporal** dejando fuera la estación objetivo (sus datos se enmascaran), con 7 estaciones cercanas o las 11.
- **Modelos:** regresión lineal, FFN, LSTM, GRU, LSTM apilada (LSTM-4); baseline de media del último valor.
- **Resultados:** 1 h, 7 estaciones: R² medio **0,741**, RMSE 9,85, MAE 4,40 (LSTM-4). Con 11 estaciones: R² **0,657**, RMSE 10,93. A 24 h el R² cae a **0,38**. El baseline de media del último valor es muy malo (R² ≈ 0,002 en 7 estaciones; −0,501 en 11).
- **Lección:** la predicción espacial sin historia de la estación objetivo es más difícil que la temporal pura; las estaciones lejanas degradan el modelo. El baseline elegido (media del último valor) es demasiado débil; falta persistencia real. Reporta código en GitHub.

**Peña-Ancavil, E.; Angulo, C.; Puebla, P.; Contreras, C.; Da-Costa-Vellozo, V. (2026).** *PM2.5 Forecasting in an Urban Environment: A Multi-Horizon Comparison of Statistical and Deep Learning Models in Santiago, Chile.* LACCEI 2026. DOI 10.18687/LACCEI2026.1.1.2736. 9 pp.

- **Target:** PM2,5 diario; serie 2010–2025; univariada.
- **Diseño:** train 2010–2023, validación 2024, test 2025; *walk-forward* con ventana expansiva para ARIMA/SARIMA; LSTM entrenada por horizonte y evaluada en ventanas deslizantes sin reentrenamiento completo. Horizontes **1, 7, 14, 21 y 28 días**.
- **Modelos:** Seasonal Naive semanal, ARIMA, SARIMA, LSTM.
- **Resultados (RMSE / R²):** LSTM 7,61/0,754 (1 d) → 12,98/0,284 (28 d); ARIMA 7,78/0,743 → 13,33/0,245; SARIMA 7,82/0,740 → 13,37/0,240; Seasonal Naive 14,24/0,138 → 16,13/−0,106.
- **Lección:** el LSTM gana por márgenes pequeños a horizontes cortos y pierde capacidad explicativa rápido; el baseline ingenuo es claramente peor, pero **ningún modelo reproduce los picos**. Es un ejemplo regional de comparación multi-horizonte con partición cronológica honesta, aunque la diferencia operativa entre LSTM y ARIMA es mínima (ΔRMSE ≈ 0,17–0,35).

### 4.4 Argentina

**Aira, J. (2026).** *When Does Model Complexity Pay? Multi-Horizon NO₂ Forecasting in the Sparse Monitoring Network of the City of Buenos Aires.* Preprint Research Square. DOI 10.21203/rs.3.rs-10657454/v1. 28 pp.

- **Target:** NO2 en 3 estaciones oficiales de CABA; 2019–2025; horizontes **24, 48 y 72 h**.
- **Diseño:** protocolo causal explícito: 2025 reservado para inferencia primaria; validación cruzada bloqueada de 8 pliegues; test temporal; corrección HAC/Newey–West y Diebold–Mariano; *bootstrap* de bloques; conformal prediction.
- **Modelos:** persistencia (y variante semanal), SARIMA, SARIMAX, Ridge, Random Forest, XGBoost, LSTM/GRU; ablaciones de meteorología y satélite TROPOMI.
- **Resultados:** XGBoost supera a SARIMA solo a 24 h (RMSE **7,03 vs. 7,39 ppb**; ΔRMSE −0,36; p = 0,004). A 48 y 72 h no hay diferencia detectable. El satélite no aporta mejora. La cobertura de los intervalos conformales cae al **40,2 %** en el estrato >35 ppb, justo donde importa. La ventaja de XGBoost es pequeña y dependiente del año (Ridge gana en 2020, 2023 y marginalmente 2021).
- **Lección:** es el mejor modelo metodológico de la región: declara fuga, separa validación de test, incluye baselines, prueba significancia y reporta resultados negativos. Debe citarse como referencia de protocolo, no de arquitectura.

### 4.5 Brasil y Colombia

**Godoy, A. R. L.; Silva, A. E. A.; Bueno, M. C. (2021).** *Application of machine learning algorithms to PM2.5 concentration analysis in the state of São Paulo, Brazil.* Revista Brasileira de Ciências Ambientais 56(1). DOI 10.5327/Z21769478782. 14 pp.

- 21 estaciones CETESB, 2017–2019; medias mensuales; **K-medoids** y **reglas de asociación** con meteorología. No es un modelo de pronóstico: identifica clústeres urbano/industrial, ciclo estacional y asociaciones con temperatura, humedad y viento.
- **Uso:** antecedente de análisis estadístico regional y de estructura espacial; no comparable en métricas de pronóstico.

**López-Restrepo, S. et al. (2020).** *Forecasting PM10 and PM2.5 in the Aburrá Valley (Medellín, Colombia) via EnKF based data assimilation.* Atmospheric Environment. DOI 10.1016/j.atmosenv.2020.117507.

- Asimilación de datos con filtro de Kalman por conjuntos. Se registra como antecedente regional de predicción con componente físico; **su desarrollo corresponde a EA5**, no se usa aquí para comparar ML puro. PDF no recuperado (repositorio bloqueado).

---

## 5. Corpus internacional de referencia

### 5.1 Estadística clásica, ensembles y benchmarks

**Mamani et al. (2026)** ya cubre el benchmark amplio de 44 algoritmos y la validación externa (ver §4.2). Es el ejemplo más claro de que los árboles/boosting dominan en datos tabulares de sensores de bajo costo, y de que el stacking solo generaliza si se valida temporalmente.

**Bharadwaj, R.; Gupta, M.; Arjunan, P. (2026).** *Air Quality Arena: A Large-Scale Multi-Region Ground Monitoring Dataset and Benchmark for Air Quality Forecasting with Time-Series Foundation Models.* ICML 2026 Workshop FM4SD; arXiv:2607.19381v1. 20 pp.

- **Datos:** 6 redes oficiales (EE. UU., India, China, Reino Unido, México, Francia/Alemania), 7 países, 4 continentes, 6 contaminantes, jul 2022–jun 2025, >14.000 series estación-contaminante.
- **Benchmark:** 11 TSFM y 6 baselines clásicos; evaluación zero-shot para TSFM y ajuste supervisado por red/contaminante para los baselines.
- **Resultados (MASE normalizado por Seasonal Naive):** VisionTS++ **0,7785**, TiRex 0,7825, TimesFM-2.5 0,7831, Moirai-2 0,7916, Chronos-2 0,7929; PatchTST 0,8300; AutoETS 0,8949; LightGBM 0,9268; Seasonal Naive 1,0000; Kairos 1,0121 (peor que el ingenuo).
- **Hallazgos:** los TSFM zero-shot superan a los baselines clásicos; el material particulado es más predecible que NO2/CO, y SO2/O3 son los más difíciles. En la red india CPCB —la más contaminada— DLinear y PatchTST **no superan** a Seasonal Naive, lo que indica dificultad intrínseca, no solo cambio de dominio.
- **Lección:** un benchmark solo europeo/estadounidense sobreestima el desempeño; la evaluación debe incluir redes contaminadas y múltiples contaminantes. Los TSFM son una alternativa real, pero su ventaja depende del contaminante y de la red.

### 5.2 Arquitecturas secuenciales, atención y grafos

**Wang, S.; Li, Y.; Zhang, J.; Meng, Q.; Meng, L.; Gao, F. (2020).** *PM2.5-GNN: A Domain Knowledge Enhanced Graph Neural Network For PM2.5 Forecasting.* SIGSPATIAL '20. DOI 10.1145/3397536.3422208. 11 pp.

- **Datos:** 184 ciudades de China (KnowAir), 2015–2018; predicción a **72 h** con meteorología futura.
- **Modelo:** grafo dirigido con conocimiento de dominio (dirección del viento, montañas) y módulo temporal de largo alcance.
- **Resultados (RMSE / MAE):** a 24 h 20,16/15,91; 48 h 32,11/25,68; 72 h 44,36/36,32. Supera a MLP, LSTM, GC-LSTM y nodesFC-GRU en casi todas las métricas; el texto señala sobreajuste en nodesFC-GRU.
- **Lección:** el conocimiento físico (transporte por viento) mejora la GNN; pero el error crece fuerte con el horizonte y el benchmark es una sola región. El código y el dataset KnowAir están disponibles.

**Chabalala, V. et al. (2026).** *Spatiotemporal Graph Neural Networks for PM2.5 Concentration Forecasting.* Air 2026, 4(1), 2. DOI 10.3390/air4010002. 20 pp.

- **Datos:** Suiza (8 estaciones NABEL) y Gauteng, Sudáfrica (8 estaciones), 2016–2021; ST-GNN con índices hiperespectrales de teledetección.
- **Resultados:** Suiza RMSE 1,4660 → 1,4591 y MAE 1,1147 → 1,1053 al añadir índices espectrales; Gauteng RMSE 6,3486 → 6,2319 y MAE 4,4891 → 4,4066. La mejora es **marginal**. A 1 día, el conjunto sin índices es levemente mejor; con índices mejora desde 2 días.
- **Lección:** la teledetección puede aportar a horizontes medios, pero el efecto es pequeño y dependiente de la región. El caso sudafricano es un antecedente relevante para redes dispersas de países del Sur Global.

### 5.3 Modelos fundacionales de series temporales

**Bharadwaj et al. (2026)** es el benchmark principal (ver §5.1). Aporta evidencia de que los TSFM zero-shot son competitivos y a veces superiores a modelos ajustados, pero también de que:
- la ventaja se concentra en contaminantes «fáciles» (PM, CO, NO2);
- en redes de alta contaminación el rendimiento cae;
- los modelos multimodales (VisionTS++, que convierte la serie en imagen) lideran;
- el *prompt* / longitud de contexto importa (Kairos, optimizado para contextos largos, rinde mal con 168 h).

### 5.4 Evaluación orientada a decisiones y fuga de información

**Berlinghieri, R.; Burt, D. R.; Giani, P.; Fiore, A.; Broderick, T. (2026).** *Are Hourly PM2.5 Forecasts Sufficiently Accurate to Plan Your Day? Individual Decision Making in the Face of Increasing Wildfire Smoke.* Bulletin of the American Meteorological Society. DOI 10.1175/bams-d-24-0291.1; arXiv:2409.05866v2. 20 pp.

- **Diseño:** evalúa 6 pronósticos operativos (HRRR-Smoke, CAMS, GEOS-CF, NAQFC, HAQES ensemble y Aurora AI) en EE. UU. contiguo durante la temporada de incendios 2023.
- **Aporte:** métricas orientadas a decisiones individuales (¿salir? ¿a qué hora?), no solo MAE/RMSE agregados. Introduce una evaluación de «mejor hora» y penaliza los errores en episodios.
- **Resultados:** ningún pronóstico es uniformemente mejor; todos aportan información sobre la timing, pero fallan en magnitud y duración de los picos. El ensemble y el modelo de IA son competitivos, no dominantes. Código y datos públicos.
- **Lección:** la métrica agregada oculta lo que importa; hay que evaluar por estratos de concentración y por decisión. Es el contrapunto internacional a la obsesión por RMSE medio.

**Milli, M. (2026).** *Data Preprocessing and Evaluation Pitfalls in Multivariate Time Series Forecasting.* Journal of Naval Sciences and Engineering 22(2). DOI 10.56850/jnse.2053286. 23 pp.

- **Diseño:** PM2,5 horario de Pekín; 5 etapas de preprocesamiento (imputación, detección de anomalías, encoding, normalización, suavizado), 10 modelos (LR, RF, XGBoost, LSTM, GRU, ARIMAX, Prophet, kNN, etc.), 17 configuraciones; parámetros aprendidos solo con 2010–2013 y test 2014 con información causal.
- **Resultados:** el suavizado **aumenta** el MAE de todos los modelos entre 5 % y 93 %; la eliminación estadística de atípicos hasta 35 %; evaluar contra la serie preprocesada reduce el MAE reportado entre 4 % y 55 % **sin fuga de test**. La diferencia entre modelos competitivos es < 2 %; la persistencia queda en 11,96 µg/m³ y los mejores modelos en 11,73–11,94.
- **Lección:** el preprocesamiento y el target de evaluación son fuentes de optimismo tan importantes como la fuga clásica. Es la referencia metodológica más directamente aplicable a la auditoría de Carlés.

---

## 6. Tabla comparativa de estudios

| Estudio | Ciudad / red | Target | Modelos | Horizonte | Validación | Baselines | Resultado clave | Datos |
|---|---|---|---|---|---|---|---|---|
| Carlés 2023 | Asunción, 10 est. FIUNA | AQI2.5 | SVR, XGBoost | 6/12/24 h | 12/3/3 meses por estación | Ninguno | MAE 2,77/4,64/7,82; fuga múltiple | No público |
| Carlés 2024 | Asunción, multiestación | AQI (corregido) | LightGBM | 6/12 h | «desde 2020» / abr 2023–abr 2024 | Ninguno | MAE 3,11/5,98; R² 0,94/0,83 | No público |
| Recalde 2026 | Asunción, red metropolitana | PM2,5/PM10 | — (dataset) | — | — | — | Descriptor de datos | Público (Mendeley) |
| Hoyos 2021 | Lima, 5 est. | PM10 | MLP, LSTM | 1 h | Hold-Out + BNCV | Persistencia implícita | MAE 6,5–41,5 según estación; irregular no predecible | No público |
| Montalvo 2022 | Lima, bajo costo | CO, NO2, PM2,5 | CNN, LSTM, GRU | 6 h | 80/20 + LOOC espacial | Persistencia | PM2,5 RMSE 13,62 vs 15,74 | Parcial |
| Mamani 2026 | Arequipa, IoT 4 nodos | PM2,5, PM10 | 44 algoritmos + stacking | t+1 (10 min) | 70/30 temporal + TS-CV k=5 | Modelos clásicos | R² 0,90 local; 0,55 en México | Parcial |
| Peralta 2022 | Santiago, 11 est. | PM2,5 | LR, FFN, LSTM, GRU, LSTM-4 | 1 h, 24 h | 2012 train / 2013 test | Media del último valor | R² 0,741 (7 est.) / 0,657 (11); 0,38 a 24 h | GitHub |
| Peña-Ancavil 2026 | Santiago, 1 est. | PM2,5 diario | Seasonal Naive, ARIMA, SARIMA, LSTM | 1–28 d | 2010–2023 / 2024 / 2025 | Seasonal Naive | RMSE 7,61→12,98; R² 0,754→0,284 | No público |
| Aira 2026 | Buenos Aires, 3 est. | NO2 | Persistencia, SARIMA(X), Ridge, RF, XGBoost, LSTM/GRU | 24/48/72 h | CV bloqueada + 2025 test | Persistencia | XGBoost 7,03 vs SARIMA 7,39 a 24 h; nada a 48–72 h | Público |
| Godoy 2021 | São Paulo, 21 est. | PM2,5 mensual | K-medoids, reglas | — | — | — | Clústeres y asociaciones | CETESB |
| Wang 2020 | China, 184 ciudades | PM2,5 | PM2.5-GNN + 4 baselines | 72 h | Train/val/test temporal | MLP, LSTM, GC-LSTM, nodesFC-GRU | RMSE 20,16 / 32,11 / 44,36 | KnowAir público |
| Chabalala 2026 | Suiza y Gauteng | PM2,5 | ST-GNN | 1–6 d | Train/val/test | Con/sin índices espectrales | RMSE 1,46 / 6,23; mejora marginal | No público |
| Bharadwaj 2026 | 7 países, 6 redes | 6 contaminantes | 11 TSFM + 6 baselines | corto plazo | Benchmarkzero-shot/supervisado | Seasonal Naive, AutoETS, LightGBM, etc. | VisionTS++ MASE 0,7785 | Público |
| Berlinghieri 2026 | EE. UU. (CONUS) | PM2,5 | 6 pronósticos operativos | horario | Temporada 2023 | Entre modelos | Ninguno domina; fallan picos | Público |
| Milli 2026 | Pekín | PM2,5 | 10 modelos | 1 h | 2010–2013 / 2014 causal | Persistencia | Preprocesamiento > elección de modelo | Público |

---

## 7. Contradicciones y resultados negativos

1. **Complejidad vs. beneficio.** Aira (2026) encuentra ventaja de XGBoost solo a 24 h y ninguna a 48–72 h; Peña-Ancavil (2026) encuentra LSTM apenas por encima de ARIMA/SARIMA; Bharadwaj (2026) halla TSFM superiores pero con excepciones (Kairos peor que Seasonal Naive); Wang (2020) mejora con GNN pero con error creciente. **No hay evidencia de que la arquitectura más compleja sea sistemáticamente mejor.**
2. **El baseline importa.** Peralta (2022) usa una media del último valor demasiado débil; Montalvo (2022) usa persistencia y la ventaja profunda aparece solo desde ~4 h; Milli (2026) muestra que siete modelos competitivos quedan a <2 % entre sí y a 0,1–1,9 % de persistencia. **Sin persistencia/climatología, los resultados no son interpretables.**
3. **Generalización geográfica.** Mamani (2026) pasa de R² 0,90 en Arequipa a 0,55 en Ciudad de México; Bharadwaj (2026) muestra que las redes más contaminadas son las más difíciles y que un benchmark europeo sobreestima el rendimiento. **La transferibilidad no está demostrada.**
4. **Episodios extremos.** Hoyos (2021), Peña-Ancavil (2026), Berlinghieri (2026) y Aira (2026) coinciden: los modelos siguen la tendencia media pero **no reproducen los picos**; las métricas agregadas los ocultan y la cobertura de intervalos cae justo en esos estratos.
5. **Preprocesamiento.** Milli (2026) invierte la intuición habitual: suavizar o limpiar atípicos puede empeorar el pronóstico real y, si se evalúa contra la serie limpia, **parecer** mejor. Esto es exactamente el riesgo de Carlés 2023/2024.
6. **Métricas.** MAPE con ceros (Carlés 2023), «accuracy» sin definición (Carlés 2024), R² negativo (Mamani 2026; Peña-Ancavil 2026) y comparaciones de MAPE entre datasets distintos son problemas recurrentes. La literatura regional no tiene un estándar de reporte.

---

## 8. Brechas y agenda para la tesis

1. **Vacío paraguayo.** No existe un estudio paraguayo de pronóstico de PM2,5 con protocolo causal completo, baselines y test intocado. La tesis puede llenar ese vacío sin competir en tamaño de red.
2. **Reproducibilidad.** Solo Aira (2026), Peralta (2022), Wang (2020) y Bharadwaj (2026) publican código/datos de forma verificable. La tesis debería publicar pipeline, splits y hashes.
3. **Evaluación.** Adoptar el protocolo de §3.4 y reportar por estratos de concentración, no solo medias. Incluir persistencia y climatología; usar MAE/RMSE contra observaciones sin preprocesar; documentar MAPE o omitirlo.
4. **Horizontes.** La comparación 6/12/24 h de Carlés es razonable para alerta; los horizontes de 1–10 min (Mamani) son nowcast y no deben mezclarse. La tesis debería fijar horizontes operativos y justificarlos.
5. **Transferencia.** La caída R² 0,90 → 0,55 (Mamani) sugiere que la validación externa es obligatoria si se pretende generalizar. Para Asunción, la comparación con otras redes sudamericanas debe ser explícitamente qualitativa.
6. **Modelos fundacionales.** Los TSFM son una línea viable y barata de evaluar como baseline adicional, pero no sustituyen la validación local. Un experimento zero-shot con Chronos/TimesFM sobre la serie de Asunción sería un aporte novedoso y de bajo costo.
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
- Recalde, C.; Bernal, L.; Rincón, A.; Stalder, D. (2026). *Air quality dataset of particulate matter PM2.5 & PM10 from the monitoring network in Asuncion metropolitan area, Paraguay.* Data in Brief. DOI 10.1016/j.dib.2026.112752.
- Wang, S.; Li, Y.; Zhang, J.; Meng, Q.; Meng, L.; Gao, F. (2020). *PM2.5-GNN: A Domain Knowledge Enhanced Graph Neural Network For PM2.5 Forecasting.* SIGSPATIAL '20. DOI 10.1145/3397536.3422208.

---

## 10. Estado de la evidencia y límites de esta revisión

- **Cobertura:** no es una revisión sistemática exhaustiva; es una recuperación dirigida y verificada. Se priorizaron fuentes con PDF accesible y protocolo identificable.
- **Fuentes no recuperadas:** Recalde et al. (2026) y López-Restrepo et al. (2020) se registran por metadata; no se usaron para cifras. Sasse et al. (2025) y Millı (2026) se intentaron; solo el segundo se recuperó.
- **Sesgo de publicación:** los estudios con resultados negativos están subrepresentados; Aira (2026), Bharadwaj (2026) y Milli (2026) son valiosos precisamente porque los reportan.
- **Verificación:** todos los PDFs archivados se validaron con `pdfinfo`, se les calculó SHA-256 y se comprobó que no duplican los 77 ejemplares previos de la biblioteca IA.
