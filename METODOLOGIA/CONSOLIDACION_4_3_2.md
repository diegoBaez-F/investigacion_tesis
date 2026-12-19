# Consolidación científica y editorial de §4.3.2

**Integridad, repetición y construcción del producto intermedio**

19 de diciembre de 2026. El investigador aprueba los fundamentos científicos, las tres ecuaciones (4.5)–(4.7), la Tabla A–E y la decisión de no añadir figuras nuevas, tras su discusión personal y la validación independiente favorable. Se autoriza la incorporación provisional para revisión editorial personal, sin publicación todavía. La base de la memoria es `fc85cc487085155ac1e5fd079901caf8f6502387`. Se conserva la organización previamente aprobada y el expediente de §4.3.2.

## 1. Documentos preservados y alcance de la validación

| Original preservado | SHA-256 |
|---|---|
| [PROPUESTA_4_3_2.md](PROPUESTA_4_3_2.md) | 1b90cac0eaa787b4a74e77d00cc97993a3bd53ef2895153711e3b321ee8727cc |
| [DICTAMEN_4_3_2.md](DICTAMEN_4_3_2.md) | 1d38d56e70e12d4e1e84d5253c21f7c633f3fccfeea266e3260dfd942b16feba |

Se preservan íntegros ambos originales. El dictamen independiente declara que no hay errores científicos ni matemáticos comprobados: las ecuaciones (4.5)–(4.7) reproducen `consolidate`, `grid` y el balance de `process_file` de `construir_producto.py`; la Tabla A–E es fiel al esquema de v1; y los recuentos reservados coinciden con la recomputación independiente de `BALANCE_REGISTROS.tsv` y `LIMITES_RETICULA.tsv`. La atribución de la validación a cada agente se conserva en el expediente; la memoria emplea la expresión impersonal «validación independiente».

El producto validado es `fiuna_intermedio_propio_v1` ([ESPECIFICACION_METODOLOGICA.md](../CARACTERIZACION_DATOS/FIUNA/CODEX/PRODUCTO_INTERMEDIO_PROPIO/ESPECIFICACION_METODOLOGICA.md), [ESQUEMA_DATOS.md](../CARACTERIZACION_DATOS/FIUNA/CODEX/PRODUCTO_INTERMEDIO_PROPIO/ESQUEMA_DATOS.md), [REGISTRO_DECISIONES.tsv](../CARACTERIZACION_DATOS/FIUNA/CODEX/PRODUCTO_INTERMEDIO_PROPIO/REGISTRO_DECISIONES.tsv), D01–D12). La adopción de v1 en el manuscrito no implica que todos los experimentos históricos lo hayan utilizado.

## 2. Decisiones editoriales aprobadas e implementación

| Decisión del investigador | Incorporación y trazabilidad |
|---|---|
| 1. Ecuaciones y tabla | Se conservan las tres ecuaciones (equivalencia exacta bajo patrón de disponibilidad, retícula cerrada de cinco minutos y balance de conservación) y la Tabla A–E. No se añade ninguna figura. Numeración automática 4.5–4.7 y Tabla 4.3. |
| 2. Recuentos | Ningún recuento empírico del balance figura en la prosa, en las ecuaciones ni en la nota de la tabla. Se reservan para Resultados (sección 4 de este documento). |
| 3. Uniformidad con §4.3.1 | «Orden físico» sustituido por «orden original» en todo el texto. «Tramos de bytes» sustituido por la referencia a los registros originales y a la remontada hasta el registro original. Los detalles informáticos (bytes, `uint8`, `decimal128(18,6)`, claves internas) permanecen en el expediente técnico. La nota de la tabla conserva «aritmética decimal exacta». |
| 4. Precisiones del dictamen | **P1** aplicada en el expediente: el bloque de decisiones D04–D05 corresponde a «22 bloques de marzo de 2020–2021 + bloque de 6 filas de Cerrito del 8/10/2019» (23 bloques, 534 filas). **S2**: «dos filas con contenido» en lugar de «no vacías». **S3**: se introduce \(M_s=(t_{\max,s}^{\mathrm a}-t_{\min,s}^{\mathrm a})/\delta\) como entero en la Ec. (4.6). S1 y S4 permanecen en el expediente técnico por no afectar la prosa. |
| 5. Prosa | Sin nombres de agentes, sin códigos internos de expedientes (M021…, E052, D01…) y sin localizadores bibliográficos no cotejados. Única cita: `recalde2026eadatos`, ya consolidada. |

Ajustes de composición respecto de la propuesta, sin cambio científico: se retiran de la prosa y de la tabla los detalles de implementación (tramos de bytes, tipos de almacenamiento, claves internas); el título de la subsección se parte en dos líneas con título corto para el índice; la Tabla 4.3 se coloca como flotante superior y sus celdas se componen con alineación a la izquierda para evitar avisos de relleno; la oración de cierre del último párrafo señala la doble ejecución, el balance, el contraste de valores con los archivos originales y la retícula, además de la validación independiente.

## 3. Procedencia de resultados y salvedades que se conservan

- **Estructura de etapas.** Los conteos deben mantenerse separados por etapa: los 3.866 excedentes por marca de la UTC candidata anteriores a la separación entre B y C, los 1.620 excedentes asignables posteriores a la compensación y a la separación (1.432 completos y 188 parciales) y los 194 residuales de [DUPLICADOS_RESIDUALES](../CARACTERIZACION_DATOS/FIUNA/CODEX/DUPLICADOS_RESIDUALES/README.md) (188 parciales y 6 de la compensación adicional de Cerrito). No se mezclan.
- **Salvedad diferida para Resultados.** La afirmación de que las anclas contiguas de la frontera 2020→2021 distan cinco minutos y un incremento de identificador procede de [FECHAS_AUSENTES](../CARACTERIZACION_DATOS/FIUNA/CODEX/FECHAS_AUSENTES/README.md) y es coherente con la continuidad comprobada en la retícula (`grid`); no se re-verificó contra los CSV porque el acceso a `cluster` está suspendido. Se registra como cotejo diferido, no como discrepancia.
- **Mecanismo.** No se atribuye causa instrumental o informática a los bloques repetidos, al formato de miles con doble punto ni a los huecos periódicos de 2020 sin documentación de adquisición y recepción.
- **Localizador pendiente.** El pasaje «§7.4, paso 1, p. 9» de Recalde et al. (2026) permanece en el expediente y no se emplea en el manuscrito.
- **Alcance.** §4.3.2 no aplica filtros metrológicos, correcciones por humedad ni exclusión de extremos o inversiones granulométricas (§4.3.3) ni reglas de agregación horaria o cobertura mínima (§4.3.5). La escala de la presión se conserva en su valor numérico original; su interpretación en hPa se fijó en §4.2.1.

## 4. Resultados cuantitativos reservados para el capítulo de Resultados

Cifras verificadas en el dictamen; no se incorporan a la memoria en esta unidad. Detalle completo en la sección 5 de [PROPUESTA_4_3_2.md](PROPUESTA_4_3_2.md).

| Magnitud | Valor |
|---|---:|
| Filas físicas de los 32 CSV | 2.901.003 |
| Líneas terminales vacías | 72 |
| Representantes asignables (B) | 2.897.064 |
| Copias vinculadas (completas 1.432 + parciales 188) | 1.620 |
| Filas indeterminadas (C), con 2.244 vectores representantes | 2.247 |
| Normalizaciones de PM₁₀ | 94 |
| Posiciones de la retícula (D) | 3.090.138 |
| Posiciones sin observación | 193.074 |
| Posiciones observadas con algún campo nulo | 271.272 |
| Retrocesos remanentes en B | 0 (secuencia 39 → 38 → 3 → 0) |

El contraste con el archivo procesado del depósito (627 filas perdidas al localizar, 4.256 duplicados retirados, textos de PM₁₀ anulados) también se reserva para Resultados.

## 5. Figura y tabla

No se añade figura. La Tabla 4.3 describe los componentes A–E y se genera directamente en LaTeX; su contenido es el único elemento nuevo. Las figuras archivadas de normalización, duplicados y cobertura se reservan para Resultados o para §4.3.3 según la propuesta.

## 6. Verificación del bloque y cierre provisional

Compilación en copia aislada con `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex` (XeLaTeX y Biber, limpieza previa de auxiliares). Resultado: 212 páginas (base 209), con las mismas 129 referencias y `main.bbl` idéntico al de la compilación anterior de referencia. Se resuelven las ecuaciones (4.5)–(4.7), la Tabla 4.3 y las referencias cruzadas; no hay referencias indefinidas. Persisten los 5 avisos Overfull y los 69 Underfull preexistentes, más el aviso de xdvipdfmx, sin nuevos avisos. Se inspeccionaron PDF 194–198 (impresas 193–197): la subsección ocupa las páginas impresas 194–195, la Tabla 4.3 la 196 como flotante superior y el Capítulo 5 comienza en la 197.

La diferencia con `capitulos/03_metodologia.tex` anterior consiste únicamente en 60 líneas añadidas tras §4.3.1 (60 inserciones, 0 eliminaciones): ninguna sección, figura, tabla o referencia anterior se modificó. `main.pdf` está excluido de Git.

| Recurso | SHA-256 |
|---|---|
| `capitulos/03_metodologia.tex` | 72f363fba180caeb3a9e2f089ed6166e8e93fbdab792b1fa4954e017b7fa33bd |
| `main.pdf` (provisional) | 4d09241020104043735a02021410203212070c17c36dc752d8594ed4540601b5 |
| `main_anotado.pdf` (intacto, excluido de Git) | 369287ee80d4225c4e076e602bc2cc91d54c073895ed1c4b952631696218d398 |

La aprobación científica se encuentra registrada. La sección se incorpora provisionalmente para la revisión editorial personal del investigador. MADES permanece aplazada hasta recuperar el acceso a `cluster`. No se inicia §4.3.3 ni se realizan nuevos análisis, commits o pushes.

## 7. Redacción incorporada provisionalmente

~~~latex


\subsection[Integridad, repetición y construcción del producto intermedio]{Integridad, repetición y construcción\\del producto intermedio}
\label{sec:producto_intermedio_fiuna}

El producto intermedio propio se construyó directamente a partir de los 32 archivos originales, de manera independiente del archivo procesado incluido en el depósito publicado \cite{recalde2026eadatos}. Esta decisión evita las pérdidas de registros asociadas a la localización directa en hora civil, a la anulación de cadenas numéricas con formato atípico y al descarte de filas que comparten marca temporal pero difieren en sus mediciones. En esta etapa se resuelven la integridad de los valores, la organización temporal y la trazabilidad de las observaciones, conservando las escalas originales, los valores extremos y las relaciones entre fracciones granulométricas, cuya evaluación corresponde a las unidades siguientes.

En cada fila con fecha y hora se examinaron siete campos en orden fijo: \(\mathrm{PM}_{1}\), \(\mathrm{PM}_{2{,}5}\), \(\mathrm{PM}_{10}\), temperatura, humedad relativa, presión atmosférica y nivel de batería. Las cadenas vacías y los marcadores textuales de dato ausente se representaron como valores nulos sin invalidar las demás variables de la misma observación. La única transformación aplicada a los textos numéricos corresponde a registros de \(\mathrm{PM}_{10}\) mayores o iguales que \(1000\,\mu\mathrm{g\,m}^{-3}\) exportados con dos puntos, bajo el patrón de un dígito seguido de dos grupos de tres dígitos. En ellos el primer punto actúa como separador de miles y el segundo precede a las tres cifras decimales habituales. Tras comprobar cada caso por estación, archivo, línea, identificador y marca temporal, se suprimió únicamente el primer punto y se conservaron el texto original y el normalizado. Los valores válidos se almacenaron con aritmética decimal exacta y la presencia de cada variable en la fila \(i\) se codificó mediante el vector de disponibilidad \(\mathbf{a}_i=(a_{i,1},\dots,a_{i,7})\in\{0,1\}^{7}\).

Una vez determinada la marca temporal asignada \(t_i^{\mathrm a}\) conforme a la Sección~\ref{sec:referencia_temporal_fiuna} —igual a la UTC candidata \(t_i^{\mathrm c}\) en los registros ordinarios, a la propuesta común en las rachas compatibles con dos anclas y nula en las rachas indeterminadas—, se evaluó la repetición de observaciones dentro de cada estación sin mezclar copias idénticas con lecturas discrepantes. Sean \(\mathbf{v}_i=(v_{i,1},\dots,v_{i,7})\) los valores decimales de la fila \(i\) y \(s(i)\) su estación. Dos filas \(i\neq i'\) con contenido y con \(s(i)=s(i')\) se consideraron equivalentes cuando pertenecían al mismo dominio temporal de comparación —igual marca asignada, \(t_i^{\mathrm a}=t_{i'}^{\mathrm a}\), entre observaciones asignables, o pertenencia a una misma racha indeterminada con igual marca candidata, \(t_i^{\mathrm c}=t_{i'}^{\mathrm c}\)— y satisfacían simultáneamente
\begin{equation}
  \sum_{j=1}^{7} a_{i,j} \ge 1,
  \qquad
  \mathbf{a}_i = \mathbf{a}_{i'},
  \qquad
  v_{i,j} = v_{i',j} \;\;\forall\, j \text{ tal que } a_{i,j}=1.
  \label{eq:equivalencia_exacta_fiuna}
\end{equation}
La consolidación se clasificó como completa cuando las siete variables estaban presentes y como parcial cuando existían campos ausentes comunes a ambas filas, situación característica de Cerrito por la falta de las tres variables meteorológicas. En cada clase de equivalencia se designó como representante a la primera aparición en el orden original del archivo, tanto en repeticiones de filas aisladas como en bloques contiguos repetidos, y cada copia se vinculó a su representante. Ningún par de observaciones con mediciones discrepantes se promedió ni se fusionó.

Tras separar las rachas indeterminadas y vincular las copias exactas, y sin reordenar cronológicamente las filas, se verificó que las marcas asignadas de los representantes fueran únicas, estrictamente crecientes y múltiplos enteros del paso nominal \(\delta=5\,\mathrm{min}\). La comprobación se realizó en el orden original de adquisición, dentro de cada archivo anual y a través de las fronteras entre años consecutivos de una misma estación.

Para cada estación \(s\), sea \(B_s\) el conjunto ordenado de sus observaciones representantes con marca asignada no nula, con extremos \(t_{\min,s}^{\mathrm a}=\min_{i\in B_s} t_i^{\mathrm a}\) y \(t_{\max,s}^{\mathrm a}=\max_{i\in B_s} t_i^{\mathrm a}\). Como ambos son múltiplos de \(\delta\), el número de pasos \(M_s=(t_{\max,s}^{\mathrm a}-t_{\min,s}^{\mathrm a})/\delta\) es un entero y se definió la retícula regular cerrada
\begin{equation}
  \mathcal{G}_s = \left\{\, t_{\min,s}^{\mathrm a} + m\delta \;:\; m = 0, 1, \dots, M_s \,\right\},
  \label{eq:reticula_cinco_minutos_fiuna}
\end{equation}
acotada al tramo cubierto por los archivos de cada emplazamiento, sin extrapolar períodos anteriores al inicio de su registro. Las observaciones de \(B_s\) se proyectaron sobre \(\mathcal{G}_s\) por correspondencia exacta de la marca temporal, sin remuestreo por intervalos, agregación ni interpolación. Un indicador de presencia distingue las posiciones vacías, en las que no existe observación asignada y permanecen nulos el identificador de fila, el vector de disponibilidad y las siete variables, de las posiciones observadas que presentan valores nulos solo en variables individuales.

La totalidad de las filas leídas de los archivos originales, \(N_{\mathrm{fís}}\), queda particionada de forma exhaustiva y excluyente mediante
\begin{equation}
  N_{\mathrm{fís}} = N_{\mathrm{vac}} + N_{B} + N_{B,\mathrm{vinc}} + N_{C},
  \label{eq:balance_conservacion_fiuna}
\end{equation}
donde \(N_{\mathrm{vac}}\) corresponde a las líneas terminales vacías, \(N_{B}\) a los representantes con marca asignada que ingresan en las retículas \(\mathcal{G}_s\), \(N_{B,\mathrm{vinc}}\) a las copias exactas vinculadas a su representante y \(N_{C}\) a las filas de rachas con marca asignada nula. El producto se organizó en cinco componentes complementarios (Tabla~\ref{tab:componentes_intermedio_fiuna}) que permiten remontarse desde cualquier valor hasta su registro original. Su construcción se ejecutó dos veces con resultados idénticos y se comprobó el balance~\eqref{eq:balance_conservacion_fiuna}, el contenido de cada valor frente a los archivos originales y la retícula de cada estación, además de la validación independiente a partir de las fuentes y las reglas de reconstrucción.

\begin{table}[!t]
  \centering
  \caption{Componentes de la representación reversible del producto intermedio propio de FIUNA.}
  \label{tab:componentes_intermedio_fiuna}
  \small
  \setlength{\tabcolsep}{5pt}
  \renewcommand{\arraystretch}{1.15}
  \begin{tabular}{@{}c p{2.6cm} p{3.2cm} p{6.0cm}@{}}
    \toprule
    Comp. & Denominación & Unidad y clave lógica & Contenido y función metodológica \\
    \midrule
    A & {\raggedright Registro de ingestión\par} & {\raggedright Archivo y línea original\par} & {\raggedright Inventario de fuentes con huellas digitales, marcas original, candidata y asignada, destino de cada fila según la partición~\eqref{eq:balance_conservacion_fiuna} y enlace al representante.\par} \\
    B & {\raggedright Observaciones asignables\par} & {\raggedright Estación y marca asignada \(t_i^{\mathrm a}\)\par} & {\raggedright Representantes únicos en orden estrictamente creciente, con las tres marcas, el vector de disponibilidad y las siete variables.\par} \\
    C & {\raggedright Observaciones indeterminadas\par} & {\raggedright Fila original de una racha sin marca asignada\par} & {\raggedright Mediciones, orden original, marca candidata, propuestas de ambas anclas y representante numérico interno.\par} \\
    D & {\raggedright Retícula regular por estación\par} & {\raggedright Estación y posición de \(\mathcal{G}_s\), cada \(5\,\mathrm{min}\)\par} & {\raggedright Serie regular entre las marcas extremas, con indicador de presencia, enlace al representante en B y nulos por variable sin interpolación.\par} \\
    E & {\raggedright Registro de operaciones\par} & {\raggedright Fila afectada y regla aplicada\par} & {\raggedright Líneas vacías, normalizaciones de \(\mathrm{PM}_{10}\) con texto anterior y posterior, compensaciones horarias, decisiones por racha, consolidaciones y tablas de reglas.\par} \\
    \bottomrule
  \end{tabular}

  \begin{minipage}{0.93\textwidth}
    \footnotesize
    \vspace{3pt}
    Las siete variables se almacenan con aritmética decimal exacta. Ninguna fila se elimina del registro A; las copias vinculadas a B y las filas de C permanecen fuera de la retícula D sin pérdida de sus valores originales. Elaboración propia.
  \end{minipage}
\end{table}
~~~
