# Evaluación independiente de las brechas B02, B03, B05 y B06

**Dictamen para discusión · 18 de diciembre de 2026.** Evaluación científica independiente, redactada exclusivamente sobre los expedientes de `ESTADO_DEL_ARTE/SINTESIS_BRECHAS/` y las consolidaciones del estado del arte ya cerradas. No repite auditorías bibliográficas, no inicia búsquedas nuevas, no propone candidatas adicionales, no modifica el manuscrito ni los expedientes existentes y no realiza commits ni pushes.

**Marco de referencia del evaluador.** Tesis de maestría cuyo producto central es la aplicación de modelos de inteligencia artificial al pronóstico horario de PM₂,₅ en Paraguay. No se exige arquitectura novedosa ni contribución inédita a escala internacional; una aplicación rigurosa y científicamente pertinente al contexto paraguayo es válida. Toda la evaluación se emite bajo ese criterio.

---

## 1. Objeto y método

Se evalúan cuatro candidatas retenidas en `R01_CIERRE_PRELIMINAR_PARAGUAY.md`: B02 (representatividad y consistencia de las observaciones), B03 (procesos atmosféricos: transporte regional, acumulación local y mezcla vertical), B05 (predictibilidad del inicio, la persistencia y la disipación de episodios) y B06 (uso predictivo de las simulaciones, condicionado por su procedencia temporal).

La evaluación se apoya en: `CUARTA_RONDA_CONEXION_IA.md`, `EVALUACION_ADVERSARIAL_B05_B06.md`, `EVALUACION_FISICA_B04.md`, `R01_CIERRE_PRELIMINAR_PARAGUAY.md`, `R02_PREDICTIBILIDAD_EPISODIOS/`, `R03_INTEGRACION_FISICA_IA/`, la `ESTRUCTURA_ESTADO_DEL_ARTE.md` (§3.5) y su `MATRIZ_ARGUMENTAL_ESTADO_DEL_ARTE.tsv`. No se reauditan U01–U07 ni los expedientes EA1–EA6; se los consulta solo como fundamento ya consolidado.

**Alcance.** Es una evaluación de solidez, consistencia interna, redundancia, riesgo de sobreestimación de originalidad e integración en el producto central. No es una nueva búsqueda ni una validación externa de los antecedentes.

---

## 2. Hallazgo estructural: las cuatro candidatas no son objetos del mismo tipo

El defecto más importante de la formulación vigente es taxonómico. B02, B03, B05 y B06 se presentan como una lista plana de "brechas", cuando cumplen cuatro funciones epistémicas distintas:

| Candidata | Función real en la tesis | Tipo de objeto |
|---|---|---|
| **B02** | Delimitar qué variación del registro es atribuible a concentración y no a instrumento | **Precondición de validez** (compuerta de calidad), no una pregunta abierta |
| **B03** | Aportar hipótesis físicas contrastables (circulación, mezcla, transporte) para interpretar los cambios | **Marco explicativo** (capa de interpretación), no una brecha autónoma |
| **B05** | Medir qué transiciones se anticipan y bajo qué condiciones | **Pregunta empírica central** (el producto de la tesis) |
| **B06** | Determinar si los campos simulados conservan información temporal transferible | **Extensión metodológica condicionada** (dos subproblemas distintos) |

La consecuencia es que tratarlas como cuatro brechas de igual jerarquía produce (a) una inflación aparente del alcance, (b) un riesgo de dispersar la tesis en cuatro frentes con exigencias de validación distintas —advertencia que la propia `EVALUACION_ADVERSARIAL_B05_B06.md` ya formula— y (c) una confusión entre "qué falta saber" y "qué hay que hacer para poder afirmar lo que se sepa". Esta reclasificación no es un matiz editorial: cambia qué se puede reivindicar como contribución de cada bloque.

---

## 3. Evaluación por candidata

### 3.1 B02 — Representatividad y consistencia de las observaciones

**Solidez de la evidencia.** Alta en lo descriptivo, baja como "brecha". Los expedientes acumulan evidencia consistente de inestabilidad instrumental en FIUNA (cambios de nivel, cocientes granulométricos, frecuencia de ceros, desajustes temporales, respuesta del OPC-N2 a la humedad), el contraste FIUNA–MADES con coincidencias parciales y el efecto del suavizado sobre la predictibilidad aparente (Milli). Esta base es sólida y bien trazada.

**Problema.** B02 no es una brecha de conocimiento con contenido abierto. `R01` lo reconoce explícitamente: el diagnóstico de representatividad "tiene ya trabajo desarrollado o documentado" en el manuscrito propio reciente, y Prox, Recalde y los diagnósticos existentes "proporcionan antecedentes". Lo que queda no es "descubrir" algo, sino **aplicar un criterio de admisibilidad**: decidir qué sitios, períodos y soportes permiten interpretar la variación como concentración. Es un procedimiento, no una pregunta.

**Dictamen.** Retener B02 como **compuerta metodológica obligatoria** (determina la población horaria interpretable y la disponibilidad histórica de las entradas), no como brecha científica. Su contribución es de diseño experimental: hace que las conclusiones de B05 sean defendibles. Reivindicar B02 como brecha de conocimiento sobredimensiona lo que queda por saber y duplica trabajo ya documentado.

### 3.2 B03 — Procesos atmosféricos (transporte regional, acumulación local, mezcla vertical)

**Solidez de la evidencia.** Sólida en su función de hipótesis. Existen antecedentes locales y regionales de transporte (Crinó, López Rojas, Mulena, Darbyshire), de modelización nacional (Recalde Acosta, ARGENCON) y una caracterización fisicoquímica en marcha (R01-03). El expediente distingue correctamente entre evidencia óptica/trayectoria (columna) y evidencia superficial (masa), y entre correlación, causalidad y atribución.

**Problema.** B03 formulada como "brecha" corre dos riesgos. Primero, deslizarse hacia un estudio de **atribución de fuentes**, que exige evidencia independiente y excede el alcance de una maestría; los propios expedientes lo advierten ("Afirmaciones sobre qué proceso domina requieren respaldo físico independiente"). Segundo, una dependencia circular con B05: B05 necesita la estratificación física de B03 para ser más que una evaluación descriptiva, pero B03 solo es viable si hay cobertura atmosférica suficiente por episodio —cobertura que aún no está acreditada.

**Dictamen.** Retener B03 como **capa de interpretación**, con dos usos estrictamente separados: (i) estratificación *retrospectiva* de los episodios de evaluación para explicar errores (legítima y compatible con pronóstico genuino); (ii) uso *predictivo* de un régimen solo si ese régimen es reconocible con información disponible al origen. Debe admitir explícitamente casos de mecanismo indeterminado. La pregunta científicamente defendible dentro de B03 es acotada: **el acoplamiento entre la llegada de humo (o el cambio de mezcla) y la concentración superficial horaria, con límites de atribución declarados**. No es una brecha abierta en el sentido de "nadie sabe nada", sino un marco para no interpretar en exceso.

### 3.3 B05 — Predictibilidad del inicio, la persistencia y la disipación

**Solidez de la evidencia.** Es la candidata mejor fundada y la única que coincide con el producto central. La reformulación de la `EVALUACION_ADVERSARIAL_B05_B06.md` corrige el defecto decisivo de la formulación original (la circularidad de definir fases a partir de la concentración futura, que fabrica el resultado). La versión reformulada —"ante historias superficiales semejantes, ¿en qué condiciones puede anticiparse si la concentración seguirá elevada, descenderá o comenzará un episodio?"— es científicamente limpia y experimentalmente viable con FIUNA y los antecedentes EXP01–EXP04.

**Estado de originalidad.** Correctamente delimitado en R02: "la búsqueda no establece prioridad nacional ni internacional". Los antecedentes internacionales son cercanos (Liou, Miskell, Yang, AirPhyNet, Berlinghieri, Pérez-Carrasquilla) y el antecedente nacional directo (Carlés/Respira) ya pronostica el subíndice. **La contribución de B05 es empírica y local**, no bibliográfica. Su valor depende de que produzca una relación concreta entre fase, contexto atmosférico y capacidad de anticipación con referencias competitivas (persistencia, ciclo horario) sobre el mismo blanco y origen. Si solo se logra ordenar errores retrospectivos por fase, B05 colapsa a evaluación descriptiva, como los expedientes ya anticipan.

**Dictamen.** B05 reformulada es **la pregunta central de la tesis** y debe ser el eje del que dependan las demás. Es la única candidata que, en sí misma, constituye una contribución empírica defendible para Paraguay bajo el criterio de "aplicación rigurosa". Su riesgo no es de solidez sino de **deriva**: volver a la versión de "separar error por inicio/permanencia/disipación" (ya refutada) o reivindicar novedad general (ya descartada).

### 3.4 B06 — Uso predictivo de las simulaciones (transferibilidad de la información dinámica)

**Solidez de la evidencia.** La más frágil como "brecha" unitaria, porque **confla dos problemas distintos** que los expedientes no siempre mantienen separados:

1. **Corrección/transferencia retrospectiva** de reconstrucciones WRF–CHIMERE. Feasible, de bajo costo, pero **en parte ya cubierta por trabajo propio**: el artículo ARGENCON (Báez y Rincón) ya documenta la coexistencia de sesgo (−20,57/−23,16 µg/m³) y concordancia temporal parcial (r=0,39/0,42), y el manuscrito interno ya aplica ajustes aditivos locales/comunes. Lo genuinamente abierto es angosto: (a) transferencia a episodios *independientes*, y (b) aislamiento del valor de la *secuencia* simulada frente a la historia local y el ciclo.
2. **Pronóstico híbrido genuino** (campos disponibles al origen). Condicionado a la existencia de corridas con procedencia temporal acreditable; hoy solo hay reconstrucciones GDAS/FNL. Producir una colección de pronósticos "ampliaría considerablemente la tesis" — es decir, excede el alcance de maestría.

**Problema de originalidad.** Es la candidata con mayor riesgo de sobreestimación. Bertrand (CAMS, −22 % RMSE horario), Dong (HRRR-Smoke), Pappa, Djalalova y Xu ya cubren la metodología de posprocesamiento; el precedente local propio ya cubre parte del diagnóstico. Una corrección que mejore el RMSE global frente al CTM crudo "difícilmente constituiría por sí sola una brecha científica" (reconocido en la propia cuarta ronda).

**Dictamen.** Desdoblar B06: (i) la **corrección/transferencia retrospectiva** se incorpora a B03 como valor propio (diagnóstico de concordancia de fase y magnitud), no como brecha de predicción; (ii) la **extensión predictiva** solo se activa si se acreditan pronósticos históricos verificables y episodios independientes suficientes —condición que hoy no se cumple y que probablemente quede fuera del alcance temporal de la maestría. No declarar prioridad nacional.

---

## 4. Contradicciones y redundancias detectadas

1. **Doble taxonomía de brechas no reconciliada.** La `ESTRUCTURA_ESTADO_DEL_ARTE.md` §3.5 propone **tres brechas de conocimiento** (transporte regional→superficial; valor predictivo incremental bajo información disponible; transferencia/cobertura/habilidad en episodios), mientras la ronda de síntesis mantiene **cuatro candidatas B02/B03/B05/B06**. Son dos sistemas de cierre que no se han puesto en correspondencia. Su solapamiento es alto (la brecha 1 ≈ B03+B02; la brecha 2 ≈ B01+B05; la brecha 3 ≈ B06+B04). Mantener ambos en paralelo duplica la síntesis y confunde al lector del capítulo. Debe elegirse una formulación única (ver §7).

2. **Tensión terminológica "brecha bibliográfica" vs. "pregunta empírica".** Los expedientes usan "brecha" para B05 y B06 y, a la vez, concluyen reiteradamente que no son brechas bibliográficas (la literatura internacional es rica y el precedente local directo existe). Esta ambigüedad es la principal fuente de sobreestimación potencial. Debe sustituirse el rótulo: B05 es una *pregunta empírica local*; B06 es una *extensión metodológica condicionada*.

3. **Confusión entre hipótesis pendiente y brecha.** Varias afirmaciones de B05/B03 son hipótesis físicas por contrastar (p. ej., si la mezcla vertical diluye o incorpora aerosol, si la persistencia de una pluma regional es más predecible que una acumulación local). Son hipótesis experimentales, no ausencias de literatura. Formularlas como "brechas" las desnaturaliza y sugiere una novedad que no tienen.

4. **Redundancia entre rondas.** R01, R02, R03, la cuarta ronda y la evaluación adversarial convergen en el mismo dictamen (B02→B03→B05 como eje; B06 condicional). A partir de este punto, nuevas rondas deberían **consolidar** (fijar una formulación y sus puertas de viabilidad), no acumular documentos que rederivan la misma conclusión.

5. **B06 parcialmente cubierta por trabajo propio no integrado.** El artículo ARGENCON y el manuscrito interno ya producen parte del resultado que B06 propondría obtener. No integrar ese avance como punto de partida (y no como "tarea inédita") es una redundancia con costo de credibilidad; `R01` lo señala y debe volverse vinculante.

No se identifican contradicciones fácticas entre las cifras internas citadas (sesgos/correlaciones de ARGENCON, horas pareadas del manuscrito, reducciones de Bertrand/Pappa), que resultan consistentes entre documentos.

---

## 5. Sobreestimaciones de originalidad: inventario de riesgo

| Riesgo | Dónde aparece | Corrección exigida |
|---|---|---|
| Presentar la evaluación separada de horas altas/bajas o extremos como novedad | B05, formulación original | Ya refutada por AirPhyNet, Berlinghieri, Petetin. Descartada. No reintroducir. |
| "No se localizó una evaluación equivalente" leído como "no existe" | R01 §5 (B05), §6 | Convertir en afirmación de cobertura: "no documentado en las búsquedas efectuadas (alcance limitado)". La propia R01 §6 ya lo declara; debe hacerse idiomático en todo el texto. |
| Corrección de CTM que mejora RMSE como brecha | B06 | Precedente Bertrand/Dong/Pappa/Djalalova/Xu. Solo el aislamiento de la *secuencia* y la *transferencia a episodios independientes* es aporte específico. |
| Atribución causal de fuentes o de la disipación | B03, B06 | Exige evidencia independiente; ARGENCON ya muestra un caso (lluvia omitida por WRF) que desautoriza la atribución simple. Mantener límites explícitos. |
| "Contribución original" sin calificar el tipo | Uso transversal de "brecha" | Distinguir contribución científica (conocimiento empírico local), metodológica (protocolo de verificación) y experimental (corridas). Ver §6. |
| Prioridad nacional en B06 | R01 §5 | "No se puede declarar prioridad nacional." Ratificar. |

---

## 6. Distinción de contribuciones

La tesis produce tres clases de aporte que no deben mezclarse en una sola reivindicación de "originalidad":

**Contribución científica (conocimiento).** Establecer, para receptores paraguayos y con disciplina de procedencia temporal, qué componente del problema resuelve el aprendizaje automático en el pronóstico horario: la evolución recurrente, la continuidad de un episodio ya iniciado o la anticipación efectiva de una transición; y bajo qué condiciones atmosféricas reproducibles esa capacidad se mantiene o falla. Este es el aporte central y es **local**, no global. Una respuesta negativa respaldada por evidencia sigue siendo válida.

**Contribución metodológica.** (i) La adaptación de la verificación por eventos y tiempos de antelación (Loughe et al.) a la transición de PM₂,₅, con salvaguardas anticircularidad (definir transiciones independientemente del error, exigir falsas alarmas y error de hora). (ii) La taxonomía de cuatro resultados temporales (reconstrucción retrospectiva / corrección retrospectiva / pronóstico condicionado a información idealizada / pronóstico genuino), que es el instrumento que impide la fuga de información. (iii) La clasificación de regímenes independiente del blanco. Estas son aportaciones de *método*, transferibles, y constituyen la originalidad más defendible de la tesis.

**Contribución experimental.** Los experimentos concretos sobre FIUNA/MADES (objetivo horario trazable, referencias competitivas, pruebas de transferencia). Son el soporte material de las dos anteriores, no aportan novedad por sí mismos.

La reivindicación de la tesis debe centrarse en las dos primeras y nombrar la tercera como ejecución. Esto es exactamente lo que exige el encuadre de maestría.

---

## 7. Jerarquización recomendada y formulación integrada

### Jerarquía

```
Nivel 1 — PREGUNTA CENTRAL (B05 reformulada)
  Ante historias superficiales semejantes, ¿qué transiciones de la concentración
  horaria de PM₂,₅ pueden anticiparse en receptores paraguayos y bajo qué
  condiciones atmosféricas, con referencias competitivas y disciplina temporal?

Nivel 2 — COMPUERTA (B02)
  Determina la población horaria interpretable y la disponibilidad histórica de
  entradas. Sin ella, las conclusiones de la pregunta central no son defendibles.
  Función: metodológica, no de conocimiento.

Nivel 3 — INTERPRETACIÓN (B03 + corrección retrospectiva de B06)
  Estratifica episodios por circulación/mezcla/transporte para explicar errores
  (retrospectivo) o, excepcionalmente, para condicionar el predictor (si es
  reconocible al origen). Admite casos indeterminados. La corrección/transferencia
  retrospectiva de simulaciones vive aquí, con valor propio.

Nivel 4 — EXTENSIÓN CONDICIONADA (B06 predictivo)
  Solo si existen pronósticos históricos verificables y episodios independientes.
  Hoy no acreditado; probablemente fuera del alcance de maestría.
```

### Formulación integrada (una sola frase de cierre, para discusión)

> La tesis aplica aprendizaje supervisado al pronóstico horario de la concentración superficial de PM₂,₅ en el área metropolitana de Asunción para responder una pregunta empírica específica: partiendo de estados recientes comparables de un receptor, ¿en qué medida la información disponible —historia local, meteorología y, de manera condicionada, campos de simulación atmosférica— permite anticipar si la concentración ascenderá, persistirá o se disipará, y bajo qué condiciones atmosféricas reproducibles esa capacidad se mantiene o se pierde? La contribución es empírica y local: delimitar, con procedencia temporal verificada y referencias competitivas, qué parte del problema es soluble y cuál no, en el contexto observacional paraguayo.

Esta formulación (a) conserva la concentración horaria como objetivo central, (b) subordina B02/B03/B06 a la pregunta de predicción, (c) declara el tipo de contribución (empírica, local), y (d) elimina la pretensión de novedad general.

---

## 8. Puertas de viabilidad (criterios de descarte)

- **B05 decae a evaluación descriptiva** si no se dispone de una estratificación física sustentable, si el número de episodios independientes por clase es insuficiente (caso de estudio) o si la variación instrumental domina sobre la atmosférica. Conservarla entonces como evaluación descriptiva de pronóstico, sin pretensión de relación mecanística.
- **B06 predictivo se desactiva** si solo se recuperan reconstrucciones GDAS/FNL; su componente retrospectivo pasa a B03. Si además la corrección solo aprende peculiaridades de un sitio o episodio, su alcance se limita a ese contexto.
- **B02 no se "descarta"**: es condición de validez permanente. La única decisión es qué alcance de población interpretable es alcanzable.

---

## 9. Recomendaciones operativas para la discusión

1. Adoptar la jerarquía de §7 y sustituir el rótulo "brecha" por una taxonomía de función (pregunta central / compuerta / interpretación / extensión condicionada) en toda la síntesis.
2. Reconciliar las **tres brechas** de `ESTRUCTURA_ESTADO_DEL_ARTE.md` §3.5 con la formulación integrada de §7, evitando dos sistemas de cierre paralelos.
3. Hacer idiomática la formulación de ausencia: "no documentado en las búsquedas efectuadas" en lugar de "no se localizó" a secas.
4. Fijar como punto de partida (no como tarea inédita) el trabajo propio ya producido: artículo ARGENCON y manuscrito interno para B03/B06, Carlés/Respira para B05.
5. Congelar las nuevas rondas de discusión de brechas y pasar a fijar las puertas de viabilidad y el protocolo experimental de B05.

---

## 10. Límites de esta evaluación

Se basa exclusivamente en los expedientes indicados y en las consolidaciones ya cerradas; no verifica externamente los antecedentes, no reabre auditorías, no inicia búsquedas y no propone candidatas nuevas (no se identifica justificación sólida para hacerlo). Los juicios de originalidad son relativos al corpus ya reunido y heredan sus límites de cobertura declarados en R01–R03. No se modificó ningún archivo previo; este documento es la única salida generada.

**Se detiene aquí para discusión con el investigador.**
