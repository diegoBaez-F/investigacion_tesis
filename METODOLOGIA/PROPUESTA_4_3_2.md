# §4.3.2. Integridad, repetición y construcción del producto intermedio

19 de diciembre de 2026. Propuesta para discusión con el investigador y posterior validación independiente. Se desarrolla exclusivamente la unidad 4.3.2 conforme a la estructura aprobada en [PROPUESTA_ESTRUCTURA_CAPITULO_4.md](PROPUESTA_ESTRUCTURA_CAPITULO_4.md), asegurando continuidad editorial y notacional con §4.3.1 ya incorporada en el manuscrito ([CONSOLIDACION_4_3_1.md](CONSOLIDACION_4_3_1.md), [INCORPORACION_4_3_1.md](INCORPORACION_4_3_1.md)). El acceso a `cluster` permanece suspendido; la exposición reconstruye fielmente la metodología ya ejecutada y verificada en `fiuna_intermedio_propio_v1`, sin diseñar procedimientos nuevos ni repetir experimentos.

---

## 1. Propuesta conceptual y continuidad con §4.3.1

En §4.3.1 se estableció cómo cada fila física $i$ de los 32 archivos CSV originales conserva su procedencia, su identificador secuencial $I_i$ y tres atributos temporales diferenciados: la marca escrita $r_i$, la hora UTC candidata $t_i^{\mathrm c}$ y la marca temporal asignada, que aquí se denota $t_i^{\mathrm a}$ ($t_i^{\mathrm a}=t_i^{\mathrm c}$ en los registros ordinarios, $t_i^{\mathrm a}=t_{i,a}=t_{i,b}$ en las rachas reconstruibles mediante dos anclas y $t_i^{\mathrm a}=\varnothing$ tanto en las rachas temporalmente indeterminadas como en las líneas terminales vacías).

Para pasar de esa reconstrucción temporal por fila a una base observacional regular por estación sin pérdida de información ni decisiones opacas, §4.3.2 debe resolver cuatro problemas estructurales documentados en los datos crudos y en el contraste con el producto intermedio publicado en el depósito original:

| Problema estructural | Limitación de un preprocesamiento convencional | Solución metodológica ejecutada en el producto propio |
|---|---|---|
| **Representación numérica y formato decimal** | La conversión numérica directa anula lecturas válidas de $\mathrm{PM}_{10} \ge 1000\,\mu\mathrm{g\,m}^{-3}$ exportadas con dos puntos separadores (`d.ddd.ddd`) e introduce redondeo binario. | Normalización léxica reversible restringida al patrón verificado `d.ddd.ddd` en $\mathrm{PM}_{10}$, preservando texto original y normalizado, máscara binaria de disponibilidad por variable y almacenamiento decimal exacto. |
| **Multiplicidad de filas por marca temporal** | Eliminar duplicados por clave `(estación, marca)` reteniendo la primera fila mezcla copias idénticas con observaciones de mediciones distintas (como las rachas de marca fija). | Separación previa de rachas indeterminadas ($t_i^{\mathrm a}=\varnothing$) y consolidación exclusiva por igualdad decimal exacta bajo el mismo patrón de disponibilidad (completa o parcial), reteniendo representante y vínculo físico. |
| **Orden cronológico y retrocesos aparentes** | Ordenar cronológicamente tras descartar duplicados oculta discontinuidades sin verificar si la secuencia física es consistente. | Comprobación directa, en orden físico de adquisición dentro de cada archivo y entre años consecutivos, de que las marcas asignadas de los representantes son únicas, estrictamente crecientes y múltiplos de $\delta=5\,\mathrm{min}$. |
| **Regularización temporal y tipos de ausencia** | Promediar en intervalos (*bins*) de cinco minutos o usar una única bandera de hueco confunde posición sin registro con observación que presenta alguna variable nula. | Construcción por indexación exacta sobre la retícula cerrada de cinco minutos de cada estación, distinguiendo tramos fuera de archivo, posiciones sin observación y observaciones con campos individuales nulos. |
| **Trazabilidad y reversibilidad** | Un archivo plano único sobrescribe o descarta filas excluidas y dificulta auditar el efecto de cada regla. | Representación particionada y reversible en cinco componentes (A–E) que conserva la totalidad de las filas físicas y registra cada transformación aplicada. |

### Fundamentos científicos y bibliográficos

- **Fuente primaria y antecedente de procesamiento publicado.** Recalde et al. (2026), clave existente `recalde2026eadatos`, documenta los diez campos originales y sus unidades nominales (Tabla 1, p. 5), la cadencia de adquisición de cinco minutos (§7.3, p. 8) y el flujo general de preparación del conjunto intermedio publicado en el depósito (§7.4, p. 9). El contraste con dicho flujo publicado justifica metodológicamente construir un producto intermedio propio desde los 32 CSV crudos: en el cuaderno del depósito, la localización directa en hora civil descarta registros en cambios estacionales, la coerción numérica convierte en nulos los textos de $\mathrm{PM}_{10}$ con doble punto y la deduplicación por primera aparición descarta lecturas con mediciones distintas antes de ordenar y remuestrear.
- **Continuidad con el Capítulo 2 y deslinde con §§4.3.3 y 4.3.5.** La distinción entre soporte muestral de cinco minutos, ausencia de registro en la retícula y agregación posterior responde a los principios de representación de series temporales ya desarrollados en el Capítulo 2, sin reiterar aquí su formulación teórica. Esta subsección es estrictamente estructural: no aplica filtros metrológicos, correcciones por humedad, exclusión de extremos o inversiones granulométricas (objeto de §4.3.3) ni reglas de agregación horaria o umbrales mínimos de cobertura por hora (objeto de §4.3.5).
- **Suficiencia bibliográfica.** Las reglas de equivalencia decimal, partición física sin pérdida y reindexación exacta sobre retícula regular constituyen operaciones formales propias del diseño de datos de la tesis y no requieren incorporar referencias bibliográficas nuevas.

---

## 2. Propuesta de redacción para el manuscrito

> **Nota de continuidad notacional:** el texto siguiente está redactado para situarse inmediatamente después del último párrafo de §4.3.1 en `capitulos/03_metodologia.tex`, manteniendo los símbolos $i$, $r_i$, $I_i$, $\delta=5\,\mathrm{min}$, $t_i^{\mathrm c}$, $t_{i,a}$, $t_{i,b}$ y $s(i)$, e introduciendo únicamente $t_i^{\mathrm a}$ (marca asignada), $\mathbf{v}_i$ y $\mathbf{a}_i$ (vector decimal y patrón de disponibilidad de las siete variables), las cardinalidades de la partición física y la retícula por estación $\mathcal{G}_s$. Se evitan todos los códigos internos de expedientes y se reservan los recuentos empíricos para el capítulo de resultados.

### Propuesta LaTeX / prosa científica

\subsection{Integridad, repetición y construcción del producto intermedio}
\label{sec:producto_intermedio_fiuna}

La construcción del producto intermedio propio se realizó directamente a partir de los 32 archivos CSV originales, de manera independiente del archivo procesado incluido en el depósito publicado \cite{recalde2026eadatos}. Esta decisión evita arrastrar pérdidas de registros asociadas a la conversión directa según la hora civil, la anulación automática de cadenas numéricas con formato atípico y el descarte indiscriminado de filas que comparten marca temporal pero difieren en sus mediciones. En esta etapa se resuelve exclusivamente la integridad léxica, la organización temporal y la trazabilidad física de las observaciones, conservando sin alteración las escalas numéricas originales, los valores extremos y las relaciones entre fracciones granulométricas para su evaluación específica posterior.

En cada fila con marca de fecha y hora se examinaron los siete campos de medición y diagnóstico en orden fijo: \(\mathrm{PM}_{1}\), \(\mathrm{PM}_{2{,}5}\), \(\mathrm{PM}_{10}\), temperatura, humedad relativa, presión atmosférica y nivel de batería. Las cadenas vacías y los marcadores textuales de dato ausente se representaron como valores nulos sin invalidar las demás variables registradas en la misma observación. La única transformación léxica aplicada sobre los textos numéricos corresponde a registros de \(\mathrm{PM}_{10}\) mayores o iguales que \(1000\,\mu\mathrm{g\,m}^{-3}\) exportados con dos puntos separadores bajo el patrón de un dígito seguido de dos grupos de tres dígitos, donde el primer punto actúa como separador de miles y el segundo precede a las tres cifras decimales habituales del registro. Previa verificación individual por estación, archivo, línea, identificador y marca temporal, se suprimió únicamente el primer punto y se conservaron tanto la cadena original como la normalizada. Todas las mediciones válidas se almacenaron en representación decimal exacta de punto fijo, evitando errores de redondeo binario, y la presencia efectiva de las siete variables en cada fila \(i\) se codificó mediante un vector binario de disponibilidad \(\mathbf{a}_i=(a_{i,1},\dots,a_{i,7})\in\{0,1\}^{7}\).

Una vez determinada la marca temporal asignada \(t_i^{\mathrm a}\) conforme a la Sección~\ref{sec:referencia_temporal_fiuna} —igual a la UTC candidata \(t_i^{\mathrm c}\) en los registros ordinarios, a la propuesta común en las rachas compatibles con dos anclas y nula en las rachas temporalmente indeterminadas—, se evaluó la repetición de observaciones dentro de cada estación sin mezclar copias idénticas con lecturas discrepantes. Sean \(\mathbf{v}_i=(v_{i,1},\dots,v_{i,7})\) los valores decimales de la fila \(i\) y \(s(i)\) su estación. Dos filas no vacías \(i\neq i'\) con \(s(i)=s(i')\) se consideraron equivalentes por contenido cuando pertenecían al mismo dominio temporal de comparación —igual marca asignada \(t_i^{\mathrm a}=t_{i'}^{\mathrm a}\) entre observaciones asignables, o pertenencia a una misma racha indeterminada con igual marca candidata \(t_i^{\mathrm c}=t_{i'}^{\mathrm c}\)— y satisfacían simultáneamente
\begin{equation}
  \sum_{j=1}^{7} a_{i,j} \ge 1,
  \qquad
  \mathbf{a}_i = \mathbf{a}_{i'},
  \qquad
  v_{i,j} = v_{i',j} \;\;\forall\, j \text{ tal que } a_{i,j}=1.
  \label{eq:equivalencia_exacta_fiuna}
\end{equation}
La consolidación se clasificó como completa cuando las siete variables estaban presentes (\(\sum_{j=1}^{7} a_{i,j}=7\)) y como parcial cuando existían campos ausentes comunes a ambas filas (\(1\le \sum_{j=1}^{7} a_{i,j}<7\)), situación característica de Cerrito por la ausencia sistemática de las tres variables meteorológicas. En cada clase de equivalencia se designó como representante a la primera aparición en el orden físico del archivo, tanto en repeticiones de filas aisladas como en bloques contiguos repetidos, manteniendo el vínculo explícito desde cada copia hacia su representante. Ningún par de observaciones con mediciones discrepantes fue promediado ni fusionado.

Separadas las rachas indeterminadas y vinculadas las copias exactas completas y parciales, desaparecen los retrocesos aparentes ocasionados por bloques repetidos en los archivos originales. Antes de construir las series regulares y sin aplicar ningún reordenamiento cronológico posterior, se verificó en el orden físico de adquisición —dentro de cada archivo anual y a través de las fronteras entre años consecutivos de una misma estación— que las marcas asignadas de las observaciones representantes fueran únicas, estrictamente crecientes y múltiplos enteros del paso nominal \(\delta=5\,\mathrm{min}\).

Para cada estación \(s\), sea \(B_s\) el conjunto ordenado de sus observaciones representantes con marca asignada no nula, con extremos \(t_{\min,s}^{\mathrm a}=\min_{i\in B_s} t_i^{\mathrm a}\) y \(t_{\max,s}^{\mathrm a}=\max_{i\in B_s} t_i^{\mathrm a}\). Se definió la retícula regular cerrada de cinco minutos
\begin{equation}
  \mathcal{G}_s = \left\{\, t_{\min,s}^{\mathrm a} + m\delta \;:\; m = 0, 1, \dots, \frac{t_{\max,s}^{\mathrm a}-t_{\min,s}^{\mathrm a}}{\delta} \,\right\},
  \label{eq:reticula_cinco_minutos_fiuna}
\end{equation}
acotada estrictamente al tramo cubierto por los archivos disponibles de cada emplazamiento, sin extrapolar períodos previos al inicio de su registro. Las observaciones de \(B_s\) se proyectaron sobre \(\mathcal{G}_s\) por correspondencia exacta de índice temporal, sin remuestreo por intervalos, agregación ni interpolación. Un indicador booleano de presencia distingue en \(\mathcal{G}_s\) las posiciones vacías —en las cuales no existe observación asignada y permanecen nulos el identificador de fila, el vector de disponibilidad y las siete variables— de las posiciones efectivamente observadas que presentan valores nulos únicamente en variables individuales no medidas.

La totalidad de las filas físicas leídas de los archivos originales (\(N_{\mathrm{fís}}\)) queda particionada de forma exhaustiva y mutuamente excluyente mediante el balance de conservación
\begin{equation}
  N_{\mathrm{fís}} = N_{\mathrm{vac}} + N_{B} + N_{B,\mathrm{vinc}} + N_{C},
  \label{eq:balance_conservacion_fiuna}
\end{equation}
donde \(N_{\mathrm{vac}}\) corresponde a las líneas terminales vacías, \(N_{B}\) a las observaciones representantes con marca asignada que ingresan en las retículas \(\mathcal{G}_s\), \(N_{B,\mathrm{vinc}}\) a las copias exactas vinculadas a su respectivo representante en \(B\) y \(N_{C}\) a las filas pertenecientes a rachas con hora asignada nula. La representación se materializó en cinco componentes complementarios (Tabla~\ref{tab:componentes_intermedio_fiuna}), lo que garantiza la reversibilidad hasta los tramos de bytes de cada archivo CSV original. La integridad del producto se comprobó mediante doble ejecución determinista con coincidencia exacta de huellas digitales, cotejo directo de cada valor decimal contra los archivos crudos y validación independiente a partir de las fuentes originales y las tablas de reglas.

\begin{table}[htbp]
  \centering
  \caption{Componentes de la representación reversible del producto intermedio propio de FIUNA.}
  \label{tab:componentes_intermedio_fiuna}
  \small
  \setlength{\tabcolsep}{5pt}
  \renewcommand{\arraystretch}{1.15}
  \begin{tabular}{@{}c p{2.7cm} p{3.1cm} p{6.2cm}@{}}
    \toprule
    Comp. & Denominación & Unidad y clave lógica & Contenido y función metodológica \\
    \midrule
    A & Registro físico de ingestión & Archivo y fila física de los CSV originales & Inventario de fuentes con huellas digitales, posición y longitud en bytes por línea, marcas original, candidata y asignada, destino en la partición~\eqref{eq:balance_conservacion_fiuna} y enlace al representante. \\
    B & Observaciones asignables & Estación y marca UTC asignada \(t_i^{\mathrm a}\) & Representantes únicos en orden creciente estricto, con las tres marcas temporales, vector de disponibilidad y las siete variables en precisión decimal exacta. \\
    C & Observaciones indeterminadas & Fila física en racha sin hora asignada & Registros de rachas no reconstruibles (\(t_i^{\mathrm a}=\varnothing\)), conservados con sus mediciones, orden físico, marca candidata, propuestas de ambas anclas y representante numérico interno. \\
    D & Retícula regular por estación & Estación y posición \(\tau \in \mathcal{G}_s\) cada \(5\,\mathrm{min}\) & Serie regular sobre \([t_{\min,s}^{\mathrm a}, t_{\max,s}^{\mathrm a}]\) con indicador explícito de presencia de observación, enlace al representante de B y conservación de nulos por variable sin interpolación. \\
    E & Registro de operaciones & Fila afectada y regla aplicada & Trazabilidad auditable de líneas vacías, normalizaciones léxicas de \(\mathrm{PM}_{10}\) con texto anterior y posterior, compensaciones horarias, decisiones por racha, consolidaciones y tablas rectoras. \\
    \bottomrule
  \end{tabular}

  \begin{minipage}{0.96\textwidth}
    \footnotesize
    \vspace{3pt}
    Los componentes se almacenan en formato columnar tipado con aritmética decimal exacta para las siete variables observadas. Ninguna fila física se elimina del registro A; las copias exactas vinculadas a B y las filas indeterminadas de C quedan excluidas de la retícula D sin pérdida de sus valores originales. Elaboración propia.
  \end{minipage}
\end{table}

---

## 3. Justificación de ecuaciones, tabla y ausencia de nueva figura en Metodología

### Ecuaciones seleccionadas (3 ecuaciones, numeradas correlativamente tras (4.1)–(4.4) de §4.3.1 como (4.5)–(4.7))

1. **Ecuación `eq:equivalencia_exacta_fiuna` — Condición de equivalencia exacta bajo patrón de disponibilidad:** imprescindible para definir con rigor matemático cuándo dos filas se consolidan (y cuándo no) y formalizar sin ambigüedad la diferencia entre consolidación completa ($\sum_j a_{i,j}=7$) y parcial ($1\le \sum_j a_{i,j}<7$), reproduciendo exactamente la función `consolidate` de `construir_producto.py` (ll. 180–210).
2. **Ecuación `eq:reticula_cinco_minutos_fiuna` — Definición de la retícula cerrada por estación $\mathcal{G}_s$:** necesaria para fijar los bordes exactos $[t_{\min,s}^{\mathrm a}, t_{\max,s}^{\mathrm a}]$ por estación, el paso $\delta=5\,\mathrm{min}$ heredado de §4.3.1 y la diferencia respecto de esquemas de remuestreo por intervalos (*bins*) o extrapolación a meses sin archivo, reproduciendo exactamente `grid(b)` en `construir_producto.py` (ll. 327–342).
3. **Ecuación `eq:balance_conservacion_fiuna` — Identidad de conservación física de registros:** formaliza en una línea que la transformación desde los CSV crudos hasta las tablas del producto es una partición exhaustiva y disjunta ($N_{\mathrm{fís}} = N_{\mathrm{vac}} + N_B + N_{B,\mathrm{vinc}} + N_C$), verificada por `assert counts["filas_fisicas"] == counts["vacias"] + counts["B"] + counts["B_vinculadas"] + counts["C_fisicas"]` (`construir_producto.py`, l. 316).

*Descarte de ecuaciones superfluas:* no se introduce una ecuación separada para la codificación entera del octeto `uint8` ($\sum_{j=0}^6 a_{i,j}2^j$) ni para la fórmula aritmética de clave interna `fila_uid = 1_000_000 * fuente_id + linea`, pues son detalles de implementación informática ya cubiertos conceptualmente por el vector binario $\mathbf{a}_i$ y la clave lógica `(archivo, línea)` de la Tabla A–E.

### Tabla seleccionada (1 tabla: `tab:componentes_intermedio_fiuna`)

- Es indispensable porque la estructura aprobada del Capítulo 4 especifica explícitamente la *«Representación reversible con tablas A–E»*, y presentar los cinco componentes en una tabla estructurada evita recargar la prosa con descripciones repetitivas de claves y columnas, a la vez que documenta con precisión cómo se articulan B, C y D con los registros de procedencia (A) y operaciones (E).

### Evaluación de figuras (recomendación: 0 figuras nuevas en §4.3.2)

- **No se recomienda añadir una figura metodológica en §4.3.2.** La Figura 4.1 ya presenta el flujo metodológico general, la Figura 4.2 la red espacial y la Figura 4.3 (al cierre de §4.3.1) el mecanismo temporal de dos anclas. La partición de filas y el paso a la retícula quedan completamente especificados mediante las ecuaciones `eq:equivalencia_exacta_fiuna`–`eq:balance_conservacion_fiuna` y la Tabla `tab:componentes_intermedio_fiuna`; un diagrama de cajas A–E resultaría redundante con la tabla inmediatamente contigua.
- **Figuras existentes en `CARACTERIZACION_DATOS/FIUNA` que se reservan íntegramente para Resultados (o discusión de §4.3.3):**

| Expediente de origen | Figuras archivadas | Motivo de reserva a Resultados / §4.3.3 |
|---|---|---|
| `VALORES_AMBIGUOS_PM10/figuras/` | `E01_2020-01-29.pdf` a `E18_2021-12-24.pdf` (18 figuras) | Muestran series empíricas de concentración y humedad en los 18 episodios donde ocurren los 94 tokens `d.ddd.ddd`; constituyen hallazgos observacionales. |
| `DUPLICADOS_IDENTICOS/figuras/` | `01_fila_repetida.pdf`, `02_secuencia_de_13.pdf`, `03_secuencia_de_9.pdf` | Ejemplifican casos empíricos concretos de filas aisladas y bloques repetidos de 13 y 9 filas en estaciones específicas. |
| `DUPLICADOS_RESIDUALES/figuras/` | `01_secuencia_superpuesta.pdf`, `02_ajuste_horario.pdf`, `03_caso_aislado.pdf` | Documentan hallazgos empíricos específicos en Cerrito (bloques superpuestos, E052 y tripleta D003). |
| `COBERTURA_RAW/figuras/` | `01_cobertura_mensual.pdf`, `02_cronologia_presencia.pdf`, `03_duracion_huecos.pdf` | Cuantifican la cobertura mensual, la cronología de presencia y la distribución empírica de huecos (incluidos los saltos periódicos de 25 min de 2020); corresponden al capítulo de resultados y se relacionan además con §4.3.3. |

---

## 4. Decisiones metodológicas del investigador efectivamente incorporadas

Todas las decisiones expuestas en la propuesta provienen del registro cerrado `PRODUCTO_INTERMEDIO_PROPIO/REGISTRO_DECISIONES.tsv` (D01–D12) y cuentan con verificación interna e independiente aprobada:

| Código interno | Decisión adoptada por el investigador | Reflejo metodológico en §4.3.2 |
|---|---|---|
| **D01–D02** | Ingestión íntegra de los 32 CSV con registro de bytes y huellas; exclusión de las líneas terminales vacías de la población observacional conservando su procedencia. | Conectado con §4.3.1 e integrado como término $N_{\mathrm{vac}}$ en el balance `eq:balance_conservacion_fiuna` y en los componentes A y E. |
| **D03** | Normalizar exclusivamente el primer punto de los tokens `d.ddd.ddd` archivados en $\mathrm{PM}_{10}$, preservando texto anterior y posterior sin redondeo binario. | Expuesto en el segundo párrafo de §4.3.2; se deslinda de la validación física/metrológica de picos de $\mathrm{PM}_{10}$ y humedad (reservada a §4.3.3). |
| **D04–D05** | Bloques compensatorios (22 de marzo + bloque de 6 filas de Cerrito del 8/10/2019) y cortes estacionales por estación. | Ya formalizados en §4.3.1; §4.3.2 recibe directamente $t_i^{\mathrm c}$ y registra su trazabilidad en E sin repetir la derivación. |
| **D06–D07** | Consolidación en observaciones asignables por igualdad decimal completa (7 campos) o parcial bajo idéntico patrón de disponibilidad (4 campos disponibles en Cerrito), reteniendo la primera aparición como representante en B y vinculando las copias desde A. | Formalizado en `eq:equivalencia_exacta_fiuna` y en el balance $N_B$ vs. $N_{B,\mathrm{vinc}}$. |
| **D08–D10** | Asignación en B de las rachas compatibles con dos anclas sin colisión y preservación en C de todas las filas de rachas indeterminadas con $t_i^{\mathrm a}=\varnothing$ (incluidos sus vínculos internos de igualdad parcial), fuera de la retícula D. | Articulado entre §4.3.1 y §4.3.2; explica por qué ninguna fila indeterminada contamina D ni se pierde físicamente. |
| **D11** | Construcción de la retícula regular de 5 minutos por estación entre su primera y su última marca asignada, sin interpolación, agregación ni imputación. | Formalizado en `eq:reticula_cinco_minutos_fiuna` y componente D, diferenciando hueco de retícula y campo nulo individual. |
| **D12** | Construcción directa e independiente respecto del producto intermedio publicado (`processed_data.csv`), circunscrita a estructura, tiempo y procedencia (conservando escalas originales, extremos e inversiones granulométricas). | Párrafo de apertura de §4.3.2 y nota de alcance hacia §4.3.3 y §4.3.5. |

> **Nota sobre la escala de la presión:** en el archivo técnico `ESQUEMA_DATOS.md` (redactado el 8 de diciembre de 2026) figuraba como pendiente conciliar documentalmente la unidad de presión. Dicha interpretación científica ya fue resuelta e incorporada por el investigador en §4.2.1 (presión barométrica local sin reducción al nivel del mar interpretada en hPa). El producto intermedio propio v1 conserva intactos los valores numéricos originales cercanos a $1000$, lo cual es plenamente coherente con §4.2.1.

---

## 5. Resultados cuantitativos verificados que se reservan para Resultados

Los siguientes valores empíricos están cerrados y verificados de manera coincidente en `RESULTADOS_VERIFICACION.md`, `VERIFICACION_INDEPENDIENTE.json` y los expedientes específicos. **No se incluyen en la prosa metodológica de §4.3.2** y quedan documentados aquí para la futura redacción del capítulo de Resultados:

1. **Balance físico exacto de los 32 archivos CSV (`2019–2021`):**
   - $N_{\mathrm{fís}} = 2\,901\,003$ filas físicas totales leídas de los 32 CSV ($772\,771$ en 2019 [10 archivos], $972\,287$ en 2020 [11 archivos] y $1\,155\,945$ en 2021 [11 archivos]).
   - $N_{\mathrm{vac}} = 72$ filas terminales vacías (`;;;;;;;;;`), distribuidas en bloques de 1 a 6 líneas al final de los 22 CSV de 2020 ($34$ filas) y 2021 ($38$ filas); $0$ en 2019. En las fronteras 2020→2021 las anclas fechadas contiguas distan exactamente $5\,\mathrm{min}$ y $\Delta I = +1$, confirmando ausencia de hueco observacional intermedio.
   - Filas con contenido observacional: $2\,900\,931$.
   - $N_B = 2\,897\,064$ observaciones representantes con marca UTC asignada única en **B** (incluidas las $33$ filas recuperadas de las 4 rachas compatibles con dos anclas `M021`, `M023`, `M028` y `M030` en Cerrito, 2020).
   - $N_{B,\mathrm{vinc}} = 1\,620$ copias exactas vinculadas desde **A** hacia representantes en **B**:
     - $1\,432$ excedentes por **igualdad completa** de los 7 campos (provenientes de $1\,382$ grupos que involucran $2\,814$ filas en las estaciones metropolitanas 1–10; incluyen tanto filas aisladas como 35 pares de bloques contiguos repetidos —34 en 2020 y 1 en 2021, de hasta 13 filas consecutivas— y 81 marcas con duplicados simultáneos en dos a cuatro estaciones, con concentración destacada el 23–25 de septiembre de 2019 con 255 grupos).
     - $188$ excedentes por **igualdad parcial** de los 4 campos disponibles ($\mathrm{PM}_1, \mathrm{PM}_{2,5}, \mathrm{PM}_{10}$ y batería, con temperatura, humedad y presión nulas) en Cerrito (`Estacion11`: $80$ en 2019, $65$ en 2020 y $43$ en 2021, distribuidos en 186 pares y 1 tripleta `D003`, incluidos tres bloques repetidos `E090`, `E119` y `E120`).
   - $N_C = 2\,247$ filas físicas en **C** correspondientes a las 36 rachas temporalmente indeterminadas de Cerrito ($2\,179$ filas en 35 rachas de 2020 y $68$ filas en 1 racha de 2021), con $2\,244$ representantes numéricos únicos tras vincular internamente 3 pares de igualdad parcial de 4 campos dentro de la racha `M032` (sin ingreso en **D**).
   - Comprobación exacta de cierre: $72 + 2\,897\,064 + 1\,620 + 2\,247 = 2\,901\,003$.

   > **Precaución para Resultados (anotada desde `DICTAMEN_4_3_1.md`, S4):** no mezclar los conteos de etapas distintas. Antes de separar las 40 rachas ($2\,240$ excedentes) y aplicar `E052` ($6$ colisiones), la serie UTC candidata presentaba $3\,866$ excedentes por marca ($1\,432 + 2\,240 + 188 + 6 = 3\,866$). Una vez aplicado `E052` y separadas las rachas en B/C, los excedentes asignables son exactamente $1\,620 = 1\,432 + 188$, con **cero** pares asignables discrepantes.

2. **Eliminación completa de retrocesos temporales sin reordenamiento (`sort`):**
   - La reconstrucción candidata previa a `E052` y a la consolidación presentaba $39$ enlaces consecutivos con diferencia temporal negativa en orden físico de archivo: $1$ desaparece con el bloque compensatorio `E052` en Cerrito ($39\to 38$), $35$ corresponden exactamente a la transición entre el final de la primera copia y el inicio de la segunda copia de los 35 bloques de duplicados completos ($38\to 3$), y los $3$ restantes corresponden a los bloques repetidos parciales `E090`, `E119` y `E120` de Cerrito ($3\to 0$). El conjunto resultante **B** tiene $0$ retrocesos en orden físico dentro de cada CSV y a través de todas las fronteras interanuales 2019→2020 y 2020→2021.

3. **Normalización léxica de $\mathrm{PM}_{10}$ y valores no numéricos:**
   - Exactamente $94$ registros presentan el patrón `d.ddd.ddd` (todos en $\mathrm{PM}_{10}$, en 2020 [$54$ casos] y 2021 [$40$ casos], agrupables en 18 ventanas temporales `E01`–`E18`, con máximo de 34 registros el 18 de septiembre de 2020 en cinco estaciones; 2 de los 94 forman un par duplicado idéntico `1.016.519` en Botánico).
   - Existe un único registro asignable con marca válida y las tres fracciones de material particulado no numéricas (`N/A`), en Botánico (`Estacion10`, 5 de noviembre de 2021 a las 21:55 hora escrita / 6 de noviembre 00:55 UTC, donde temperatura $22{,}2\,^\circ\mathrm{C}$ y variables ambientales sí están presentes).

4. **Dimensiones y estructura de ausencias en la retícula regular D (`5 min`):**
   - Total de posiciones de cinco minutos en $\bigcup_{s=1}^{11} \mathcal{G}_s$: $3\,090\,138$ posiciones ($284\,997$ a $289\,716$ por estación con archivos 2019–2021; $210\,528$ en Campus UNA con archivos 2020–2021).
   - Posiciones observadas (`hay_observacion = True`): $2\,897\,064$ ($93{,}75\,\%$ de la retícula acumulada).
   - Posiciones vacías (`hay_observacion = False`): $193\,074$ huecos de cinco minutos (concentrados principalmente en 2020, donde el análisis crudo documenta $34\,635$ huecos periódicos de 4 marcas / 20 minutos —separados típicamente 50 minutos entre inicios consecutivos en julio–septiembre de 2020, equivalentes a $138\,540$ posiciones ausentes— y un hueco máximo individual de $44\,095\,\mathrm{min}$ [30 días, 14 h y 55 min] en Botánico entre octubre y noviembre de 2020).
   - Posiciones observadas con al menos un campo individual nulo (`mascara_disponibilidad < 127`): $271\,272$ filas ($271\,271$ correspondientes a la totalidad de las observaciones asignadas de Cerrito por ausencia de las 3 variables meteorológicas, más $1$ fila en Botánico por las 3 fracciones `N/A`), que totalizan $271\,271\times 3 + 1\times 3 = 813\,816$ celdas de medición nulas en **B**.

5. **Contraste cuantitativo con el producto intermedio publicado (`processed_data.csv` de Recalde et al., 2026):**
   - Aunque el producto publicado también suma casualmente $3\,090\,138$ filas, retiene solo $2\,896\,048$ observaciones (frente a $2\,897\,064$ en **B**, además de las $2\,247$ preservadas en **C**) e introduce $194\,090$ posiciones vacías (frente a $193\,074$ en **D**): pierde $627$ filas fechadas al localizar directamente en `America/Asuncion`, convierte en nulos $93$ registros retenidos de $\mathrm{PM}_{10}\ge 1000\,\mu\mathrm{g\,m}^{-3}$, y elimina por primera aparición $4\,256$ duplicados de marca provenientes de $2\,005$ grupos en $436$ de los cuales al menos una variable cambiaba de valor entre la primera y la última fila.

---

## 6. Trazabilidad documental y reproducibilidad

Todas las operaciones descritas en §4.3.2 se verificaron en modo de solo lectura sobre los artefactos archivados en `CARACTERIZACION_DATOS/FIUNA/` (consolidados en el historial del repositorio de investigación desde el commit `bce973e`):

| Componente metodológico | Scripts, especificaciones y tablas rectoras verificadas |
|---|---|
| Especificación, esquema y decisiones D01–D12 | `CODEX/PRODUCTO_INTERMEDIO_PROPIO/ESPECIFICACION_METODOLOGICA.md` (SHA-256 `2a407f4177dda9ae0b4cab3edba81e6b607c8bbd19290e699e7ddbc004f0c4f5`); `ESQUEMA_DATOS.md` (SHA-256 `26fda56bb17a99222507869f6a27851e83988507480a6fc5be47819e682fb578`); `REGISTRO_DECISIONES.tsv` (SHA-256 `a495a0b4ba2da47626a0bae22c76904607dc309ba39d2ae2f95e21b9534a81ee`). |
| Constructor reproducible de A–E y retícula | `CODEX/PRODUCTO_INTERMEDIO_PROPIO/construir_producto.py` (SHA-256 `9c1637e06c73844d5cdc4b2c06cf18639aeec90852c1daa7eb840dd60a598e0c`): funciones `original_bytes`, `archive_pairs`, `add_clock`, `apply_runs`, `consolidate`, `events_for_rows`, `process_file` y `grid`. Tablas de salida `BALANCE_REGISTROS.tsv`, `LIMITES_RETICULA.tsv`, `MANIFIESTO_PRODUCTO.json` y `SHA256SUMS_DATOS.txt`. |
| Normalización léxica de $\mathrm{PM}_{10}$ | `CODEX/VALORES_AMBIGUOS_PM10/README.md`, `REGISTROS_AMBIGUOS.tsv`, `ACONTECIMIENTOS.tsv`, `graficar_acontecimientos.py`; expresión regular `r'\d\.\d{3}\.\d{3}'` verificada en `REFERENCIA_TEMPORAL/REVISION_CODEX/auditar_estructura.py` (l. 116). |
| Filas terminales vacías | `CODEX/FECHAS_AUSENTES/README.md`, `FILAS_SIN_FECHA.tsv`, `ANCLAS.tsv`, `BLOQUES_TERMINALES.tsv`, `estudiar_fechas_ausentes.py`. |
| Repeticiones completas, parciales y retrocesos | `CODEX/DUPLICADOS_IDENTICOS/README.md`, `estudiar_duplicados.py` (`numeric`, `repetitions`), `FILAS_COINCIDENTES.tsv`, `SECUENCIAS.tsv`; `CODEX/DUPLICADOS_RESIDUALES/README.md`, `PARES.tsv`, `RETROCESOS_VINCULADOS.tsv`; `CODEX/MARCAS_TEMPORALES_REPETIDAS/IGUALDADES_PARCIALES.tsv`; `CODEX/RETROCESOS_RESIDUALES/README.md`, `RETROCESOS_39.tsv`, `BALANCE.tsv`, `ENLACES_REMANENTES.tsv`, `estudiar_retrocesos.py`. |
| Contraste con intermedio publicado y cobertura cruda | `CODEX/PROCESAMIENTO_INTERMEDIO/README.md` (`auditar.py`, `verificar.py`, tablas de flujo y discrepancias); `CODEX/COBERTURA_RAW/README.md` (`analizar_cobertura.py`, `verificar_cobertura.py`). |
| Verificación interna y validación independiente | `CODEX/PRODUCTO_INTERMEDIO_PROPIO/verificar_producto.py` (SHA-256 `d526acd13064bc0a67ebb7d600fe34c6ca02b930ebf96e79a89e6df60b6459b0`), `RESULTADOS_VERIFICACION.md`, `VERIFICACION.json`; `ANTIGRAVITY/VALIDACION_PRODUCTO_INTERMEDIO_PROPIO/validar_independiente.py` (SHA-256 `dfd567791cddcac97b5d11b8c7271e4765103a965971c721c37179bc5d113006`), `README.md` y `VERIFICACION_INDEPENDIENTE.json`. |

### Detalles técnicos menores preservados en el expediente (para la validación independiente)

1. **Ámbito por archivo frente a ámbito por estación en `consolidate`:** en `construir_producto.py`, `consolidate` agrupa dentro de cada archivo anual `(estacion, anio)` y prefiltra mediante `f.utc_candidata.duplicated(keep=False)`. Esta implementación equivale exactamente a consolidar sobre toda la serie histórica de la estación porque: (i) las 4 rachas asignadas por dos anclas se verificaron libres de colisiones externas y mutuas en `apply_runs`, y (ii) al concatenar las tablas anuales `B` de cada estación en orden físico (`ll. 366–368`), `grid(b)` verifica `np.all(np.diff(observed) > 0)`, demostrando que no existe ninguna colisión de `utc_asignada` entre archivos anuales distintos de una misma estación.
2. **Alcance complementario de `verificar_producto.py` y `validar_independiente.py`:** mientras que `verificar_producto.py` comprueba tramos de bytes, igualdad decimal de todas las filas de B, copias vinculadas y C contra los CSV originales, paso constante de $300\,\mathrm{s}$ en D y determinismo byte a byte entre dos corridas completas (65 archivos con idéntico SHA-256), `validar_independiente.py` añade la recomputación independiente de las tres marcas temporales desde `(fecha, hora)` y las tablas rectoras, la verificación bit a bit de `mascara_disponibilidad` frente a las siete columnas, la igualdad en los tres pares parciales internos de `M032` en C y la presencia observada en ambos extremos de D (`hay_observacion[0]` y `hay_observacion[-1]`). La frase final propuesta en §2 recoge con precisión ambos niveles sin sobreacreditar a ninguno por separado.

---

## 7. Comprobaciones pendientes y puntos sometidos a discusión con el investigador

1. **Localizador bibliográfico puntual pendiente (heredado de §4.3.1, P3):** en `PROCESAMIENTO_INTERMEDIO/README.md` se consigna «§7.4, paso 1, p. 9» de Recalde et al. (2026) para la descripción del producto intermedio publicado. En la redacción propuesta en §2 se cita únicamente `\cite{recalde2026eadatos}` sin número de paso, por lo que no introduce ningún localizador no verificado en el manuscrito; el cotejo puntual del número de paso sobre `Recalde2026.pdf` permanece anotado en el expediente.
2. **Causas operativas no documentadas en la fuente original:** la falta de bitácoras de firmware, tarjeta SD y recepción MySQL impide atribuir el mecanismo físico o informático que generó los bloques duplicados contiguos, el formato `d.ddd.ddd` para $\mathrm{PM}_{10} \ge 1000\,\mu\mathrm{g\,m}^{-3}$ o los huecos periódicos de 25 minutos en 2020. La propuesta describe estrictamente su estructura verificada y su tratamiento reversible, sin especular sobre su origen.
3. **Correspondencia con matrices históricas de experimentos previos (para §§4.3.5 y 4.6):** la exposición de §4.3.2 documenta la construcción de `fiuna_intermedio_propio_v1`. Confirmar qué experimentos previos almacenados en `cluster` emplearon productos anteriores y cuáles se evaluarán o contrastarán sobre derivados de `v1` queda reservado para la etapa en que se recupere el acceso a `cluster` (unidades 4.3.5 y 4.6).
4. **Decisiones editoriales a confirmar con el investigador antes de la validación independiente / incorporación:**
   - ¿Aprueba la inclusión de las **tres ecuaciones** (`eq:equivalencia_exacta_fiuna`, `eq:reticula_cinco_minutos_fiuna`, `eq:balance_conservacion_fiuna`) y la **Tabla A–E** (`tab:componentes_intermedio_fiuna`), manteniendo **cero figuras nuevas** en §4.3.2?
   - ¿Está de acuerdo con reservar íntegramente los conteos empíricos del balance ($2\,901\,003$ filas, $1\,432$ copias completas, $188$ parciales, $94$ normalizaciones, $193\,074$ huecos, etc.) al capítulo de Resultados, manteniendo §4.3.2 libre de cifras diagnósticas adelantadas?

No se modificó el manuscrito (`tesis_maestria`) ni documentos previamente aprobados. No se inició §4.3.3 ni se realizaron commits o pushes. Propuesta detenida para discusión con el investigador y posterior validación independiente.
