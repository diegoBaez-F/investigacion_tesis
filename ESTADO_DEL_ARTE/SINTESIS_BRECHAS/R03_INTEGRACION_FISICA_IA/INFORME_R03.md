# R03 — Integración de modelos físico-químicos y aprendizaje automático

18 de diciembre de 2026. Continuación de [R01](../R01_CIERRE_PRELIMINAR_PARAGUAY.md), [R02](../R02_PREDICTIBILIDAD_EPISODIOS/INFORME_R02.md) y la [evaluación adversarial](../EVALUACION_ADVERSARIAL_B05_B06.md). Base de trabajo: memoria 0c056455, investigación c4ef7d3. Se proponen alternativas para discusión, sin resultados experimentales nuevos.

## 1. Dictamen

Existe fundamento científico suficiente para ensayar la corrección estadística de WRF–CHIMERE y estudiar el valor de la información de columna y de la evolución simulada. Dong et al. (2026) ofrecen el precedente más cercano al problema físico de B06 y Bertrand et al. (2023) una referencia metodológica para el posprocesamiento de pronósticos. Los dos trabajos cubren problemas de escala y productos de concentración diferentes.

La alternativa inmediata consiste en investigar la información aprovechable en las reconstrucciones existentes, comenzando con ajustes simples y añadiendo un modelo supervisado pequeño. El paso a un pronóstico de PM₂,₅ horario requiere comprobar los ciclos y la procedencia temporal. Puede mantenerse la predicción basada en historia observacional de B05 como línea principal. La integración físico-estadística añade valor si responde a preguntas sobre transiciones, mezclado vertical o transferencia entre episodios.

## 2. Cuatro preguntas y sus verificadores

| Problema | Resultado científicamente sustentable | Evidencia requerida |
|---|---|---|
| Reconstrucción retrospectiva | Concordancia de una simulación de un período pasado con observaciones, fase, intensidad, distribución espacial y condiciones meteorológicas. | Concentraciones, campos físicos y observaciones emparejados temporal y espacialmente. |
| Corrección retrospectiva | Capacidad de transformar campos históricos en estimaciones superficiales más próximas a los receptores. | Ajuste y evaluación en bloques separados, referencias simples, verificador superficial y trazabilidad de los campos. |
| Pronóstico genuino | Predicción de la concentración futura usando información disponible en un origen de emisión definido. | Tiempo de inicialización, plazo, validez, retraso de publicación, disponibilidad de cada entrada y ajuste con etiquetas conocidas al corte. |
| Generalización independiente | Evidencia de que una relación estimada funciona en nuevos períodos, sitios o episodios. | Exclusión completa de la unidad evaluada del ajuste y selección, contraste sobre casos comunes y población claramente delimitada. |

La generalización es una propiedad que puede investigarse tanto en reconstrucciones como en pronósticos. Retener un episodio dentro de una colección de simulaciones retrospectivas prueba transferencia bajo esa información. Si el forzamiento contiene análisis futuros respecto del origen, el resultado conserva carácter retrospectivo o condicionado a información idealizada.

## 3. Antecedentes prioritarios

### R03-01 · Bertrand et al. (2023), CAMS europeo

J.-M. Bertrand, F. Meleux, A. Ung, G. Descombes y A. Colette. *Technical note: Improving the European air quality forecast of the Copernicus Atmosphere Monitoring Service using machine learning techniques*. Atmospheric Chemistry and Physics, 23, 5317–5333. [Artículo original](https://doi.org/10.5194/acp-23-5317-2023) · [Consolidación U06](https://github.com/diegoBaez-F/investigacion_tesis/blob/c4ef7d3a4793c1e507aa72c84ad115f4fe583a9d/ESTADO_DEL_ARTE/REDACCION/SECCION_04/CONSOLIDACION_U06.md).

Se recupera el cotejo existente, sin repetirlo. La mediana de siete CTM (entre ellos CHIMERE) con meteorología IFS se posprocesa para las primeras 24 h. Ajustes locales con datos de 2018 y un esquema global actualizado diariamente con ventana final de tres días y corrección reciente de sesgo por estación. Comparación en 2019 de regresión lineal, regularizadas y métodos de árboles. Tabla 2 para 498 estaciones de PM₂,₅: RF global reduce RMSE horario medio de 8,6 µg/m³ en un 22 %, la media diaria en 37 % y el máximo diario directo en 31 %. Son resultados con agregaciones y referencias propias. U06 conserva localizadores y reconstrucciones numéricas.

**Aplicación.** Proporciona una referencia directa para ajustes locales y compartidos, actualización con residuo reciente y comparación con regresión sencilla. Su estrategia global cuenta con cientos de estaciones y numerosos ciclos históricos. La réplica paraguaya dispone de pocos receptores y episodios, por lo que no cabe trasladar la ventana óptima de tres días ni la magnitud de mejora. Se debe distinguir qué salidas y observaciones estarían accesibles al corte y si el sesgo por estación se estima en el ajuste previo. Un ajuste compartido que se apoya en residuos históricos del sitio es diferente de transferir a una estación completamente nueva.

### R03-02 · Dong et al. (2026), humo en Alaska

Z. Dong, J. Mao, A. Sayeed, P. Gupta, T. Zhao, R. Ahmadov y E. James. *Machine Learning Bias Correction of HRRR-Smoke Surface PM2.5 Forecasts during the Alaska Wildfire Season*. ACS ES&T Air, 3(5), 1263–1275. [DOI](https://doi.org/10.1021/acsestair.5c00409) · [Registro NOAA](https://repository.library.noaa.gov/view/noaa/74016) · [Manuscrito aceptado completo](https://repository.library.noaa.gov/view/noaa/74016/noaa_74016_DS1.pdf).

Se recuperó el PDF de 25 páginas y se cotejó su SHA-512 con el registro NOAA. Los localizadores siguientes corresponden a ese PDF.

**Diseño verificado (§2, PDF 2–5).** HRRR-Smoke a 3 km, con humo pasivo y emisiones estimadas desde FRP. Se usan dos campos de humo (superficie e integrado en columna), visibilidad y ocho predictores meteorológicos, entre ellos altura de capa límite. Para cada sensor se extraen 24 plazos horarios del ciclo 00 UTC, que forman el vector para estimar la **media diaria** de PM₂,₅. La etiqueta procede de PurpleAir corregido por humedad; las mediciones EPA apoyan su contraste. Se comparan RF, CNN1D y CNN2D. El objetivo supervisado es la concentración absoluta; el aprendizaje del residuo se discute pero se reserva por la amplitud y variabilidad de los errores del simulador.

**Separación y resultados (§3.1, tabla 1, PDF 5; figs. 1–2 y tabla 2, PDF 6–9).** Retienen junio o julio de 2022 alternativamente para selección comparativa y ajustan con los otros siete meses de 2021–2022. La selección incorpora meses posteriores a algunos ensayos. Reajustan en ocho meses y evalúan 2019, 2023 y 2024; los dos últimos son posteriores. CNN1D y RF mejoran el sesgo, persiste subestimación en extremos (por ejemplo, la mayor categoría de junio: observación media 177,98, CNN1D 50,05 µg/m³). El manuscrito excluye ciertos días de validación y existe una discordancia de fechas de 2024 entre texto y tabla 1. Se requiere verificar dichos criterios antes de replicar.

**Información física (§§3.2–3.4, tabla 3 y figs. 4–6, PDF 11–14).** La permutación muestra marcada dependencia del humo superficial e integrado verticalmente. Los sondeos aportan evidencia de inversiones diurnas omitidas. Los autores plantean, entre otras explicaciones, errores de distribución vertical y retroalimentación radiativa del humo.

**Implicación para Paraguay (inferencia propia).** La señal integrada de columna puede aportar información que el nivel superficial pierde. Dong proporciona un precedente de aprovechamiento conjunto sin necesitar una malla neuronal espacial grande. Una corrección escalar de superficie tampoco permite afirmar que el modelo redistribuyó masa verticalmente. Para probar esa explicación hacen falta perfiles u observaciones independientes. El cociente de desviaciones estándar de la fig. 4 merece cautela adicional porque las variables superficial e integrada tienen unidades distintas, salvo que se documente su transformación a escala comparable. Su fórmula de calibración instrumental no debe aplicarse automáticamente a OPC–N2. HRRR trata principalmente humo; CHIMERE estima partículas de varias fuentes y procesos químicos. La concatenación de plazos 0–23 h disponibles de un ciclo diario es admisible para un blanco diario, mientras que una aplicación horaria exige demostrar disponibilidad del ciclo al emitir, contemplar latencias y separar plazos. La publicación no establece una evaluación horaria de inicio/disipación ni una prueba de estaciones completamente retenidas.

### R03-03 · Pappa y Kioutsioukis (2021), corrección con análogos frente a LSTM

*Forecasting Particulate Pollution in an Urban Area: From Copernicus to Sub-Km Scale*. Atmosphere, 12(7), 881. [Texto completo](https://doi.org/10.3390/atmos12070881).

Ocho estaciones con sensores de bajo costo calibrados en Patras. CAMS europeo a aproximadamente 10 km, datos de ajuste 2018 y prueba 2019, hasta 90 h con incrementos de seis horas. AnEn utiliza pronósticos históricos semejantes y observaciones correspondientes, con selección de análogos en ajuste. §§3.3–3.4 documentan la comparación. Ambos enfoques reducen el error CAMS, y AnEn logra una reducción de RMSE de PM₂,₅ del 55 % según conclusiones. LSTM atenúa valores elevados y AnEn resulta más eficaz en invierno. La separación anual aporta un antecedente de evaluación temporal. Se conservan los mismos sitios y la interpolación espacial hacia una malla no equivale a verificación independiente en cada punto.

**Aplicación.** Refuerza la necesidad de comparar el ML con métodos estadísticos sencillos. Un conjunto pequeño de episodios paraguayos puede carecer de análogos representativos. La escala de malla y sensores constituye una analogía útil para B02, con otra topografía y cobertura. El estudio no verifica resolución horaria comparable a la de la tesis.

### R03-04 · Djalalova, Delle Monache y Wilczak (2015), referencia convencional

*PM2.5 analog forecast and Kalman filter post-processing for the Community Multiscale Air Quality (CMAQ) model*. Atmospheric Environment, 119, 431–442, versión identificada en repositorio NOAA. [DOI](https://doi.org/10.1016/j.atmosenv.2015.05.057) · [Manuscrito completo](https://repository.library.noaa.gov/view/noaa/68213/noaa_68213_DS1.pdf).

Compara cinco correcciones de las primeras 24 h de CMAQ, entre ellas sustracción del sesgo medio de los siete días previos por hora y filtro de Kalman combinado con análogos. Usa observaciones AIRNow. El análisis de noviembre de 2010 emplea los meses previos del archivo, pero el análisis anual rota meses de ajuste, incluyendo posteriores a algunos meses de evaluación. §§3 y 5, PDF 9 y 23. La estimación adaptativa ofrece una referencia convencional y el protocolo rotado tiene alcance de evaluación estacional retrospectiva.

**Aplicación.** Una media móvil de errores disponibles o un corrector lineal constituye una comparación mínima frente al ML. La actualización debe esquivar la latencia de observaciones. No se recomienda trasladar siete días de ventana sin contrastar el soporte local.

### R03-05 · Xu et al. (2021), predicción del residuo de CTM

M. Xu, J. Jin, G. Wang, A. Segers, T. Deng y H. X. Lin. *Machine learning based bias correction for numerical chemical transport models*. Atmospheric Environment, 248, 118022. [DOI](https://doi.org/10.1016/j.atmosenv.2020.118022) · [Repositorio TU Delft](https://resolver.tudelft.nl/uuid:ce12fa48-8d28-42af-84f9-80fc07a6fc8d).

El resumen describe estimación del sesgo con redes neuronales combinada con CTM en Shanghái, con mejoras a plazos inferiores a 12 h y ausencia de garantía de mejora a largo plazo. El texto completo no se recuperó. Predictores concretos, cortes de ajuste/prueba y disponibilidad temporal quedan pendientes. Se conserva por ser un precedente directo del aprendizaje del residuo. Sus métricas no se usan para prescribir un algoritmo.

### R03-06 · Chimla, Chotamonsak y Chaipimonplin (2025), integración en episodios de quema

*Integration of WRF-Chem Model-Based, Satellite-Based, and Ground-Based Observation Data to Predict PM2.5 Concentration by Machine Learning Approach*. Atmosphere, 16(11), 1304. [Texto completo](https://doi.org/10.3390/atmos16111304).

En el norte de Tailandia combinan 54 monitores, WRF-Chem, meteorología, focos/área quemada y variables geográficas en rejilla de 1 km. §§2.4–2.5 y fig. 2: ajustan una corrección con partición de entrenamiento/validación y luego entrenan modelos sobre PM₂,₅ corregido como objetivo usando 72 h de entradas para las 24 h siguientes. Evalúan con observaciones. La tabla 4 muestra bloques de prueba intercalados con ajustes posteriores. La prosa menciona seis días de prueba por bloque y la tabla lista cuatro. Los productos retrospectivos de incendio diarios y mensuales requieren comprobar disponibilidad al origen. La procedencia por ciclo de los campos de WRF-Chem no queda establecida en los pasajes examinados.

**Aplicación.** Constituye un precedente cercano a integración de predictores sobre una malla. Ilustra por qué el aprendizaje sobre una etiqueta simulada corregida requiere verificación final independiente de esa etiqueta. La prueba intercalada evalúa transferencia entre bloques dentro de una temporada con acceso a otros bloques posteriores; carece del alcance de un pronóstico histórico ex ante plenamente acreditado.

### Otros antecedentes consolidados y contraste físico

U06 y §3.4 documentan Petetin et al. (O₃, pérdida de detección de extremos a pesar de mejorar errores), Ivatt y Evans (corrección GEOS-Chem y pérdida de desempeño en dominios retenidos), Qiu et al. (fusión retrospectiva de humo y diferencias regionales), López-Restrepo et al. (diferencia análisis/ventanas de pronóstico). U07 distingue acuerdo con simulador, análisis y verificación superficial. AirPhyNet mezcla información de viento con estructura espacial. Se preservan las conclusiones de esos expedientes.

Como referencia física complementaria, Ye et al. (2021), [*Evaluation and intercomparison of wildfire smoke forecasts from multiple modeling systems for the 2019 Williams Flats fire*](https://doi.org/10.5194/acp-21-14427-2021), comparan 12 sistemas. §§4.1–4.2 y fig. 24 describen incertidumbre de emisiones y diferencias del desempeño de AOD y PM superficial, coherentes con la necesidad de examinar inyección, mezcla y propiedades ópticas. Es intercomparación de modelos, con alcance de un episodio, sin ajuste ML. Sustenta separar el diagnóstico de columna de la verificación superficial.

## 4. Aplicación a los recursos de Paraguay

- ARGENCON 2026, artículo local recuperado y cotejado en la evaluación adversarial B06. Configuración de septiembre de 2024 a 9 km, WRF forzado con GDAS/FNL, CAMS-GLOB-ANT y GFAS. Comparación regional MADES con 299 pares horarios por región, tabla II: sesgos −20,57 y −23,16 µg/m³ y correlaciones 0,39 y 0,42. La simulación conserva concordancia temporal parcial. Falta establecer correspondencia horaria por receptor, contribución de errores de meteorología/mezcla y aprovechamiento de esa señal en otros episodios. WRF omitió precipitación observada en un caso de descenso. AOD, NO₂ y CO en columna tienen verificadores diferentes.
- R01 registra dos reconstrucciones en el manuscrito reciente de circulación interna *What network averaging conceals in hourly PM₂.₅ evaluation*. Marzo 2020 y septiembre 2024, correcciones aditivas locales y comunes, 406 horas pareadas en marzo, diez monitores en cinco celdas y límite inferior de RMSE de 6,51 µg/m³ para la representación compartida considerada. El contraste local depende de exclusiones. Conviene recuperar ese avance para evitar repetir los ajustes simples. Marzo usa FIUNA y septiembre 2024 queda fuera del período FIUNA documentado, de modo que el cambio de red y episodio puede confundirse con generalización.
- C7 y EA3 documentan E01–E15, muestras 9 km y 15 niveles químicos, posibles campos PM₂,₅, AOD, vientos, pblh, emisiones y depósito. E01 tiene contraste AOD–MODIS; E08 productos diagnósticos. Se conocen las familias de insumos y no se ha verificado aquí la disponibilidad de todos los perfiles tridimensionales ni el soporte temporal por episodio. Antes de calcular masa de columna, confirmar variables por especie/tamaño, unidades de masa, espesor de capa, densidad y límites verticales. AOD es un observable óptico y puede servir como predictor propio sujeto a cobertura.
- Los experimentos EXP01–EXP04 ya documentan historia, meteorología, multifracción y variables de eventos. El producto FIUNA de cinco minutos preserva vacíos y relojes indeterminados. Su agregación horaria requiere el trabajo de B02. MADES necesita verificación de ubicación histórica, unidades y comparabilidad. La recepción cada treinta minutos de FIUNA y sus interrupciones condicionan los retardos admisibles. Los resultados de R02 sugieren conservar B05 como ruta principal si las simulaciones disponibles son reconstrucciones.

Trazabilidad: [inventario C7](https://github.com/diegoBaez-F/investigacion_tesis/blob/c4ef7d3a4793c1e507aa72c84ad115f4fe583a9d/IA/C7/CODEX/consolidacion/INVENTARIO_EXPERIMENTAL_C7.md) · [EA3](https://github.com/diegoBaez-F/investigacion_tesis/blob/c4ef7d3a4793c1e507aa72c84ad115f4fe583a9d/ESTADO_DEL_ARTE/EA3/CODEX/INVESTIGACION_EA3.md) · [R01](../R01_CIERRE_PRELIMINAR_PARAGUAY.md) · [evaluación B06](../EVALUACION_ADVERSARIAL_B05_B06.md).

## 5. Alternativas experimentales ordenadas

Las opciones comparten un objetivo horario superficial y referencias compatibles con el soporte observado. Sea M(s,t) concentración simulada emparejada a la estación s, Y(s,t) la concentración observada. Un ajuste del residuo aprende r=Y−M y produce M+r̂. El ajuste directo aprende Y a partir de M y otras variables. Con pérdida cuadrática y M conocido como predictor, los óptimos condicionales son equivalentes en una clase de funciones suficientemente rica. Con regularización, diferentes clases y tamaño muestral sus resultados pueden diferir. El residuo y la respuesta directa comparten incertidumbre de Y. Una corrección más flexible puede incorporar amplitud, ciclo local y discrepancias instrumento–malla. Distinguir mecanismos físicos exige evidencia independiente.

| Orden y alternativa | Pertinencia y recursos | Viabilidad / costo | Riesgo y alcance |
|---|---|---|---|
| **1. Corrección y transferencia de reconstrucciones** | Cotejos ya realizados de marzo 2020 y septiembre 2024, más episodios recuperables. B02 y B03. | Alta para análisis tabular una vez recuperados datos. Bajo costo de CPU. | Confusión entre episodio, sitio e instrumento. Investigación retrospectiva. |
| **2. Información vertical y temporal adicional** | Superficie, masa de aerosol integrada o perfiles CHIMERE, meteorología WRF, contexto de fuego. Inspirada en Dong. | Media, dependiente de salidas verticales y unidades. Costo bajo-medio para extracción y ajuste supervisado tabular. | Fuga de información por campos posteriores; atribución física indebida a la importancia de variables. Inicialmente retrospectiva. |
| **3. Pronóstico genuino híbrido** | Historia superficial y campos WRF–CHIMERE de ciclos disponibles al origen; eventualmente productos operacionales archivados de composición como comparación. B05 principal. | Condicional. Ajuste tabular económico; nuevas corridas CTM podrían tener costo alto. | Mayor riesgo de procedencia temporal y escasez de períodos con archivos y observaciones coincidentes. Pronóstico si se acredita el ciclo. |

### 1 · Corrección de reconstrucciones como extensión del trabajo desarrollado

Recuperar las correcciones aditivas ya documentadas. Comparar campo crudo, corrección media, regresión regularizada y un modelo RF o boosting pequeño de residuo/directo. Considerar ajuste compartido por receptores con contexto físico y sin identificadores que memoricen la etiqueta. El contraste decisivo es la transferencia a un bloque completo posterior. Si solo hay dos episodios con redes diferentes, documentar la prueba como contraste entre dominios, sin generalizar a episodios paraguayos en conjunto.

Evaluar error por receptor y media regional, evitando que la agregación de red oculte discrepancias. Mantener soporte común y la cobertura propia de cada variante. El aprendizaje de la diferencia simulación–observación es complementario a B02: la discrepancia recoge errores de instrumento y de representatividad además de errores físicos.

### 2 · ¿Añaden información la vertical y la secuencia simulada?

Comparar sobre mismos casos tres grupos progresivos de predictores: superficie simulada y calendario, adición de meteorología y condiciones de mezcla, adición de perfiles/masa integrada y evolución temporal. Si están disponibles perfiles coherentes, pueden derivarse diagnósticos compactos como concentración media en la capa de mezcla, integral total, fracción de masa en la capa y gradiente bajo–alto. Todas son cantidades físicas que requieren definición e integración consistente. El contraste de columna frente a superficie puede explicar por qué una simulación acierta la llegada regional y subestima niveles del receptor. Una ablación con modelos ajustados con las mismas particiones puede estimar el aporte predictivo de cada grupo. La importancia de variables por permutación es diagnóstico de dependencia aprendida, sensible a correlaciones entre covariables, y carece de interpretación causal automática.

Para la componente temporal, comparar el campo local a la hora pertinente y una secuencia de valores disponibles. Examinar si una ganancia persiste en transiciones y al retener episodios. En pronóstico, la secuencia de pasos futuros de un ciclo puede ser un predictor si ya estaba disponible íntegramente al emitir. Una secuencia de campos históricos retrospectivos permite estimación condicionada. Una CNN1D dependería de suficientes episodios; comenzar por resúmenes y árboles permite verificar señal con menor complejidad y evitar una arquitectura grande. Si no se recuperan perfiles, la opción se acota a AOD, superficie y meteorología.

### 3 · Pronóstico híbrido horario genuino

Puerta de viabilidad: recuperar por cada corrida origen, forzamiento meteorológico, emisiones, contornos, hora de producción/disponibilidad y plazos reales. Con archivo de ciclos, formar filas estación-origen-plazo que contengan solo observaciones disponibles y campos previstos. Evaluar una concentración futura horario por horario mediante predictor directo o residual y referencias comunes: persistencia, ciclo horario, un autorregresivo o boosting basado en historia, corrección convencional de simulación y CTM crudo. Una versión con solo observaciones y meteorología permite evaluar la contribución incremental del CTM.

Los resultados de B05 distinguen inicio, permanencia y disipación. Evaluar conjuntamente pérdidas continuas pareadas, errores de tiempo, detecciones omitidas y falsas alarmas por origen y episodio. Usar el diagnóstico físico de B03 para interpretar discrepancias; una mejoría de amplitud frente al CTM puede coexistir con retraso de inicio. Los datos futuros de reanálisis pueden caracterizar retrospectivamente las condiciones de prueba, siempre que esa clasificación no se use para elegir el predictor al emitir.

Si se recuperan únicamente reconstrucciones GDAS/FNL, mantener las opciones 1 y 2 y el pronóstico de B05 basado en observaciones y predictores de disponibilidad verificable. Un experimento con productos globales archivados podría servir de comparación adicional si existe cobertura y archivo por ciclo, condicionado a recuperación y decisión del investigador. La producción de nuevas corridas WRF–CHIMERE para construir un archivo de entrenamiento requiere una evaluación separada de costo y recursos.

## 6. Articulación científica y decisión pendiente

B02 establece qué registros y soportes pueden compararse. B03 permite identificar contextos de transporte, acumulación y mezcla donde los campos físicos concuerdan o discrepan. B05 mide qué evolución se anticipa antes de ocurrir. B06 puede contribuir a la última pregunta si el modelo químico contiene información adicional utilizable al origen. Si la corrección retrospectiva resulta informativa, tendrá valor propio dentro de B03. Para sostener una conclusión de generalización se necesitarán más episodios independientes y un verificador comparable; la evaluación por horas o estaciones dentro de un único episodio no resuelve por sí sola esa cuestión.

Recomendación para discusión: comenzar recuperando los resultados existentes y evaluar la factibilidad de las opciones 1–2. La opción 3 solo se incorpora como integración genuinamente predictiva si la trazabilidad temporal y la cobertura resultan suficientes. La evidencia bibliográfica muestra precedentes sustanciales, y la aportación de la tesis puede ser una aplicación empírica rigurosa en Paraguay. La selección y los resultados de búsqueda se conservan en [REGISTRO_BUSQUEDA.md](REGISTRO_BUSQUEDA.md).
