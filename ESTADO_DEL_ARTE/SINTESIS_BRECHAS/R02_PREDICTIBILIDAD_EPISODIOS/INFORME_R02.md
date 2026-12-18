# R02 — Predictibilidad de episodios de PM₂,₅

18 de diciembre de 2026. Continuación del [cierre R01](../R01_CIERRE_PRELIMINAR_PARAGUAY.md) y de la [evaluación adversarial B05–B06](../EVALUACION_ADVERSARIAL_B05_B06.md). Corpus de partida: memoria 0c056455 y expedientes de investigación c4ef7d3. B05 busca determinar qué transiciones de concentración pueden anticiparse en Paraguay y bajo qué condiciones atmosféricas.

## 1. Dictamen científico

La literatura internacional ya contiene antecedentes muy cercanos a B05. Destacan la investigación de cambios súbitos en Taiwán, el pronóstico subhorario de picos en Nueva Zelanda y el análisis de fases de acumulación y disipación en China. El precedente latinoamericano más pertinente recuperado es Pérez-Carrasquilla et al. (2023): combina información de fuego transportado, pronósticos meteorológicos, aerosoles y observaciones de superficie en el valle de Aburrá.

La investigación paraguaya puede apoyarse en esa metodología y abordar la concentración **horaria**, conservando el contraste entre anticipar un cambio y seguirlo después de comenzar. El resultado científico local sería establecer si, desde estados iniciales semejantes, las señales disponibles antes de la transición permiten diferenciar subida, continuidad y descenso, y si la ventaja se relaciona con condiciones físicas reproducibles. La búsqueda no establece prioridad nacional ni internacional.

## 2. Antecedentes ya consolidados

Se recuperaron sin reauditar las consolidaciones U03–U07. Carlés et al. pronostican AQI₂,₅ en Paraguay y R01 identifica el producto móvil de 24 observaciones horarias de Respira. Montalvo et al. encuentran una ventaja sobre persistencia más visible desde cuatro horas en Lima. Peña-Ancavil et al. pronostican medias diarias con dificultades en máximos abruptos. AirPhyNet evalúa cambios bruscos en China. Milli demuestra la sensibilidad al tratamiento de la señal. Berlinghieri et al. evalúan pronósticos horarios durante incendios estadounidenses y encuentran diferencias de desempeño según la decisión evaluada. El precedente de ARGENCON 2026 y el manuscrito propio reciente permiten interpretar discrepancias retrospectivas de CHIMERE, incluida la sensibilidad al soporte espacial. Se mantiene su alcance establecido en R01.

Fuentes internas: [capítulo 3](https://github.com/diegoBaez-F/tesis_maestria/blob/0c056455b0bbbd415f8de9e48c98229bac565658/capitulos/03_estado_del_arte.tex), [U03](https://github.com/diegoBaez-F/investigacion_tesis/blob/c4ef7d3a4793c1e507aa72c84ad115f4fe583a9d/ESTADO_DEL_ARTE/REDACCION/SECCION_03/CONSOLIDACION_U03.md), [U04](https://github.com/diegoBaez-F/investigacion_tesis/blob/c4ef7d3a4793c1e507aa72c84ad115f4fe583a9d/ESTADO_DEL_ARTE/REDACCION/SECCION_03/CONSOLIDACION_U04.md), [U06](https://github.com/diegoBaez-F/investigacion_tesis/blob/c4ef7d3a4793c1e507aa72c84ad115f4fe583a9d/ESTADO_DEL_ARTE/REDACCION/SECCION_04/CONSOLIDACION_U06.md).

## 3. Nuevas fuentes de investigación

Los siguientes identificadores son estables dentro de este expediente. Se incluyen los localizadores del texto consultado y las reservas de acceso. Las aplicaciones propuestas son inferencias para la tesis.

### R02-01 · Pérez-Carrasquilla et al. (2023) — precedente regional prioritario

J. S. Pérez-Carrasquilla, P. A. Montoya, J. M. Sánchez, K. S. Hernández y M. Ramírez. *Forecasting 24 h averaged PM₂.₅ concentration in the Aburrá Valley using tree-based machine learning models, global forecasts, and satellite information*. Advances in Statistical Climatology, Meteorology and Oceanography, 9, 121–135. [Texto completo](https://ascmo.copernicus.org/articles/9/121/2023/) · [DOI](https://doi.org/10.5194/ascmo-9-121-2023) · [Datos asociados](https://doi.org/10.5281/zenodo.7091239).

- Diseño: 19 estaciones, hasta cuatro días de pronóstico de medias de 24 h mediante RF y gradient boosting (salida múltiple directa o recursiva), frente a regresión lineal. Usa GFS, CAMS, historia de PM₂,₅ y MODIS. Ajuste 2017–2020, prueba de 2021. Los autores ponderan la pérdida según densidad de la distribución objetivo.
- Evidencia (§§2–4, figs. 2–3 y 6–8): integran potencia radiativa de fuego dentro de un entorno de 50 km alrededor de retrotrayectorias de cuatro días a 800 hPa, calculadas con GFS para horizontes futuros y focos conocidos. La fig. 6 muestra un caso en que los predictores de aerosoles e incendios ayudan a anticipar un aumento de la media móvil más de un día antes. Los errores dependen del plazo y la hora, asociados por los autores a incertidumbre de la expansión de la capa límite.
- Aplicación: es el antecedente más cercano a la combinación de hipótesis B03 y predicción B05. Sirve como referencia para comparar meteorología, historia local e indicadores regionales.

**Alcance.** La variable es una media de 24 h, aunque se produzcan pronósticos con paso horario. El rendimiento y el adelanto ilustrado en un episodio no equivalen a adelanto horario de la concentración instantánea agregada por hora. Hay una inconsistencia de fechas entre el texto de §4 (6–7 marzo) y el pie de la fig. 6 (21 marzo de 2021). También se imprime 31 de abril como fin de prueba. Registrar estas reservas antes de citar fechas exactas. La correlación del indicador de fuego con PM₂,₅ y su importancia predictiva no identifican causalmente la contribución del fuego.

### R02-02 · Liou et al. (2020) — cambios bruscos y fallos de previsión

N.-C. Liou, C.-H. Luo, S. Mahajan y L.-J. Chen. *Why Is Short-Time PM2.5 Forecast Difficult? The Effects of Sudden Events*. IEEE Access. [DOI](https://doi.org/10.1109/ACCESS.2019.2963341) · [Copia de autor disponible, manuscrito aceptado](https://www.researchgate.net/publication/338288415_Why_is_Short-Time_PM25_Forecast_Difficult_The_Effects_of_Sudden_Events).

- Diseño: datos Airbox de Taichung, pronóstico a una hora mediante Adaptive Iterative Forecast. SETD detecta episodios súbitos y agrupa los contextos mediante clustering jerárquico.
- Evidencia (§III, figs. 5–6, tabla 1): identifica retraso ante aumentos y prolongación de señales transitorias. El método de detección seleccionado maximiza la separación del error entre horas de eventos y normales. Los grupos se asocian con cambios meteorológicos (lluvia, temperatura y viento) y actividad humana.
- Aplicación: estudiar errores de transición y relacionarlos con condiciones meteorológicas en Paraguay. La circularidad parcial de elegir el detector por separación de errores exige definir los eventos observados de manera independiente del predictor en nuestra evaluación.

**Alcance.** El análisis retrospectivo identifica circunstancias asociadas con fallos. Todavía habría que evaluar prospectivamente las falsas señales y los cambios efectivamente anticipados. Se consultó el manuscrito aceptado de acceso público, no la composición final de IEEE.

### R02-03 · Yang, Duan y Wang (2023) — fundamento físico por fases

L. Yang, W. Duan y Z. Wang. *An approach to refining the ground meteorological observation stations for improving PM₂.₅ forecasts in the Beijing–Tianjin–Hebei region*. Geoscientific Model Development, 16, 3827 y ss. [DOI y texto completo](https://doi.org/10.5194/gmd-16-3827-2023).

- Diseño (§§3.2–3.3, tabla 2): ocho episodios de niebla contaminante, 32 pronósticos de acumulación y 16 de disipación a 12 h. Estudian sensibilidad a perturbaciones iniciales de temperatura, viento y humedad mediante CNOP y WRF.
- Evidencia: las áreas meteorológicas sensibles varían con fase y origen. Las mejoras de acumulación se asocian principalmente a condiciones termodinámicas más precisas y las de disipación a condiciones termodinámicas y dinámicas.
- Aplicación: justifica estudiar por separado la evolución de la mezcla, humedad y circulación, evitando interpretar uniformemente el efecto del viento.

**Alcance.** Experimento de simulación de sistemas de observación (OSSE). La referencia es una corrida inicializada con ERA5 y se asimilan observaciones sintéticas de esa corrida. Carece del alcance de una validación prospectiva independiente de ML frente a monitores. El mecanismo y escala de la región china requieren contrastes propios en Paraguay.

### R02-04 · Miskell et al. (2019) — pronóstico de ocurrencia de picos

G. Miskell, W. Pattinson, L. Weissert y D. Williams. *Forecasting short-term peak concentrations from a network of air quality instruments measuring PM2.5 using boosted gradient machine models*. Journal of Environmental Management, 242, 56–64. [DOI](https://doi.org/10.1016/j.jenvman.2019.04.010) · [Resumen publicado](https://pubmed.ncbi.nlm.nih.gov/31026803/).

Clasificador binario de ocurrencia de pico subhorario dentro de los sesenta minutos siguientes en Christchurch. El resumen informa exactitud de 80–90 % y destaca temperatura, viento y óxidos de nitrógeno como precursores. Separa picos subhorarios de aquellos definidos con agregaciones mayores. Es un antecedente directo de detección anticipada por ML.

**Alcance.** Solo se recuperó resumen y ficha editorial. Falta comprobar definición de pico, prevalencia, partición temporal, sensibilidad, falsas alarmas y referencias. La exactitud global puede resultar elevada si los eventos son raros. Conservarlo como fuente prioritaria para recuperar el texto completo y evitar usar la cifra como prueba comparativa.

### R02-05 · Marsha y Larkin (2019) — humo y retraso de pronósticos

A. Marsha y N. K. Larkin. *A statistical model for predicting PM2.5 for the western United States*. Journal of the Air & Waste Management Association, 69(10), 1215–1229. [DOI](https://doi.org/10.1080/10962247.2019.1640808) · [Resumen](https://pubmed.ncbi.nlm.nih.gov/31291168/) · [PDF editorial localizado, p. 1224](https://www.tandfonline.com/doi/pdf/10.1080/10962247.2019.1640808#page=10).

Regresión por monitor con concentración previa, AOD, potencia radiativa de incendios, extensión de humo y riesgo de incendio. Evaluación operativa durante 2016–2017. La media diaria se actualiza cada hora con información parcial del día. En la fig. 7 se describe un retraso de aproximadamente un día para picos de humo en pronósticos de medianoche, que se reduce al incorporar observaciones de las primeras horas de la mañana. Las ecuaciones 1–3 muestran la diferencia entre el ajuste de medianoche y las actualizaciones.

**Aplicación y alcance.** Es una advertencia concreta para distinguir mejora al recibir observaciones recientes de anticipación antes de la llegada. El producto objetivo es diario. Se recuperaron resumen y pasajes del PDF indexados, incluido el método y la discusión de la figura, con acceso incompleto al artículo editorial. Las cifras de desempeño y su comparador completo quedan pendientes.

### R02-06 · Kang et al. (2023) — referencia complementaria de predictores

J. Kang, X. Zou, J. Tan, J. Li y H. Karimian. *Short-Term PM₂.₅ Concentration Changes Prediction: A Comparison of Meteorological and Historical Data*. Sustainability, 15, 11408. [Texto completo](https://www.mdpi.com/2071-1050/15/14/11408).

El estudio compara RF, XGBoost, LightGBM y stacking para horizontes de 1–6 h y 1–6 días. Los §§2.2–2.3 describen emparejamiento temporal, división 90/10 y validación cruzada. Diferencia estimación simultánea de concentración y predicción futura. Se consultaron también resultados de §§3.1–3.2. Interesa como referencia de modelos sencillos y de contraste meteorología/historia. La descripción de partición requiere verificar el orden cronológico, y el desempeño simultáneo tiene un significado diferente del de pronóstico. Prioridad menor respecto de R02-01–04.

### R02-07 · Loughe, Madine y Mahoney — metodología transferible

*A Lead-Time Metric for Assessing Skill in Forecasting the Onset of IFR Conditions*. NOAA/ESRL. [Texto completo PDF](https://gsl.noaa.gov/fiqas/publications/articles/TAF_Leadtime_Metric_FULL_Description.pdf), figs. 5–6 y §5. El método aeronáutico distingue tiempo desde la primera emisión acertada hasta el inicio observado, error en hora prevista y continuidad de las emisiones acertadas. Incluye asociación de eventos con tolerancia temporal y estratificación meteorológica. Es transferible a B05 como método de verificación, sujeto a adaptación de duración, tolerancia y reglas de asociación. El fenómeno original es visibilidad/techo de nubes, y su desempeño no se traslada cuantitativamente a partículas. Año bibliográfico pendiente de comprobar.

## 4. Propuesta metodológica para discusión

Mantener el resultado principal como concentración media de una hora en µg/m³, por estación y plazo. Una evaluación adicional por transiciones puede construirse sobre las mismas predicciones. Para una definición sencilla de episodio, elegir un umbral previamente justificado y una duración mínima, aplicar reglas idénticas a observaciones y predicciones. Examinar sensibilidad a esa decisión. Un umbral experimental horario carece de equivalencia automática con un límite normativo diario.

Para cada origen t y horizonte h, la referencia predice Y(t+h). Considerar persistencia Y(t), referencia de ciclo diario Y(t+h−24 h) cuando h≤24 h, regresión y árboles de boosting como candidatos. Los relojes de disponibilidad deben sustituir Y(t) por la última medición accesible cuando haya latencia. Las referencias y modelos deben evaluarse sobre los mismos orígenes y verificadores. Se puede diagnosticar por separado el aporte de meteorología y señales regionales. El contraste de modelos con información ampliada tiene sentido al explicar qué transiciones se anticipan.

| Pregunta | Contraste propuesto |
|---|---|
| ¿Qué error continuo tiene la predicción? | MAE, RMSE y sesgo por horizonte, con diferencias pareadas frente a referencias. |
| ¿Se anticipa el inicio? | Entre orígenes que aún presentan nivel bajo, comprobar futuro ascenso, horas que permanecen bajas y falsas alarmas. |
| ¿Se anticipa la disipación? | Desde nivel alto, comparar descenso sostenido frente a continuidad y falsas terminaciones. |
| ¿Cuándo se anuncia el episodio? | Asociar eventos observados/pronosticados con tolerancia establecida. Documentar antelación desde emisión y error con signo de la hora prevista, duración y eventos omitidos. |
| ¿Depende del contexto atmosférico? | Comparar situaciones de nivel y tendencia inicial semejantes según categorías de mezcla, viento, lluvia e indicios independientes de transporte, con incertidumbre al nivel de episodio. |

Ejemplo conceptual propio. Si un evento empieza a las 15 h y un pronóstico emitido a las 10 h lo sitúa a las 16 h, la antelación es cinco horas y el error de inicio es +1 h. Otro pronóstico emitido a las 16 h puede reconstruir mejor su magnitud durante la permanencia y haber perdido el inicio. La verificación conjunta detecta esa diferencia. Para evitar premiar falsas alertas aisladas, registrar también precisión de asociaciones, eventos omitidos y antelación de pronósticos que mantienen la alerta en emisiones sucesivas.

B02 delimita qué cambios de FIUNA merecen interpretación atmosférica, particularmente ante ceros, desajustes temporales y cambios instrumentales. B03 aporta la clasificación física, que puede admitir casos indeterminados. Una clasificación realizada retrospectivamente sirve para interpretar resultados, mientras un régimen utilizado por el predictor requiere información previa al origen. Con pocos episodios por clase, corresponde un análisis de casos y no una generalización nacional. La atribución cuantitativa a fuentes exige evidencia independiente. Los experimentos de tesis ya documentados pueden proporcionar una vía de evaluación inicial basada en historia y meteorología. Las simulaciones retrospectivas aportan diagnóstico de contexto y quedan condicionadas para su uso predictivo según R03.

## 5. Decisiones propuestas

- Priorizar R02-01 por cercanía geográfica, tratamiento de incendios y meteorología, y estructura de pronósticos. Precisar el soporte de 24 h antes de transferir resultados.
- Priorizar R02-02 y R02-07 al estudiar la anticipación efectiva. Definir transiciones independientemente del error, y verificar antelación, falsas señales y error temporal.
- Incorporar R02-03 como fundamento de la dependencia con mecanismos físicos, y R02-04 como antecedente de detección binaria cuando se consiga su metodología íntegra.
- Mantener B05 como pregunta empírica paraguaya de predicción horaria. Sustituir afirmaciones de novedad general por una delimitación de la evidencia que falta obtener en los sitios y períodos estudiados.

El alcance de la búsqueda y el acceso por fuente constan en [REGISTRO_BUSQUEDA.md](REGISTRO_BUSQUEDA.md). La selección cubre seis estudios de PM₂,₅ y una referencia de verificación meteorológica. Constituye una selección dirigida, sujeta a posterior validación bibliográfica y discusión metodológica.
