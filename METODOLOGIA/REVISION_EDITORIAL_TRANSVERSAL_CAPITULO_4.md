# Revisión transversal de pertinencia científica y editorial del capítulo 4

**Documento de trabajo — dictamen para discusión con el investigador.** 21 de diciembre de 2026.

**Base examinada:** `tesis_maestria/capitulos/03_metodologia.tex` en `HEAD = 4616952` (SHA-256 del capítulo revisado: `035c7d5201b87144c3e63dcffcd2650bbffe8f6b3a76ed927c5bc4455efb9582`), con el título del manuscrito en `main.tex`, las hipótesis H1–H3 y los tres ejes de §4.1.

**Alcance:** este dictamen no modifica el manuscrito, no elimina expedientes, no ejecuta experimentos, no accede a datos reservados y no realiza nuevas investigaciones empíricas. Solo clasifica y evalúa lo ya escrito.

**Advertencia de método:** la clasificación no concede valor a un contenido por el hecho de haber sido escrito, validado o publicado antes. Cada bloque se examina únicamente por la función que cumple en la tesis tal como se presenta ahora.

---

## 1. Marco de referencia

### 1.1 Título del manuscrito

> «Caracterización de contaminantes atmosféricos y predicción horaria de material particulado fino mediante aprendizaje automático».

El título anuncia dos contribuciones: caracterización atmosférica y predicción horaria mediante aprendizaje automático. La modelización WRF–CHIMERE no aparece de forma explícita en el título, pero forma parte del tercer eje declarado en §4.1 y del objetivo general.

### 1.2 Objetivo general declarado

§4.1, primera oración: caracterizar la contaminación atmosférica en Paraguay y desarrollar y evaluar métodos de predicción horaria de las concentraciones superficiales de PM₂,₅ mediante aprendizaje automático, sobre un diseño empírico que combina observaciones, simulaciones atmosféricas y experimentos computacionales.

**Observación:** el capítulo no contiene una lista numerada de objetivos específicos. Para esta revisión se adoptan como referencia operativa los tres ejes y las tres hipótesis aprobadas. La ausencia de objetivos específicos explícitos es en sí un punto que conviene discutir, porque dificulta decidir qué procedimientos deben conservarse.

### 1.3 Los tres ejes de investigación

Según §4.1:

1. **Eje 1 (E1).** Caracterización de la variabilidad temporal y espacial de las concentraciones observadas, de la consistencia de los registros y de su relación con los procesos atmosféricos.
2. **Eje 2 (E2).** Desarrollo y evaluación de modelos de predicción horaria mediante aprendizaje automático.
3. **Eje 3 (E3).** Integración de estos métodos con las simulaciones WRF–CHIMERE.

### 1.4 Hipótesis aprobadas

- **H1.** La evolución temporal y espacial de las concentraciones superficiales durante los episodios estudiados presenta patrones asociados al transporte regional, la acumulación local, la mezcla y la remoción atmosférica.
- **H2.** La información meteorológica y los indicadores de incendios y transporte disponibles al emitir aportan información predictiva adicional respecto de la historia de PM₂,₅, con contribución dependiente del horizonte y de las condiciones atmosféricas.
- **H3.** Las reconstrucciones atmosféricas contienen información física y temporal aprovechable mediante aprendizaje automático para mejorar la estimación de concentraciones superficiales en episodios distintos de los usados para ajustar los modelos.

### 1.5 Regla de pertinencia adoptada

Un contenido permanece en el manuscrito cuando cumple al menos una de estas condiciones:

1. Define el objeto, el alcance o la unidad de análisis de la investigación.
2. Es necesario para comprender cómo se obtiene un resultado que se prevé presentar.
3. Es necesario para evaluar la validez, la incertidumbre o la representatividad de ese resultado.
4. Es necesario para reproducir el procedimiento científico.

No basta con que el procedimiento se haya ejecutado, con que haya sido validado en una revisión anterior ni con que esté publicado en GitHub.

---

## 2. Criterios de examen y clases de clasificación

### 2.1 Las cinco preguntas aplicadas a cada bloque

| Pregunta | Qué se examina |
|---|---|
| **Q1. Función** | Qué papel cumple el bloque dentro de la tesis: marco, adquisición, tratamiento, simulación, verificación, definición experimental o exploración. |
| **Q2. Objetivo** | Si responde a un objetivo, eje o hipótesis identificable. |
| **Q3. Resultados previstos** | Si el procedimiento descrito corresponde a resultados que se prevé presentar, o si solo documenta una prueba, un piloto o una capacidad técnica. |
| **Q4. Necesidad** | Si su inclusión es necesaria para comprender, evaluar o reproducir la investigación. |
| **Q5. Exploración o actividad interna** | Si se trata únicamente de una exploración, una prueba de funcionamiento, una adquisición de productos o una actividad interna del agente. |

### 2.2 Clases

| Clase | Definición operativa |
|---|---|
| **Conservar** | Cumple una función científica definida, corresponde a resultados previstos o es imprescindible para comprender, evaluar o reproducir la investigación. |
| **Simplificar** | Pertenece al manuscrito, pero con menor detalle: se conserva la decisión, el criterio y su alcance, y se remiten los pormenores operativos al expediente. |
| **Trasladar a otro apartado** | El contenido es pertinente, pero su lugar natural es otra sección (por ejemplo, diseño experimental, verificación o fuentes de datos). |
| **Retirar del manuscrito y conservar en el expediente** | No responde a un objetivo, no corresponde a resultados previstos y no es necesario para comprender, evaluar o reproducir la investigación. No se elimina el registro: permanece en el expediente. |
| **Someter a discusión con el investigador** | La pertinencia depende de una decisión científica que este dictamen no puede adoptar por sí solo. |

**Regla de decisión para exploraciones:** cuando un bloque solo documenta una exploración o un piloto, la clase por defecto es **Retirar del manuscrito y conservar en el expediente**. Solo se reclasifica si el investigador decide convertirlo en un resultado formal con objetivo, alcance, criterio de evaluación y lugar previsto en Resultados.

---

## 3. Inventario y clasificación general

| Apartado | Función principal | Eje / hipótesis | ¿Resultados previstos? | ¿Necesario? | Clasificación |
|---|---|---|---|---|---|
| §4.1 Diseño de la investigación | Marco, ejes e hipótesis | E1–E3 / H1–H3 | No produce resultados | Sí, es el marco | **Conservar** |
| §4.2.1 Red LME–FIUNA | Fuente observacional primaria | E1, E2 / H1, H2 | Habilita resultados | Sí | **Conservar** |
| §4.2.3 Meteorología y reanálisis | Fuente de forzamiento y verificación | E1, E3 / H1, H3 | Habilita resultados | Sí | **Conservar** |
| §4.2.4 Incendios, aerosoles y satélites | Fuentes de emisiones y evaluación satelital | E1, E3 / H1, H3 | Parcialmente | Sí para las fuentes; no para el relato de usos exploratorios | **Conservar** fuentes; **Simplificar** usos; **Trasladar** Septiembre 2024; **Retirar** E01 |
| §4.3.1 Referencia temporal | Construcción y trazabilidad del tiempo | E1, E2 / H1, H2 | Habilita resultados | Sí el núcleo; no todo el contraste | **Conservar** + **Simplificar** |
| §4.3.2 Producto intermedio | Integridad y representación reversible | E1, E2 | Habilita resultados | Sí | **Conservar** |
| §4.3.3 Estabilidad instrumental | Calidad y representatividad de los registros | E1 / H1 | Habilita resultados | Sí | **Conservar** + **Simplificar** |
| §4.3.5 Producto horario | Agregación horaria y admisibilidad | E1, E2 / H1, H2 | Habilita resultados | Sí | **Conservar**; período principal **Someter a discusión** |
| §4.3.6 Caracterización estadística | Dependencia, ciclos, persistencia y coherencia | E1, E2 / H1, H2 | Habilita resultados | Sí | **Conservar**; regla de entrenamiento **Trasladar** |
| §4.5.1 Diseño de simulaciones | Dominio, períodos y configuración | E3 / H1, H3 | Habilita resultados | Sí | **Conservar** |
| §4.5.2 Configuración meteorológica | Interfaz WRF–CHIMERE | E3 / H3 | Habilita resultados | Sí | **Conservar** |
| §4.5.3 Emisiones y química | Configuración química de CHIMERE | E3 / H3 | Habilita resultados | Sí | **Conservar** |
| §4.5.4 Productos y operadores | Operadores de comparación | E3 / H3 | Parcialmente | Sí para PM y TROPOMI de Septiembre 2024; no para E01 | **Conservar** el núcleo; **Retirar** AOD y pilotos E01 |
| §4.5.5 Verificación atmosférica | Evaluación de WRF–CHIMERE | E3 / H1, H3 | Sí para Septiembre 2024; no para E01 | Sí para la evaluación científica | **Conservar** Septiembre 2024; **Retirar** pilotos E01 |
| §4.6.1 Definición de tarea | Unidad de predicción y horizontes | E2 / H2, H3 | Habilita resultados | Sí | **Conservar**; AQI **Simplificar** |

**Apartados no clasificables por estar pendientes:** §4.2.2 (MADES), §4.3.4, §4.4 y §4.6.2. Su ausencia no se valora como contenido, pero afecta la numeración y las referencias cruzadas del capítulo.

---

## 4. Análisis detallado por apartado

### 4.1 Diseño de la investigación (pp. 184–186)

- **Q1. Función:** fija el objeto, los tres ejes, las hipótesis y las unidades de análisis (estación–hora, celdas, conjuntos de estaciones, episodios).
- **Q2. Objetivo:** es la formulación del objetivo general y la articulación con H1–H3.
- **Q3. Resultados:** no produce resultados; define qué resultados serán pertinentes.
- **Q4. Necesidad:** imprescindible. Sin este apartado no se comprende la arquitectura del capítulo.
- **Q5. Exploración:** no.
- **Clasificación: Conservar.**

### 4.2.1 Red de monitoreo atmosférico del LME–FIUNA (pp. 186–189)

- **Q1. Función:** describir la fuente observacional primaria, su instrumentación, sus unidades y su cobertura.
- **Q2. Objetivo:** E1 y E2; sustenta H1 y H2.
- **Q3. Resultados:** habilita la caracterización y los experimentos predictivos.
- **Q4. Necesidad:** sí. La Tabla 4.1 y la Figura 4.1 identifican estaciones, coordenadas y tipos; las especificaciones del OPC–N2 permiten interpretar la incertidumbre de las fracciones.
- **Q5. Exploración:** no. La adquisición de datos no es el objeto, pero la descripción de la fuente es necesaria.
- **Clasificación: Conservar.**

### 4.2.3 Observaciones meteorológicas y productos de análisis y reanálisis (pp. 189–190)

- **Q1. Función:** documentar las series meteorológicas de superficie, el reanálisis y los campos usados como forzamiento o para retrotrayectorias.
- **Q2. Objetivo:** E1 y E3; sustenta la reconstrucción temporal de §4.3.1 y la verificación de §4.5.5.
- **Q3. Resultados:** habilita resultados de caracterización y de modelización.
- **Q4. Necesidad:** sí.
- **Q5. Exploración:** no.
- **Clasificación: Conservar.**

### 4.2.4 Incendios, aerosoles y observaciones satelitales (pp. 190–191)

- **Q1. Función:** inventariar las fuentes de fuego activo, emisiones, AOD y columnas de NO₂/CO.
- **Q2. Objetivo:** E1 y E3; H1 y H3.
- **Q3. Resultados:** las fuentes habilitan las simulaciones y la evaluación; las menciones a comparaciones concretas no describen un resultado previsto.
- **Q4. Necesidad:** la descripción de FIRMS, GFAS, MODIS y TROPOMI es necesaria. El relato de «experimentos previos» y de usos concretos no lo es.
- **Q5. Exploración:** las frases sobre indicadores FIRMS en experimentos previos y sobre las comparaciones de julio de 2019 son exploratorias o históricas.
- **Clasificación:** **Conservar** las fuentes; **Simplificar** las menciones a experimentos previos; **Trasladar** la evaluación de Septiembre de 2024 a §4.5.5; **Retirar** la mención al piloto E01 si este se retira.

### 4.3.1 Ingestión y reconstrucción de la referencia temporal (pp. 191–195)

- **Q1. Función:** construir una referencia temporal verificable a partir de marcas e identificadores, documentar las hipótesis de conversión y resolver las rachas indeterminadas.
- **Q2. Objetivo:** E1 y E2; es la base temporal de todas las series y de la unidad estación–hora.
- **Q3. Resultados:** habilita todos los resultados; no es un resultado en sí.
- **Q4. Necesidad:** el núcleo (ingestión, ecuación 4.1, hipótesis adoptada, tabla de regímenes, compensaciones, reconstrucción de dos anclas y conservación de marcas) es necesario. La descripción exhaustiva del contraste meteorológico, del RMSE de anomalías y del análisis subhorario es documentación de verificación interna.
- **Q5. Exploración:** el contraste de seis hipótesis y el barrido subhorario son procedimientos internos de verificación; la conclusión sobre la incertidumbre debe conservarse, pero no el proceso completo.
- **Clasificación: Conservar** el núcleo; **Simplificar** el contraste y el análisis subhorario, remitiendo el detalle al expediente.

### 4.3.2 Integridad, repetición y construcción del producto intermedio (pp. 195–197)

- **Q1. Función:** definir la normalización, la equivalencia exacta de filas, la retícula de cinco minutos, el balance de filas y la representación reversible en cinco componentes.
- **Q2. Objetivo:** E1 y E2.
- **Q3. Resultados:** habilita la construcción del producto horario y la trazabilidad.
- **Q4. Necesidad:** sí. Las ecuaciones 4.5–4.7 y la Tabla 4.3 explican cómo se conserva y se recupera cada observación.
- **Q5. Exploración:** no. La verificación de reproducibilidad es control de calidad, no una exploración científica.
- **Clasificación: Conservar.** La extensión de los párrafos es un problema editorial, no de pertinencia.

### 4.3.3 Estabilidad instrumental y representatividad de los registros (pp. 197–200)

- **Q1. Función:** examinar cobertura, huecos, distribuciones, lecturas repetidas, consistencia granulométrica y humedad para determinar la representatividad de los registros.
- **Q2. Objetivo:** E1; sustenta H1 y la interpretación de la incertidumbre.
- **Q3. Resultados:** habilita la admisibilidad y la interpretación de resultados; no presenta cifras.
- **Q4. Necesidad:** sí el conjunto de criterios y su finalidad; no cada diagnóstico con el mismo nivel de detalle.
- **Q5. Exploración:** algunos diagnósticos son exploratorios, pero convergen en una decisión metodológica. No se propone retirarlos; se propone condensarlos.
- **Clasificación: Conservar** con **Simplificar** del detalle diagnóstico.

### 4.3.5 Construcción del producto horario y admisibilidad de observaciones (pp. 200–201)

- **Q1. Función:** definir la media horaria, el indicador de cobertura, el error de submuestreo y el criterio de seis observaciones.
- **Q2. Objetivo:** E1 y E2; H1 y H2.
- **Q3. Resultados:** habilita la serie horaria objetivo y la evaluación de soporte.
- **Q4. Necesidad:** sí. Las ecuaciones 4.11–4.12 son centrales.
- **Q5. Exploración:** no.
- **Clasificación: Conservar.** El bloque sobre el período principal de estudio y la reserva de 2021 se mantiene en el manuscrito, pero **Someter a discusión** si debe residir aquí o en el diseño experimental (§4.6/§4.8).

### 4.3.6 Caracterización estadística y espaciotemporal de las series horarias (pp. 201–203)

- **Q1. Función:** definir los diagnósticos de dependencia temporal, variabilidad multihorizonte, persistencia y dependencia espacial que informan el diseño predictivo.
- **Q2. Objetivo:** E1 y E2; H1 y H2.
- **Q3. Resultados:** habilita la elección de retardos, ventanas y horizontes.
- **Q4. Necesidad:** sí. Las cuatro ecuaciones 4.13–4.16 son definiciones operativas.
- **Q5. Exploración:** no son exploraciones; son procedimientos de caracterización.
- **Clasificación: Conservar.** La oración final sobre estimar parámetros solo en entrenamiento es una regla de validación: **Trasladar** al diseño experimental.

### 4.5.1 Diseño de simulaciones, dominios y períodos (pp. 203–205)

- **Q1. Función:** definir dominio, malla, capas, períodos y motivación de las simulaciones.
- **Q2. Objetivo:** E3; H1 y H3.
- **Q3. Resultados:** habilita la evaluación de las reconstrucciones.
- **Q4. Necesidad:** sí. La Figura 4.4 y la Tabla 4.4 fijan el alcance espacial y temporal.
- **Q5. Exploración:** no.
- **Clasificación: Conservar.**

### 4.5.2 Configuración meteorológica e interfaz con el transporte químico (pp. 205–206)

- **Q1. Función:** documentar el forzamiento, las parametrizaciones y la interfaz meteorológica.
- **Q2. Objetivo:** E3; H3.
- **Q3. Resultados:** habilita la reproducibilidad de las simulaciones.
- **Q4. Necesidad:** sí, especialmente la Tabla 4.5.
- **Q5. Exploración:** no.
- **Clasificación: Conservar.**

### 4.5.3 Inventarios de emisiones y condiciones químicas (pp. 206–208)

- **Q1. Función:** documentar emisiones antropogénicas, quema de biomasa, fuentes naturales, mecanismo químico, aerosoles y condiciones de contorno.
- **Q2. Objetivo:** E3; H3.
- **Q3. Resultados:** habilita la reproducibilidad de CHIMERE.
- **Q4. Necesidad:** sí. La Tabla 4.6 sintetiza la configuración.
- **Q5. Exploración:** no.
- **Clasificación: Conservar.**

### 4.5.4 Productos simulados y operadores de comparación (pp. 208–209)

- **Q1. Función:** definir los diagnósticos de PM, la agregación horaria simulada, el emparejamiento con FIUNA/MADES y los operadores satelitales.
- **Q2. Objetivo:** E3; H3.
- **Q3. Resultados:** los operadores de PM y el de TROPOMI de Septiembre de 2024 corresponden a evaluaciones previstas; la AOD de E01 y el piloto TROPOMI de E01 no.
- **Q4. Necesidad:** sí para los operadores usados en la evaluación científica; no para el piloto E01.
- **Q5. Exploración:** la conversión espectral AOD y el emparejamiento MODIS se presentan únicamente para E01; el piloto TROPOMI de E01 es una prueba de funcionamiento.
- **Clasificación:** **Conservar** productos de PM, emparejamiento MADES y operadores TROPOMI; **Retirar** la ecuación 4.12 y el procedimiento MODIS de E01; **Retirar** la mención al piloto TROPOMI de E01.

### 4.5.5 Procedimientos de verificación atmosférica (pp. 209–212)

- **Q1. Función:** describir la verificación de WRF, de PM₂,₅ superficial y de las columnas satelitales.
- **Q2. Objetivo:** E3; H1 y H3.
- **Q3. Resultados:** la evaluación de Septiembre de 2024 corresponde al trabajo presentado en ARGENCON; los pilotos de E01 no.
- **Q4. Necesidad:** sí para la evaluación de Septiembre de 2024 y para la verificación meteorológica.
- **Q5. Exploración:** los pilotos de E01 son exploraciones de funcionamiento; no son evaluaciones científicas del episodio.
- **Clasificación:** **Conservar** la verificación meteorológica, la evaluación histórica de PM₂,₅, la comparación MADES de Septiembre de 2024 y la evaluación TROPOMI de Septiembre de 2024; **Retirar del manuscrito y conservar en el expediente** los pilotos MODIS y TROPOMI de E01.

### 4.6.1 Definición de tarea, orígenes y horizontes (pp. 212–213)

- **Q1. Función:** definir la variable objetivo, la convención temporal, la ecuación 4.13 y la rejilla de horizontes.
- **Q2. Objetivo:** E2; H2 y H3.
- **Q3. Resultados:** habilita los experimentos predictivos.
- **Q4. Necesidad:** sí.
- **Q5. Exploración:** no. El subíndice de calidad del aire se presenta como tarea complementaria; es una delimitación de alcance.
- **Clasificación: Conservar.** **Simplificar** el párrafo del AQI móvil si se desea reducir la digresión.

---

## 5. Caso especial: MODIS y TROPOMI en E01 frente a Septiembre de 2024 (ARGENCON)

### 5.1 Septiembre de 2024: evaluación científica presentada en ARGENCON

La evaluación de Septiembre de 2024 se describe en §4.5.4 y §4.5.5 y está respaldada por `baezrincon2026argencon` («Satellite and In Situ Assessment of a CHIMERE Simulation During the September 2024 Fire Episode in Paraguay»). Comprende:

- comparación regional de PM₂,₅ con estaciones de MADES, con criterios de emparejamiento y agregación explícitos;
- evaluación TROPOMI de NO₂ y CO con operadores de sensibilidad vertical, kernel de promediado y criterios de calidad y cobertura;
- periodos y sobrevuelos definidos, y una campaña mensual completa.

**Función:** validar la reconstrucción atmosférica frente a observaciones independientes y examinar su capacidad para representar el episodio. **Clasificación: Conservar** como evaluación científica de E3, con la salvedad de que su lugar definitivo (Métodos o Resultados) debe decidirse.

### 5.2 E01 (julio de 2019): pilotos exploratorios

El texto actual incluye dos usos distintos:

1. **MODIS AOD en E01.** §4.5.4 define la conversión espectral de la ecuación 4.12 y el emparejamiento espacial por sobrevuelo; §4.5.5 lo describe como «piloto de comparación espacial».
2. **TROPOMI NO₂/CO en E01.** §4.5.4 menciona el piloto; §4.5.5 indica que produjo pares y mapas comparativos con registro de cobertura y exclusiones por sobrevuelo.

**Examen:**

- **Q1. Función:** probar que el procedimiento funciona sobre un episodio con sobrevuelos disponibles.
- **Q2. Objetivo:** no hay un objetivo específico declarado para E01, ni una pregunta científica distinta de la evaluación general de la reconstrucción.
- **Q3. Resultados previstos:** no se anuncia un resultado de E01 en Resultados. El texto no presenta magnitudes, interpretación ni criterio de aceptación.
- **Q4. Necesidad:** no es necesario para comprender el método general ni la evaluación de Septiembre de 2024. Los operadores TROPOMI se comprenden mejor con la aplicación de Septiembre de 2024.
- **Q5. Exploración:** sí. Son pruebas de funcionamiento y adquisición de productos.

**Conclusión:** la ejecución previa no justifica por sí sola la inclusión. La clase recomendada es **Retirar del manuscrito y conservar en el expediente** para:

- la ecuación de conversión espectral AOD;
- el emparejamiento MODIS por sobrevuelo de E01;
- la descripción del piloto MODIS de E01;
- la mención al piloto TROPOMI de E01 y a sus mapas y exclusiones.

**Excepción editorial:** la descripción del operador TROPOMI (kernel, capas TM5, corrección de masa de aire, criterio de cobertura) se **Conserva** porque se aplica a la evaluación de Septiembre de 2024. Solo se retira la frase que atribuye su aplicación previa a E01.

**Si el investigador decide conservar E01:** debe convertirlo en un resultado formal, con objetivo, alcance, número de sobrevuelos, cobertura, métricas, limitaciones y lugar en Resultados. Mientras eso no ocurra, su presencia en Métodos es una prueba de funcionamiento, no una contribución científica.

---

## 6. Evaluación editorial (solo sobre contenidos que se conservan)

Esta segunda parte se aplica únicamente a los bloques clasificados como Conservar, Simplificar o Trasladar. No se evalúa la redacción de lo que se propone retirar.

### 6.1 Observaciones transversales

1. **Densidad y longitud de párrafo.** Varios párrafos superan las 200 palabras y encadenan definiciones, decisiones y resultados de verificación (por ejemplo, §4.3.2 y §4.3.3). Conviene separar en párrafos de una sola función: definición, criterio, decisión y alcance.
2. **Duplicación entre §4.2.4, §4.5.4 y §4.5.5.** Las fuentes satelitales se presentan en §4.2.4, los operadores en §4.5.4 y la verificación en §4.5.5, con solapamientos. La consolidación propuesta es: fuentes en §4.2.4; operadores en §4.5.4; evaluación y resultados en §4.5.5 o en Resultados.
3. **Referencias cruzadas por número fijo.** Expresiones como «Sección~4.3.2», «Sección~4.3.3», «Sección~4.4.1» y «Sección~4.5.4» conviven con `\ref`. Mientras §4.2.2, §4.3.4, §4.4 y §4.6.2 estén pendientes, una referencia numérica puede quedar desalineada. Deberían usarse etiquetas cuando las secciones existan.
4. **Numeración provisional.** Los ajustes `\setcounter` de §4.2.3, §4.3.5 y §4.5.1 son una solución transitoria. El capítulo contiene huecos visibles (4.2.2, 4.3.4, 4.4, 4.6.2) que afectan la lectura y las referencias.
5. **Notación heterogénea.** Conviven `\mathrm{PM}_{2,5}`, `\mathrm{PM}_{2{,}5}`, `µg/m³`, `\mu\mathrm{g}\,\mathrm{m}^{-3}`, `$\mathrm{NO}_2$` y variantes de coma decimal. Conviene una única convención, coherente con el resto de la memoria.
6. **Estilo nominal y voz pasiva.** Abundan «se realizó», «se examinó», «se conservó» y cadenas de sustantivos. No es un error científico, pero reduce la naturalidad. Sustituir algunas por verbos activos o por oraciones más breves mejoraría la lectura.
7. **Repetición de fórmulas de cierre.** «Estos procedimientos permiten examinar…», «Estas comparaciones describen…» y «…permanece pendiente» aparecen varias veces. Conviene reservar esas fórmulas para los cierres realmente necesarios.
8. **Tiempos verbales.** Se alternan presente («se dispone»), pretérito («se utilizaron») y futuro («se estimarán»). Conviene decidir si el capítulo describe procedimientos ya ejecutados en pretérito y definiciones en presente.
9. **Términos internos.** «Producto propio», «producto intermedio propio», «desarrollo 2A», «cubre_6» y nombres de variables como `hora_utc` pertenecen al expediente o a notas técnicas. En el manuscrito conviene traducirlos a denominaciones científicas y dejar los nombres de archivo en una nota de reproducibilidad.
10. **Cohesión entre §4.3 y §4.6.** §4.3.5 y §4.3.6 definen la serie horaria y sus diagnósticos; §4.6.1 los presupone. Conviene una transición explícita de una a otra sección.

### 6.2 Observaciones por apartado

| Apartado | Observación editorial | Acción sugerida |
|---|---|---|
| §4.1 | El objetivo general y los ejes están bien formulados; falta una lista de objetivos específicos o una remisión explícita a los ejes e hipótesis. | Añadir una enumeración breve de objetivos específicos o declarar que los ejes operan como tales. |
| §4.2.1 | La tabla y la figura son pertinentes. La descripción instrumental es muy específica; los caudales y la densidad son interpretables, pero su exceso compite con el texto principal. | Conservar los datos que afectan la interpretación; agrupar los detalles técnicos en una nota. |
| §4.2.3 | Clara y breve. La frase sobre la sección de modelización es una remisión útil. | Conservar. |
| §4.2.4 | Mezcla fuentes con usos. La mención a «experimentos previos» no aporta criterio científico. | Separar fuente, uso previsto y evaluación; retirar E01. |
| §4.3.1 | Es el apartado más largo del capítulo. La secuencia de hipótesis, contraste y barrido subhorario puede condensarse. La conclusión sobre la incertidumbre subhoraria debe quedar explícita. | Conservar la decisión y una frase de incertidumbre; remitir el contraste detallado al expediente. |
| §4.3.2 | Muy denso, pero bien estructurado por ecuaciones. La Tabla 4.3 justifica la representación reversible. | Dividir párrafos; conservar ecuaciones y tabla. |
| §4.3.3 | Largo y sin subencabezados. La secuencia de diagnósticos se pierde. | Añadir encabezados funcionales o numerar los diagnósticos; condensar. |
| §4.3.5 | Bien delimitado. La ecuación 4.11 mezcla media e indicador; conviene explicar el dominio antes y después. El período principal es un bloque de alcance experimental. | Mantener; discutir ubicación del período; revisar la notación de la máscara. |
| §4.3.6 | Los encabezados en negrita mejoran la lectura. La notación `med_s(u(t),g(t))` exige definir con precisión la fase y el semestre. | Mantener; definir `u(t)`, `g(t)` y el dominio de la mediana antes de la ecuación. |
| §4.5.1 | Buena articulación entre motivación, dominio y tabla de períodos. La limitación de almacenamiento explica el número de episodios. | Conservar. |
| §4.5.2 | Muy técnica, pero contenida por la Tabla 4.5. La interfaz meteorológica es reproducible. | Conservar; dividir el párrafo de la interfaz. |
| §4.5.3 | Densa. La nota al pie sobre 2024 es importante y no debería quedar oculta. | Conservar; valorar elevar la nota al texto o aclararla en la tabla. |
| §4.5.4 | Mezcla operadores generales con pilotos. La ecuación AOD solo sirve a E01. La notación `C_g` y `\widehat{\overline C}_{g,h}` requiere una definición explícita de la capa inferior. | Conservar el núcleo; retirar AOD/E01; uniformar unidades. |
| §4.5.5 | Mezcla evaluación formal de Septiembre de 2024 con pilotos de E01. La evaluación de Septiembre de 2024 está bien referenciada; los pilotos no tienen métricas ni interpretación. | Conservar la primera; retirar los segundos al expediente. |
| §4.6.1 | Clara. El párrafo del AQI móvil es una digresión de alcance; puede resumirse en una oración. | Conservar; simplificar el AQI. |

### 6.3 Cohesión y naturalidad: prioridades

1. Una sola notación para PM₂,₅ y para las unidades de concentración.
2. Una sola secuencia para las fuentes satelitales: fuente → operador → evaluación.
3. Párrafos de extensión controlada, con una idea directora por párrafo.
4. Referencias cruzadas mediante etiquetas, no por número fijo.
5. Distinción explícita entre «método», «decisión adoptada», «limitación» y «resultado previsto».

---

## 7. Síntesis de clasificaciones

### Conservar
- §4.1 completo.
- §4.2.1, §4.2.3 y las fuentes de §4.2.4.
- §4.3.2 completo.
- Núcleo de §4.3.1, §4.3.3, §4.3.5 y §4.3.6.
- §4.5.1, §4.5.2 y §4.5.3 completos.
- En §4.5.4: diagnósticos de PM, agregación horaria simulada, emparejamiento MADES y operadores TROPOMI.
- En §4.5.5: verificación meteorológica, evaluación histórica de PM₂,₅, comparación MADES de Septiembre de 2024 y evaluación TROPOMI de Septiembre de 2024.
- §4.6.1, con simplificación del AQI.

### Simplificar
- §4.2.4: menciones a experimentos previos y usos concretos.
- §4.3.1: contraste meteorológico, RMSE de anomalías y barrido subhorario.
- §4.3.3: detalle de diagnósticos, conservando su finalidad.
- §4.6.1: párrafo del AQI móvil.

### Trasladar a otro apartado
- §4.2.4: evaluación de Septiembre de 2024 → §4.5.5.
- §4.3.6: regla de estimación exclusiva en entrenamiento → diseño experimental.
- §4.3.5: período principal y reserva de 2021 → discutir su lugar en el diseño experimental (§4.6/§4.8).

### Retirar del manuscrito y conservar en el expediente
- Ecuación de conversión espectral AOD y emparejamiento MODIS por sobrevuelo de E01.
- Descripción del piloto MODIS de E01 en §4.5.5.
- Mención al piloto TROPOMI de E01 y a sus mapas, pares y exclusiones.

### Someter a discusión con el investigador
- Si los pilotos de E01 se retiran o se convierten en resultados formales.
- Ubicación del período principal y de las particiones.
- Nivel de detalle del expediente de procedencia temporal (§4.3.1) y de estabilidad instrumental (§4.3.3).
- Si la evaluación de Septiembre de 2024 se describe en Métodos o se presenta como Resultados.
- Si §4.3.6 es una caracterización metodológica o un resultado de caracterización.
- Cómo se cubre §4.2.2 (MADES), que se cita en §4.1 y en las comparaciones de §4.5.4–§4.5.5 sin estar redactada.

---

## 8. Cuestiones prioritarias para la discusión

1. **Pilotos satelitales de E01.** ¿Se retiran al expediente, como recomienda este dictamen, o se convierten en un resultado exploratorio formal? Si se conservan, necesitan objetivo, métricas, cobertura, limitaciones y ubicación en Resultados.
2. **Evaluación de Septiembre de 2024.** Está bien fundamentada y referenciada. Debe decidirse si pertenece a Métodos (como descripción del procedimiento) o a Resultados (como evaluación), evitando duplicarla en ambas partes.
3. **Período principal y particiones.** §4.3.5 contiene una decisión de alcance experimental que podría corresponder a §4.6 o a una sección específica de diseño experimental.
4. **Nivel de detalle.** §4.3.1 y §4.3.3 documentan verificaciones internas muy extensas. Se propone conservar la decisión y la incertidumbre, y remitir el proceso al expediente.
5. **MADES.** La fuente se menciona en §4.1 y se usa en §4.5.4–§4.5.5, pero §4.2.2 no está redactada. Es una laguna estructural, no un problema de estilo.
6. **Numeración y referencias.** Los huecos 4.2.2, 4.3.4, 4.4 y 4.6.2 y las referencias numéricas fijas deben resolverse antes de una versión definitiva.

---

## 9. Cierre

Este dictamen se limita a clasificar la pertinencia y a evaluar la redacción de lo conservado. No se modificó `capitulos/03_metodologia.tex`, no se retiró ningún expediente, no se ejecutaron experimentos y no se accedió a datos reservados. Se detiene la revisión para su discusión con el investigador.

---

# Addendum de decisiones y propuestas textuales · 21 de diciembre de 2026

Este addendum actualiza la síntesis de §7 para los pilotos satelitales de E01. No modifica el manuscrito: las propuestas se presentan para aprobación editorial.

## 10. Decisiones del investigador incorporadas al expediente

- **D1. Retiro provisional de E01.** Se retiran provisionalmente del manuscrito las comparaciones exploratorias MODIS y TROPOMI del episodio E01 y los procedimientos exclusivamente asociados a ellas.
- **D2. Conservación en el repositorio de investigación.** Dichos procedimientos y resultados se conservan íntegramente en el repositorio de investigación. El retiro del manuscrito no implica eliminación del expediente.
- **D3. Septiembre de 2024.** Se preserva la metodología de la evaluación de septiembre de 2024 presentada en ARGENCON. Los resultados cuantitativos se reservan para el capítulo de Resultados.
- **D4. Reglas experimentales.** Las reglas de partición, entrenamiento y validación se concentran en §4.8.
- **D5. MADES.** §4.2.2 permanece pendiente hasta disponer de los recursos necesarios.

**Estado:** decisiones registradas. Las modificaciones textuales de §11 y los traslados de §12 quedan pendientes de aprobación editorial.

## 11. Modificaciones textuales propuestas

Las propuestas se refieren a `capitulos/03_metodologia.tex` en `HEAD = 4616952`. No se aplicaron.

### 11.1 §4.3.1: condensar el contraste temporal y el análisis subhorario

**Texto actual (líneas 179–196).**

> La coherencia temporal de las seis hipótesis se evaluó mediante las series horarias de temperatura y presión de Asunción obtenidas de Meteostat para 2019--2021, y del reanálisis de superficie ERA5 para 2019--2020. Se utilizaron las estaciones FIUNA 1 a 10, con registros de ambas variables. Las series de ERA5 se extrajeron en la celda más cercana a cada estación y se examinó también la interpolación espacial bilineal. En la comparación de presión se emplearon las lecturas FIUNA comprendidas entre 900 y 1060 hPa. En Cerrito, donde no se dispone de registros meteorológicos originales, la reconstrucción se basó en la secuencia de marcas e identificadores.
>
> El contraste principal se realizó sobre las observaciones FIUNA correspondientes a horas en punto, conservando las mismas filas y exigiendo disponibilidad de la referencia bajo las seis hipótesis. Si varias filas tenían la misma marca bajo una hipótesis, se retuvo la primera aparición en el archivo para este contraste y se examinó la sensibilidad a la media de esas filas. Se compararon las anomalías de nivel de cada variable y sus cambios respecto de la hora anterior, calculados cuando existían ambos extremos separados exactamente una hora. En el análisis específico de las ventanas de cambio de régimen, las diferencias puntuales se cotejaron además manteniendo la identidad de la observación anterior entre hipótesis.
>
> Para las comparaciones de nivel se calculó el RMSE de las anomalías, centradas por estación y período. Sean \(x_i\) la lectura FIUNA, \(y_i^{(h)}\) la referencia emparejada bajo la hipótesis \(h\), \(\mathcal S\) el conjunto de observaciones del soporte común, \(N=|\mathcal S|\) su tamaño y \(s(i)\) la estación correspondiente a la fila \(i\). Se calculó
>
> \[
>   R_h=\left[
>     \frac{1}{N}\sum_{i\in\mathcal S}
>     \left((x_i-\overline{x}_{s(i)})-
>     (y_i^{(h)}-\overline{y}_{s(i)}^{(h)})\right)^2
>     \right]^{1/2},
>   \label{eq:rmse_anomalias_fiuna}
> \]
>
> donde las medias de ambas series se calculan dentro del período examinado sobre el soporte común. El centrado permite comparar su evolución ante las diferencias medias de nivel relacionadas con la altitud, la reducción de la presión al nivel del mar y las condiciones locales de temperatura. Para las diferencias horarias se evaluaron directamente los cambios de las series. Se utilizaron también el error absoluto medio y los coeficientes de correlación de Pearson y Spearman en el contraste global. La concordancia meteorológica aportó evidencia sobre la coherencia temporal de las hipótesis de reconstrucción.
>
> Sobre la UTC candidata se estudiaron desplazamientos residuales entre \(-60\) y \(+80\) minutos, con incrementos de cinco minutos. Se comparó la referencia en la hora \(u\) con la lectura FIUNA en \(u-\ell\), de modo que un desplazamiento positivo \(\ell\) asignaría a dicha lectura una hora UTC posterior. Los perfiles de error se calcularon por estación, variable, mes y régimen horario sobre un conjunto común de horas de referencia. Como controles se utilizaron Meteostat sin relleno por modelo en 2019--2020 y la estación 10 como referencia relativa para las demás estaciones metropolitanas.
>
> Se compararon las lecturas puntuales con las medias de doce marcas consecutivas de cinco minutos. Para una media calculada con las marcas comprendidas entre los minutos 0 y 55, el centro de las marcas está en el minuto 27,5. Asignar a la media la hora de la primera lectura introduce un desplazamiento respecto de ese centro temporal. El control aproximadamente centrado utilizó las marcas desde el minuto \(-30\) hasta el \(+25\). Se examinó además la sensibilidad a la interpolación de la referencia entre horas consecutivas y la estabilidad de los perfiles mediante remuestreo de bloques consecutivos de días. Las diferencias entre alineaciones estimadas según variable, referencia y período impiden establecer una corrección subhoraria generalizada con suficiente precisión. Se conservó esta variación temporal como incertidumbre observacional.

**Reemplazo propuesto.**

> La coherencia temporal de las seis hipótesis se evaluó con las series horarias de temperatura y presión de Asunción (Meteostat, 2019--2021) y del reanálisis de superficie ERA5 (2019--2020), sobre las estaciones FIUNA 1 a 10 y un soporte común. Para las comparaciones de nivel se calculó el RMSE de las anomalías centradas por estación y período; para las diferencias horarias se evaluaron directamente los cambios de las series, junto con el error absoluto medio y las correlaciones de Pearson y Spearman. En Cerrito, sin registros meteorológicos originales, la reconstrucción se basó en la secuencia de marcas e identificadores. El detalle de las referencias, ventanas y cotejos se conserva en el expediente de investigación.
>
> Se examinaron además desplazamientos residuales de la UTC candidata entre \(-60\) y \(+80\) minutos, en incrementos de cinco minutos, y la sensibilidad a la interpolación de la referencia y al remuestreo por bloques de días. Las diferencias entre alineaciones estimadas según variable, referencia y período impiden establecer una corrección subhoraria generalizada con suficiente precisión; esa variación temporal se conserva como incertidumbre observacional. Los perfiles y el detalle del barrido permanecen en el expediente.

**Efecto:** se conserva la decisión metodológica (seis hipótesis), el criterio de comparación y la conclusión sobre la incertidumbre. Se retiran del manuscrito la ecuación 4.3 y el relato operativo del contraste; ambos quedan en el expediente. La ecuación `eq:rmse_anomalias_fiuna` dejaría de estar referenciada en el manuscrito.

### 11.2 §4.3.3: condensar los diagnósticos conservando su finalidad

**Edición A. Texto actual (líneas 294–298).**

> Se caracterizaron las distribuciones mensuales y anuales de las tres fracciones de material particulado mediante cuantiles empíricos y medidas de dispersión. Se examinaron las frecuencias de concentraciones iguales a cero y de valores negativos, así como la frecuencia mensual de concentraciones superiores al percentil 99,9 de cada estación y fracción durante su período registrado.
>
> Los cambios de nivel se estudiaron mediante comparaciones entre meses consecutivos y entre el mismo mes calendario de distintos años. Como comprobación de sensibilidad se consideraron las comparaciones entre meses completos con cobertura temporal de al menos el 95\,\% en ambos períodos. Se examinó asimismo la influencia de las marcas repetidas sobre las distribuciones, asignando en un cálculo complementario un peso total unitario a cada marca, distribuido uniformemente entre sus filas elegibles. La comparación principal utilizó las filas como unidades de observación.
>
> Se identificaron secuencias de lecturas exactamente iguales dentro de cada canal de partículas. Para establecer su duración se exigieron marcas consecutivas separadas por cinco minutos y, en presencia de varias filas en una misma marca, concordancia numérica de todas ellas para el canal considerado. Los huecos y las discrepancias interrumpieron las secuencias. La duración entre la primera y última marca de una secuencia de \(k\) posiciones fue de \((k-1)\delta\). Se examinaron también los casos persistentes de concentraciones nulas en relación con las demás variables del mismo nodo y con las mediciones coetáneas de otras estaciones.

**Reemplazo propuesto (Edición A).**

> Se caracterizaron las distribuciones mensuales y anuales de las tres fracciones mediante cuantiles empíricos y medidas de dispersión, incluidas la frecuencia de ceros, de valores negativos y de concentraciones superiores al percentil 99,9 de cada estación y fracción. Los cambios de nivel se examinaron entre meses consecutivos y entre el mismo mes de años distintos, con una comprobación de sensibilidad restringida a meses completos de cobertura temporal de al menos el 95\,\%. Se identificaron secuencias de lecturas exactamente iguales por canal, exigiendo marcas consecutivas de cinco minutos y concordancia numérica entre filas de una misma marca; los huecos y las discrepancias interrumpieron las secuencias. El detalle de ponderaciones, umbrales y períodos se conserva en el expediente.

**Edición B. Texto actual (líneas 326–328).**

> La humedad relativa puede modificar la respuesta de los contadores ópticos por el crecimiento higroscópico y las propiedades ópticas de las partículas \cite{crilley2018eaopc}. Para examinar su relación con los registros de FIUNA se compararon las distribuciones mensuales de \(\mathrm{PM}_{2,5}\) y del cociente \(\mathrm{PM}_{2,5}/\mathrm{PM}_{10}\) en los estratos de humedad relativa concurrente de hasta el 80\,\% y superior al 80\,\%, siguiendo el umbral empleado en el procesamiento del conjunto de datos publicado por Recalde et al.~\cite{recalde2026eadatos}. Las observaciones sin humedad registrada se contabilizaron por separado, incluido Cerrito. Se consideraron las diferencias de nivel entre estratos y la evolución temporal de cada uno durante los cambios observados. La comparación refleja conjuntamente la respuesta del instrumento y las variaciones atmosféricas y de composición del aerosol asociadas a las condiciones de humedad.
>
> Se examinó asimismo la influencia del procedimiento de corrección por humedad empleado en el conjunto de datos publicado sobre la escala de las concentraciones y su consistencia granulométrica. La evaluación de estabilidad se basó en los registros originales y consideró conjuntamente los cambios de nivel, la persistencia de ceros, la separación entre fracciones, la continuidad de los demás canales y la evolución de las demás estaciones. Estos análisis permiten identificar períodos que requieren especial atención al determinar la representatividad de las observaciones, sin atribuir las discontinuidades exclusivamente al instrumento. El producto intermedio conserva las concentraciones originales, cuya admisibilidad para la construcción de las series horarias se establece posteriormente.

**Reemplazo propuesto (Edición B).**

> La humedad relativa puede modificar la respuesta de los contadores ópticos \cite{crilley2018eaopc}. Se compararon las distribuciones mensuales de \(\mathrm{PM}_{2,5}\) y del cociente \(\mathrm{PM}_{2,5}/\mathrm{PM}_{10}\) en estratos de humedad concurrente de hasta el 80\,\% y superior al 80\,\%, siguiendo el umbral del procesamiento del conjunto publicado por Recalde et al.~\cite{recalde2026eadatos}, y se examinó la influencia del procedimiento de corrección por humedad sobre la escala y la consistencia granulométrica. La evaluación de estabilidad integró los cambios de nivel, la persistencia de ceros, la separación entre fracciones, la continuidad de los demás canales y la evolución de las demás estaciones. Estos análisis identifican períodos que requieren atención al determinar la representatividad de las observaciones, sin atribuir las discontinuidades exclusivamente al instrumento. El producto intermedio conserva las concentraciones originales, cuya admisibilidad para las series horarias se establece posteriormente.

**Nota:** no se propone retirar las ecuaciones 4.8–4.10 ni los criterios de persistencia granulométrica. El bloque intermedio (líneas 300–324) es pertinente, aunque conviene dividirlo en párrafos más breves.

### 11.3 §4.5: retirar E01 y preservar la evaluación de septiembre de 2024

#### 11.3.1 Modificación colateral en §4.2.4 (fuentes satelitales)

**Texto actual (líneas 124 y 126, extremos pertinentes).**

> Se empleó la AOD a 550 nm en una comparación con las simulaciones CHIMERE durante el episodio de julio de 2019.
>
> […] Estas observaciones se compararon con las columnas simuladas en julio de 2019 y septiembre de 2024.

**Reemplazo propuesto.**

> [Se suprime la oración sobre la comparación de AOD en julio de 2019.]
>
> […] Estas observaciones se emplearon en la evaluación de septiembre de 2024 descrita en la Sección~4.5.5.

#### 11.3.2 §4.5.4: suprimir el bloque AOD–MODIS de E01

**Texto actual (líneas 564–571).**

> La profundidad óptica de aerosoles se comparó con las observaciones de MODIS Terra y Aqua a 550 nm \cite{nasamodis04l2} en un piloto correspondiente al episodio E01. Para armonizar la longitud de onda se estimó la profundidad óptica a partir de los diagnósticos de CHIMERE a 400 y 600 nm mediante una relación de Ångström. Para valores positivos y finitos de ambas profundidades ópticas se calculó
>
> \[
>   \alpha=-\frac{\ln(\tau_{400}/\tau_{600})}{\ln(400/600)},\qquad \tau_{550}=\tau_{600}\left(\frac{550}{600}\right)^{-\alpha},
>   \label{eq:conversion_espectral_aod}
> \]
>
> donde \(\tau_\lambda\) es la profundidad óptica a la longitud de onda \(\lambda\) expresada en nanómetros. En las comparaciones espaciales de sobrevuelos seleccionados se utilizaron los píxeles MODIS emparejados con la malla de CHIMERE, se calculó la mediana de las observaciones asignadas a cada celda y se seleccionó el estado horario del modelo más próximo al centro temporal de la pasada. Este procedimiento examina la distribución y evolución de la carga óptica de aerosoles sobre el dominio.

**Reemplazo propuesto:** supresión completa del bloque. La ecuación `eq:conversion_espectral_aod` y el procedimiento de emparejamiento MODIS quedan conservados en el expediente de investigación.

#### 11.3.3 §4.5.4: retirar la mención al piloto TROPOMI de E01

**Texto actual (línea 573, oración pertinente).**

> El procedimiento se aplicó a septiembre de 2024 en el trabajo presentado en ARGENCON \cite{baezrincon2026argencon} y posteriormente en un piloto sobre E01.

**Reemplazo propuesto.**

> El procedimiento se aplicó a septiembre de 2024 en el trabajo presentado en ARGENCON \cite{baezrincon2026argencon}.

**Nota:** se conservan íntegramente los operadores TROPOMI de las líneas 573–575, porque describen la evaluación de septiembre de 2024.

#### 11.3.4 §4.5.5: separar la evaluación de septiembre de 2024 de los pilotos de E01

**Texto actual (línea 597).**

> La verificación mediante MODIS comprendió un piloto de comparación espacial de la profundidad óptica de aerosoles durante E01 con diagnósticos agrupados por sobrevuelo. En la evaluación multiorbital de TROPOMI de septiembre de 2024 se emplearon, para cada gas y sobrevuelo, los píxeles válidos comunes a la columna modelada original y a la ajustada mediante el kernel de promediado. Se calcularon las correlaciones espaciales de Pearson y Spearman, la mediana de las diferencias pareadas modelo--observación y la mediana de los cocientes modelo/observación para observaciones distintas de cero. Los resultados por sobrevuelo se resumieron mediante sus medianas y rangos \cite{baezrincon2026argencon}. El piloto TROPOMI de E01 produjo pares y mapas comparativos de \(\mathrm{NO}_2\) y CO mediante los operadores correspondientes, con registro de cobertura y exclusiones por sobrevuelo.

**Reemplazo propuesto.**

> En la evaluación multiorbital de TROPOMI de septiembre de 2024 se emplearon, para cada gas y sobrevuelo, los píxeles válidos comunes a la columna modelada original y a la ajustada mediante el kernel de promediado. Se calcularon las correlaciones espaciales de Pearson y Spearman, la mediana de las diferencias pareadas modelo--observación y la mediana de los cocientes modelo/observación para observaciones distintas de cero. Los resultados por sobrevuelo se resumieron mediante sus medianas y rangos \cite{baezrincon2026argencon}; sus valores cuantitativos se presentan en el capítulo de Resultados.

**Efecto:** se elimina el piloto MODIS de E01 y el piloto TROPOMI de E01. Se mantiene la metodología de la evaluación de septiembre de 2024 y se reservan sus valores cuantitativos para Resultados.

## 12. Reglas de partición, entrenamiento y validación que se propone concentrar en §4.8

§4.8 aún no está redactada. Las siguientes son reglas ya presentes en el capítulo 4 que, por decisión D4, deberían residir allí. No se propone redactar §4.8 en esta intervención.

| Ubicación actual | Texto actual o contenido | Acción propuesta |
|---|---|---|
| §4.1, línea 29 | «Los experimentos predictivos se evalúan sobre observaciones reservadas para ese propósito, mediante comparaciones para distintos horizontes de pronóstico.» | Trasladar la regla a §4.8; en §4.1 dejar una remisión: «El diseño experimental y las reglas de evaluación se desarrollan en la Sección~4.8.» |
| §4.3.5, línea 356 | «El análisis de las concentraciones se restringió al período de desarrollo, mientras que los metadatos posteriores permitieron identificar los patrones de ausencia estudiados.» | Trasladar la delimitación del período a §4.8; conservar aquí solo la referencia a los metadatos. |
| §4.3.5, línea 360 | «El período principal de estudio comprende desde abril de 2019 hasta diciembre de 2020, respetando el inicio efectivo de los registros de cada estación. […] Los registros de 2021 se reservaron para posibles análisis complementarios de estabilidad y generalización, considerando las alteraciones documentadas en la Sección~4.3.3.» | Trasladar el período principal y la reserva de 2021 a §4.8. Conservar en §4.3.5 los indicadores de estabilidad instrumental. |
| §4.3.6, línea 365 | «Los análisis se realizaron sobre el período de desarrollo comprendido entre abril de 2019 y abril de 2020, preservando los períodos reservados para la evaluación predictiva.» | Sustituir por una remisión al período definido en §4.8. |
| §4.3.6, línea 411 | «Los parámetros derivados de las observaciones que intervengan en la validación temporal se estimarán exclusivamente sobre los respectivos conjuntos de entrenamiento.» | Trasladar íntegramente a §4.8 como regla de prevención de fuga. |
| §4.5.5, línea 586 | «La comparación principal excluyó las primeras 24 horas de cada episodio y se contrastó con la evaluación del período completo.» | **Someter a discusión:** es una regla de evaluación; puede permanecer en §4.5.5 o concentrarse en §4.8 según el alcance que se dé a «validación». |

## 13. Otros procedimientos exploratorios incorporados

| Procedimiento | Función científica definida | Clase propuesta |
|---|---|---|
| §4.2.4: indicadores FIRMS en «experimentos previos» | Ninguna; es un antecedente histórico sin resultado asociado en el capítulo. | **Simplificar** o retirar la mención al expediente. |
| §4.3.1: contraste de seis hipótesis y barrido subhorario | Verificación interna de la referencia temporal; concluye en una decisión y una incertidumbre. | **Simplificar**, conservando la decisión y la conclusión. |
| §4.3.2: doble construcción idéntica y validación independiente | Control de calidad y reproducibilidad. | **Conservar** en una frase; el detalle va al expediente. |
| §4.3.3: diagnósticos de distribuciones, repeticiones y humedad | Caracterización de la calidad y representatividad. | **Conservar** con **Simplificar**. |
| §4.5.4–§4.5.5: piloto MODIS de E01 | Ninguna función científica definida; prueba de funcionamiento. | **Retirar del manuscrito y conservar en el expediente.** |
| §4.5.4–§4.5.5: piloto TROPOMI de E01 | Ninguna función científica definida; prueba de funcionamiento y mapas comparativos. | **Retirar del manuscrito y conservar en el expediente.** |
| §4.6.1: «experimentos previos» sobre frecuencias, longitudes de historia y series regionales | Antecedente histórico; la decisión vigente es la rejilla de horizontes y la unidad de evaluación. | **Simplificar**: conservar la decisión, remitir el relato al expediente. |
| §4.6.1: AQI móvil | Tarea complementaria explícitamente delimitada. | **Conservar**; **Simplificar** su extensión. |
| §4.5.1: limitación de almacenamiento | Contexto del número de episodios simulados. | **Conservar** como limitación. |
| §4.5.2: rotación del viento de septiembre de 2024 pendiente | Limitación declarada. | **Conservar** como limitación. |

No se identificaron otros pilotos satelitales además de los de E01. Las exploraciones de §4.3.1 y §4.3.3 no se proponen para retiro porque convergen en decisiones metodológicas verificables; se proponen para condensación.

## 14. Cierre del addendum

Las decisiones D1–D5 quedan registradas y las propuestas de §11–§13 se presentan para aprobación editorial. No se modificó el manuscrito, no se eliminaron expedientes, no se ejecutaron experimentos y no se accedió a datos reservados.

## 15. Estado de aplicación · 21 de diciembre de 2026

Las correcciones editoriales aprobadas se aplicaron al manuscrito en el commit `308cee9` de `tesis_maestria` («Aplica las correcciones editoriales transversales del capítulo 4»). La redacción anterior se preserva en el commit `4616952` y en las citas de este dictamen.

- **E01:** se retiraron del manuscrito las comparaciones MODIS y TROPOMI de E01 y sus procedimientos exclusivos, incluida la ecuación de conversión espectral AOD y la descripción del piloto en §4.5.5. No se eliminó ningún producto del repositorio de investigación. Los textos retirados quedan registrados en este dictamen y en el historial de Git del manuscrito.
- **Septiembre de 2024:** se conservó la metodología de la evaluación presentada en ARGENCON. Los valores cuantitativos se reservan para el capítulo de Resultados.
- **§4.3.1 y §4.3.3:** se aplicaron las simplificaciones. Se mantuvo la ecuación `eq:rmse_anomalias_fiuna` (4.3) y las definiciones matemáticas de §4.3.3 (4.8–4.10).
- **§4.8:** la concentración de reglas de partición, entrenamiento y validación permanece pendiente. §4.8 no está redactada y esta intervención no podía iniciar nuevas subsecciones. Las reglas siguen en sus ubicaciones actuales y su traslado queda registrado.
- **§4.2.2:** continúa pendiente.
- **Numeración:** se eliminó `eq:conversion_espectral_aod`. Las ecuaciones restantes se renumeraron automáticamente: `eq:media_horaria_simulada` es ahora 4.17 y `eq:intervalo_objetivo_horario`, 4.18. No quedaron referencias indefinidas.
- **Compilación:** XeLaTeX + Biber en copia aislada, 229 páginas (antes 230), 141 referencias, 5 Overfull, 69 Underfull y el aviso preexistente de `xdvipdfmx`, sin errores ni referencias indefinidas.
- **Inspección visual:** páginas PDF 191, 193, 198, 200, 208, 209, 210, 211, 212 y 213 (impresas 190, 192, 197, 199, 207, 208, 209, 210, 211 y 212).
- **Pendiente:** la referencia preexistente a la Sección 4.4.1 sigue apuntando a una subsección aún no redactada. La revisión personal y la validación independiente permanecen pendientes.
