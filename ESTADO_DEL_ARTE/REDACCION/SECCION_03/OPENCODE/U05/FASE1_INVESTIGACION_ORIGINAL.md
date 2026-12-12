# U05 — Fase 1: investigación independiente de las fuentes primarias

Fecha de cierre: 11 de diciembre de 2026.  
Alcance: Peralta et al. (2022), Mamani-Suclla et al. (2026) y Bharadwaj et al. (2026), junto con los materiales de datos o código enlazados que fueron necesarios para resolver dudas metodológicas. Esta fase se realizó antes de consultar la versión de referencia de la memoria y sin consultar productos de otros agentes.

## 1. Peralta et al. (2022)

### Diseño comprobado

- El estudio utiliza registros horarios de PM2.5 y variables meteorológicas de Santiago. El año 2012 se destina al entrenamiento y 2013 a la prueba; el conjunto de 2013 se subdivide en 30 % para validación y 70 % para evaluación final (artículo, §4.4.1 y §5).
- Cada ejemplo recibe 24 horas previas. Se estudian dos tareas: pronóstico a una hora y producción simultánea de las 24 salidas comprendidas entre `t+1` y `t+24`. La segunda no debe describirse como una única predicción del promedio diario.
- Se comparan configuraciones con las siete estaciones cercanas y con las once estaciones disponibles. Los modelos tabulados son regresión lineal, FFN, LSTM, GRU y la red apilada LSTM-4.
- En el horizonte de una hora, LSTM-4 alcanza un R² medio de 0,741 con siete estaciones y 0,657 con once (tablas 7 y 8, pp. 13–14). Para 24 horas, el mejor R² medio es aproximadamente 0,38 tanto con siete como con once estaciones; el artículo aclara que el valor resume 24 R², uno por hora de adelanto (tablas 9 y 10, pp. 16–17).

### Alcance espacial y comparadores

- El aporte es un pronóstico espacio-temporal de una estación a partir de información de otras estaciones. El comparador espacial simple promedia las observaciones recientes de PM2.5 de las estaciones de entrada; no constituye un modelo de transporte atmosférico. La discusión también contrasta los resultados con el modelo bayesiano espacio-temporal de Nicolis et al. (2019), pero no lo reimplementa bajo el mismo protocolo.
- El artículo contiene una ambigüedad material sobre la estación objetivo. §4.4.1 y la discusión/conclusión describen el enmascaramiento de su historia durante entrenamiento y prueba; otro pasaje atribuye mejores resultados a considerar entradas de la estación objetivo durante el entrenamiento. Por ello, la publicación no permite certificar de manera inequívoca el protocolo exacto detrás de todas las tablas.

### Código enlazado

- Se inspeccionó estáticamente el cuaderno `space_time.ipynb` en el commit `8e144fc405cb72b3f425d17ffa36aefba433b34a` (SHA-256 del archivo descargado: `13577e441e8efc0733f097ad391a6edcfad83c4b021f1286836e5ce680e0bb66`).
- El cuaderno permite configurar años, horizonte de una o 24 horas, estación objetivo y siete u once estaciones; contiene LSTM-4, GRU, LSTM simple, FFN, regresión lineal y bases simples. Sus valores por defecto son una hora, once estaciones y El Bosque.
- En la ruta ejecutable inspeccionada se eliminan las columnas de la estación elegida y sus filas objetivo del entrenamiento, y luego se la evalúa. El cuaderno respalda, por tanto, un esquema estricto de exclusión de la estación objetivo, pero es una demostración configurada manualmente y no una reproducción automática de todas las tablas ni resuelve la contradicción del artículo.

## 2. Mamani-Suclla et al. (2026)

### Diseño y resultados comprobados

- Los cuatro nodos locales registran PM1.0, PM2.5, PM10, temperatura y humedad cada 10 minutos durante aproximadamente 180 días (§3.3). Los predictores declarados incluyen retardos `t−1`, `t−2` y `t−3` de PM2.5/PM10, variables meteorológicas y variables temporales derivadas (§3.5).
- La tarea principal es `t+1`, equivalente a 10 minutos. Un análisis adicional usa `t+6`, equivalente a 60 minutos, manteniendo configuración, partición y métricas (§4.4 y tabla 9). No corresponde presentar todo el estudio como pronóstico horario.
- El mejor ensamble local, Stacking Ridge K-Fold, informa para PM2.5 R² = 0,9019 y RMSE = 1,98 µg/m³, y para PM10 R² = 0,9170 y RMSE = 3,01 µg/m³ (§4.2). En México, sus R² son 0,5535 y 0,5582; el stacking ordinario obtiene R² negativos en ambos contaminantes (tabla 10, p. 32).

### Validación externa y conjunto de Mendeley

- El conjunto citado (`10.17632/gjvrn32zbm.2`) es un único CSV de la Universidad Iberoamericana, Ciudad de México, con registros horarios de PM2.5, PM10, O3, CO, temperatura y humedad. La versión 2 fue publicada el 16 de noviembre de 2023 bajo CC BY 4.0.
- La inspección estructural del CSV encontró 11.263 marcas horarias únicas entre el 31 de enero de 2022 a las 12:00 y el 30 de mayo de 2023 a las 23:00, sin duplicados y con 365 horas ausentes dentro del intervalo. Esto confirma la diferencia de cadencia, cobertura y localización respecto de Arequipa; no se entrenaron modelos ni se recalcularon métricas.
- El artículo describe para México el mismo preprocesamiento, una partición cronológica propia y la evaluación de los modelos (§3.5), pero después afirma que la validación se realizó sin reentrenamiento, transferencia ni adaptación (§4.5). Ambas descripciones no son compatibles por sí solas. No es posible decidir a partir del texto y los datos publicados si se transfirió un modelo entrenado en Arequipa o si se ajustaron modelos independientes en México.

### Inconsistencias documentales

- Cuatro nodos × 144 registros diarios × 180 días equivalen a 103.680 observaciones, no a las 25.920 declaradas. Esta última cifra equivale a 180 días para un solo flujo de 10 minutos. El artículo no aclara si cada fila agrega los cuatro nodos o si solo se utilizó uno.
- El 70 % de 25.920 es 18.144, no 18.172. Un conjunto final de 5.192 registros representa aproximadamente 20 %, no el 15 % indicado. La conclusión cambia además el total a 25.964.
- §4.4 presenta resultados a 60 minutos, mientras que la limitación L4 sostiene que no se evaluaron horizontes de una hora o más. La afirmación de la limitación contradice el experimento publicado.
- La declaración de disponibilidad indica que los datos locales se entregan a solicitud del autor; el DOI de Mendeley corresponde solo al conjunto externo mexicano. Por tanto, los resultados locales no son reproducibles íntegramente con los materiales públicos identificados.

## 3. Bharadwaj et al. (2026)

### Datos, tarea y protocolo

- AQA-Data reúne lecturas horarias del 1 de julio de 2022 al 30 de junio de 2025 de seis contaminantes, siete países y seis redes; el benchmark retiene 14.139 series estación–contaminante (artículo, §3 y tabla 3).
- La tarea es estrictamente univariada: 168 horas observadas de cada serie alimentan un pronóstico de las 24 horas siguientes, con ventanas móviles separadas por 24 horas (§4). No se emplean covariables.
- El primer año funciona como entrenamiento y los dos restantes como evaluación. Las TSFM se usan sin actualizar pesos ni adaptarlas a AQA-Data; las bases supervisadas se entrenan por red y contaminante en el primer año, y las bases estadísticas se ajustan en cada ventana de prueba (apéndice B, p. 8).
- «Zero-shot» describe la ausencia de ajuste de pesos con AQA-Data, no la ausencia de datos de calidad del aire durante la inferencia: cada pronóstico recibe las 168 horas recientes de la propia serie objetivo. La formulación «without seeing any air quality data» no es literal respecto del contexto de inferencia.

### MASE, exclusiones y agregación

- Para cada ventana, el código calcula el MAE de la mediana pronosticada y lo divide por `mean(abs(context[24:] − context[:-24]))`, es decir, el error de una base ingenua estacional diaria dentro del contexto de 168 horas. Si el denominador no es positivo, devuelve `NaN`.
- Se promedian las ventanas por serie y las series por contaminante. Después se da el mismo peso a cada contaminante dentro de cada red, se divide cada resultado por el de Seasonal Naive de la misma red y se toma la media geométrica entre las siete redes. El código publicado confirma esta secuencia y agrega una exclusión común: se descartan para MASE/CRPS las series cuya media entre modelos supera 50; no se aplica ese descarte a MAE/RMSE.
- La normalización adicional por Seasonal Naive no hace que el MASE de esa base sea necesariamente uno antes de normalizar. El propio apéndice muestra valores MASE no normalizados distintos de uno; uno es el valor de referencia solo después del cociente por red.

### Resultados y contaminación de preentrenamiento

- En la tabla 1, VisionTS++ obtiene el menor MASE normalizado (0,7785), seguido de TiRex (0,7825) y TimesFM-2.5 (0,7831). Kairos alcanza 1,0121 y es la única TSFM peor que Seasonal Naive en el agregado normalizado.
- La revisión de contaminación se limita a los corpus de preentrenamiento públicamente disponibles. Detecta solapamiento de algunas estaciones CNEMC y AURN de Londres, pero no intersección temporal con AQA-Data (§3.1). Este control respalda una contaminación temporal limitada en los corpus examinados; no demuestra ausencia en corpus no divulgados ni constituye una auditoría exhaustiva modelo por modelo.

## 4. Síntesis para la comparación crítica

- Los tres trabajos no son comparables mediante sus R² sin atender a la tarea: Peralta pronostica una estación excluida usando una red espacial y horizontes de 1/24 horas; Mamani-Suclla evalúa principalmente persistencia local a 10 minutos con retardos de la propia variable; Bharadwaj evalúa series univariadas a 24 horas con 168 horas de contexto y MASE normalizado.
- La diferencia entre usar o no la historia de la estación objetivo es decisiva. Peralta intenta transferencia espacial; Mamani-Suclla y AQA-Bench proporcionan al modelo observaciones recientes de la propia serie objetivo.
- Las afirmaciones más fuertes sobre reproducibilidad y generalización deben moderarse: Peralta presenta una ambigüedad de protocolo; Mamani-Suclla acumula contradicciones de tamaño, partición, horizonte y reentrenamiento; Bharadwaj ofrece código más preciso para la evaluación, pero su control de contaminación tiene un alcance explícitamente limitado.

## Fuentes primarias consultadas

1. Peralta, B., Sepúlveda, T., Nicolis, O. y Caro, L. (2022). *Space-Time Prediction of PM2.5 Concentrations in Santiago de Chile Using LSTM Neural Networks*. Applied Sciences, 12, 11317. PDF completo y cuaderno enlazado en commit fijado.
2. Mamani-Suclla, P., Vargas-Sanchez, S. y Arias-Paz, A. (2026). *Machine Learning Algorithms and Ensemble Learning Strategies for Particulate Matter Prediction Using IoT-Based Environmental Data*. Sensors, 26, 4315. PDF completo; registro y CSV externo de Mendeley Data, versión 2.
3. Bharadwaj, R., Gupta, M. y Arjunan, P. (2026). *Air Quality Arena: A Large-Scale Multi-Region Ground Monitoring Dataset and Benchmark for Air Quality Forecasting with Time-Series Foundation Models*. PDF completo y código público de `Rishi-Bharadwaj/Air-Quality-Arena`, commit observado `40bbb168c6d25d1135f733e853349371cb9e2cc0`.
