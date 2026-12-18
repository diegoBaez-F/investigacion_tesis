# R01 — Contraste bibliográfico nacional y revisión complementaria de Respira

Fecha de cierre preliminar: 18 de diciembre de 2026.

## 1. Alcance y criterio

A partir de las cuatro rondas de discusión de brechas y del examen adversarial de B05–B06, el objetivo es delimitar una contribución viable de maestría en IA aplicada a la predicción horaria de PM₂,₅ en Paraguay. La metodología puede apoyarse en métodos establecidos. Se conservan B02 (representatividad), B03 (procesos atmosféricos), B05 (predictibilidad de las transiciones) y B06 (uso predictivo de simulaciones, condicionado por su disponibilidad temporal). B01 y B04 quedan como posibles ensayos subordinados.

La investigación combina búsquedas en español, inglés y portugués, revisión de fuentes institucionales y publicaciones, y cotejo con la bibliografía y el capítulo 3 de tesis_maestria, ESTADO_TESIS.md y las consolidaciones U02/U03 de investigacion_tesis en GitHub. Se evita repetir auditorías cerradas. No es una revisión sistemática exhaustiva ni prueba la ausencia de antecedentes.

## 2. Hallazgos nacionales y tratamiento

| ID | Fuente y tipo | Estado | Relevancia y decisión |
|---|---|---|---|
| R01-01 | Recalde y Rincón, 2024. Study of atmospheric dispersion of particulate matter using a meteorological model, a photochemical model and an emissions model in Asuncion, Paraguay. Póster CTBTO, Viena. [Registro](https://repositorio.conacyt.gov.py/handle/20.500.14066/4437) | No localizado en bibliografía ni U02. Imagen examinada en conversación. | Declara validación del sistema WRF–SMOKE–CMAQ y diferencias estacionales. La imagen disponible no permite verificar métricas, períodos y pares estación-modelo que demuestren la validación cuantitativa. FIUNA indica que el trabajo seguía en desarrollo. Cotejar original si se obtiene. |
| R01-02 | María Fernanda Carlés Galeano, 2023. Ampliación de capacidades de monitoreo y alerta de la red de estaciones de calidad del aire del LME–FIUNA. TFG del 22/11/2023. [FIUNA](https://www.ing.una.py/FIUNA3/?p=59169) | Memoria completa no localizada públicamente. | Los MAE oficiales a 6/12/24 h coinciden con CLEI: 2,774 / 4,643 / 7,819 puntos de AQI. Tratar como documento de la misma línea experimental, no como validación independiente. Puede aclarar cuestiones de U03. |
| R01-03 | Recalde, Fertonani, Rincón y Bernal, 2026. Caracterización fisicoquímica del material particulado fino (PM2.5) en Asunción, Paraguay: identificación de fuentes locales y transfronterizas mediante técnicas microanalíticas. XVII LASEAC, Costa Rica, julio 2026. [FIUNA](https://www.ing.una.py/FIUNA3/?p=88025), [proyecto](https://datos.conacyt.gov.py/proyectos/nid/4081) | Comunicación científica confirmada. Artículo o resumen técnico completo no localizado. | B03. El grupo investiga composición y posibles fuentes con técnicas microanalíticas. No inferir porcentajes, atribución causal ni cobertura de las muestras desde la nota de prensa. Consultar al tutor sobre resultados y coincidencia con episodios. |
| R01-04 | [ProyectoRespira/respira-data](https://github.com/ProyectoRespira/respira-data/tree/fd00da7a5eec7404262e35f6af2007c08a7300b8), código público | Nuevo repositorio técnico respecto de U03. | Ver sección 3. Sin nueva evaluación científica localizada. |

El artículo de Prox et al., *Integrating satellite and sensor measurements to understand urban air quality*, es de **2022**, con manuscrito público en PMC desde 2023. Ya figura como prox2022eaasuncion en la bibliografía y §3.1. El [informe de Rochester 2021–2022](https://www.rit.edu/dirs/sites/rit.edu.dirs/files/2022-09/DIRS_Annual_Report_2021-2022.pdf#page=40) remite a ese mismo trabajo. [Artículo](https://pmc.ncbi.nlm.nih.gov/articles/PMC10395758/). No duplicarlo.

El estudio regional de Pachón et al. (2024), [intercomparación de modelos en América Latina](https://doi.org/10.5194/gmd-17-7467-2024), ya figura en la bibliografía. En el texto consultado se menciona Paraguay en la discusión espacial de CO, pero no se localizó una evaluación específica para Asunción. El servicio público de predicción de Respira ya está documentado por CLEI y AMARU. También se localizaron portales de difusión de productos globales para Asunción. Su presencia no demuestra ajuste local supervisado ni evaluación local de modelos híbridos.

## 3. Cotejo estático de Respira

Referencia fija: fd00da7a5eec7404262e35f6af2007c08a7300b8 (26/11/2026). Árbol no truncado: 259 archivos. Se examinaron los componentes de inferencia, SQL de entradas y cálculo del AQI, configuración, documentación y los 30 archivos Python de aplicación y soporte seleccionados fuera de pruebas e inicializadores. La revisión fue estática. No se ejecutaron servicios, modelos ni archivos pickle, ni se accedió a bases de datos.

### 3.1 Continuidad con el antecedente de U03

| Archivo | Tamaño (bytes) | Identificador Git de blob |
|---|---:|---|
| models/2024-09-26_v0.1.0_model-6h.pkl | 1759973 | 818405b3a9e3fc0a94f47beb30a56b9213b5a256 |
| models/2024-09-26_v0.1.0_model-12h.pkl | 3504475 | fe01662ddac42873b7976884955b577b102ca6b0 |

Ambos identificadores coinciden con los del árbol de data_retriever en 144444f3f4941f635a8c02680560d86d2e67d8a6 (enero de 2026, cotejado en U03). Es coincidencia de identidad de objetos Git, no una inspección de su contenido serializado ni una prueba de identidad con los modelos evaluados en AMARU. Los nombres contienen una fecha posterior al congreso de agosto de 2024; esa fecha no establece por sí sola cuándo se entrenaron.

### 3.2 Qué predice y con qué información

- src/inference/predictor.py define TARGET_COLUMN = "aqi_pm2_5". Con la ruta Darts usa la serie objetivo y covariables pasadas. No predice directamente una concentración horaria de PM₂,₅.
- dbt/models/projects/respira_gold/gold/int_station_hourly_aqi.sql calcula la media de 24 filas (actual y 23 precedentes) por estación; con una serie horaria completa equivale a 24 horas. Debe distinguirse el caso de filas faltantes.
- src/inference/feature_adapter.py y dbt/models/projects/respira_gold/inference/station_inference_features.sql contienen 28 campos: historia de contaminantes e índices, estadísticos de estación/región y 6 variables meteorológicas (temperatura, humedad, presión, velocidad del viento y seno/coseno de dirección).
- pipelines/config/settings.py declara 24 horas de ventana por defecto; pipelines/tasks/inference_tasks.py restringe las lecturas al intervalo anterior al origen de inferencia (incluyendo el origen, excluyendo el extremo inicial).
- src/inference/predictor.py reconstruye la rejilla horaria y aplica ffill seguido de bfill. El procedimiento requiere distinguir disponibilidad al emitir el pronóstico de causalidad por cada instante de entrada.
- No se identificaron campos de WRF, CHIMERE, CMAQ o CAMS entre los predictores declarados. No se localizó rutina de entrenamiento ni evaluación por fases de episodios en los archivos examinados. El arnés de inferencia documentado usa un CSV sintético, por lo que sus pruebas funcionales no constituyen validación predictiva ambiental.

### 3.3 Diferencias de implementación respecto del código de U03

U03 registró un denominador 94,4 en la interpolación de un tramo del AQI y duplicación del objetivo en la lista de columnas para Darts. En respira-data, dbt/macros/aqi.sql calcula automáticamente la amplitud del tramo 55,5–150,4, igual a 94,9; el adaptador del predictor construye la lista de series sin repetir el objetivo. El objetivo permanece dentro de las covariables pasadas. Se trata de correcciones observables de código, sin evidencia de su aplicación retrospectiva a los resultados científicos.

Conservar las conclusiones de U03 acerca de las versiones históricas, y documentar la diferencia. No atribuir estas correcciones al póster de 2024, ni asumir que los dos artefactos se entrenaron con el preprocesamiento actual.

Fuentes de código:
- https://github.com/ProyectoRespira/respira-data/blob/fd00da7a5eec7404262e35f6af2007c08a7300b8/src/inference/predictor.py
- https://github.com/ProyectoRespira/respira-data/blob/fd00da7a5eec7404262e35f6af2007c08a7300b8/src/inference/feature_adapter.py
- https://github.com/ProyectoRespira/respira-data/blob/fd00da7a5eec7404262e35f6af2007c08a7300b8/dbt/macros/aqi.sql
- https://github.com/ProyectoRespira/respira-data/blob/fd00da7a5eec7404262e35f6af2007c08a7300b8/dbt/models/projects/respira_gold/gold/int_station_hourly_aqi.sql
- https://github.com/ProyectoRespira/respira-data/blob/fd00da7a5eec7404262e35f6af2007c08a7300b8/inference/test/README.md
- https://github.com/ProyectoRespira/data_retriever/tree/144444f3f4941f635a8c02680560d86d2e67d8a6
- https://github.com/diegoBaez-F/investigacion_tesis/blob/main/ESTADO_DEL_ARTE/REDACCION/SECCION_03/CONSOLIDACION_U03.md

## 4. Delimitación frente al manuscrito reciente en revisión de autor

Se identificó en los archivos del investigador Asuncion_PM25_manuscript.docx, versión 1 del 17/12/2026, titulado *What network averaging conceals in hourly PM₂.₅ evaluation: Two episodes in metropolitan Asunción, Paraguay*. No se ha confirmado su publicación ni autoría mediante fuentes externas. El documento se leyó selectivamente (resumen, metodología y discusión/conclusiones); no constituye validación independiente de los experimentos.

El manuscrito reporta dos reconstrucciones retrospectivas WRF–CHIMERE (marzo 2020 y septiembre 2024), efectos de la agregación de red, límites de representatividad dentro de celdas y ajustes aditivos locales y comunes evaluados en horas posteriores de cada episodio. Para marzo informa 406 horas pareadas, 10 monitores en 5 celdas y un límite inferior de RMSE por estación de 6,51 µg/m³ bajo la representación compartida por celda. La mejora por ajuste local es sensible a la exclusión de un monitor. No establece transferencia entre episodios independientes ni atribución causal de incendios.

Implicación: el diagnóstico de representatividad (B02) y la corrección estadística simple de simulaciones retrospectivas (parte de B06) tienen ya trabajo desarrollado o documentado en este manuscrito. Incorporar ese avance a la delimitación científica y evitar presentarlo como una tarea inédita. Los ajustes aditivos son referencias útiles para evaluar IA si los datos permiten experimentos comparables. Mantener separado el ajuste de una reconstrucción que usa GDAS/FNL de la predicción genuina, para la cual se necesitan insumos accesibles al origen de emisión. El manuscrito debe tratarse como material de trabajo, sin atribuir publicación.

## 5. Alcance alcanzado y decisión científica provisional

- B02: Prox, Recalde y los diagnósticos recientes proporcionan antecedentes. Interesa profundizar las implicaciones observacionales para el entrenamiento y la evaluación.
- B03: existen estudios de transporte regional, modelización nacional y caracterización fisicoquímica en marcha. Se conserva el interés en el acoplamiento entre llegada de humo y concentración superficial, con límites de atribución explícitos.
- B05: Carlés/Respira constituye antecedente nacional directo de pronóstico del subíndice de PM₂,₅. No se localizó en las búsquedas efectuadas una evaluación equivalente de concentración horaria y de las transiciones según los mecanismos atmosféricos. La aplicación rigurosa es pertinente aunque existan precedentes internacionales. Comparar persistencia y modelos sencillos a igual plazo y sobre el mismo blanco. La media móvil introduce solapamiento entre objetivos, por lo que los errores AQI no son directamente equiparables a errores horarios en µg/m³.
- B06: Recalde y ARGENCON son antecedentes de modelización físico-química local. No se localizó una evaluación paraguaya publicada que combine salidas de un CTM y ML para pronóstico de concentración superficial de PM₂,₅ en episodios independientes. El manuscrito reciente ya considera ajustes aditivos. No se puede declarar prioridad nacional. Viabilidad condicionada a procedencia temporal y cobertura de simulaciones y observaciones.

## 6. Límite de la búsqueda y continuidad

Se consultaron buscadores web con términos como "Asunción/Asuncion/Assunção", "Paraguay/Paraguai", "PM2.5", "pronóstico/forecast/previsão", "machine learning/aprendizaje automático", "CHIMERE", "CMAQ", "CAMS", "GEOS-CF", "bias correction", Recalde, Carlés, Respira y PINV01-40. También resultados de FIUNA, CONACYT, congresos, GitHub y trabajos universitarios. Algunos dominios de congresos (AMS/AGU) bloquearon el acceso y documentos completos de R01-01–03 no se recuperaron por web; para R01-01 el investigador aportó una imagen. No se consultaron exhaustivamente todas las actas internas, tesis no indexadas, Scopus o Web of Science. Los resultados negativos son dependientes de la cobertura.

Cierre preliminar suficiente para avanzar a R02 (evaluación predictiva de transiciones) y R03 (corrección/postprocesado de CTM mediante IA), recuperando primero las referencias ya consolidadas de §3.3–3.4. La validación independiente queda pendiente. No se modificaron los repositorios, el manuscrito de tesis ni los documentos originales. No se realizaron experimentos.
