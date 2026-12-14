# Propuesta de criterios editoriales para el marco teórico

13 de diciembre de 2026 · Para discusión con el investigador

El investigador confirmó que su lectura preliminar se centró en la presentación de las citas y en el uso de los dos puntos y el punto y coma. Estas dos tareas pasan a encabezar la revisión del capítulo 2. Los resaltados que incluyen un término matemático o científico y un signo se examinan primero como señales de edición. La conveniencia de cambiar cada pasaje se decide al leer la oración y el párrafo.

Esta actualización se lee junto al [inventario original](INVENTARIO_ANOTACIONES_MARCO_TEORICO.tsv), el [diagnóstico preliminar](DIAGNOSTICO_REVISION_MARCO_TEORICO.md) y el [plan preliminar](PROPUESTA_PLAN_REVISION_MARCO_TEORICO.md). Se conservan sus identificadores, citas, coordenadas, comentarios y categorías. Las prioridades actualizadas figuran al final de este documento.

Base de cotejo del manuscrito **be83a68**. Se examinó el código LaTeX del capítulo completo y la vista del PDF recuperada en la revisión previa. Los localizadores citados aquí proceden del manuscrito y de sus registros. Su inclusión en esta propuesta describe cómo se usan en el capítulo, sin asignarles un nuevo estado de validación.

## 1. Diagnóstico actualizado de las 221 anotaciones

El inventario contiene 218 resaltados y tres notas de texto. El siguiente reparto asigna a cada anotación un tratamiento principal para esta discusión. Permite conservar las observaciones secundarias sin contarlas dos veces.

| Anotaciones | Cantidad | Lectura anterior y tratamiento actualizado |
| --- | ---: | --- |
| Resaltados bibliográficos de categoría preliminar exclusivamente G | 179 | La función quedaba por confirmar y en general se les daba prioridad baja. Se incorporan a la revisión editorial prioritaria. Cada localizador se evalúa en su contexto. |
| Resaltados breves que terminan en dos puntos o punto y coma, fuera del grupo anterior | 20 | Algunos llevaban categorías conceptuales o matemáticas por el fragmento que acompaña al signo. Se tratan primero como marcas de puntuación y continuidad. |
| Resaltados mixtos de fuente o procedencia | 5 | MT-033-02, MT-042-02, MT-043-02, MT-077-01 y MT-087-04. Revisar si el localizador o la atribución cumple una función propia. Conservar la procedencia y examinar por separado la composición de la frase. |
| Notas de texto explícitas | 3 | MT-045-05, MT-099-02 y MT-106-02. Prevalece el comentario literal del investigador. Su alcance requiere discusión. |
| Encabezados de §2.6 | 5 | MT-157-03, MT-159-01, MT-162-01, MT-163-01 y MT-165-01. Pendientes de aclarar su propósito de estudio o de organización. |
| Otros resaltados de alcance didáctico, matemático, científico o indeterminado | 9 | Se conservan para discusión individual. Véase §5 de esta propuesta. |
| **Total** | **221** | |

Los 20 resaltados breves son MT-026-01, MT-028-02, MT-029-01, MT-029-02, MT-029-04, MT-029-05, MT-031-02, MT-032-03, MT-037-01, MT-037-02, MT-037-03, MT-037-04, MT-038-01, MT-039-02, MT-040-01, MT-040-02, MT-041-02, MT-042-01, MT-044-03 y MT-054-02. MT-039-02 y MT-044-03 también contienen información de procedencia. Si un resaltado de cita incluye el signo que la sigue, como MT-046-01, se lee en ambas pasadas y se cuenta una vez, en el grupo bibliográfico.

La unidad de intervención será el pasaje. MT-038-02 y MT-039-01 cubren una cita partida entre páginas. MT-127-01 y MT-128-01 cubren otra y el «126» que aparece en la selección de MT-127-01 es el folio impreso. Se conserva en el inventario como parte de la selección original y queda fuera del localizador bibliográfico. Un resaltado también puede cubrir dos citas contiguas, como MT-046-01.

## 2. Presentación bibliográfica

### Configuración y usos del capítulo

[`main.tex`, líneas 24–32](/home/dbaez/tesis_maestria/main.tex:24) configura BibLaTeX con Biber, estilo numérico y `sorting=none`. Carga [`bibliografia/referencias.bib`](/home/dbaez/tesis_maestria/bibliografia/referencias.bib) y asigna a `legislation` el formato de `incollection`. La configuración explica la numeración y la presentación de las llamadas. La longitud de los localizadores y la repetición de citas se originan principalmente en los argumentos y la ubicación de los comandos de cada pasaje. La propuesta editorial se puede aplicar con la configuración actual.

- `\cite{clave}` y `\parencite{clave}` se usan para las llamadas numéricas. En el capítulo, el argumento opcional de estas llamadas suele añadir una nota posterior con localizadores. `\textcite` integra los autores en la oración y puede mostrar también una nota posterior.
- Dos comandos contiguos pueden producir dos bloques visibles, con o sin espacio entre ellos. `\cites` reúne varias llamadas y permite notas distintas por obra. Se puede usar una sola lista de claves, como `\cite{claveA,claveB}`, cuando ambas obras respaldan el mismo enunciado y basta la referencia numérica. Las notas particulares son pertinentes cuando la relación de cada obra con el texto necesita quedar visible.
- Con `sorting=none`, desplazar la primera aparición de una clave puede cambiar su número en el manuscrito. Las propuestas emplean los números actuales para facilitar la discusión. La clave estable y el orden de primera mención se comprobarán en una eventual edición.

El rastreo del código muestra que la revisión debe ir más allá de los pasajes resaltados. Los recuentos siguientes son de comandos en el código del capítulo. La segunda columna cuenta cada comando una vez y la tercera indica si comienza con un argumento opcional. Una llamada múltiple puede contener varias citas y la longitud de sus notas sucesivas se revisa en contexto.

| Sección | Llamadas | Con argumento opcional | Patrón que conviene examinar |
| --- | ---: | ---: | --- |
| §2.1 Calidad del aire | 51 | 6 | Repetición de [1, 2] en oraciones consecutivas sobre primarios y secundarios. `02_marco_teorico.tex:17` |
| §2.2 Material particulado | 97 | 39 | Secciones y páginas en la exposición, atribución detallada en leyendas y citas contiguas que apoyan aspectos distintos. `02_marco_teorico.tex:364,369,537` |
| §2.3 Meteorología y transporte | 98 | 98 | Localizadores sucesivos antes de ecuaciones y varios conjuntos de páginas, secciones, figuras y ecuaciones en un mismo párrafo. `02_marco_teorico.tex:623,1559` |
| §2.4 Procesos estocásticos | 26 | 26 | Secciones, teoremas y páginas junto a definiciones y pasos de una derivación. `02_procesos_estocasticos.tex:137,149,172` |
| §2.4.1 Formulación del pronóstico | 16 | 16 | Localizadores en el texto que introduce expresiones, como los del Brier escalar y el CRPS. `02_fundamentos_probabilisticos_pronostico.tex:280,317` |
| §2.4.2 Generalización y referencias | 10 | 10 | Citas que reúnen secciones, ecuaciones y páginas. El localizador de [29] marcado en dos páginas es una sola cita. `02_generalizacion_modelos_referencia.tex:85` |
| §2.5.1 Aprendizaje supervisado | 10 | 10 | Notas detalladas junto a afirmaciones sobre definiciones, algoritmos y su uso. `02_aprendizaje_supervisado_ensambles.tex` |
| §2.5.2 Aprendizaje profundo | 16 | 14 | Llamadas múltiples al discutir expresiones y convenciones de arquitectura. `02_aprendizaje_profundo_secuencial.tex:43,106` |
| §2.5.3 Preentrenamiento y transferencia | 11 | 10 | Repetición de secciones de Chronos al describir la cuantización, la pérdida y el modelo completo. `02_preentrenamiento_transferencia.tex:58,77,108` |
| §2.6 Integración y validación | 15 | 13 | El localizador ayuda en un teorema específico de validación. Una referencia sencilla puede bastar para una descripción general de un enfoque. `02_integracion_validacion.tex:96,100,115` |

### Criterio uniforme propuesto

1. **Acercar la referencia a lo que sustenta.** Una cita numérica sencilla basta para una explicación general cuando el expediente conserva la evidencia precisa. Una cita puede respaldar varias oraciones consecutivas sobre el mismo asunto si su alcance se entiende al leerlas juntas. Cuando cambia la afirmación, la obra, el pasaje pertinente o la atribución, se mantiene la llamada necesaria. Las referencias detalladas que hoy quedan en medio de un sujeto y su verbo o al final de varias cláusulas pueden acortarse o desplazarse al cierre de la unidad que respaldan.
2. **Conservar el localizador visible más directo cuando sirve al lector.** Identificar la figura original reproducida, el lugar de una cita textual, el teorema usado con su alcance, la ecuación original cuya forma se adopta o el apartado de una especificación que fija un criterio. En el Appendix L de la EPA, apartados y edición permiten distinguir un método regulado concreto de una explicación general del muestreo. En la derivada material, la equivalencia entre la expresión del manuscrito y las fórmulas citadas se registra por obra antes de decidir qué detalle conviene conservar junto a la ecuación (2.42).
3. **Dar una función clara a cada cita en texto y figuras.** La explicación puede remitir a la figura propia y citar brevemente la fuente que sustenta la interpretación. La leyenda conserva su atribución y, cuando corresponda, la figura y página originales. Una elaboración propia inspirada en una fuente conserva la descripción de ese vínculo. Si el párrafo, la expresión matemática y la leyenda reiteran el mismo localizador, conviene mostrarlo donde permite verificar el objeto específico y mantener una referencia corta donde sigue siendo necesaria para identificar el apoyo. Las remisiones internas como `\eqref` o `\ref` conservan su función.
4. **Distinguir repeticiones de citas y repeticiones de metadatos.** Si el número de teorema, figura o ecuación permite una identificación inequívoca con la edición citada, puede bastar con ese elemento y la página pertinente. Si el pasaje usa la tabla de una obra para una afirmación y sus experimentos para otra, cada vínculo se conserva aunque la clave se repita. En las notas visibles que queden, conviene uniformar `sección`, `tabla`, `figura`, `ec.` y `p.` según el tipo de elemento.

### Conservación de la trazabilidad

Antes de reducir un localizador visible, localizar o completar, con autorización, su asiento en los expedientes existentes. El asiento debe permitir recuperar el identificador o ancla de la afirmación en el capítulo, los pasajes de la revisión asociados, la clave de BibLaTeX, la edición o versión, la sección o capítulo, las páginas impresas y PDF, y la figura, tabla, ecuación o teorema pertinente. Debe conservar también la evidencia examinada, su estado de validación, el alcance de la afirmación y si corresponde a un resultado de la fuente o a una elaboración de la tesis. Registrar la decisión sobre qué detalle se mantiene visible. Si hay una página PDF o un vínculo aún sin documentar, dejar constancia y mantener el localizador actual hasta resolverlo.

Los informes y propuestas físicas ya viven en [`notas/`](/home/dbaez/tesis_maestria/notas). Para los desarrollos matemáticos y computacionales se reutilizan los expedientes `IA/C1` a `IA/C7` del repositorio de investigación, que incluyen registros de afirmaciones, cotejos y estados de validación. El inventario personal enlaza la anotación, la ubicación en el capítulo y la clave cuando se pudo recuperar. Los localizadores de un resaltado pueden estar incompletos o repartidos en varias anotaciones. La comprobación de cobertura se hace por afirmación y por uso de la cita, con el expediente que corresponda. [Registro de C1](/home/dbaez/investigacion_tesis/IA/C1/CODEX/consolidacion/REGISTRO_AFIRMACIONES_C1.tsv) · [Registro de C6](/home/dbaez/investigacion_tesis/IA/C6/CODEX/REGISTRO_AFIRMACIONES_C6.tsv)

## 3. Puntuación y continuidad

| Construcción observada | Tratamiento propuesto |
| --- | --- |
| Dos puntos reiterados para explicar un efecto, como en MT-040-01 y MT-040-02. | Dar al mecanismo una oración propia con sujeto explícito. Si una explicación es breve y depende de la anterior, integrarla con una subordinada causal o relativa. |
| Dos puntos después de una remisión o de una expresión matemática dentro de la prosa, como MT-026-01, MT-029-04 y MT-037-04. | Leer primero a qué se refiere la remisión. Usar oraciones completas cuando el signo enlaza dos afirmaciones autónomas. En MT-026-01, conservar el vínculo entre (2.4) y el tiempo de residencia aunque cambie la puntuación. |
| Punto y coma al unir consideraciones con funciones distintas. En MT-039-02 une la atribución de la figura y el alcance de la curva. En `02_integracion_validacion.tex:175` enlaza la fracción remanente durante el tránsito y los condicionantes del registro superficial. | Dar a cada consideración una oración y mantener explícitos ambos sujetos. En el segundo caso quedan la exposición requerida por la fracción remanente y la dependencia adicional del registro superficial respecto de la mezcla y la representatividad instrumental. |
| Punto y coma antes de una definición, precisión o contraste, como en MT-037-01, MT-037-03 y MT-042-01. | Si el segundo miembro tiene autonomía, considerar un punto seguido. Si completa una definición breve, usar subordinación o coordinación que preserve la relación lógica. En unidades de medida, mantener el vínculo entre la magnitud, la masa y el volumen de aire. |
| Dos puntos que anuncian una expresión o una enumeración. La derivada material de §2.3, `02_marco_teorico.tex:623`, y la enumeración de ciclos de §2.1, `02_marco_teorico.tex:97`, cumplen esa función. Los puntos y coma pueden separar elementos complejos que ya tienen comas. | Conservarlos cuando facilitan reconocer la estructura. También es natural una introducción como «la pérdida logarítmica […] es» seguida de (2.203), donde la ecuación completa la oración. La puntuación matemática dentro de una fórmula, por ejemplo el separador de argumentos en `02_aprendizaje_profundo_secuencial.tex:58`, tiene su propia función. |

Una oración más corta debe conservar las condiciones y el alcance de las relaciones científicas. En cada pasaje, comprobar a qué se aplica una condición, si la segunda oración describe un mecanismo o una consecuencia y si el lugar del conector permite seguir el argumento. En los párrafos sobre estabilidad, procesos estocásticos o validación, separar oraciones exige especial cuidado para conservar el alcance de supuestos, desigualdades y excepciones. Los signos de los localizadores y de las fórmulas se leen con esas unidades.

## 4. Seis ejemplos para discutir

Las citas se muestran con su numeración actual. Se han unido los renglones partidos por la maquetación del PDF. Los localizadores abreviados en las propuestas presuponen la comprobación documental indicada en §2.

### 1. Clasificación de contaminantes · §2.1 · impresa 6, PDF 7

**Texto actual**

> Atendiendo a su origen y mecanismo de formación, los contaminantes atmosféricos se clasifican en primarios y secundarios [1, 2]. Los contaminantes primarios se emiten directamente desde fuentes estacionarias, móviles o de área, como sucede con el monóxido de carbono, el óxido nítrico, el dióxido de azufre, diversos compuestos orgánicos volátiles y las partículas liberadas en procesos mecánicos o de combustión [1, 2]. Los contaminantes secundarios, en cambio, no proceden de una emisión directa, sino que se forman en la propia atmósfera mediante reacciones químicas, incluidas las fotoquímicas, o procesos de conversión de gas a partícula; los contaminantes primarios que intervienen en estas transformaciones reciben la denominación de precursores [1, 2]. Pertenecen al grupo secundario el ozono troposférico y una fracción importante de los aerosoles inorgánicos y orgánicos formados a partir de gases reactivos [1, 2].

**Problema.** Cuatro llamadas iguales separan oraciones que desarrollan la misma clasificación. El punto y coma une la formación de los secundarios y la función de los precursores.

**Propuesta**

> Los contaminantes atmosféricos se clasifican en primarios y secundarios según su origen y mecanismo de formación. Los primarios se emiten directamente desde fuentes estacionarias, móviles o de área. Entre ellos se encuentran el monóxido de carbono, el óxido nítrico, el dióxido de azufre, diversos compuestos orgánicos volátiles y las partículas liberadas en procesos mecánicos o de combustión. Los secundarios se forman en la atmósfera mediante reacciones químicas, incluidas las fotoquímicas, o procesos de conversión de gas a partícula. Los contaminantes primarios que intervienen en esas transformaciones se denominan precursores. El ozono troposférico y una fracción importante de los aerosoles inorgánicos y orgánicos formados a partir de gases reactivos son secundarios [1, 2].

**Justificación y conservación.** Una referencia al final del tramo mantiene juntas las definiciones y los ejemplos si se confirma el apoyo de ambas obras. Preservar la correspondencia de cada afirmación con `seinfeld2016` y `vallero2008`. Si los apoyos son distintos, citar por afirmación. La frase posterior sobre los efectos directos y la función precursora tiene una llamada propia a Vallero y queda fuera de este ejemplo. [Pasaje](/home/dbaez/tesis_maestria/capitulos/02_marco_teorico.tex:17)

### 2. Histéresis y figura reproducida · §2.2 · impresas 31–32, PDF 32–33

**Texto actual**

> Durante el secado, la cristalización puede ocurrir a una humedad inferior a la de delicuescencia, por lo que a una misma humedad relativa pueden corresponder estados de fase y tamaños distintos según la trayectoria previa [1, Sección 10.2, pp. 409–410]. La Figura 2.6 muestra esta histéresis para el sulfato de amonio: la lectura aproximada de la curva original sitúa la delicuescencia cerca del 80 % de humedad relativa y la cristalización, durante el secado, cerca del 35 %. Estos valores son estimaciones gráficas del sistema representado, no umbrales universales.

La leyenda incluye «Reproducida de Seinfeld y Pandis [1, Figura 10.4, p. 410], conservando la imagen original sin remuestreo».

**Problema.** El localizador general corta el paso de la explicación al ejemplo. Los dos puntos encadenan la identificación de la imagen y la lectura de la curva, que pueden leerse por separado.

**Propuesta**

> Durante el secado, la cristalización puede ocurrir a una humedad inferior a la de delicuescencia. A una misma humedad relativa pueden corresponder entonces distintos estados de fase y tamaños según la trayectoria previa [1]. La Figura 2.6 muestra esta histéresis para el sulfato de amonio. En la curva representada se estima una humedad relativa cercana al 80 % para la delicuescencia y al 35 % para la cristalización durante el secado.

Conservar la atribución detallada de la leyenda.

**Justificación y conservación.** Las oraciones enlazan el comportamiento general con la lectura aproximada de una curva específica y mantienen los dos valores como estimaciones gráficas del sistema representado. Conservar la sección 10.2, pp. 409–410, de `seinfeld2016` en el expediente y la Figura 10.4, p. 410, en la atribución visible. Mantener el contraste posterior con el ácido sulfúrico y el alcance de las curvas respecto de las mezclas atmosféricas. Se mantienen pendientes las intenciones particulares de MT-032-01 y MT-032-04. [Pasaje](/home/dbaez/tesis_maestria/capitulos/02_marco_teorico.tex:364) · [Leyenda](/home/dbaez/tesis_maestria/capitulos/02_marco_teorico.tex:369)

### 3. Sesgos de aspiración · §2.2 · impresa 39, PDF 40

**Texto actual**

> Bajo estas condiciones de flujo y orientación, la aspiración subisocinética, con velocidad de entrada inferior a la exterior, sobrerrepresenta las partículas con suficiente inercia: estas no siguen la desviación de las líneas de corriente alrededor de la boca y entran en mayor proporción respecto del volumen de aire aspirado. La aspiración superisocinética, con velocidad de entrada superior a la exterior, produce el sesgo contrario: algunas partículas no acompañan las líneas de corriente que convergen hacia la boca y quedan subrepresentadas.

**Problema.** Dos oraciones largas repiten la estructura de un efecto seguido de dos puntos y su mecanismo. Al comenzar el segundo caso, «el sesgo contrario» obliga a recuperar mentalmente el primero.

**Propuesta**

> Bajo estas condiciones de flujo y orientación, la aspiración subisocinética ocurre cuando la velocidad de entrada es inferior a la exterior. Las partículas con suficiente inercia se apartan de las líneas de corriente que se desvían alrededor de la boca y entran en mayor proporción respecto del volumen de aire aspirado. En la aspiración superisocinética, con velocidad de entrada superior a la exterior, algunas partículas dejan de seguir las líneas de corriente que convergen hacia la boca y quedan subrepresentadas.

**Justificación y conservación.** La descripción conserva ambas relaciones entre velocidades, los sentidos del sesgo y las condiciones de flujo y orientación. Mantener las frases posteriores sobre la atenuación del efecto para las partículas que siguen el gas y las dependencias de tamaño, geometría, orientación y velocidades. Su cita es Vallero [2], `vallero2008`, pp. 464–465. Los fragmentos MT-040-01 y MT-040-02 se atienden como signos dentro de esa descripción. [Pasaje](/home/dbaez/tesis_maestria/capitulos/02_marco_teorico.tex:496)

### 4. Inyección de plumas de incendio · §2.3 · impresa 86, PDF 87

**Texto actual**

> Los experimentos de Freitas y colaboradores ilustran estas dependencias bajo condiciones prescritas [17, Secciones 2–3, pp. 3387–3390, ecs. (1)–(5) y figs. 2–4]. El umbral de ascenso y el reparto uniforme entre límites que emplea el artículo son decisiones del modelo. Las fracciones de biomasa consumida en fase de llama de su Tabla 1 se pueden convertir en fracciones de masa de un contaminante si se conocen los factores de emisión de cada fase. El artículo separa el reparto vertical de la fuente de CO de la concentración posterior. Su evaluación observacional usa CO [17, pp. 3388 y 3392–3395, tabla 1, figs. 7–8 y secciones 5.1–5.2].

**Problema.** Los dos conjuntos extensos de localizadores interrumpen el párrafo. La Tabla 1 queda incluida en la nota de la evaluación observacional aunque el enunciado que la identifica trata sobre fracciones de biomasa.

**Propuesta**

> Los experimentos de Freitas y colaboradores [17] ilustran estas dependencias bajo condiciones prescritas. El umbral de ascenso y el reparto uniforme entre límites son decisiones del modelo. Las fracciones de biomasa consumida en fase de llama que figuran en la tabla 1 del estudio pueden convertirse en fracciones de masa de un contaminante si se conocen los factores de emisión de cada fase. El artículo describe por separado el reparto vertical de la fuente de CO y la concentración posterior. La evaluación observacional utiliza CO [17, secciones 5.1–5.2].

**Justificación y conservación.** La tabla queda nombrada donde se explica su uso. Se mantiene un localizador directo para la evaluación y se conservan por afirmación ambos conjuntos de metadatos de `freitas2007plumerise`. Preservar las decisiones del modelo, la condición sobre los factores de emisión, la distinción entre la fuente y la concentración posterior, y la especie evaluada. El cotejo documental deberá precisar la correspondencia de cada página, ecuación y figura antes de abreviar. [Pasaje](/home/dbaez/tesis_maestria/capitulos/02_marco_teorico.tex:1559)

### 5. Proyección ortogonal · §2.4 · impresa 98, PDF 99

**Texto actual**

> En consecuencia, $m_{\mathcal G}$ es la proyección ortogonal $\Pi_{L^2(\mathcal G)}Y$ [20, Teorema 4.1.15, p. 213] y, al expandir el cuadrado, se obtiene

El pasaje continúa con (2.133).

**Problema.** La proyección y la introducción de la identidad siguiente se encadenan en una oración. El localizador del teorema es específico y el investigador escribió «ver bibliografia 20» junto al pasaje.

**Propuesta**

> En consecuencia, $m_{\mathcal G}$ es la proyección ortogonal $\Pi_{L^2(\mathcal G)}Y$ [20, Teorema 4.1.15, p. 213]. Al expandir el cuadrado se obtiene

La ecuación (2.133) conserva su lugar y contenido.

**Justificación y conservación.** El punto seguido aproxima la llamada al enunciado de la proyección y deja una introducción directa a la identidad. Se conservan `durrett2019`, el número y la página del teorema, las condiciones de cuadrado-integrabilidad y el paso de ortogonalidad precedente. La propuesta de puntuación es independiente de la intención de MT-099-02, que queda por aclarar. [Pasaje](/home/dbaez/tesis_maestria/capitulos/02_procesos_estocasticos.tex:172)

### 6. Chronos y su pérdida · §2.5.3 · impresas 149 y 151, PDF 150 y 152

**Texto actual**

> En el caso discreto de Chronos [53, seccs. 3.2–3.3], la pérdida logarítmica negativa de una trayectoria observada, indexada por $i$, es

El pasaje continúa con (2.203). Más adelante se lee

> El Chronos original convierte valores en tokens, estima probabilidades categóricas y muestrea trayectorias univariadas que recuperan los centros de cuantización en las unidades del contexto [53, seccs. 3.1–3.3].

**Problema.** Las dos llamadas tienen secciones parcialmente coincidentes, aunque la primera localiza un procedimiento asociado a una expresión y la segunda acompaña una descripción general del modelo.

**Propuesta**

> En el caso discreto de Chronos [53, seccs. 3.2–3.3], la pérdida logarítmica negativa de una trayectoria observada, indexada por $i$, es

> El Chronos original convierte valores en tokens, estima probabilidades categóricas y muestrea trayectorias univariadas que recuperan los centros de cuantización en las unidades del contexto [53].

**Justificación y conservación.** Mantener ambas llamadas permite reconocer los dos usos de la publicación. Conservar las secciones 3.2–3.3 junto a (2.203), y las secciones 3.1–3.3 para la descripción de la arquitectura y el muestreo en el registro de `Ansari2024Chronos`. Respetar las distinciones con Chronos-2 y con la cita previa a la sección 3.1 para la cuantización. [Pérdida](/home/dbaez/tesis_maestria/capitulos/02_preentrenamiento_transferencia.tex:77) · [Descripción](/home/dbaez/tesis_maestria/capitulos/02_preentrenamiento_transferencia.tex:108)

## 5. Observaciones para discusión aparte

| Tipo | Identificadores | Qué se conserva para discusión |
| --- | --- | --- |
| Didáctica | MT-045-04 y nota MT-045-05 | El pasaje sobre valores instantáneos, medias temporales y determinaciones ponderadas por caudal. La nota literal «alguna figura o esquema». Confirmar el objeto que el investigador desea ilustrar. |
| Matemática | MT-029-03, nota MT-099-02 y MT-160-02 | El párrafo completo sobre el empuje y la aproximación de velocidades terminales, la nota «ver bibliografia 20» junto a la proyección ortogonal y la marca de intervalo «(10, 11]». El alcance de cada lectura queda abierto. Las marcas vecinas de puntuación siguen su curso editorial. |
| Científica o metodológica | MT-032-04, MT-042-05, nota MT-106-02 y MT-117-01 | El alcance de las estimaciones gráficas de histéresis, el alcance de las especificaciones del método de referencia, la nota «ver referencia 27» junto al uso de información conocida por anticipado en Lim et al. y el requisito sobre la semilla y los insumos del selector. Son pasajes que el inventario permite recuperar para discusión. |
| Indeterminada | MT-028-01, MT-032-01 y MT-042-03 | Las selecciones literales «priori.», «delicuescencia,» y «PTFE». Admiten más de una lectura. La selección y su contexto permanecen disponibles. |
| Intención de los encabezados | MT-157-03, MT-159-01, MT-162-01, MT-163-01 y MT-165-01 | Los cinco encabezados señalados de §2.6. Confirmar si son puntos de estudio o si existe una propuesta concreta sobre el orden expositivo. |

Una marca de alcance indeterminado puede coincidir con un fragmento útil para discutir un cambio editorial. Por ejemplo, la mención de la curva en el ejemplo 2 permite ensayar una oración más fluida y la marca sobre el alcance de las estimaciones sigue disponible para discusión científica. Los comentarios literales conservan prioridad sobre las interpretaciones preliminares de su propósito.

## 6. Prioridades actualizadas para la siguiente discusión

1. **Prioridad alta · Presentación bibliográfica.** Acordar el alcance de la cita numérica sencilla, las excepciones con localizador visible y el control de trazabilidad. Comenzar por las citas contiguas y extensas de §2.3, después aplicar el criterio al conjunto del capítulo, incluidas las repeticiones sin localizador de §2.1 y las atribuciones de figuras de §2.2. Los casos de §2.4 a §2.6 sirven para comprobar que el criterio conserva la precisión en teoremas, procedimientos y arquitecturas.
2. **Prioridad alta · Puntuación y continuidad.** Discutir los pasajes de §2.2 donde coinciden varias marcas y probar el mismo razonamiento en pasajes de §2.3 a §2.6. En una edición autorizada se revisaría el párrafo completo, con sus fórmulas, citas y leyendas, y se conservarían los signos con función justificada.
3. **Discusión específica · Notas explícitas.** Aclarar qué espera el investigador de «alguna figura o esquema», «ver bibliografia 20» y «ver referencia 27». Su resolución puede seguir el ritmo de la discusión personal.
4. **Pendientes de aclaración · Otras marcas.** Mantener abiertos los resaltados relativos a supuestos, notación, alcance y encabezados. Para elevar una observación a revisión científica, matemática o estructural, acordar primero la pregunta concreta.

Tras la discusión, cualquier intervención editorial requerirá verificar las afirmaciones y localizadores que vayan a abreviarse contra sus expedientes y revisar el resultado en el PDF compilado. La revisión de ese resultado comprobará el alcance de las citas, la continuidad de la prosa y la integridad de la numeración, las fórmulas, las figuras y sus atribuciones.
