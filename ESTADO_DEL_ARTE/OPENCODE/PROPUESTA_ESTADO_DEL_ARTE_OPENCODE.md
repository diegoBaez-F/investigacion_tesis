# Propuesta independiente para el estado del arte

**Memoria de maestría — FIUNA**
**Fecha:** 5 de diciembre de 2026
**Estado:** propuesta conceptual. No es un capítulo, no incorpora publicaciones y no modifica el manuscrito.

## Síntesis de la propuesta

- El estado del arte debe confrontar las expectativas de B1–B7 y C1–C7 con evidencia empírica, no ordenar la literatura por familias de modelos.
- La estructura propuesta comprende una delimitación inicial y siete secciones de contenido: procesos y predictibilidad; observación y datos; modelación atmosférica; predicción estadística y ML; integración físico–estadística; evaluación y valor decisional; síntesis crítica y brechas.
- Las líneas prioritarias son la modelación físico-química, la asimilación y reanálisis, la predicción estadística y ML, el aprendizaje profundo y los modelos fundacionales, la IA meteorológica, la integración físico–estadística, la observación y representatividad, la atribución de fuentes y el transporte regional, la evaluación probabilística y la interpretabilidad causal.
- La realidad experimental impone condiciones: red mixta, cobertura desigual, diagnóstico de PM₂.₅ de CHIMERE por validar, productos satelitales con control de calidad pendiente y recursos computacionales limitados.
- La biblioteca debe incorporar primero estudios primarios con blanco, horizonte, origen y protocolo explícitos; las revisiones sirven para descubrir originales, no como evidencia principal.
- La revisión debe registrar resultados nulos y contradictorios, y distinguir valor predictivo, atribución mecanística y valor decisional.

## 0. Naturaleza, alcance y relación con la propuesta existente

Esta propuesta se apoya en la estructura consolidada del marco teórico de `/home/dbaez/tesis_maestria` y en los registros científicos y experimentales ya documentados. No reconstruye el contenido de las fuentes primarias del marco; utiliza sus bloques, ecuaciones, decisiones registradas y verificaciones para derivar un conjunto de expectativas contrastables. El anteproyecto v5 se considera un antecedente histórico, no una delimitación obligatoria del objeto ni de la metodología.

El documento es independiente de `PROPUESTA_PRELIMINAR_ESTADO_DEL_ARTE.md` (Codex), que se conserva sin modificaciones. La diferencia principal es de encuadre: la propuesta existente organiza la revisión en torno a una pregunta relativamente específica sobre PM₂.₅, fuego y transporte; esta propuesta parte del conjunto B1–B7 y C1–C7 y mantiene abiertas varias contribuciones posibles: predicción, caracterización, atribución, integración físico–estadística o evaluación metodológica. Ambas convergen en la necesidad de trazabilidad temporal, baselines explícitos, evidencia regional y registro de resultados negativos.

El estado del arte que aquí se propone no debe escribirse como un catálogo de métodos ni como una sucesión de resúmenes. Su función es confrontar las expectativas del marco con evidencia empírica publicada, identificar dónde esa evidencia respalda, complementa, matiza o contradice esas expectativas, y delimitar qué puede afirmarse con la información disponible. La revisión debe admitir estudios cuyos resultados sean débiles, nulos o incompatibles con nuestras hipótesis.

### Base documental utilizada

- Marco teórico consolidado: `capitulos/02_marco_teorico.tex` (secciones 2.1–2.3, bloques B1–B7) y archivos C1–C7 (`02_procesos_estocasticos.tex`, `02_fundamentos_probabilisticos_pronostico.tex`, `02_generalizacion_modelos_referencia.tex`, `02_aprendizaje_supervisado_ensambles.tex`, `02_aprendizaje_profundo_secuencial.tex`, `02_preentrenamiento_transferencia.tex`, `02_integracion_validacion.tex`).
- Registro de continuidad y decisiones: `ESTADO_TESIS.md`.
- Mapa de evidencia y validación: `REVISION_TRANSVERSAL/RT01/MAPA_EVIDENCIA_CIENTIFICA.tsv` e `INFORME_RT01.md`.
- Expedientes de investigación C1–C7 en `/home/dbaez/investigacion_tesis/IA/`.
- Realidad experimental: `README.md` de `/home/dbaez/pm25_ml_experiment`, `INVENTORY.md`, `PILOT_ASSESSMENT.md` y `SCIENTIFIC_LINES.md` de `/home/dbaez/wrf_chimere_scientific_products`.
- Biblioteca existente: `bibliografia/referencias.bib` (71 entradas verificadas) y `/home/dbaez/biblioteca_tesis/`.

No se afirma que todas las publicaciones candidatas mencionadas más adelante hayan sido leídas ni verificadas. La propuesta distingue explícitamente entre referencias ya incorporadas, candidatas a verificar y documentación técnica.

## 1. El marco teórico como conjunto de expectativas contrastables

Los bloques B1–B7 no son un manual de meteorología: describen los procesos que, según la teoría, deberían limitar o posibilitar la predicción de la concentración en un receptor. Los bloques C1–C7 no son un recetario de algoritmos: formulan las condiciones bajo las cuales una regla de pronóstico, su evaluación y su integración con información física pueden considerarse válidas. El estado del arte debe preguntar, para cada expectativa, qué evidencia empírica existe y con qué alcance.

### 1.1 Expectativas derivadas de los bloques B1–B7

| Bloque | Expectativa central | Evidencia empírica pertinente | Lectura posible |
|---|---|---|---|
| **B1. Transporte, continuidad y balance de aerosol** | La concentración en el receptor es el residuo de un balance entre emisiones, transporte, transformación y remoción; la masa no se crea. | Estudios de cierre de masa, inventarios de emisiones, atribución de fuentes, trazadores, evaluaciones de modelos de transporte químico. | **Respalda** el principio contable, pero **matiza** su utilidad predictiva: con observaciones rutinarias el balance está subdeterminado y varias combinaciones de fuentes y transporte reproducen la misma concentración. **Cuestiona** atribuciones que identifican un proceso sin diagnóstico de transporte ni análisis de sensibilidad. |
| **B2. Termodinámica de la parcela y estabilidad** | La estabilidad y la humedad modulan la mezcla vertical y el estado de fase del aerosol. | Estudios de altura de capa límite, índices de estabilidad, crecimiento higroscópico, agua asociada al aerosol, equilibrio termodinámico. | **Respalda** la relación cualitativa; **matiza** las correlaciones simples, con frecuencia confundidas por el ciclo diurno; **cuestiona** que un índice de estabilidad añada información si no se controlan hora, estación y régimen de emisiones. |
| **B3. Formación del viento y circulaciones** | Circulaciones locales y regionales, incluidos los chorros de bajo nivel y los sistemas de mesoescala, transportan masa a escalas que exceden el entorno inmediato. | Campañas regionales, climatologías de chorros, modelación mesoescalar, estudios de transporte de humo, análisis de trayectorias. | **Respalda** el transporte regional en episodios; **matiza** la interpretación localista; **cuestiona** atribuir a una fuente remota sin trazadores, sensibilidad o consistencia temporal. |
| **B4. Turbulencia, transporte y cierres** | La turbulencia no se reduce a difusión local; los cierres de primer orden tienen límites y puede existir transporte no local o contragradiente. | Experimentos de dispersión, campañas de capa límite, simulaciones LES, presupuestos de energía y flujos, comparaciones de esquemas. | **Respalda** la necesidad de cierres y la existencia de límites; **matiza** que los modelos operacionales con cierres locales sigan produciendo pronósticos útiles; **cuestiona** que una mayor sofisticación turbulenta se traduzca automáticamente en mejor pronóstico de PM₂.₅ en una estación. |
| **B5. Capa límite y ciclo diurno** | La evolución diurna de la capa límite, la capa residual, el entrainment y la subsidencia organizan la dilución y la persistencia de los contaminantes. | Lidar, radiosondeos, torres, estudios de ciclo diurno, evaluaciones de esquemas de capa límite, análisis de episodios nocturnos. | **Respalda** con fuerza el papel de la capa límite; **matiza** que la altura de mezcla por sí sola no explique la concentración sin emisiones y química; **cuestiona** comparaciones que no separan el efecto de la altura del efecto de la hora. |
| **B6. Dispersión, trayectorias y escalas** | La dispersión de Taylor, la diferencia entre dispersión absoluta y relativa y la incertidumbre de las trayectorias limitan la interpretación determinista de una retrotrayectoria. | Experimentos con trazadores, modelos lagrangianos, ensambles de trayectorias, estudios de crecimiento de error, comparaciones entre modelos. | **Respalda** la formulación estadística; **matiza** el uso de una trayectoria única como evidencia de fuente; **cuestiona** atribuciones fuente–receptor sin ensemble, sin incertidumbre y sin control de la dispersión relativa. |
| **B7. Transporte regional, intercambio vertical y remoción** | La inyección vertical, el solapamiento entre plumas y capa límite, la deposición seca y húmeda y la exportación regional controlan la concentración y su vida media. | Medidas de deposición, estudios de penachos de incendio, comparaciones satélite–modelo, balances regionales, campañas de aerosoles. | **Respalda** el papel de estos procesos; **matiza** la cuantificación disponible, especialmente en regiones con pocas observaciones; **cuestiona** conclusiones sobre remoción o transporte regional basadas solo en coincidencias temporales. |

### 1.2 Expectativas derivadas de los bloques C1–C7

| Bloque | Expectativa central | Evidencia empírica pertinente | Lectura posible |
|---|---|---|---|
| **C1. Procesos estocásticos y fundamentos probabilísticos** | Las series ambientales presentan dependencia temporal, estacionalidad y posibles cambios de régimen; la estacionariedad es una hipótesis, no un hecho. | Análisis de autocorrelación, memoria larga, cambios de régimen, no estacionariedad, estudios de series de contaminantes. | **Respalda** la necesidad de modelar dependencia; **matiza** los supuestos de estacionariedad y las particiones aleatorias; **cuestiona** resultados que no examinan cambios de régimen ni estabilidad temporal. |
| **C2. Formulación matemática del pronóstico y su evaluación** | Un pronóstico es una decisión bajo información limitada; su evaluación exige definir el origen, la información disponible, la pérdida y la calibración. | Literatura de verificación de pronósticos, puntuaciones propias, cost–loss, estudios de fuga de información, evaluaciones operativas. | **Respalda** el marco; **matiza** la comparabilidad de métricas entre estudios; **cuestiona** trabajos que no declaran el origen, la latencia, la versión del dato ni la pérdida. |
| **C3. Generalización y modelos de referencia** | La generalización requiere baselines explícitos, validación temporal o espacial y separación entre riesgo empírico y riesgo poblacional. | Comparaciones con persistencia y climatología, validación cruzada temporal, Diebold–Mariano, estudios de overfitting. | **Respalda** la necesidad de referencias; **matiza** las ganancias reportadas sin baseline; **cuestiona** comparaciones entre arquitecturas sobre particiones no comparables. |
| **C4. Aprendizaje supervisado y ensambles de árboles** | Los métodos tabulares y los ensambles pueden aproximar relaciones no lineales, pero no garantizan generalización fuera de la distribución observada. | Estudios con Random Forest, boosting, SVM, comparaciones con modelos lineales, análisis de importancia de variables. | **Respalda** el buen desempeño tabular en muchos problemas; **matiza** la superioridad automática del aprendizaje profundo; **cuestiona** la interpretación causal de la importancia de variables. |
| **C5. Aprendizaje profundo secuencial y atención** | Las arquitecturas secuenciales y de atención pueden capturar dependencia temporal, pero requieren datos, regularización y una evaluación cuidadosa. | Estudios con LSTM, GRU, TCN, Transformers, comparaciones con baselines, horizontes múltiples, series cortas. | **Respalda** la capacidad de representación; **matiza** los resultados mixtos y la sensibilidad al tamaño de muestra; **cuestiona** que una arquitectura más compleja sea siempre mejor. |
| **C6. Preentrenamiento y transferencia** | El preentrenamiento puede reutilizar regularidades, pero el dominio objetivo, la disponibilidad y la definición del funcional siguen siendo determinantes. | Modelos fundacionales de series temporales, aprendizaje por transferencia, few-shot, cambios de dominio, estudios de adaptación. | **Respalda** la posibilidad de transferencia en algunos dominios; **matiza** el alcance de la transferencia; **cuestiona** el uso cero-shot en calidad del aire sin validación local. |
| **C7. Integración física y validación predictiva** | La integración físico–estadística puede aportar información, pero la validación debe separar valor predictivo, representatividad y atribución mecanística. | Modelos híbridos, corrección de sesgo, asimilación, ensambles, estudios de ablación, comparaciones CTM–ML. | **Respalda** la existencia de ganancias en algunos casos; **matiza** que la ganancia dependa del horizonte, la variable y el protocolo; **cuestiona** afirmaciones de mejora sin ablación, sin control de información anidada y sin análisis de incertidumbre. |

## 2. Ejes de tensión que deben organizar la evidencia

La estructura del estado del arte no debería ordenarse por familias de modelos, sino por los problemas que la evidencia permite resolver. Estos ejes atraviesan tanto los bloques físicos como los computacionales.

1. **Determinismo físico frente a predictibilidad limitada.** El marco describe procesos y balances, pero la concentración en un receptor depende de emisiones, condiciones iniciales y procesos turbulentos que no se observan por completo. La evidencia debe mostrar qué parte de la variabilidad es explicable y qué parte es irreducible con la información disponible.

2. **Concentración puntual frente a representatividad espacial y temporal.** Una medición no es un valor instantáneo ni una propiedad de toda el área urbana. La comparación entre estudios exige distinguir el blanco, el instrumento, el tiempo de promediado y el soporte espacial.

3. **Modelos físicos frente a modelos estadísticos.** No son sustitutos naturales. Los modelos físicos aportan estructura y variables diagnósticas; los modelos estadísticos aportan flexibilidad y capacidad de ajuste local. La evidencia relevante no es "cuál gana", sino en qué condiciones y para qué pregunta cada uno aporta información.

4. **Complejidad del modelo frente a ganancia empírica.** Un modelo más complejo no es necesariamente mejor. La literatura debe leerse buscando comparaciones con baselines, ablaciones y evaluaciones fuera de muestra, no solo métricas de ajuste.

5. **Generalización temporal y espacial frente a cambio de distribución.** Un modelo ajustado en un periodo o una ciudad puede fallar en otro. La evidencia sobre transferencia, validación temporal y cambios de régimen es tan importante como la evidencia sobre precisión media.

6. **Precisión media frente a eventos extremos y calibración.** Un buen error cuadrático medio puede ocultar un mal desempeño en episodios de alta concentración. La evaluación debe incluir excedencias, cuantiles, calibración y cost–loss.

7. **Atribución causal frente a valor predictivo.** Que una variable mejore el pronóstico no demuestra que sea la causa de la concentración. La literatura de atribución de fuentes, trayectorias y modelos físicos debe leerse con criterios causales explícitos.

8. **Disponibilidad y latencia frente a información "conocida".** Un dato puede ser válido para el instante objetivo y no estar disponible al emitir. La distinción entre información observada, pronosticada, reanalizada y publicada con retraso es central para comparar estudios.

9. **Escala local frente a escala regional y global.** La contaminación urbana y la regional comparten rangos espaciales y temporales. La evidencia debe indicar qué parte de la señal es local y qué parte es transporte, sin presuponer una separación limpia.

10. **Ciencia consolidada frente a innovación tecnológica.** Los modelos fundacionales y la IA meteorológica avanzan rápido, pero su pertinencia para calidad del aire en una red urbana compacta y con datos limitados no está establecida. La revisión debe distinguir promesa tecnológica, evidencia empírica y condición de aplicabilidad.

## 3. Líneas de investigación aplicada

Las líneas siguientes no agotan el campo. Se seleccionan porque permiten contrastar alguna expectativa del marco y porque tienen consecuencias para la realidad experimental documentada: red mixta de sensores, series horarias con cobertura desigual, episodios simulados con WRF–CHIMERE, productos satelitales y de reanálisis, y recursos computacionales limitados.

### 3.1 Modelación físico-química y pronóstico operacional

**Objeto.** Modelos eulerianos de transporte químico (CTM) acoplados o en línea con modelos meteorológicos: CMAQ, CAMx, CHIMERE, WRF–Chem, GEOS–Chem, EMEP. También sistemas operacionales de composición atmosférica como CAMS y GEOS–CF.

**Qué aporta al marco.** Permite examinar si los balances de B1, la termodinámica de B2, las circulaciones de B3, la turbulencia de B4, la capa límite de B5, la dispersión de B6 y la remoción de B7 se traducen en concentraciones superficiales comparables con observaciones. Aporta variables diagnósticas que no se miden rutinariamente: altura de capa límite, campos de viento, flujos de deposición, perfiles verticales, contribuciones por especie.

**Evidencia representativa.** Descripciones y evaluaciones de CHIMERE, WRF–Chem, CMAQ, GEOS–Chem y CAMS; estudios de episodios de humo con CHIMERE; comparaciones multi-modelo; evaluaciones operacionales de CAMS para PM₂.₅; análisis de sensibilidad a emisiones y condiciones de borde.

**Qué respalda, complementa, matiza o cuestiona.** Respalda la estructura física y la utilidad de los diagnósticos. Complementa la predicción estadística con variables que no se infieren de una serie local. Matiza la expectativa de que un CTM reproduzca la concentración en una estación: los errores de emisiones, resolución, química y representatividad pueden dominar. Cuestiona el uso de una salida de CTM como "verdad" para entrenar o evaluar un modelo estadístico sin caracterizar su sesgo y su soporte.

**Límites.** Los inventarios de emisiones son inciertos, especialmente en regiones con poca información local. La resolución de la grilla no resuelve la escala de una estación. Los diagnósticos de PM₂.₅ pueden ser parámetros internos no validados. Las condiciones de borde y los episodios de quema introducen dependencia de productos externos.

**Relevancia para nuestra realidad.** La línea WRF–CHIMERE ya cuenta con episodios simulados y pilotos documentados. Los pilotos muestran que las relaciones simples entre meteorología y contaminantes pueden estar confundidas por el ciclo diurno y que una sola celda o una semana no permiten generalizar. La revisión debe incorporar estudios que hayan evaluado CTM a escala de estación, con horizontes y protocolos explícitos, y estudios que hayan caracterizado la incertidumbre de emisiones y bordes en Sudamérica.

### 3.2 Asimilación de datos y reanálisis de composición

**Objeto.** Asimilación de observaciones satelitales, de superficie y de perfiles en modelos de transporte químico; reanálisis de composición (CAMS, MERRA-2, GEOS–CF); interpolación óptima, 4D-Var, ensemble Kalman, filtros de partículas y métodos híbridos.

**Qué aporta al marco.** Conecta B1 y B7 con C2: la información disponible al corte no es solo la observación local, sino también el estado estimado por un sistema de asimilación. Permite discutir la diferencia entre un pronóstico condicionado a campos asimilados y un pronóstico operacional con la información realmente disponible.

**Evidencia representativa.** Estudios de asimilación de AOD y PM₂.₅; evaluaciones de reanálisis de composición; comparaciones entre reanálisis y observaciones de superficie; análisis de sensibilidad a la densidad y calidad de la red.

**Qué respalda, complementa, matiza o cuestiona.** Respalda la idea de que la información adicional puede mejorar el estado inicial. Complementa la predicción local con campos espacialmente completos. Matiza la expectativa de que un reanálisis sea equivalente a un pronóstico: incorpora observaciones futuras y no respeta el reloj operativo. Cuestiona comparaciones que usan reanálisis como entrada y las presentan como pronóstico.

**Límites.** La asimilación depende de la calidad de las observaciones y del modelo; puede introducir sesgos y correlaciones espurias. En regiones con pocas estaciones, la ganancia puede ser limitada o concentrada en la escala sinóptica. La latencia de los productos satelitales y la disponibilidad de AOD con cielo despejado condicionan su uso.

**Relevancia para nuestra realidad.** El marco C2 ya distingue información disponible, versión del registro y reloj de emisión. La revisión debe incorporar evidencia sobre productos de reanálisis y asimilación usados en Sudamérica, y sobre el riesgo de confundir reconstrucción con pronóstico.

### 3.3 Predicción estadística y aprendizaje automático tabular

**Objeto.** Modelos de persistencia, climatología, regresión lineal y regularizada, modelos de espacio de estados, GAM, árboles, Random Forest, boosting (XGBoost, LightGBM, CatBoost), SVM y ensembles.

**Qué aporta al marco.** Contrasta C3 y C4 con evidencia empírica: qué tan lejos se puede llegar con variables tabulares, ventanas temporales y relaciones no lineales; cuánto aportan la meteorología, el calendario, la memoria del contaminante y los indicadores de fuente.

**Evidencia representativa.** Estudios horarios y diarios de PM₂.₅ con árboles y boosting; comparaciones con persistencia y climatología; análisis de importancia de variables; estudios con y sin meteorología; evaluaciones en ciudades de América Latina y otras regiones con redes limitadas.

**Qué respalda, complementa, matiza o cuestiona.** Respalda la utilidad de los ensambles de árboles en datos tabulares y su robustez relativa. Complementa los modelos físicos con flexibilidad local. Matiza la expectativa de que el aprendizaje profundo sea siempre superior. Cuestiona los estudios que reportan mejoras sin baseline, sin validación temporal o con variables construidas con información futura.

**Límites.** La importancia de variables no es causal. Los modelos tabulares pueden capturar asociaciones estacionales y confundir el efecto de la meteorología con el ciclo diurno o semanal. La extrapolación a episodios extremos es limitada.

**Relevancia para nuestra realidad.** Los experimentos EXP01–EXP05 documentan una línea tabular con resultados mixtos y una comparación explícita con persistencia. La revisión debe buscar estudios que hayan evaluado el valor incremental de bloques de información bajo orígenes comunes, no solo comparaciones de arquitecturas.

### 3.4 Aprendizaje profundo secuencial y espacial

**Objeto.** LSTM, GRU, TCN, CNN–LSTM, Transformers, Informer, Autoformer, PatchTST, DLinear, modelos gráficos (GCN, Graph WaveNet, STGCN, ASTGCN) y modelos espaciotemporales para redes de estaciones.

**Qué aporta al marco.** Contrasta C5 con evidencia sobre dependencia temporal, horizontes múltiples, series cortas, datos faltantes y estructura espacial. Permite evaluar si la atención o la convolución aportan algo que un modelo tabular bien ajustado no capture.

**Evidencia representativa.** Estudios de PM₂.₅ con LSTM y CNN–LSTM; modelos gráficos para redes urbanas; comparaciones multihorizonte; estudios con atención y Transformers; evaluaciones en Santiago, ciudades chinas, europeas y norteamericanas.

**Qué respalda, complementa, matiza o cuestiona.** Respalda la capacidad de las arquitecturas secuenciales para representar dependencia. Complementa la modelación local con estructura espacial. Matiza los resultados: la ventaja depende del tamaño de muestra, la ventana, el horizonte y el baseline. Cuestiona la idea de que una arquitectura más compleja resuelva la falta de datos o la no estacionariedad.

**Límites.** Muchos estudios usan particiones aleatorias o métricas de ajuste que inflan el desempeño. La comparación entre arquitecturas suele omitir el costo computacional y la sensibilidad de hiperparámetros. La interpretabilidad de la atención no equivale a explicación física.

**Relevancia para nuestra realidad.** La red es compacta, con cobertura desigual y periodos no necesariamente comunes. La revisión debe distinguir estudios con redes densas y series largas de aquellos comparables con una red pequeña y datos faltantes.

### 3.5 Modelos fundacionales y transferencia de aprendizaje

**Objeto.** Modelos preentrenados para series temporales (Chronos, TimesFM, Moirai, Lag-Llama, TTM, MOMENT), aprendizaje por transferencia, adaptación de dominio, ajuste fino y few-shot.

**Qué aporta al marco.** Contrasta C6: qué regularidades pueden reutilizarse, qué datos sustentan la transferencia y qué significa "cero-shot" en una serie ambiental con frecuencia, escala y régimen propios.

**Evidencia representativa.** Evaluaciones de modelos fundacionales en benchmarks de series temporales; estudios de transferencia entre dominios; comparaciones con modelos específicos; análisis de sensibilidad al contexto y a la longitud de la historia.

**Qué respalda, complementa, matiza o cuestiona.** Respalda la posibilidad de transferencia en dominios con patrones similares. Complementa la modelación local cuando hay pocos datos. Matiza la magnitud de la ganancia y la dependencia del benchmark. Cuestiona el uso de un modelo fundacional sin ajuste ni validación local, y la extrapolación de resultados de benchmarks genéricos a calidad del aire.

**Límites.** Los benchmarks no representan necesariamente series ambientales con huecos, cambios de régimen y errores de medición. La licencia, el costo de inferencia y la reproducibilidad de los pesos son condiciones prácticas. La interpretación física de las representaciones aprendidas es limitada.

**Relevancia para nuestra realidad.** La biblioteca ya incorpora varios modelos fundacionales y el marco C6 los discute. La revisión debe buscar evidencia empírica independiente sobre su desempeño en contaminantes atmosféricos, no solo en demanda energética o tráfico.

### 3.6 Predicción meteorológica con inteligencia artificial

**Objeto.** Modelos globales de predicción meteorológica basados en aprendizaje profundo (GraphCast, Pangu–Weather, FourCastNet, GenCast, AIFS) y benchmarks como WeatherBench 2.

**Qué aporta al marco.** Afecta B3–B5 y C7: si la meteorología de entrada mejora, cambia el límite de predictibilidad de la calidad del aire. También ofrece una alternativa a los campos meteorológicos de WRF o de reanálisis, con implicaciones para la latencia y la resolución.

**Evidencia representativa.** Evaluaciones de skill global, comparaciones con el sistema operacional del ECMWF, pronósticos probabilísticos, análisis de resolución efectiva, estudios de sesgo y de eventos extremos.

**Qué respalda, complementa, matiza o cuestiona.** Respalda la madurez de la IA meteorológica para variables de gran escala. Complementa la cadena de modelación atmosférica. Matiza su utilidad para calidad del aire: la composición requiere emisiones, química y transporte de especies, no solo meteorología. Cuestiona la extrapolación directa de skill meteorológico a skill de PM₂.₅.

**Límites.** Los modelos globales no resuelven la escala urbana ni la capa límite local con la precisión necesaria. La disponibilidad de variables, la resolución y la latencia deben verificarse. La evaluación de extremos y de incertidumbre es todavía un campo activo.

**Relevancia para nuestra realidad.** Es una línea tecnológica pertinente, pero no sustituye la observación local ni la modelación de emisiones. La revisión debe incluirla como alternativa de información meteorológica y como posible fuente de predictores, no como solución automática.

### 3.7 Integración físico–estadística y corrección de sesgo

**Objeto.** Uso de salidas físicas como predictores; corrección de sesgo y postproceso (MOS, quantile mapping, aprendizaje automático); asimilación; modelos híbridos; ensembles físico–estadísticos; emuladores y surrogates.

**Qué aporta al marco.** Es el núcleo de C7. Permite examinar si la información física añade valor predictivo, si la corrección estadística elimina sesgos sistemáticos y si la combinación supera a cada componente por separado.

**Evidencia representativa.** Estudios de corrección de sesgo de CTM con ML; comparaciones CTM–ML para humo; ensembles multi-modelo; emuladores de modelos físicos; modelos diferenciables y parameterizaciones aprendidas.

**Qué respalda, complementa, matiza o cuestiona.** Respalda la existencia de ganancias en casos documentados. Complementa la modelación física con ajuste local. Matiza la generalidad de las ganancias y su dependencia del horizonte y la variable. Cuestiona las afirmaciones de mejora sin ablación, sin control de información anidada y sin evaluación de extremos.

**Límites.** La corrección de sesgo puede aprender relaciones espurias y fallar bajo cambio de régimen. La integración en línea es costosa y requiere acoplamiento. La atribución de la mejora a un mecanismo físico específico exige diseños experimentales adicionales.

**Relevancia para nuestra realidad.** La corrección de CHIMERE con IA es una línea en discusión, no un experimento realizado. La revisión debe separar estudios de corrección de sesgo, de asimilación y de emulación, y registrar qué información estaba disponible al emitir.

### 3.8 Observación, representatividad y redes de sensores

**Objeto.** Estaciones de referencia, sensores ópticos de bajo costo, calibración y deriva, humedad, co-locación, satélites de aerosoles (MODIS, VIIRS, TROPOMI), productos de PM₂.₅ derivados de satélite, campañas móviles.

**Qué aporta al marco.** Conecta B1, B2 y B5 con la medición real. Permite discutir qué se mide, con qué incertidumbre, con qué representatividad y cómo se compara con un modelo o con otra estación.

**Evidencia representativa.** Estudios de calibración de sensores de bajo costo; evaluaciones de deriva y humedad; comparaciones con estaciones de referencia; estimaciones satelitales de PM₂.₅; análisis de representatividad espacial.

**Qué respalda, complementa, matiza o cuestiona.** Respalda la utilidad de las redes densas. Complementa la observación regulatoria. Matiza la equivalencia entre sensores y referencia. Cuestiona comparaciones que mezclan dominios instrumentales sin declarar calibración, cobertura y periodo común.

**Límites.** Los sensores de bajo costo requieren calibración local y pueden derivar. La AOD satelital no es PM₂.₅ superficial; su conversión depende de perfil vertical, humedad y composición. La cobertura satelital es discontinua por nubes y geometría.

**Relevancia para nuestra realidad.** La red mixta y la falta de un periodo común son condiciones centrales. La revisión debe incluir evidencia sobre calibración, transferibilidad y representatividad en ciudades con redes limitadas.

### 3.9 Atribución de fuentes, incendios y transporte regional

**Objeto.** Modelos de recepción (PMF, CMB), trazadores químicos, análisis de retrotrayectorias, ensembles lagrangianos, potencia radiativa del fuego, inventarios de emisiones, estudios de humo y de corredores regionales.

**Qué aporta al marco.** Contrasta B1, B3, B6 y B7. Permite distinguir entre describir una masa de aire, atribuir una fuente y predecir una concentración. También permite evaluar si los indicadores de fuego o transporte añaden información incremental.

**Evidencia representativa.** Estudios de atribución de PM₂.₅; análisis de humo en Sudamérica; comparaciones entre FRP y emisiones; ensembles de trayectorias; estudios de chorro de bajo nivel y transporte regional; trabajos locales de Asunción y la cuenca del Plata.

**Qué respalda, complementa, matiza o cuestiona.** Respalda la existencia de transporte regional y de episodios de quema. Complementa la predicción local con información de fuente. Matiza la atribución cuando no hay trazadores ni sensibilidad. Cuestiona los estudios que infieren causalidad de una coincidencia entre AOD, trayectoria y concentración.

**Límites.** Los inventarios de emisiones de fuego son inciertos. La inyección vertical y la evolución del penacho son difíciles de observar. La atribución química requiere mediciones específicas que no siempre existen. La estacionalidad de la quema puede confundirse con la estacionalidad meteorológica.

**Relevancia para nuestra realidad.** La región combina quema de biomasa, polvo, tráfico y fuentes industriales. La revisión debe priorizar evidencia regional y distinguir estudios de diagnóstico de aquellos con evaluación predictiva fuera de muestra.

### 3.10 Evaluación, incertidumbre y valor decisional

**Objeto.** Verificación de pronósticos, puntuaciones propias (CRPS, log score), calibración, intervalos, eventos extremos, excedencias, cost–loss, valor económico y sanitario, análisis de decisiones.

**Qué aporta al marco.** Contrasta C2, C3 y C7. Permite definir qué significa "útil" y evitar que una mejora métrica se confunda con valor para la gestión o la salud.

**Evidencia representativa.** Literatura de verificación probabilística; estudios de cost–loss; evaluaciones de alertas de calidad del aire; análisis de episodios extremos; comparaciones de calibración entre modelos.

**Qué respalda, complementa, matiza o cuestiona.** Respalda la necesidad de evaluación probabilística. Complementa las métricas puntuales. Matiza la comparabilidad entre estudios que usan métricas y umbrales distintos. Cuestiona los pronósticos que solo reportan RMSE o R² y no examinan extremos ni calibración.

**Límites.** El valor decisional depende del contexto institucional y de los costos relativos. Los umbrales regulatorios varían. La evaluación de salud requiere funciones de exposición–respuesta que exceden el pronóstico.

**Relevancia para nuestra realidad.** La tesis puede contribuir a clarificar qué métricas son adecuadas para una red urbana y qué evidencia falta para una alerta operativa.

### 3.11 Interpretabilidad, explicabilidad y causalidad

**Objeto.** Importancia de variables, SHAP, PDP, atención, mapas de saliencia, grafos causales, inferencia causal, experimentos de ablación.

**Qué aporta al marco.** Conecta C4–C7 con B1–B7. Permite distinguir entre "el modelo usa esta variable" y "esta variable causa la concentración". También permite evaluar si una mejora es consistente con un mecanismo físico.

**Evidencia representativa.** Estudios de interpretabilidad en calidad del aire; análisis de importancia de variables; críticas a la interpretación causal de modelos predictivos; estudios de atribución con diseños cuasi-experimentales.

**Qué respalda, complementa, matiza o cuestiona.** Respalda la utilidad de la interpretabilidad como diagnóstico. Complementa la evaluación predictiva. Matiza la equivalencia entre importancia y causalidad. Cuestiona las narrativas mecanísticas basadas solo en importancia de variables o atención.

**Límites.** Los métodos de interpretabilidad son sensibles al modelo, a la colinealidad y al diseño. La inferencia causal requiere supuestos que no se verifican con datos observacionales.

**Relevancia para nuestra realidad.** La distinción es central para no atribuir a incendios o transporte un efecto que solo refleja estacionalidad o correlación.

## 4. Desarrollos científicos y tecnológicos pertinentes para la realidad experimental

La revisión no debe limitarse a publicaciones. También debe registrar qué infraestructura, productos y estándares existen, porque condicionan qué evidencia es reproducible en nuestro entorno.

| Desarrollo | Qué aporta | Condición de uso | Riesgo o límite |
|---|---|---|---|
| **Reanálisis meteorológico** (ERA5, GDAS/FNL) | Campos horarios consistentes, cobertura global, variables de capa límite y viento. | Verificar versión, resolución, latencia y correspondencia con el periodo de observación. | No es un pronóstico; incorpora observaciones futuras. La representatividad local puede ser limitada. |
| **Reanálisis y pronóstico de composición** (CAMS, MERRA-2, GEOS–CF) | Concentraciones y AOD de fondo, condiciones de borde, variables auxiliares. | Distinguir reanálisis de pronóstico; registrar versión y disponibilidad temporal. | Resolución gruesa; sesgos regionales; dependencia de emisiones globales. |
| **Satélite de aerosoles** (MODIS, VIIRS, TROPOMI) | AOD, índice de aerosol, información espacialmente distribuida. | Control de calidad, nubosidad, geometría, algoritmo y conversión a PM₂.₅. | AOD no es PM₂.₅; la relación depende de perfil, humedad y composición. |
| **Focos de calor y emisiones de fuego** (FIRMS, GFAS, inventarios regionales) | Indicadores de actividad ígnea, potencia radiativa, emisiones estimadas. | Verificar latencia, resolución, duplicados y cobertura. | Los productos satelitales pueden omitir fuegos pequeños o de baja temperatura. La atribución requiere transporte. |
| **Modelos atmosféricos de código abierto** (WRF, CHIMERE, CMAQ, CAMx, GEOS–Chem, FLEXPART, HYSPLIT, STILT) | Simulación, diagnóstico y trayectorias. | Compilar, documentar configuración, validar insumos y salidas. | Costo computacional; configuración experta; resultados sensibles a emisiones y bordes. |
| **Bibliotecas de aprendizaje automático** (scikit-learn, XGBoost, LightGBM, CatBoost, PyTorch, TensorFlow) | Modelos tabulares, secuenciales y gráficos. | Fijar versiones, semillas, hardware y protocolo de evaluación. | Reproducibilidad; sobreajuste; comparaciones injustas por falta de ajuste. |
| **Herramientas de series temporales** (Darts, GluonTS, NeuralForecast, sktime) | Pipelines, validación temporal, modelos probabilisticos. | Verificar implementación y supuestos de las métricas. | Pueden ocultar fugas o tratar mal los huecos. |
| **Modelos fundacionales de series** (Chronos, TimesFM, Moirai, Lag-Llama, TTM, MOMENT) | Representaciones preentrenadas, adaptación con pocos datos. | Verificar pesos, licencia, contexto, frecuencia y calibración. | Los benchmarks no garantizan transferencia a calidad del aire. |
| **IA meteorológica** (GraphCast, Pangu, FourCastNet, GenCast, AIFS; WeatherBench 2) | Campos meteorológicos alternativos y benchmarks. | Verificar resolución, variables, latencia y disponibilidad. | No resuelve emisiones ni química; la escala local sigue siendo un límite. |
| **Infraestructura de datos** (xarray, Zarr, Dask, Parquet, NetCDF) | Extracción selectiva, almacenamiento eficiente, reproducibilidad. | Documentar esquema, unidades, versión y transformaciones. | Los archivos grandes y las convenciones inconsistentes favorecen errores. |
| **Verificación y calibración** (properscoring, xskillscore, bootstrapping, Diebold–Mariano) | Métricas propias, intervalos, comparaciones. | Declarar métrica, agregación, periodo y dependencia. | La significación estadística no equivale a relevancia práctica. |
| **Guías y normativa** (WHO 2021, estándares nacionales, EPA) | Umbrales, promedios, criterios de exposición. | Distinguir guía sanitaria, norma y índice. | Los umbrales no son fronteras físicas ni universales. |

**Lectura para nuestra realidad.** La infraestructura disponible permite construir una cadena reproducible con reanálisis, satélite, modelos de código abierto y bibliotecas de ML. Lo que no está resuelto es la calidad y comparabilidad de los insumos locales: inventario de emisiones, red de referencia, periodo común, validación del diagnóstico de PM₂.₅ de CHIMERE y latencia efectiva de los productos. La revisión debe tratar esos puntos como condiciones de evidencia, no como detalles de implementación.

## 5. Alternativas en modelación atmosférica

| Familia | Ejemplos | Fortalezas | Límites | Encaje con nuestra realidad |
|---|---|---|---|---|
| **CTM eulerianos acoplados** | WRF–Chem, CHIMERE, CMAQ, CAMx, GEOS–Chem, EMEP | Representan emisiones, transporte, química y remoción; producen campos tridimensionales y diagnósticos. | Costo computacional; emisiones inciertas; resolución limitada; parametrizaciones sensibles. | Alta pertinencia por la línea WRF–CHIMERE ya documentada; requiere validar configuración y productos. |
| **Modelos lagrangianos de partículas** | FLEXPART, STILT, HYSPLIT | Buen desempeño para dispersión, trayectorias, fuentes y penachos; menor costo que un CTM 3D. | Dependen de campos meteorológicos; la turbulencia se parametriza; no resuelven química compleja. | Útil para conectividad fuente–receptor y para construir indicadores de transporte. |
| **Modelos gaussianos y regulatorios** | AERMOD, CALPUFF | Simples, transparentes, adecuados para fuentes industriales y evaluación regulatoria. | Supuestos de estacionariedad y gaussianidad; difícil para química secundaria y escalas regionales. | Pueden servir como contraste, no como núcleo de la predicción urbana. |
| **Reanálisis y pronóstico operacional** | CAMS, MERRA-2, GEOS–CF | Cobertura global, series largas, condiciones de borde y variables auxiliares. | Resolución gruesa; no son pronósticos locales; sesgos regionales. | Útiles como predictores, condiciones de borde y referencia de fondo. |
| **Modelos reducidos y estadísticos** | Modelos de caja, GAM, modelos de regresión, emuladores | Bajo costo, interpretables, útiles para explorar hipótesis. | No representan toda la dinámica; pueden omitir procesos relevantes. | Adecuados para análisis exploratorio y para construir baselines. |
| **Ensayos multi-modelo** | Ensambles de CTM, combinaciones físico–estadísticas | Reducen incertidumbre de un solo modelo; permiten comparar hipótesis. | Costo de coordinación; dependencia entre modelos; difícil calibración. | Posible a menor escala con los episodios disponibles; requiere infraestructura. |

**Criterio de elección.** La pregunta científica, no la disponibilidad de un modelo, debe determinar la familia. Un CTM es pertinente si se busca representar procesos y generar diagnósticos; un modelo lagrangiano, si se busca conectividad fuente–receptor; un modelo reducido, si se busca explorar una hipótesis o construir un baseline. La revisión debe registrar qué familia usó cada estudio y si su elección estaba justificada por la pregunta.

## 6. Alternativas en predicción con inteligencia artificial

| Familia | Ejemplos | Fortalezas | Límites | Evidencia y encaje |
|---|---|---|---|---|
| **Baselines y modelos estadísticos** | Persistencia, climatología, ARIMA, SARIMA, espacio de estados, GAM, regresión cuantílica | Transparentes, reproducibles, bajo costo; imprescindibles para medir valor incremental. | Supuestos lineales o de estacionariedad; difícil capturar interacciones. | Deben estar en toda comparación; la literatura suele omitirlos o reportarlos débilmente. |
| **ML tabular y ensambles** | Random Forest, XGBoost, LightGBM, CatBoost, SVM | Buen desempeño en datos tabulares; robustos; interpretables con cuidado. | Extrapolación limitada; importancia no causal; sensibles a la construcción de variables. | Alta pertinencia para una red pequeña y variables heterogéneas. |
| **Deep sequence** | LSTM, GRU, TCN, CNN–LSTM, Transformer, Informer, Autoformer, PatchTST, DLinear | Capturan dependencia temporal y patrones no lineales; admiten múltiples horizontes. | Requieren datos y ajuste; resultados mixtos; riesgo de sobreajuste. | Pertinentes si hay suficiente historia y se comparan con baselines fuertes. |
| **Espaciotemporales y grafos** | GCN, Graph WaveNet, STGCN, ASTGCN, PM2.5-GNN | Explotan correlación entre estaciones y estructura espacial. | Requieren red densa y grafo bien definido; pueden propagar errores. | Condicionados por la densidad y la cobertura de la red local. |
| **Modelos fundacionales** | Chronos, TimesFM, Moirai, Lag-Llama, TTM, MOMENT | Preentrenamiento, adaptación con pocos datos, inferencia directa. | Transferencia incierta; costo; licencia; benchmarks no específicos. | Línea emergente; debe evaluarse con validación local y baselines. |
| **IA meteorológica** | GraphCast, Pangu, FourCastNet, GenCast, AIFS | Campos meteorológicos de alta calidad y bajo costo relativo. | No resuelve composición ni emisiones; escala local limitada. | Útil como fuente de predictores, no como sustituto del modelo de calidad del aire. |

**Criterio de elección.** La comparación debe hacerse sobre la misma tarea, el mismo origen, la misma información disponible y la misma pérdida. La pregunta no es qué familia es "mejor" en abstracto, sino qué familia aporta valor bajo las condiciones de datos y de decisión de nuestro problema. La revisión debe registrar si los estudios comparan familias o solo reportan el desempeño de una.

## 7. Alternativas de integración físico–estadística

| Modo de integración | Descripción | Ejemplos | Validación exigible | Riesgo principal |
|---|---|---|---|---|
| **Salidas físicas como predictores** | Un modelo estadístico usa campos del CTM, trayectorias, altura de mezcla o indicadores de fuego como entradas. | CTM + Random Forest; WRF–CHIMERE + boosting; HYSPLIT + regresión. | Ablación con y sin cada bloque; control de información disponible; comparación con baseline. | La ganancia puede deberse a una variable correlacionada, no al proceso. |
| **Corrección de sesgo y postproceso** | Se corrige la salida del modelo físico con un modelo estadístico. | MOS, quantile mapping, ML sobre residuos, calibración. | Validación fuera de muestra por periodo y estación; evaluación de extremos. | Aprender sesgos específicos del periodo y fallar bajo cambio de régimen. |
| **Asimilación de datos** | Se combinan observaciones y modelo para estimar el estado inicial. | 4D-Var, ensemble Kalman, filtros de partículas, asimilación de AOD. | Comparación con y sin asimilación; evaluación de la latencia; análisis de sensibilidad. | Introducir información futura y confundir reanálisis con pronóstico. |
| **Modelos híbridos o diferenciables** | Se acoplan componentes físicos y aprendidos, o se aprenden parameterizaciones. | Parameterizaciones neuronales, neural operators, modelos diferenciables. | Consistencia física, estabilidad, extrapolación, comparación con parameterizaciones tradicionales. | Costo, opacidad y dificultad de atribución. |
| **Ensayos físico–estadísticos** | Se combinan varios modelos para reducir incertidumbre. | Ensambles multi-modelo, stacking, mezclas probabilísticas. | Calibración, diversidad, evaluación de extremos, cost–loss. | Dependencia entre miembros y sobreajuste del ensemble. |
| **Emuladores y surrogates** | Se aproxima un modelo físico costoso con un modelo rápido. | Surrogates de CTM, emuladores de química, neural operators. | Error de emulación, dominio de validez, extrapolación. | La emulación puede reproducir sesgos del modelo sin aportar información nueva. |

**Distinción central.** Una mejora predictiva no identifica el proceso que la produce. La integración puede ser valiosa aunque la atribución mecanística sea débil; pero la tesis no debe presentar una mejora como evidencia de un mecanismo sin un diseño que lo sostenga. La revisión debe separar explícitamente estudios de predicción, de corrección de sesgo, de asimilación y de atribución.

## 8. Estructura temática propuesta

La estructura se organiza por preguntas de evidencia, no por familias de modelos. Cada sección debe poder responder qué se sabe, con qué evidencia, en qué condiciones y qué queda abierto. La extensión y la jerarquía final dependerán de la delimitación que el autor apruebe; esta propuesta ofrece una arquitectura modular.

### Sección 0. Delimitación y pregunta de evidencia

**Propósito.** Explicar por qué el estado del arte no es un catálogo y qué tipo de evidencia se buscará. Definir el objeto sin cerrarlo prematuramente: predicción, caracterización, atribución, integración o evaluación. Explicitar la relación con el marco teórico y con el anteproyecto histórico.

**Preguntas guía.** ¿Qué evidencia existe sobre la posibilidad de anticipar o caracterizar la concentración en un receptor urbano? ¿Qué distingue una estimación contemporánea, una reconstrucción, un pronóstico y una atribución? ¿Qué condiciones hacen comparables dos estudios?

### Sección 1. Procesos atmosféricos y límites de predictibilidad

**1.1 Emisiones, transformación y remoción.** Qué se sabe sobre el peso relativo de fuentes, química y deposición; qué se puede atribuir con observaciones rutinarias; qué evidencia existe sobre cierre de masa y atribución de fuentes.

**1.2 Estructura vertical, capa límite y ciclo diurno.** Evidencia sobre altura de mezcla, estabilidad, entrainment, capa residual y subsidencia; relaciones con concentraciones; límites de los diagnósticos.

**1.3 Aerosol: tamaño, composición, higroscopicidad y medición.** Evidencia sobre distribución granulométrica, modos, agua asociada, crecimiento higroscópico y definición operacional de PM₂.₅; consecuencias para comparar estudios.

**1.4 Transporte regional, incendios y corredores.** Evidencia sobre chorros de bajo nivel, circulaciones regionales, inyección de penachos, transporte de humo y polvo; atribución fuente–receptor.

**Pregunta guía.** ¿Qué procesos explican la variabilidad observada y cuáles son predictibles con la información disponible?

### Sección 2. Observación, representatividad y datos

**2.1 Redes de referencia y sensores de bajo costo.** Calibración, deriva, humedad, co-locación, representatividad, comparabilidad entre dominios instrumentales.

**2.2 Satélite, AOD y productos de composición.** Algoritmos, control de calidad, conversión AOD–PM₂.₅, cobertura, limitaciones.

**2.3 Reanálisis, asimilación y productos operacionales.** Qué información aportan, qué latencia tienen, cómo se distinguen de un pronóstico.

**2.4 Calidad, latencia, cobertura y trazabilidad.** Criterios para decidir si un dato puede usarse en un corte de pronóstico.

**Pregunta guía.** ¿Qué se puede observar, con qué incertidumbre y con qué representatividad?

### Sección 3. Modelación atmosférica

**3.1 CTM eulerianos y acoplados.** Descripción, configuración, evaluación, errores típicos, sensibilidad a emisiones y bordes.

**3.2 Lagrangianos, gaussianos y modelos reducidos.** Usos, supuestos, límites, pertinencia para conectividad fuente–receptor.

**3.3 Pronóstico operacional y reanálisis.** Skill documentado, resolución, latencia, comparaciones con observaciones.

**3.4 Emisiones, condiciones de borde y sensibilidad.** Incertidumbre, inventarios, escenarios, propagación de errores.

**3.5 Evaluación de skill y errores.** Métricas, protocolos, representatividad, comparaciones multi-modelo.

**Pregunta guía.** ¿Qué skill documentado tienen los modelos físicos para PM₂.₅ a escala de estación y qué lo limita?

### Sección 4. Predicción estadística y aprendizaje automático

**4.1 Baselines y modelos estadísticos.** Persistencia, climatología, modelos lineales, espacio de estados, GAM, regresión cuantílica.

**4.2 ML tabular y ensambles.** Árboles, boosting, SVM, selección de variables, interpretabilidad.

**4.3 Deep sequence y espaciotemporal.** LSTM, GRU, TCN, Transformers, grafos, horizontes múltiples.

**4.4 Modelos fundacionales y transferencia.** Preentrenamiento, adaptación, few-shot, cambio de dominio.

**4.5 IA meteorológica.** Modelos globales, benchmarks, utilidad como predictores.

**Pregunta guía.** ¿Qué evidencia existe sobre valor incremental, generalización y modos de fallo?

### Sección 5. Integración físico–estadística

**5.1 Taxonomía de integración.** Predictores físicos, postproceso, asimilación, híbridos, ensembles, surrogates.

**5.2 Salidas físicas como predictores.** Qué variables, con qué disponibilidad, qué ganancia.

**5.3 Corrección de sesgo y postproceso.** Métodos, validación, extremos, cambio de régimen.

**5.4 Asimilación y modelos híbridos.** Estado del arte, costo, consistencia, atribución.

**5.5 Ensayos y surrogates.** Diversidad, calibración, emulación, límites.

**Pregunta guía.** ¿Cuándo la integración añade valor y cómo se demuestra?

### Sección 6. Evaluación, incertidumbre y valor decisional

**6.1 Protocolos temporales y espaciales.** Validación cronológica, bloque, espacial, leave-one-station-out, cambios de régimen.

**6.2 Métricas probabilísticas y calibración.** CRPS, log score, intervalos, reliability, sharpness.

**6.3 Eventos extremos y excedencias.** Umbrales, curvas ROC/precisión–recall, cost–loss, episodios.

**6.4 Ablación, información anidada y atribución.** Diseños para separar valor predictivo de mecanismo.

**6.5 Valor económico y sanitario.** Cost–loss, alertas, exposición, comunicación de incertidumbre.

**Pregunta guía.** ¿Qué significa "útil" y cómo se mide sin confundir precisión con valor?

### Sección 7. Síntesis crítica y brechas

**7.1 Lo establecido.** Afirmaciones con evidencia convergente y alcance claro.

**7.2 Lo disputado.** Resultados contradictorios, condiciones de validez, explicaciones alternativas.

**7.3 Lo ausente en la región.** Falta de estudios locales, de datos, de validación, de comparaciones.

**7.4 Implicaciones para la contribución.** Qué puede aportar la tesis, qué no puede afirmar y qué evidencia necesitaría para sostenerlo.

**Pregunta guía.** ¿Qué puede afirmarse con la evidencia disponible y qué queda como pregunta abierta?

### Versión reducida opcional

Si la delimitación final se concentra en pronóstico horario de PM₂.₅, la estructura puede comprimirse en cinco secciones: (1) procesos y predictibilidad; (2) observación y datos; (3) modelación física; (4) predicción estadística y ML; (5) integración y evaluación. La versión completa conserva mayor capacidad de acomodar líneas de atribución, observación y valor decisional.

## 9. Matriz de evidencia y criterios de comparabilidad

La matriz es el instrumento central del estado del arte. Debe permitir decidir si dos estudios son comparables y qué parte de su evidencia es transferible. No es una tabla de métricas aisladas.

### 9.1 Campos mínimos de la ficha

| Campo | Contenido |
|---|---|
| **Identificación** | DOI o identificador; autores; año; revista o repositorio; versión; fecha de acceso. |
| **Ámbito** | País, ciudad, estación o celda; coordenadas si están disponibles; periodo. |
| **Instrumento y soporte** | Referencia, bajo costo, satélite, modelo, reanálisis; resolución; calibración. |
| **Blanco** | PM₂.₅, PM₁₀, AQI, excedencia, AOD, otro; unidad; tiempo de promediado. |
| **Tarea** | Estimación contemporánea, reconstrucción, pronóstico, atribución, clasificación, evaluación. |
| **Horizonte y origen** | h; definición del corte; información disponible; latencia. |
| **Entradas** | Historia del contaminante, meteorología, reanálisis, fuego, transporte, satélite, otras. |
| **Partición** | Aleatoria, temporal, espacial, por estación, por episodio; solapamiento. |
| **Baseline** | Persistencia, climatología, modelo lineal, CTM, otro. |
| **Contraste** | Ablación, información anidada, comparación de bloques, sensibilidad. |
| **Métricas** | RMSE, MAE, R², sesgo, correlación, CRPS, calibración, extremos. |
| **Incertidumbre** | Intervalos, bootstrap, ensemble, significación. |
| **Resultado** | Ganancias, pérdidas, resultados nulos, heterogeneidad. |
| **Limitaciones** | Fuga, cobertura, representatividad, cambios de régimen, causalidad. |
| **Grado de lectura** | Texto completo, métodos, resumen, ficha secundaria. |
| **Función en la revisión** | Antecedente regional, evidencia comparable, descriptor físico, contraste metodológico, contexto. |

### 9.2 Ejes de clasificación

1. **Tarea:** estimación contemporánea, reconstrucción con reanálisis, pronóstico con información disponible al corte, atribución, clasificación de excedencias, evaluación de valor.
2. **Blanco:** PM₂.₅ superficial, PM₁₀, AQI, excedencia, AOD, composición, deposición.
3. **Horizonte:** ahora-casting, horas, día siguiente, varios días, clima.
4. **Soporte espacial:** estación, celda, área urbana, región, dominio global.
5. **Régimen de datos:** red densa, red dispersa, sensores de bajo costo, satélite, modelo.
6. **Familia de modelo:** físico, estadístico, ML tabular, deep, fundacional, híbrido.
7. **Protocolo:** aleatorio, temporal, espacial, por episodio, operacional.
8. **Tipo de evidencia:** asociación, predicción fuera de muestra, atribución, mecanismo, valor decisional.

### 9.3 Criterios de inclusión y exclusión

**Inclusión.** Estudios primarios con blanco identificable, ámbito y periodo declarados, información de entrada y protocolo de evaluación; estudios regionales aunque no sean pronósticos; estudios metodológicos que permitan interpretar comparaciones; documentación técnica de productos y modelos cuando se use como insumo.

**Exclusión o registro aparte.** Estudios sin definición del blanco o del horizonte; comparaciones sin baseline cuando la afirmación sea de superioridad; resultados inaccesibles más allá del resumen, si la afirmación depende de métodos o cifras; estudios puramente descriptivos sin relación con las expectativas del marco.

**Resultados negativos.** Deben registrarse con la misma prioridad que los positivos. Un estudio que no encuentra valor incremental de la meteorología o del fuego es tan relevante como uno que sí lo encuentra, porque delimita las condiciones de la contribución.

### 9.4 Regla de comparabilidad

Una métrica solo entra en una tabla comparativa cuando el blanco, el tiempo de promediado, el horizonte, el origen, la partición y el baseline están suficientemente descritos. Si falta alguno, el estudio se registra como evidencia contextual o metodológica, no como comparación directa. Esta regla evita tablas de R² que mezclan tareas distintas.

## 10. Estrategia de búsqueda y selección

### 10.1 Fuentes

- **Bases bibliográficas:** Scopus, Web of Science, OpenAlex, Crossref, Semantic Scholar.
- **Literatura regional:** SciELO, repositorios institucionales paraguayos, brasileños, argentinos y chilenos; tesis y documentos de organismos.
- **Literatura gris:** WHO, WMO, CAMS, EPA, agencias nacionales, informes de proyectos, documentación de modelos.
- **Descubrimiento:** revisiones sistemáticas y snowballing hacia adelante y hacia atrás desde los estudios nucleares.

### 10.2 Cadenas de búsqueda

Las cadenas deben combinar bloques y adaptarse a cada base. Ejemplos:

- **Calidad del aire y pronóstico:** ("air quality" OR "PM2.5" OR "particulate matter") AND ("forecast*" OR "predict*" OR "nowcast*").
- **Aprendizaje automático:** ("machine learning" OR "deep learning" OR "neural network" OR "transformer" OR "foundation model") AND ("air quality" OR "PM2.5").
- **Modelación atmosférica:** ("chemical transport model" OR "WRF-Chem" OR "CHIMERE" OR "CMAQ" OR "GEOS-Chem" OR "CAMS") AND ("PM2.5" OR "air quality").
- **Integración:** ("hybrid model" OR "bias correction" OR "data assimilation" OR "physics-informed" OR "surrogate") AND ("air quality" OR "PM2.5").
- **Observación:** ("low-cost sensor" OR "AOD" OR "satellite" OR "reanalysis") AND ("PM2.5" OR "air quality").
- **Atribución:** ("source apportionment" OR "back trajectory" OR "wildfire smoke" OR "biomass burning") AND ("PM2.5" OR "air quality").
- **Evaluación:** ("forecast verification" OR "proper scoring" OR "cost-loss" OR "extreme events") AND ("air quality" OR "PM2.5").
- **Región:** ("Paraguay" OR "Asunción" OR "South America" OR "La Plata Basin" OR "Pantanal" OR "Chaco") AND ("air quality" OR "PM2.5" OR "smoke").

En español y portugués: ("calidad del aire" OR "material particulado" OR "PM2.5") AND ("pronóstico" OR "predicción" OR "aprendizaje automático"); ("qualidade do ar" OR "material particulado") AND ("previsão" OR "aprendizado de máquina").

### 10.3 Procedimiento

1. Búsqueda inicial en bases con cadenas amplias; registro de resultados y fechas.
2. Criba por título y resumen con criterios explícitos.
3. Lectura dirigida de métodos, partición, resultados y limitaciones.
4. Snowballing desde los estudios nucleares.
5. Registro en la matriz; clasificación por función y grado de lectura.
6. Detención cuando la matriz distinga diseños comparables y lagunas, no cuando se agote el número de resultados.

### 10.4 Registro y trazabilidad

Cada búsqueda debe registrar base, cadena, fecha, número de resultados y criterios de criba. Cada publicación debe conservar identificador, versión, acceso, huella si se archiva y grado de lectura. Un enlace en una bibliografía no acredita lectura ni copia local.

## 11. Publicaciones prioritarias para la biblioteca

La selección siguiente es un plan, no una bibliografía cerrada. Ninguna referencia se incorpora por prestigio ni por acumulación: cada una debe cumplir una función en la estructura. Las ya presentes en `bibliografia/referencias.bib` no requieren alta, pero sí una lectura empírica específica para el estado del arte. Las candidatas deben verificarse en edición, título, DOI y disponibilidad antes de incorporarse.

### 11.1 Criterios de prioridad

| Criterio | Pregunta |
|---|---|
| **Comparabilidad** | ¿El blanco, el horizonte y el protocolo permiten comparar con nuestra tarea? |
| **Disponibilidad** | ¿Declara el origen de los datos, la latencia y la información usada al emitir? |
| **Rigor** | ¿Tiene baseline, validación fuera de muestra, ablación e incertidumbre? |
| **Relevancia regional** | ¿Aporta evidencia de Sudamérica, Asunción, cuenca del Plata o regiones análogas? |
| **Valor mecanístico** | ¿Ayuda a interpretar un proceso de B1–B7? |
| **Potencial de contradicción** | ¿Puede cuestionar una expectativa del marco o un resultado propio? |

### 11.2 Prioridad A: núcleo empírico y metodológico

| Referencia candidata | Función en el estado del arte | Estado | Sección destino |
|---|---|---|---|
| **Menut et al. (2021)**, CHIMERE v2020r1 | Descripción del modelo físico usado en la línea WRF–CHIMERE; configuración, dominios, límites. | Ya en biblioteca (`menut2021c7`). | 3.1, 5 |
| **Grell et al. (2005)**, WRF–Chem | Acoplamiento en línea de meteorología y química; contraste con el enfoque fuera de línea. | Candidata; verificar edición. | 3.1 |
| **Byun y Schere (2006)**, CMAQ | CTM euleriano de referencia; ecuaciones, algoritmos, evaluación. | Candidata; verificar edición. | 3.1 |
| **Hodzic et al. (2007)**, humo de incendios con CHIMERE | Simulación de episodio de humo; contraste para la línea de incendios. | Candidata; verificar edición. | 3.1, 3.9 |
| **Keller et al. (2021)**, GEOS–CF v1.0 | Pronóstico operacional de composición; evaluación y posible corrección con ML. | Candidata; verificar edición. | 3.1, 3.3, 5.3 |
| **Inness et al. (2019)**, reanálisis CAMS | Reanálisis de composición; distinción entre reanálisis y pronóstico. | Candidata; verificar edición. | 3.2, 3.3 |
| **Bocquet et al. (2015)**, asimilación en química atmosférica | Estado del arte de asimilación; condiciones y límites. | Candidata; verificar edición. | 3.2, 5.4 |
| **Pérez y Gramsch (2016)**, pronóstico horario en Santiago | Antecedente regional directo; episodios nocturnos; horizonte horario. | Candidata; verificar edición. | 4.2, 4.3, 3.9 |
| **Cobourn (2010)**, regresión no lineal con retrotrayectorias | Uso de transporte como predictor; contraste con historia y meteorología. | Candidata; verificar edición. | 3.9, 4.2, 5.2 |
| **Li et al. (2017)**, LSTM para contaminantes | Referencia de aprendizaje secuencial; comparación con modelos tradicionales. | Candidata; verificar edición. | 4.3 |
| **Qi et al. (2019)**, GCN–LSTM para PM₂.₅ | Modelo espaciotemporal; dependencia entre estaciones. | Candidata; verificar edición. | 4.3 |
| **Wang et al. (2020)**, PM2.5-GNN | Grafo con conocimiento de dominio; estructura espacial. | Candidata; verificar edición. | 4.3 |
| **Chen et al. (2024)**, pronóstico horario de PM₂.₅ | Estudio reciente de pronóstico a una hora; comparabilidad. | Candidata; verificar edición. | 4.3 |
| **BAMS (2026)**, ¿son suficientes los pronósticos horarios? | Evaluación de utilidad y referencia de persistencia; valor decisional. | Candidata; verificar edición. | 6.1, 6.5 |
| **Evaluating Chemical Transport and Machine Learning Models for Wildfire Smoke PM₂.₅ (2024)** | Comparación CTM–ML para humo; blanco y escala. | Candidata; verificar edición. | 5.1, 5.2, 6.4 |
| **Rasp et al. (2024)**, WeatherBench 2 | Benchmark de IA meteorológica; límites de la evaluación. | Candidata; verificar edición. | 3.6, 4.5 |
| **Lam et al. (2023)**, GraphCast | Modelo global de IA meteorológica; skill y resolución. | Candidata; verificar edición. | 3.6, 4.5 |
| **Price et al. (2025)**, GenCast | Pronóstico probabilístico con IA; calibración y ensembles. | Candidata; verificar edición. | 3.6, 6.2 |
| **Reichstein et al. (2019)**, aprendizaje profundo y comprensión de procesos | Marco conceptual de la integración físico–estadística. | Ya en biblioteca (`reichstein2019c7`). | 5.1, 7 |
| **Irrgang et al. (2021)**, IA en el sistema terrestre | Taxonomía y desafíos de la integración. | Candidata; verificar edición. | 5.1, 5.4 |
| **Karniadakis et al. (2021)**, physics-informed ML | Fundamentos y límites de la integración con física. | Candidata; verificar edición. | 5.1, 5.4 |
| **Castell et al. (2017)**, sensores de bajo costo | Comparación con referencia; calibración y representatividad. | Candidata; verificar edición. | 2.1 |
| **Hagan et al. (2018)**, calibración de sensores electroquímicos | Metodología de co-locación y calibración. | Candidata; verificar edición. | 2.1 |
| **Levy et al. (2013)**, MODIS Collection 6 AOD | Producto satelital de referencia; algoritmo y calidad. | Candidata; verificar edición. | 2.2 |
| **van Donkelaar et al. (2016)**, PM₂.₅ satelital | Combinación satélite–modelo–monitor; límites de la conversión. | Candidata; verificar edición. | 2.2 |
| **Ichoku y Ellison (2014)**, emisiones por potencia radiativa | Estimación de emisiones de fuego; incertidumbre. | Candidata; verificar edición. | 3.9 |
| **Freitas et al. (2007)**, inyección de penachos | Distribución vertical de incendios; base de B7. | Ya en biblioteca (`freitas2007plumerise`). | 3.9, 1.4 |
| **Stein et al. (2015)**, HYSPLIT | Herramienta de trayectorias; uso y límites. | Candidata; verificar edición. | 3.2, 3.9 |
| **Stohl et al. (2005)**, FLEXPART | Modelo lagrangiano de partículas; dispersión. | Candidata; verificar edición. | 3.2, 3.9 |
| **Lin et al. (2003)**, STILT | Trayectorias inversas y sensibilidad fuente–receptor. | Candidata; verificar edición. | 3.2, 3.9 |
| **Paatero y Tapper (1994)**, PMF | Atribución de fuentes; base metodológica. | Candidata; verificar edición. | 3.9 |
| **Crinó, Coronel y Piacentini (2014)**, Asunción–Clorinda | Antecedente regional directo; AOD, NO₂ y trayectorias. | Candidata; identificar versión citable. | 2.2, 3.9 |
| **Krecl et al. (2026)**, medición fija, móvil y satelital | Evidencia regional reciente; comparabilidad de soportes. | Candidata; verificar edición. | 2.1, 2.2 |
| **Binet et al. (2026)**, episodios en el Gran Rosario | Evidencia regional de gases y aerosol óptico. | Candidata; verificar edición. | 2.2, 3.9 |
| **State of Wildfires 2024–2025 (2025)** | Contexto regional de Pantanal–Chiquitanía y productos de humo. | Candidata; verificar edición. | 1.4, 3.9 |

### 11.3 Prioridad B: complementarias y de contraste

| Referencia candidata | Función | Estado |
|---|---|---|
| **Hersbach et al. (2020)**, ERA5 | Reanálisis meteorológico de referencia. | Candidata. |
| **Gelaro et al. (2017)**, MERRA-2 | Reanálisis de composición y meteorología. | Candidata. |
| **Powers et al. (2017)**, WRF | Descripción y alcance del modelo meteorológico. | Candidata. |
| **Skamarock et al. (2019)**, WRF-ARW v4 | Documentación técnica de WRF. | Candidata. |
| **Huang y Kuo (2018)**, CNN–LSTM para PM₂.₅ | Arquitectura híbrida; comparación. | Candidata. |
| **Zhou et al. (2019)**, red multi-salida | Pronóstico regional multihorizonte. | Candidata. |
| **Hung et al. (2021)**, transporte y ML en Nueva York | Uso de transporte como predictor; contraste. | Candidata. |
| **Vu et al. (2022)**, Camp Fire | Fusión satelital y meteorológica para PM₂.₅ horario. | Candidata. |
| **Li et al. (2020)**, estimación con humo | Estimación de PM₂.₅ en episodios de humo. | Candidata. |
| **Santiago LSTM (2022)** | Transferencia espacial y pronóstico a una hora. | Candidata. |
| **Storey y Price (2022)**, descriptores de incendios | Construcción y alcance de indicadores ígneos. | Candidata. |
| **Zhou et al. (2024)**, ensembles de trayectorias | Diagnóstico de incertidumbre de trayectorias. | Candidata. |
| **Cottle, Rojano y Gili** | Contrastes de capa elevada y evidencia regional. | Candidata; verificar pertinencia. |
| **Larsen y Yang** | Asociación o contribución estimada de humo. | Candidata; verificar pertinencia. |
| **Vaezi y Lolli** | Rutas de rastreo y verificación en trabajos primarios. | Candidata; verificar pertinencia. |
| **Bocquet et al. (2015)** | Asimilación; ya listado en A. | Candidata. |
| **Richardson (2000)**, cost–loss | Valor económico de pronósticos probabilísticos. | Candidata. |
| **WHO (2021)**, guías de calidad del aire | Umbrales y criterios de exposición. | Candidata; documentación oficial. |
| **Burnett et al. (2018)**, mortalidad y PM₂.₅ | Función exposición–respuesta; contexto sanitario. | Candidata. |
| **Lundberg y Lee (2017)**, SHAP | Interpretabilidad; límites. | Candidata. |
| **Peters, Janzing y Schölkopf (2017)**, inferencia causal | Marco causal; distinción asociación–causa. | Candidata. |
| **Pearl (2009)**, causalidad | Fundamentos causales. | Candidata. |
| **Li et al. (2021)**, Fourier Neural Operator | Operadores neuronales; surrogates. | Candidata. |
| **Lu et al. (2021)**, DeepONet | Operadores neuronales; alternativa. | Candidata. |
| **Watson-Parris et al. (2022)**, ClimateBench | Benchmark de emulación climática; contraste metodológico. | Candidata. |

### 11.4 Prioridad C: contexto, revisiones y literatura gris

- Revisiones sistemáticas recientes (2020–2025) sobre aprendizaje automático para calidad del aire y PM₂.₅, identificadas con las cadenas de búsqueda. Se usan para descubrir originales y mapear métodos, no como evidencia primaria.
- Revisiones sobre sensores de bajo costo, AOD–PM₂.₅, asimilación de composición y modelos fundacionales de series temporales.
- Documentación oficial de CAMS, ERA5, MODIS/VIIRS, FIRMS, GFAS, WRF, CHIMERE, CMAQ, HYSPLIT y FLEXPART.
- Tesis, informes y publicaciones de organismos nacionales y regionales sobre calidad del aire en Paraguay, Argentina, Brasil, Chile y Bolivia.
- Literatura gris local: López (2021), Recalde (2021) y otros trabajos identificados por autores o repositorios institucionales; verificar antes de citar.

### 11.5 Regla de incorporación

Una referencia entra a la biblioteca cuando se verificó su existencia, edición y pertinencia, y cuando se identificó la función que cumple en la estructura. Las revisiones no reemplazan la lectura de los originales. Los estudios regionales sin versión citable se registran como pistas, no como evidencia. Las referencias ya incorporadas se conservan; no se duplican por conveniencia.

## 12. Brechas y preguntas abiertas

### 12.1 Brechas regionales

- Escasez de estudios de PM₂.₅ a escala de estación en Asunción y su área metropolitana, con series horarias y validación temporal.
- Falta de un inventario local de emisiones actualizado y trazable, especialmente para tráfico, quema de biomasa, polvo y fuentes industriales.
- Red de referencia limitada y cobertura desigual de sensores de bajo costo; periodos no necesariamente comunes.
- Validación insuficiente del diagnóstico de PM₂.₅ de CHIMERE y de las convenciones de deposición, unidades y bordes.
- Falta de estudios que separen el efecto de la meteorología, la quema y el transporte bajo orígenes y periodos comparables.
- Poca evidencia sobre el valor de los pronósticos para la gestión local y la comunicación de incertidumbre.

### 12.2 Brechas metodológicas

- Predominio de particiones aleatorias y métricas de ajuste en estudios de ML, con poca validación temporal o espacial.
- Comparaciones sin baselines fuertes, sin ablación y sin análisis de incertidumbre.
- Confusión entre estimación contemporánea, reconstrucción con reanálisis y pronóstico operacional.
- Uso de importancia de variables o atención como evidencia causal.
- Evaluación insuficiente de extremos, calibración y cost–loss.
- Falta de registro de latencia, versión y disponibilidad efectiva de los datos.

### 12.3 Brechas de integración

- Pocos estudios híbridos en regiones con datos escasos y redes limitadas.
- Corrección de sesgo de CTM con ML sin ablación ni evaluación de extremos.
- Asimilación de AOD y PM₂.₅ con validación local insuficiente.
- Emuladores y surrogates sin análisis de dominio de validez.
- Ensayos físico–estadísticos sin evaluación de diversidad y calibración.

### 12.4 Preguntas abiertas

1. ¿Qué parte de la variabilidad horaria de PM₂.₅ en el receptor es explicable con la información disponible al corte y qué parte es irreducible?
2. ¿La meteorología añade valor sobre la persistencia y el calendario en todos los horizontes o solo en algunos?
3. ¿Los indicadores de fuego y transporte añaden valor incremental cuando se controlan estación, ciclo diurno, estacionalidad y memoria del contaminante?
4. ¿Los modelos físicos aportan información que los modelos estadísticos no capturan, o solo un sesgo corregible?
5. ¿La corrección de sesgo de un CTM con ML mejora la predicción superficial y en qué condiciones?
6. ¿Qué protocolo de validación temporal o espacial reproduce mejor el uso operativo?
7. ¿Cómo se comportan los modelos en episodios extremos y en cambios de régimen?
8. ¿Qué evidencia sostiene atribución de fuentes y qué evidencia solo sostiene asociación?
9. ¿Los modelos fundacionales transfieren a series de calidad del aire con pocos datos y cambios de régimen?
10. ¿Qué valor decisional tienen las mejoras métricas para una alerta o una medida de gestión?

### 12.5 Qué podría cuestionar nuestras expectativas

- Un estudio bien diseñado que no encuentre valor incremental de la meteorología sobre la persistencia en horizontes cortos.
- Una comparación que muestre que un modelo tabular bien ajustado iguala o supera a arquitecturas profundas en nuestra escala de datos.
- Una evaluación que muestre que la corrección de sesgo de CHIMERE no mejora los extremos ni la calibración.
- Evidencia de que los indicadores de fuego o transporte capturan estacionalidad y no un efecto causal.
- Un análisis de transferencia que muestre que los modelos fundacionales no superan a un baseline local.
- Un estudio regional que muestre que la señal local domina sobre el transporte en la mayor parte del periodo.

Estos resultados no invalidan el marco; delimitan su alcance y obligan a reformular la contribución. La revisión debe buscarlos activamente.

## 13. Entregables y próximos pasos

1. **Esta propuesta.** Documento de trabajo para discusión con el autor; no reemplaza la propuesta de Codex ni el manuscrito.
2. **Verificación de candidatas.** Confirmar edición, título, DOI, disponibilidad y función de las referencias de prioridad A antes de incorporarlas.
3. **Matriz de evidencia.** Construir la ficha y cargar los estudios nucleares; clasificar por tarea, blanco, horizonte, protocolo y función.
4. **Lectura dirigida.** Leer métodos, partición, resultados y limitaciones de los originales prioritarios; distinguir lectura completa, parcial y de resumen.
5. **Síntesis crítica.** Redactar el capítulo solo después de la aprobación de la estructura y de la matriz; mantener la separación entre evidencia, inferencia e hipótesis.
6. **Actualización del registro.** Registrar decisiones, referencias incorporadas y cambios de alcance en `ESTADO_TESIS.md` cuando corresponda.

No se descargan publicaciones en esta etapa. No se modifica el manuscrito. No se presupone una metodología definitiva.

## 14. Advertencias de rigor

- **No inventar** referencias, DOI, títulos, resultados ni métricas. Las candidatas de este documento deben verificarse antes de citarse.
- **Distinguir** lectura completa, lectura parcial y conocimiento por resumen. Una ficha secundaria no equivale a lectura del original.
- **No confundir** estimación contemporánea, reconstrucción con reanálisis, pronóstico operacional y atribución.
- **No confundir** importancia de variables con causalidad; ni atención con explicación física.
- **No afirmar** que la IA mejora un modelo físico sin ablación, sin control de información anidada y sin evaluación de extremos.
- **No transferir** resultados de una ciudad, una red o un periodo sin declarar las condiciones de validez.
- **No comparar** métricas sin blanco, promediado, horizonte, origen, partición y baseline.
- **No adoptar** modelos fundacionales o IA meteorológica por novedad; exigir evidencia local y condiciones de uso.
- **No usar** el anteproyecto como límite obligatorio del objeto ni como justificación de una metodología.
- **No buscar** solo evidencia favorable; registrar resultados nulos, negativos y contradictorios.

## 15. Cierre

El estado del arte debe permitir que el marco teórico dialogue con la evidencia, no que la confirme. Los bloques B1–B7 aportan las condiciones físicas de la predictibilidad; los bloques C1–C7 aportan las condiciones estadísticas y computacionales para formular, evaluar e integrar un pronóstico. La evidencia empírica muestra que ninguna de esas condiciones se cumple automáticamente: las emisiones son inciertas, la representatividad es limitada, los modelos físicos tienen sesgos, los modelos estadísticos pueden sobreajustar y la integración no siempre aporta valor.

La contribución de la tesis se definirá con precisión cuando la matriz de evidencia permita distinguir qué está establecido, qué está disputado y qué falta en nuestra región. Esta propuesta no cierra esa definición; la hace explícita y verificable.





