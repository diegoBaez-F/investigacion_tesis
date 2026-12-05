# Expediente de validación independiente de C1 · Para Carbon

**Punto de entrada.** El investigador aceptó provisionalmente las cuatro unidades. El objetivo de este expediente es verificar los pasajes citados, las reconstrucciones y sus hipótesis antes de tomar decisiones editoriales. Los informes, los originales de biblioteca y las figuras se consultan en modo de solo lectura. Los cotejos internos y la coincidencia con extracciones anteriores no constituyen un dictamen independiente.

## Cómo utilizar el expediente

1. Elegir un módulo y registrar su dictamen de forma autónoma antes de pasar a otro. El orden A–H prioriza el efecto de un error sobre los desarrollos posteriores. Los módulos dependen de definiciones declaradas, de modo que pueden verificarse por separado. Completar un módulo depende del tiempo y los recursos disponibles.
2. Para cada pregunta separar **L** (lectura de la fuente original) y **R** (evaluación de la reconstrucción, condiciones o ejemplo). Un cotejo puede discrepar del uso de la fuente aunque la deducción sea correcta, o al revés. Las páginas se indican como impresa / PDF físico de base 1. Las imágenes son ayudas de localización. El [inventario TSV](INVENTARIO_DOCUMENTAL_C1.tsv) proporciona ruta y huella del PDF.
3. Entregar el estado local de cada pregunta con **confirmado**, **confirmado con precisión**, **refutado** o **no examinado**, distinguiendo los dos ejes. Registrar una hipótesis omitida, contraejemplo o formulación alternativa si corresponde. Una discrepancia en L requiere identificar página y pasaje. Una discrepancia en R requiere detallar qué paso falla y qué enunciado queda en pie. Si se interrumpe un módulo, sus dictámenes cerrados pueden aprovecharse.
4. Reservar la clasificación editorial de los resultados para H. Este expediente no inicia C2 ni exige releer capítulos o regenerar material. Los scripts de comprobación verifican ejemplos y huellas y no sustituyen las pruebas.

**Formato de retorno sugerido**

| Pregunta | L: estado y fuente | R: estado, razonamiento o contraejemplo | Hipótesis faltante o discrepancia | Consecuencia y prioridad residual |
|---|---|---|---|---|
| A1 | … | … | … | … |

**Materiales base.** [Síntesis, mapa y deducción de U04](CONSOLIDACION_CIENTIFICA_C1.md) · [Afirmaciones por identificador](REGISTRO_AFIRMACIONES_C1.tsv) · [Contraejemplos](REGISTRO_CONTRAEJEMPLOS_C1.md) · [Discrepancias](REGISTRO_DISCREPANCIAS_C1.md) · [Inventario y huellas](INVENTARIO_DOCUMENTAL_C1.tsv) · [Controles nuevos](resultados_consolidacion.txt)

## A · Objeto observado, ley de trayectorias e información · Crítica

**Entrada.** \(Y_{k,v}\) es un registro procesado por receptor, intervalo y versión. Las escalas reales siguen simbólicas. Cualquier ejemplo de acceso usa un reloj declarado. [Unidad 01](../INVESTIGACION_C1_UNIDAD_01.md) · [Adenda U01](../ADENDA_C1_UNIDAD_01.md) · [Control U01](../unidad01/resultado_comprobaciones.txt)

| ID y alcance | L · pregunta sobre la fuente y localizador | R · pregunta refutable e hipótesis | Material mínimo |
|---|---|---|---|
| **A1** · 01-01a–01-02c | ¿Qué integra (2.26) y cómo se vinculan masa, caudal y concentración en (2.34)–(2.37)? Manuscrito §2.2, **33,35–36,39–42 / PDF 34,36–37,40–43**. Vallero 4.ª ed., cap. 17 §II, **488–489 / PDF 513–514**. | Con captación y volumen de referencia coherentes, \(q_a\ge0\) y un intervalo fijo, ¿qué integrabilidad necesita el cociente para ser finito y cuándo es un promedio? ¿Qué medida gobierna sus extremos? ¿La respuesta depende solo de la concentración ideal? | U01-01–02, adenda A01–A02, CE01–04, D01–D02. |
| **A2** · 01-03a–01-04b | ¿Qué ventanas y qué tipo de cotas emplea (2.8)? Manuscrito §2.1, **11–12 / PDF 12–13**, (2.6)–(2.8). Contrastar la ec. centrada (1.1) de Shumway–Stoffer 3.ª ed., **12 / PDF 25**. Brockwell–Davis 2016, §1.3, **6–7 / PDF 21–22**, def. 1.3.1. | Si los integrandos son conjuntamente medibles, ¿qué condiciones hacen medible y finito el registro y cuáles hacen existir su esperanza? ¿Se obtiene la igualdad de medias de (2.8) para bloques disjuntos de distinta duración? ¿Cuándo existen extremos puntuales y qué ocurre al evaluar en tiempos aleatorios? | U01-03–04, adenda A03–A04, CE03, D03–D04. |
| **A3** · 01-05a–b | ¿Qué hipótesis y dominio cubre A.3.1 de Durrett, 5.ª ed. versión local, **464 / PDF 472**? ¿Cómo presentan prefijos y conjuntos finitos Brockwell–Davis 2016 **6 / PDF 21** y Grimmett–Stirzaker 3.ª ed., §8.1, **360 / PDF 371**? | Dados índices reales numerables y familias de leyes, ¿basta compatibilidad de todas las sublistas con su orden? ¿Pueden extenderse conjuntamente tres leyes de binarias por parejas anticoincidentes? ¿En qué σ-álgebra se afirma unicidad? | U01-05, CE05, control de compatibilidad. |
| **A4** · 01-06a, 01-07a–b, 03-02a | ¿Cómo define Williams 1.ª ed., reimpresión 2010, §§10.1–10.2, **93 / PDF 107**, historia, filtración y adaptación? Contrastar Brockwell–Davis 1987, **63–64 / PDF 74–75**, (2.7.10)–(2.7.12). | Para \(X\) euclídeo, ¿qué vars. \(\sigma(X)\)-medibles admiten representación real \(f(X)\)? ¿Cómo cambia para la completación? ¿Una regla medible en los datos finales es medible respecto de mensajes accesibles al emitir? Verificar el ejemplo de llegada y un caso de ventanas que descartan datos. | U01-06–07, U03-02, adenda A04, CE06 y control de particiones. |

**Resultado local.** Precisar objeto, validez, operador, ley, historia y condiciones de medibilidad. Registrar por separado qué requiere documentación de las estaciones.

## B · Momentos, estacionariedad y admisibilidad · Crítica

**Entrada.** Los momentos se toman bajo la ley de registros ya definida. Los tiempos son índices y la convención de desfase es fila en \(t+h\), columna en \(t\). [Unidad 02](../INVESTIGACION_C1_UNIDAD_02.md) · [Adenda U02](../ADENDA_C1_UNIDAD_02.md) · [Control U02](../unidad02/resultado_comprobaciones.txt)

| ID y alcance | L · pregunta sobre la fuente y localizador | R · pregunta refutable e hipótesis | Material mínimo |
|---|---|---|---|
| **B1** · 02-01a–02-02b | ¿Qué condiciones diferencian las defs. 1.6–1.7 y 1.13 en Shumway–Stoffer, §1.5 **22–24,27–28 / PDF 35–37,40–41**? ¿Qué dice Hamilton §3.1, **46 / PDF 60**? | ¿Basta un segundo momento finito en un tiempo para que un proceso estrictamente estacionario sea débilmente estacionario? ¿Con qué criterio de normalidad se puede invertir la implicación? Reevaluar el Pareto y los pares gaussianos de signo con las integrabilidades indicadas. | U02-01–02, adenda U02 B, CE07–08. |
| **B2** · 02-03a–b | ¿El teorema 2.1.1 de Brockwell–Davis 2016, §2.1, **41–42 / PDF 55–56**, incluye la equivalencia? ¿Qué demuestra el texto y cuál es su remisión? Contrastar Durrett A.3.1, **464 / PDF 472**. | Para \(\kappa\) real par en enteros, ¿es suficiente PSD de todos los Toeplitz consecutivos para construir una ley gaussiana incluso con matrices singulares? ¿Qué aporta compatibilidad? Recalcular el menor o la forma cuadrática negativa del ejemplo con \(\kappa(1)=3/5\). | U02-03, CE09, D05, control U02. |
| **B3** · 02-04a y 02-05a | ¿En qué sentido se afirma PSD en Brockwell–Davis 2016, §8.2 **232–234 / PDF 242–244**, (8.2.1)–(8.2.8)? ¿Cómo define blanco la p. **14 / PDF 29**, ej. 1.4.1–1.4.2? | ¿Qué matrices son semidefinidas, cuándo puede \(\Gamma(h)\) ser asimétrica y qué muestra un valor nulo de la covarianza para un par gaussiano conjunto o para \(A\varepsilon_t\)? Usar varianzas positivas cuando se normaliza. | U02-04–05, CE08, CE10–11. |

**Resultado local.** Registrar qué propiedades son necesarias, cuáles caracterizan un núcleo admisible y cuáles dependen de una familia de leyes.

## C · Condicionamiento, núcleos regulares y proyección · Crítica

**Entrada.** Espacio de probabilidad, sub-σ-álgebra \(\mathscr G\), variable real \(Y\). Los momentos se especifican por pregunta. [Unidad 03](../INVESTIGACION_C1_UNIDAD_03.md) · [Adenda U03](../ADENDA_C1_UNIDAD_03.md)

| ID y alcance | L · pregunta sobre la fuente y localizador | R · pregunta refutable e hipótesis | Material mínimo |
|---|---|---|---|
| **C1** · 03-01a, 03-03a–b | ¿Qué hipótesis de integrabilidad exigen Durrett §4.1, **205–207 / PDF 213–215**, y §4.1.2, **210–213 / PDF 218–221**, teoremas 4.1.9–4.1.14, para existencia, torre, Jensen y extraer un factor? Contrastar Williams §§9.2, 9.7, **84,88 / PDF 98,102**. | Reconstruir existencia para \(Y\in L^1\) en \(\mathscr G\) y unicidad c.s. Si \(H\) es medible respecto de \(\mathscr G\), ¿qué garantiza que las dos expresiones con \(HY\) sean integrables? ¿Puede extenderse de \(H\) acotado por truncación? ¿Dónde se usa el carácter numerable al justificar Jensen? | U03-01 y U03-03, CE07 y CE17a, D01 y D06. |
| **C2** · 03-04a–b | ¿Qué espacio aparece en las hipótesis de 4.1.17 y 4.1.18 de Durrett §4.1.3, **214–215 / PDF 222–223**? ¿Qué exige el cociente en Grimmett–Stirzaker, §4.6 **104–105 / PDF 115–116**, defs. (1)–(2)? | Para \(Y\) euclídeo y sub-σ-álgebra arbitraria, ¿cuándo se pueden organizar las esperanzas condicionales de indicadores como una medida simultánea? ¿Puede existir núcleo con objetivo general y con información trivial? ¿Qué se puede elegir fuera del conjunto de validez de la versión? Verificar caso mixto sin densidad conjunta. | U03-04, CE17b–c, D06, comparativa §2b. |
| **C3** · 03-05a–b | ¿Cómo formulan la proyección Durrett 4.1.15, **213 / PDF 221**, Williams §9.4, **85 / PDF 99**, y Shumway–Stoffer §B.1, **527–528 / PDF 538–539**, teorema B.1? | Si \(Y\in L^2\) y \(\mathscr G\) puede no estar completada, ¿qué demuestra que su subespacio es cerrado? ¿La selección \(2^{-j}\) y la intersección por \(r\) resuelven todos los nulos pertinentes? ¿Cómo se deducen Pitágoras y varianza total? Identificar dónde sería incorrecto inferir independencia. | U03-05, adenda A, CE18, D15. |

**Resultado local.** Señalar el dominio \(L^1\) o \(L^2\), qué igualdades valen c.s. y en qué situaciones el concepto de versión simultánea añade una condición.

## D · Mejor predictor afín e información · Crítica

**Entrada.** \(Y\) y cada coordenada de \(X\) pertenecen a \(L^2\), el vector es finito y las comparaciones de clases usan un mismo \(\sigma(X)\). [Unidad 03](../INVESTIGACION_C1_UNIDAD_03.md) · [Control U03](../unidad03/resultado_comprobaciones.txt)

| ID y alcance | L · pregunta sobre la fuente y localizador | R · pregunta refutable e hipótesis | Material mínimo |
|---|---|---|---|
| **D1** · 03-06a–b | ¿Qué identifican las normales de Brockwell–Davis 1987 §2.7, **64 / PDF 75**, (2.7.13)–(2.7.15), y de Shumway–Stoffer, **528 / PDF 539**, (B.6)? ¿Qué problema resuelve la pseudoinversa de Boyd–Vandenberghe, §A.5.4, **649 / PDF 663**? | Si \(\Sigma_X\) es singular PSD, ¿cómo se justifica \(c_{XY}\in\operatorname{Im}\Sigma_X\)? ¿La pseudoinversa minimiza norma de las pendientes o del vector con intercepto? Recalcular el ejemplo \(X=(V,2V+1)\), \(Y=3V+E\). | U03-06, CE19, D07. |
| **D2** · 03-07a–c | ¿Qué se compara en el §2.7 de Brockwell–Davis 1987, **64–65 / PDF 75–76**, ejemplo 2.7.1, y en 2016 §2.1 **40 / PDF 54**, (2.1.1)–(2.1.4)? | Con \(Y\in L^2\) y ambos espacios cerrados, ¿en qué condiciones los errores mínimos coinciden? ¿Cómo validar el caso gaussiano degenerado sin una densidad? Recalcular \(Y=X^2+Z\), discutir \(E[Z\mid X]=0\) y proponer una ley discreta con media afín. | U03-07, CE08 y CE20, adenda U03 B. |
| **D3** · 03-08a | ¿Qué anidación requieren la torre de Durrett 4.1.13, **212 / PDF 220**, y (2.7.7) de Brockwell–Davis 1987, **63 / PDF 74**? | Si los signos futuros son iid e independientes de \(A\), ¿cómo varían \(E[U_{t+1}\mid\mathscr H_t]\) y su ley al observar un primer módulo exacto, y qué pasa con historia vacía? ¿Este control prueba independencia del residuo o mejora de un modelo entrenado? | U03-08, CE11 y CE18, adenda U03 C. |

**Resultado local.** Mantener separados unicidad de coeficientes, unicidad del predictor, tamaño de la clase y calidad de los modelos estimados. Consignar si la igualdad de riesgos se sostiene en los ejemplos no gaussianos y qué información se mantuvo fija.

## E · Ergodicidad y estimadores desde una trayectoria · Crítica

**Entrada.** El desplazamiento unitario es medible. Para cada producto se declara el desfase fijo y se usa la orientación de B3. No se presume que la ley real de PM₂,₅ sea invariante. [Unidad 04](../INVESTIGACION_C1_UNIDAD_04.md) · [Deducción adicional](CONSOLIDACION_CIENTIFICA_C1.md) · [Control U04](../unidad04/resultado_comprobaciones.txt)

| ID y alcance | L · pregunta sobre la fuente y localizador | R · pregunta refutable e hipótesis | Material mínimo |
|---|---|---|---|
| **E1** · 04-01a–04-03b | ¿La definición y el teorema 6.2.1 de Durrett requieren invertir el desplazamiento? §§6.1–6.2 **331–337,339 / PDF 339–345,347**, ej. 6.1.4, ejercicios 6.1.1–6.1.2 y 6.2.1. ¿Qué modos incluye el enunciado? | Para una ley canónica estrictamente estacionaria, ¿por qué se preserva la probabilidad? ¿Cómo obtener un invariante exacto de uno módulo nulos? ¿Cómo identificar el límite de Birkhoff y probar convergencia en \(L^p\) para \(f\in L^p,1\le p<\infty\)? ¿El telescopado en \(L^2\) necesita que la isometría sea sobreyectiva? | U04-01–03, CE17d, CE25. |
| **E2** · 04-04a–b y 04-07a,e | ¿Qué afirma Hamilton para proceso de segundo orden en §3.1, **46–47 / PDF 60–61**, (3.1.14)–(3.1.16), y qué hipótesis añade la Proposición 10.5 en **279 / PDF 293**? Contrastar (1.33) de Shumway–Stoffer **28 / PDF 41** y (8.37) de Wilks **363 / PDF 382**. | ¿Qué condición exacta sale de contar pares en \(\operatorname{Var}(\bar Y_N)\)? ¿Cuáles son suficientes por suma absoluta o cancelación? ¿Qué concluye la fase alternante respecto de necesidad, mezcla y submuestreo? Comparar \(A+\varepsilon_t\) y \(A\varepsilon_t\). | U04-04,07, CE21–22 y CE25. |
| **E3** · 04-05a–b, 04-07c–d | ¿Con qué divisor y centro estima Shumway–Stoffer, (1.34)–(1.35), **29 / PDF 42**? ¿Qué pide Durrett para la norma \(L^p\), ejercicio 6.2.1, **339 / PDF 347**? | A \(h\) fijo, ¿basta segundo momento del registro para integrabilidad del producto? ¿Cuál es el límite al centrar con \(\bar Y_N\) sin ergodicidad? Revisar el Pareto de índice 3 y comprobar si las cotas del cociente bastan para \(L^2\) de la ACF. Para \(A(\varepsilon_t+\varepsilon_{t-1})\), verificar en ambos centros y divisores si las covarianzas inconsistentes producen cocientes consistentes a cada desfase fijo. Examinar el contraejemplo de uniformidad. | U04-05 y 07, CE12 y CE22–23, ampliación y controles en consolidación. |
| **E4** · 04-06a–b y 04-08a | ¿Qué canal se desplaza en (1.37) de Shumway–Stoffer **30 / PDF 43** y qué aporta el ejemplo 6.1.5 y el ejercicio 6.1.5 de Durrett **333–334 / PDF 341–342**? | ¿Cómo justificar consistencia de matriz por productos, qué cambia con canales individualmente ergódicos y qué ley debe ser invariante al utilizar \(S^d\)? Probar o refutar el caso de dos canales iid con signo común. | U04-06 y 08, CE24–25, U02-04 como control de orientación. |

**Resultado local.** Clasificar convergencia casi segura, \(L^1\), \(L^2\) y condiciones suficientes de la media, de productos y de cocientes. Registrar las hipótesis de representatividad que permanezcan abiertas.

## F · Operadores observacionales, fase y diagnóstico · Alta

| ID y alcance | L · pregunta sobre la fuente y localizador | R · pregunta refutable e hipótesis | Material mínimo |
|---|---|---|---|
| **F1** · 02-07a–b | ¿Qué se supone en (1.13) y (1.30) de Shumway–Stoffer **20,27 / PDF 33,40**? ¿Qué representan las ecs. y la Fig. 11.14 de Hsieh §11.6.1, **402–403 / PDF 423–424**? | Con entrada blanca, M fijo, avance d y pesos uniformes, verificar el recuento y el caso de ventanas disjuntas. ¿Hay independencia sin bloques independientes y dependencia con covarianza cero? Comprobar las dos construcciones. | U02-07, adenda U02 A, CE13–15, controles U02 y U03. |
| **F2** · 02-08a–b | ¿Describe Wilks §8.1.1, **337–338 / PDF 356–357**, un teorema de suficiencia o una estrategia de tratamiento? ¿Qué introduce von Storch–Zwiers §15.4, **346–347 / PDF 357–358**, def. 15.4.1 y (15.24)? | Fijado \(P\), ¿qué igualdades sobreviven al centrar y escalar? ¿Son suficientes para que la covarianza dependa solo del desfase? Probar a través de un par de fases y un par de índices concretos. | U02-08, CE16 y CE25, panel (b) de la candidata U02. |
| **F3** · 02-04a y 02-06a–b | ¿Qué convención usa §1.7, **33–35 / PDF 46–48**, Fig. 1.14? ¿Qué exige la nota 5 de Shumway–Stoffer, **29 / PDF 42**, y qué recupera (A.54), **525 / PDF 536**, para desfases fijos? | Verificar el signo en el retardo conocido. ¿Qué se puede interpretar de una banda nula bajo iid y cuarto momento? ¿Qué parte se pierde si el nulo es solo ruido blanco, hay solapamiento o se examinan muchos desfases? | U02-04,06, CE10–13, D14; ap. A.3, **520,524–525 / PDF 531,535–536**. |

## G · Discrepancias y cuestiones de alcance · Alta

| ID | Pregunta verificable y alcance | Localizadores y material |
|---|---|---|
| **G1** | Leer literalmente tras (10.5.5). ¿La frase se sostiene solo con estacionariedad de segundo orden o el contexto aporta explícitamente otra condición? Contrastarla con la Proposición 10.5 y con el contraejemplo del mismo libro. Emitir dictamen diferenciado sobre la frase, la identidad y la proposición. | Hamilton 1.ª ed. §10.5, **279 / PDF 293** y §3.1 **47 / PDF 61**. D13, CE21. |
| **G2** | ¿Qué regularidad y cobertura consta que se supusieron para (2.8)? ¿Las cotas son puntuales o esenciales y qué alcance editorial tiene generalizarlas? ¿La aceptación de las adendas cambia el manuscrito o el alcance de una formulación futura? | Manuscrito §2.1 **11–12 / PDF 12–13**, (2.6)–(2.8). Adendas U01 A03, U02 C, D03. |
| **G3** | ¿Resiste la revisión comparativa el cotejo entre estacionariedad, régimen y distribución multimodal? ¿Un \(P_t\) variable con \(\pi P_t=\pi\) fija la ley del par? ¿El teorema citado de validación aleatoria presupone condiciones más fuertes que errores sin ACF visible, y cuál es su estimando? Mantener estas cuestiones al nivel de respaldo. | [Comparativa §§2d–2g](../REVISION_COMPARATIVA_C1.md). Hamilton §§22.2–22.3 **680,682,685 / PDF 694,696,699**. Bergmeir–Hyndman–Koo, preprint local §§2–3 **2–6 / PDF 2–6**. D08–D10, CE26. |
| **G4** | ¿Qué afirmaciones sobre soporte, estacionalidad, dependencia o exógenas se pueden sostener sin caracterización de los datos de la tesis? Separar valor para media, distribución, clase y modelo aprendido. | Cierre de 2.3, p. **89 / PDF 90** como contexto físico, [manuscrito consolidado](/home/dbaez/tesis_maestria/capitulos/02_marco_teorico.tex). U01-07, U03-08, adenda U03 C, D10 y D19. |

## H · Selección y composición futura · Complementaria

| ID | Pregunta | Material y localizadores |
|---|---|---|
| **H1** | ¿Qué subconjunto de contraejemplos cubre mecanismos distintos y qué pruebas deberían quedar accesibles en anexo? Señalar si al abreviar una prueba se perdería una condición utilizada por C2, C3 o C7. | [Selección preliminar](PROPUESTA_SELECCION_MANUSCRITO_C1.md). Para comparar, Durrett A.3.1 **464 / PDF 472**, 4.1.15 **213 / PDF 221**, 6.2.1 **335 / PDF 343**. |
| **H2** | ¿Las dos figuras aportan algo que sus ecuaciones no comunican con igual claridad? Verificar \(kd\delta t\) en las salidas de U02 y la integración sobre toda la normal de \(X\) en los ECM de U03. | [Figura U02](../unidad02/ejemplos_dependencia_temporal.pdf) · [Figura U03](../unidad03/prediccion_afin_condicional.pdf) · Adendas U02 C, U03 B. Brockwell–Davis 1987, ejemplo 2.7.1, **64–65 / PDF 75–76**. |
| **H3** | ¿La secuencia de bloques deja identificadas las premisas que después se invocan, sin tratar implementación de modelos o propiedades aún no verificadas de los datos como resultados de C1? | [Mapa de dependencias](CONSOLIDACION_CIENTIFICA_C1.md) · [Arquitectura revisada §6](/tmp/AUDITORIA_CODEX_FUNDAMENTOS_IA.md). |

El primer dictamen utilizable puede consistir en cualquier módulo crítico completo. Indicar de forma explícita qué módulos y qué comprobaciones permanecen pendientes.
