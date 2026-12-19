# Consolidación científica y editorial de §4.3.3. Estabilidad instrumental y representatividad de los registros

**Fecha:** 19 de diciembre de 2026.  
**Estado:** fundamentos científicos y tres ecuaciones aprobados por el investigador tras discusión personal y validación independiente. Incorporación provisional para revisión editorial personal.  
**Base del manuscrito:** `15a5dd4`, con §§4.3.1–4.3.2 incorporadas definitivamente.

## 1. Planteamiento conceptual

### Aprobación y preservación documental

Se preservan íntegros [PROPUESTA_4_3_3.md](PROPUESTA_4_3_3.md) (SHA-256 `47f49910d9c53bd9bd9dffb0ef769944c5b9e142437524198cfd1537685efd59`) y [DICTAMEN_4_3_3.md](DICTAMEN_4_3_3.md) (SHA-256 `57e3fd5f663653c71b3b41870d98928ef75754423873ba237904606ef9268413`). El dictamen confirmó las fórmulas y los criterios descriptivos, identificó E1 y precisó P1–P4. El investigador aprobó su incorporación provisional.

| Decisión | Aplicación |
|---|---|
| E1 | Estratos de HR para PM₂,₅ y PM₂,₅/PM₁₀ exclusivamente. Se conserva el cálculo archivado. |
| P2 | Notación $c_{i,d}$ y coma decimal en los subíndices de las ecuaciones (4.9)–(4.10). |
| P3 | Cláusula de comparación contextual e indicación del análisis de coherencia espacial posterior. |
| P1 y P4 | Relación entre notaciones y poblaciones precisada en §3; denominadores archivados reservados en §4. |
| Composición | Tres ecuaciones automáticas con etiquetas; citas simples existentes; ninguna tabla ni figura nueva en el manuscrito. |

### Fundamento conceptual

El objeto de esta unidad es establecer qué procedimientos permitieron examinar la continuidad de la red, la coherencia de las concentraciones exportadas por los OPC-N2 y sus cambios temporales, como fundamento para la posterior selección de observaciones. Se conserva el título aprobado. La evaluación realizada es indirecta y caracteriza las lecturas y la cadena de adquisición. La determinación de errores metrológicos absolutos requeriría mediciones de referencia y antecedentes por instrumento.

| Contenido científico | Fundamento y procedimiento ejecutado |
|---|---|
| Cobertura y continuidad | Cadencia nominal de cinco minutos y extensión efectiva de cada archivo. Conteos diferenciados de marcas únicas, PM₂,₅ numérico, huecos y coincidencias entre estaciones. |
| Estabilidad de niveles y extremos | Distribuciones mensuales y anuales, cuantiles empíricos, colas relativas, cambios entre meses, ceros y corridas constantes. Contraste de sensibilidad al soporte temporal y a marcas repetidas. |
| Consistencia granulométrica | Carácter acumulativo de las tres fracciones nominales. Orden de las concentraciones, cocientes, diferencias exactas, igualdad positiva, ceros triples y persistencia de las transiciones. |
| Humedad y plausibilidad física | Asociación entre HR concurrente y lecturas de PM, reconocida sensibilidad de los OPC a las propiedades del aerosol y al crecimiento higroscópico. Contraste descriptivo por estratos y examen separado de las transformaciones del depósito publicado. |
| Representatividad | Comparación contextual con otras estaciones, niveles y variables simultáneas; evaluación del soporte de cada diagnóstico. Las diferencias entre emplazamientos no constituyen una colocación metrológica. |

Los estudios archivados preceden a la reconstrucción temporal y la normalización definitiva descritas en §§4.3.1–4.3.2. Utilizaron las marcas escritas, las filas fechadas y los textos numéricos interpretables entonces. Esto determina los denominadores y el alcance temporal de sus resultados. El producto intermedio propio conserva desde entonces las concentraciones extremas y las relaciones granulométricas, sin corrección física ni agregación. La normalización léxica de PM₁₀ ya aprobada implica que los diagnósticos numéricos originales de esa fracción no abarcan exactamente la misma población que el producto intermedio. No se han recalculado sobre este último.

### Fundamentos documentales

- Recalde et al. (2026), `recalde2026eadatos`, Tabla 1, p. 5, §§7.1–7.3, pp. 7–8, y Limitations, p. 15 (paginación impresa y PDF coincidentes). Documentan instrumentación, adquisición, calibración de fábrica y validación previa declaradas, además de posible variación de precisión. El expediente instrumental registra la ausencia de historial longitudinal por cabezal en las fuentes recuperadas. §4.2.1 ya contiene la descripción de calibración.
- Crilley et al. (2018), `crilley2018eaopc`, §3.3, pp. 715–717 / PDF 7–9, ecs. (4)–(5), y Fig. 9 y discusión, pp. 717–719 / PDF 9–11. El expediente anterior examinó una campaña con OPC-N2 y comparaciones con referencia, así como los efectos de la humedad sobre las lecturas y la distribución granulométrica. Sustenta el interés del diagnóstico, sin extrapolar coeficientes ni atribuir a FIUNA la deriva observada en otra campaña. Los fundamentos ópticos e higroscópicos ya desarrollados en el Capítulo 2 se mantienen.
- Recalde et al. (2026), §7.4, p. 9 / PDF 9, y cuaderno publicado `CorrectionCalculation.ipynb`. De aquí procede el corte descriptivo de HR del 80 %. La investigación previa comprobó la diferencia entre las expresiones de corrección declarada y ejecutada por los autores. Esta diferencia es relevante para interpretar el producto externo, no para establecer un factor propio.
- La definición de soporte, los cuantiles, los umbrales descriptivos de corridas y las comparaciones antes y después de transiciones son procedimientos propios documentados en los programas y tablas de los expedientes. No se presentan como criterios normativos o umbrales de aceptación metrológica.

## 2. Redacción consolidada

### 4.3.3. Estabilidad instrumental y representatividad de los registros

La caracterización de los registros de FIUNA comprendió el análisis de la continuidad temporal, las distribuciones de las concentraciones, la consistencia entre fracciones granulométricas y la evolución de la respuesta de cada estación. Estos procedimientos se aplicaron inicialmente a los registros originales, con las marcas temporales tal como fueron exportadas. Se conservaron las filas fechadas y las distintas observaciones asociadas a una misma marca. En cada diagnóstico numérico se utilizaron los campos interpretables y finitos requeridos por el cálculo.

La cobertura temporal se evaluó por estación, año y mes. Para cada archivo se consideraron las posiciones de cinco minutos comprendidas entre la primera y la última marca registrada, y para cada mes se utilizó la intersección de este intervalo con el mes calendario. Sean $N_{\mathrm{esp}}$ el número de posiciones esperadas, $N_{\mathrm{reg}}$ el número de posiciones con al menos un registro y $N_{\mathrm{num}}$ el número de posiciones con al menos una concentración numérica de $\mathrm{PM}_{2,5}$. Se calcularon las coberturas porcentuales

$$
C_{\mathrm{reg}}=100\frac{N_{\mathrm{reg}}}{N_{\mathrm{esp}}},
\qquad
C_{\mathrm{num}}=100\frac{N_{\mathrm{num}}}{N_{\mathrm{esp}}}.
\tag{4.8}
$$

El segundo indicador permite reconocer ausencias de la variable objetivo aun cuando exista un registro. Se identificaron además las secuencias consecutivas de posiciones ausentes y sus duraciones. Un hueco de $k$ posiciones representa $k\delta$ minutos sin registro, donde $\delta=5\,\mathrm{min}$. Se examinó la periodicidad de los huecos, su coincidencia entre estaciones en los intervalos comunes y la evolución de los identificadores en el orden original, con el propósito de distinguir discontinuidades localizadas de patrones compartidos por varios nodos.

Para las tres fracciones de material particulado se calcularon distribuciones mensuales y anuales mediante cuantiles de la distribución empírica, medidas de dispersión, mínimos y máximos. Se registraron las frecuencias de ceros y de valores negativos. La frecuencia de concentraciones extremas se examinó mensualmente tomando como referencia el percentil 99,9 de cada fracción y estación durante todo su período registrado. También se identificaron las diez mayores lecturas por estación y fracción, conservando su vínculo con el registro original. Este percentil define una cola relativa a la distribución observada y se utilizó exclusivamente con fines descriptivos.

Los cambios de nivel se estudiaron mediante comparaciones entre meses consecutivos y entre el mismo mes calendario de distintos años. Como comprobación de sensibilidad se consideraron las comparaciones entre meses completos con cobertura temporal de al menos el 95 % en ambos períodos. Se examinó asimismo la influencia de las marcas repetidas sobre las distribuciones, asignando en un cálculo complementario un peso total unitario a cada marca, distribuido uniformemente entre sus filas elegibles. La comparación principal utilizó las filas como unidades de observación.

Se identificaron secuencias de lecturas exactamente iguales dentro de cada canal de partículas. Para establecer su duración se exigieron marcas consecutivas separadas por cinco minutos y, en presencia de varias filas en una misma marca, concordancia numérica de todas ellas para el canal considerado. Los huecos y las discrepancias interrumpieron las secuencias. La duración entre la primera y última marca de una secuencia de $k$ posiciones fue de $(k-1)\delta$. Se examinaron también los casos persistentes de concentraciones nulas en relación con las demás variables del mismo nodo y con las mediciones coetáneas de otras estaciones.

La naturaleza acumulativa de las fracciones permite evaluar la consistencia interna mediante la relación $\mathrm{PM}_1\leq\mathrm{PM}_{2,5}\leq\mathrm{PM}_{10}$ en las lecturas simultáneas. Se examinaron tanto los pares comparables como las tripletas completas. Para cuantificar la proporción relativa de las fracciones se calcularon los cocientes $\mathrm{PM}_1/\mathrm{PM}_{2,5}$, $\mathrm{PM}_{2,5}/\mathrm{PM}_{10}$ y $\mathrm{PM}_1/\mathrm{PM}_{10}$ en cada registro con ambas concentraciones numéricas y denominador positivo. Los denominadores elegibles se contabilizaron junto con cada resumen, dada su sensibilidad a la frecuencia de ceros.

Sea $c_{i,d}$ la concentración de la fracción de diámetro nominal $d$, expresada en $\mu\mathrm{g}\,\mathrm{m}^{-3}$, en el registro $i$. Para estudiar la separación entre fracciones consecutivas se definieron

$$
\Delta_{i,2{,}5}=c_{i,2{,}5}-c_{i,1},
\qquad
\Delta_{i,10}=c_{i,10}-c_{i,2{,}5}.
\tag{4.9}
$$

Las diferencias se calcularon con la precisión decimal de los registros originales y se resumieron por día mediante cuantiles. Se distinguieron las igualdades entre fracciones positivas de las coincidencias en cero. Para un par ordenado de fracciones nominales $(d_l,d_u)$, la frecuencia de igualdad positiva dentro del conjunto de pares con ambas concentraciones mayores que cero se calculó como

$$
f_{d_l,d_u}=
\frac{\#\{i:c_{i,d_l}=c_{i,d_u}>0\}}
{\#\{i:c_{i,d_l}>0,\ c_{i,d_u}>0\}},
\tag{4.10}
$$

con ambos campos numéricos y finitos. Se calcularon asimismo las frecuencias de igualdad sobre todos los pares comparables y de ceros simultáneos en las tripletas completas. La comparación ponderada por marca permitió examinar el efecto de las repeticiones sobre estos indicadores.

Para localizar cambios persistentes se identificaron períodos de al menos cuatro días consecutivos en los que las igualdades positivas alcanzaban el 50 % o el 90 % de los pares positivos, o las tripletas en cero alcanzaban el 10 %, el 25 % o el 50 % de las tripletas completas. Cada día debía contener al menos 144 marcas registradas y 30 pares positivos o tripletas completas, según el indicador. Los puntos de interés se seleccionaron mediante la inspección de las series y se contrastaron las distribuciones en ventanas de siete y catorce días a ambos lados de cada punto. Se examinaron además las lecturas originales en torno a las transiciones y se compararon con la evolución diaria de las otras estaciones seleccionadas para contextualizar los cambios de cada estación. El análisis de coherencia espacial se desarrolla en la subsección siguiente.

La reducción de la separación granulométrica puede estar relacionada con los niveles de concentración y la precisión de los valores exportados. Por ello se compararon las frecuencias de igualdad positiva dentro de intervalos de concentración de la fracción superior y se evaluó su sensibilidad al redondeo a centésimas y décimas de $\mu\mathrm{g}\,\mathrm{m}^{-3}$. Se examinaron también las magnitudes de las diferencias positivas y sus dígitos finales. Estos cálculos permitieron caracterizar la separación observable entre las lecturas y su dependencia del nivel de concentración.

La humedad relativa puede modificar la respuesta de los contadores ópticos por el crecimiento higroscópico y las propiedades ópticas de las partículas (Crilley et al., 2018). Para examinar su relación con los registros de FIUNA se compararon las distribuciones mensuales de $\mathrm{PM}_{2,5}$ y del cociente $\mathrm{PM}_{2,5}/\mathrm{PM}_{10}$ en los estratos de humedad relativa concurrente de hasta el 80 % y superior al 80 %, siguiendo el umbral empleado por Recalde et al. (2026) en el procesamiento de su conjunto de datos. Las observaciones sin humedad registrada se contabilizaron por separado, incluido Cerrito. Se consideraron las diferencias de nivel entre estratos y la evolución temporal de cada uno durante los cambios observados. La comparación refleja conjuntamente la respuesta del instrumento y las variaciones atmosféricas y de composición del aerosol asociadas a las condiciones de humedad.

Se examinó por separado el procedimiento de corrección por humedad del producto publicado y su efecto sobre la escala de las concentraciones y la consistencia granulométrica. Se compararon los valores originales, interpolados y corregidos, teniendo en cuenta que el procesamiento de las distintas fracciones y las variables meteorológicas empleadas difiere entre columnas. La evaluación de estabilidad se basó en las concentraciones de los registros originales.

La interpretación de las discontinuidades se apoyó en la convergencia entre cambios de nivel, persistencia de ceros, reducción de la separación granulométrica, continuidad de los demás canales y comparación con la evolución de otras estaciones. Estas señales permiten identificar períodos que requieren especial atención al valorar la representatividad de las mediciones. Su origen puede involucrar tanto la cadena de medición como las condiciones atmosféricas y locales. En ausencia de comprobaciones metrológicas concurrentes por instrumento, se mantuvieron las escalas de concentración, los extremos y las relaciones granulométricas en el producto intermedio descrito en la sección anterior. La definición de las observaciones admisibles para la construcción de las series horarias se desarrolla posteriormente.

## 3. Ecuaciones y elementos gráficos

Se conservan las tres ecuaciones aprobadas (4.8)–(4.10), numeradas automáticamente en LaTeX, a continuación del balance (4.7). Se mantiene $i$ como índice de registro, $\delta$ como paso nominal y la distinción entre marca original y asignada de las subsecciones anteriores. Las dos coberturas se calculan únicamente cuando $N_{\mathrm{esp}}>0$; la frecuencia de igualdad queda indefinida cuando su denominador es cero. La notación $c_{i,d}$ identifica por diámetro nominal las lecturas numéricas interpretables de los registros originales utilizadas en estos diagnósticos. Se corresponde con los canales de partículas del vector $\mathbf v_i$ de §4.3.2, indexado por variable $j=1,\dots,7$, cuando el campo era interpretable antes de la normalización. Para los 94 textos ambiguos de PM₁₀, $c_{i,10}$ no estaba definido en estos diagnósticos, aunque su valor normalizado se conserva en el producto intermedio. Los índices y poblaciones son por tanto distintos. La coma decimal se conservará en la denominación de PM₂,₅ y las magnitudes en español.

Las definiciones estadísticas ordinarias, los cocientes y la duración de las corridas pueden expresarse en línea. El procedimiento puede comprenderse con las ecuaciones propuestas y la descripción de los criterios. La exposición propuesta prescinde de una tabla metodológica adicional y de una figura nueva; la Tabla 4.3 ya documenta los componentes y los vínculos con los registros originales. Los cuadros exhaustivos de parámetros permanecen en el expediente.

## 4. Trazabilidad y parámetros efectivos

Raíz de las rutas siguientes: `CARACTERIZACION_DATOS/FIUNA/CODEX/`. Los parámetros provienen de los expedientes y programas existentes, sin ejecutar nuevamente los cálculos.

| Procedimiento | Archivo rector y evidencia |
|---|---|
| Cobertura | `COBERTURA_RAW/README.md`, `analizar_cobertura.py`, `verificar_cobertura.py`. Tablas `estacion_anio.tsv`, `cobertura_mensual.tsv`, `huecos.tsv`, `coincidencia_pares.tsv`, `transiciones_id.tsv`, `intervalos_entre_saltos25.tsv`. Retícula de marcas escritas; extremos por archivo incluidos al pertenecer a la retícula. Tramos fuera del intervalo separados; coausencias sobre soporte común por pares. |
| Distribuciones y extremos | `ESTABILIDAD_INSTRUMENTAL_RAW/analizar_estabilidad.py`, funciones `load_file`, `summaries`, `comparisons` y `execute`; `concentraciones_mensuales.tsv`, `concentraciones_anuales.tsv`, `umbrales_extremos.tsv`, `extremos_por_estacion.tsv`, `sensibilidad_repetidas.tsv`, `comparaciones_mismo_mes.tsv`, `cambios_meses_consecutivos.tsv` en `tablas/`. Cuantiles por inversa de la distribución empírica (P1, P5, P25, P50, P75, P90, P95, P99, P99,9), rango intercuartílico, MAD sin escalar y desviación estándar con divisor $n-1$. Cola estrictamente superior al P99,9 estación/fracción. Los máximos y estratos de humedad usan peso por fila. |
| Ceros, orden y constancia | Mismo programa, `order_checks`, `constant_runs`; tablas `orden_mensual.tsv`, `frecuencia_constancia.tsv`, `distribucion_corridas_constantes.tsv`, `corridas_constantes_12_o_mas.tsv`, `cocientes_mensuales.tsv`, `soporte_cocientes.tsv`. Corridas maximales de dos o más marcas; detalle de 12 o más. La ponderación por marca se realiza para cada diagnóstico según sus propias filas elegibles. |
| Caso focal de constancia | `ESTABILIDAD_INSTRUMENTAL_RAW/foco_estacion3.py`, `tablas/estacion3_*.tsv`. Comparación de una corrida de ceros triples con ID, otros canales y registros coetáneos de las demás estaciones. |
| Diferencias y transiciones | `TRANSICIONES_GRANULOMETRICAS_RAW/analizar_transiciones.py`, `contrastar_ventanas.py`, funciones `runs`, `contiguous_window`, `reference_band`, `pooled_reference`, `resolution`. `ventanas.tsv` conserva las diez anclas de las estaciones 2, 3, 4, 6 y 11. `tablas/diario.tsv`, `anual.tsv`, `rachas_diarias.tsv`, `contrastes_ventanas.tsv`, `comparadores_diarios.tsv`, `comparadores_ventanas.tsv`, `detalle_horario.tsv`, `detalle_cinco_minutos.tsv`. Ventanas semiabiertas $[a-L,a)$ y $[a,a+L)$ con $L=7,14$ días. Detalle de ±36 h (resúmenes horarios exploratorios) y ±8 h (lecturas). Comparadores 1, 5, 7, 8, 9 y 10. Banda de rango de medianas diarias con al menos tres comparadores y 144 marcas por comparador; contraste por ventanas usa medianas de medianas diarias, omitiendo el día del ancla. |
| Cuantización | Mismo programa, `resolucion_ventanas.tsv`, `digitos_ventanas.tsv`. Diferencias en enteros de milésimas de µg/m³. Franjas de la fracción alta en µg/m³: $0<x\leq0{,}1$, $0{,}1<x\leq1$, $1<x\leq5$, $5<x\leq10$, $10<x\leq25$ y $x>25$. Pruebas de franjas y redondeo restringidas a las ventanas de 14 días. Redondeo a 0,01 y 0,1 con redondeo hacia arriba en el punto medio. Guarda empates inducidos en cero. Sin modificación de los originales. |
| Humedad | `ESTABILIDAD_INSTRUMENTAL_RAW/analizar_estabilidad.py`, `humidity`, `tablas/estratos_hr.tsv`; `ANTECEDENTES_INSTRUMENTALES.md`. HR cruda concurrente ≤80 %, >80 % y ausente. No se suplió HR de Cerrito en este diagnóstico. |
| Producto publicado | `PROCESAMIENTO_FINAL/README.md`, `auditar.py`, `verificar.py`; `CorrectionCalculation.ipynb`, celda 1, líneas 202–250 y 477–478; §7.4 del artículo, p. 9. Cotejo de las escalas, las inversiones y la procedencia del suplemento meteorológico. |
| Preservación propia | `PRODUCTO_INTERMEDIO_PROPIO/ESPECIFICACION_METODOLOGICA.md`, `REGISTRO_DECISIONES.tsv` (D12, alcance estructural), `MANIFIESTO_PRODUCTO.json` y `RESULTADOS_VERIFICACION.md`. Conservación de extremos e inversiones sin interpolación, modificación por humedad ni agregación. |

### Resultados archivados que delimitan la interpretación

Los siguientes resultados pertenecen a las inspecciones sobre los CSV originales y se reservan para su exposición cuantitativa posterior. El dictamen (P4) comprobó que se contabilizaron 3.090.258 posiciones esperadas en los crudos, frente a 3.090.138 posiciones de la retícula del producto intermedio. Las marcas únicas originales fueron 2.896.675 y las observaciones asignadas, 2.897.064. Se conservarán los denominadores propios de cada etapa al redactar Resultados.

- Cobertura: 99,6607 % en 2019 (diez archivos con intervalos parciales), 83,6182 % en 2020 y 99,9127 % en 2021. La periodicidad y coincidencia de los huecos de cuatro posiciones en 2020 merecen exposición conjunta con su contexto temporal. Fuente: `COBERTURA_RAW/README.md` y tablas citadas. La causa de las ausencias no quedó identificada.
- Orden y extremos: las 2.900.836 tripletas numéricas comparables de las inspecciones originales respetaron el orden acumulativo. Los 94 textos ambiguos de PM₁₀, todavía excluidos de los cálculos en aquel momento, fueron normalizados en la etapa posterior. El máximo numérico de PM₁₀ de aquella inspección fue 7.349,199 µg/m³, registrado con HR 97,4 %. La coincidencia no discrimina contaminación real, respuesta higroscópica o incidencias instrumentales. Los ceros triples persistentes, especialmente en estación 3, y los descensos de nivel en la red son resultados distintos.
- Transiciones: las estaciones 2, 3, 4, 6 y 11 fueron seleccionadas por su evolución observada. En algunas, la compresión granulométrica precede al descenso de nivel y en otras lo acompaña. Las igualdades positivas no se explican únicamente por los ceros. Los contrastes de franjas y redondeo no establecen el tamaño mínimo resoluble metrológicamente ni permiten inferir la causa de la compresión.
- Humedad: el contraste por estratos presenta diferencias de signo entre estaciones y meses. Los descensos localizados se observan también al separar los dos estratos. Es una asociación observacional, no una estimación de la contribución causal de HR.
- Inversiones del producto externo: el cuaderno genera siete inversiones PM₂,₅–PM₁₀ tras interpolar ambas columnas separadamente. La comparación PM₁ original frente a PM₂,₅ corregido mezcla escalas de tratamiento y produce 898.076 desigualdades. El producto publicado aplica, para HR porcentual $r>80$, $P\exp[-0,25(r-40)]$ a PM interpolado. El artículo describe $P/[1+0,014(r-40)]$. Ninguna fórmula se empleó en el producto propio. El suplemento de HR y temperatura para Cerrito proviene de una consulta externa cuyo punto se encuentra a aproximadamente 290 km de las coordenadas asociadas al depósito; su reconstrucción independiente fue parcial. Estos resultados proceden de `PROCESAMIENTO_FINAL/README.md` y deben identificarse por columna, soporte y procesamiento. No trasladar la discordancia a la interpretación de las lecturas originales.

### Figuras existentes para Resultados

Se recomienda recuperar, en función de la exposición final, las figuras siguientes; ninguna se necesita para explicar las operaciones metodológicas en esta subsección.

- `COBERTURA_RAW/figuras/`: cobertura mensual y cronología de ausencias para describir el soporte efectivo.
- `ESTABILIDAD_INSTRUMENTAL_RAW/figuras/01_niveles_y_dispersion.pdf` y `03_anomalias_mensuales.pdf`: evolución de niveles, ceros y otras incidencias; seleccionar paneles según las preguntas de caracterización.
- `TRANSICIONES_GRANULOMETRICAS_RAW/figuras/03_cronologia_estaciones_prioritarias.pdf` y `04_detalles_horarios_y_cinco_minutos.pdf`: cronología de las transiciones y su escala temporal, especialmente los casos abruptos. Las figuras 01 y 02 del mismo expediente ofrecen el contexto de red.
- `ESTABILIDAD_INSTRUMENTAL_RAW/figuras/04_contexto_humedad.pdf` y `05_foco_estacion3.pdf`: contraste por HR y comprobación contextual de una corrida de ceros triples.

La selección final deberá distinguir resultados a partir de las marcas originales de los que eventualmente se produzcan sobre las marcas asignadas.

## 5. Decisiones y comprobaciones pendientes

**Decisiones ya ejecutadas y preservadas.** Se conservaron las filas fechadas, las concentraciones interpretables y sus extremos en los diagnósticos. Las ponderaciones, cortes de cobertura, umbrales de igualdad y colas estadísticas solo definieron resúmenes o análisis de sensibilidad. El producto propio aprobado normaliza exclusivamente el formato numérico documentado y organiza el tiempo y la procedencia. Conserva las concentraciones sin filtrado físico. Los verificadores archivados cotejaron totales y reglas de lectura, orden y corridas con analizadores independientes; esas comprobaciones reproducibles se distinguen de una validación metrológica.

**Comprobaciones diferidas y límites para etapas posteriores.**

1. La exposición retrospectiva de los diagnósticos sobre las marcas escritas queda aprobada. Al recuperar capacidades de cálculo, determinar qué resultados de caracterización deben recalcularse sobre el producto propio, especialmente cobertura reconstruida, extremos de PM₁₀ una vez normalizados y transiciones cercanas a cambios de fecha u hora. No transferir automáticamente los denominadores y cifras de los crudos.
2. Resolver posteriormente la admisibilidad de ceros persistentes, igualdades positivas, escalones y extremos, atendiendo a su soporte y al propósito de cada análisis. Los expedientes no contienen una regla final de exclusión por estación o período, de recorte de concentraciones ni de corrección higroscópica. Conservar las observaciones originales y distinguir eventuales máscaras de uso de modificaciones numéricas.
3. La documentación recuperada carece de bitácoras individualizadas, colocaciones contemporáneas y resultados de comprobación metrológica longitudinal. Si se recuperan, podrán ayudar a discriminar cambios instrumentales y físicos. La contrastación entre registros de emplazamientos distintos queda en §4.3.4 conforme a la estructura aprobada; MADES permanece aplazada mientras no se recupere el acceso a cluster.
4. Mantener los localizadores de Recalde y Crilley recuperados en los expedientes. Antes de incorporar la redacción, cotejar las citas simples con sus claves existentes y la correspondencia con los pasajes ya examinados. La referencia a Hojaiji et al. (2017) en el artículo, §7.4, sigue sin comprobación de texto completo en el expediente. No hace falta citarla ni incorporar la nota AAN 003 de oxígeno en esta subsección. Tampoco se atribuye a los CSV originales la calibración remota de AMARU, descrita posteriormente (PDF 1, texto bajo Fig. 1), cuya aplicación histórica no está documentada.
5. Las tres ecuaciones y la reserva de cifras y figuras empíricas para Resultados quedan aprobadas. Los criterios diarios (144 marcas, 30 pares o tripletas, cuatro días) y el control mensual ≥95 % ya se ejecutaron como diagnósticos descriptivos y no deben confundirse con criterios de admisibilidad horaria.

**Deslinde según la estructura aprobada.** §4.3.4 tratará la comparación entre registros y el soporte espacial, incluido el contraste FIUNA–MADES. §4.3.5 establecerá la construcción del producto horario y la admisibilidad de observaciones: intervalo, etiqueta temporal, mínimo de cobertura, agregación, tratamiento de faltantes y máscaras de calidad. Los resúmenes horarios de las ventanas de transiciones fueron acercamientos exploratorios de las series originales y no definen ese producto. No se ha iniciado ninguna de estas unidades.

---
La consolidación se apoya en el trabajo archivado y en la metodología efectivamente ejecutada. La aprobación científica y la validación independiente están completadas. Queda pendiente la revisión editorial personal.

## 6. Incorporación provisional y verificación editorial

- Se añadió exclusivamente §4.3.3 después de §4.3.2. El prefijo del archivo LaTeX correspondiente a las secciones aprobadas coincide byte a byte con el de la base `15a5dd4`. Las ecuaciones se compusieron en entornos numerados y el título se dividió en dos líneas para evitar la partición de «registros». Se emplearon exclusivamente las citas existentes `crilley2018eaopc` y `recalde2026eadatos` ([83] y [75]).
- Compilación con `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex` en copia aislada del repositorio con la subsección añadida. Biber regeneró el auxiliar bibliográfico, que inicialmente estaba vacío. El PDF resultante tiene 215 páginas y 129 referencias. La bibliografía extraída del PDF coincide con la anterior tras normalizar espacios y números de página. Persisten las cinco cajas Overfull, 69 Underfull y el aviso preexistente de xdvipdfmx, sin nuevos avisos relevantes.
- Inspección visual de las páginas PDF 197–200 (impresas 196–199), incluidas las ecuaciones (4.8)–(4.10) y la Tabla 4.3 preexistente. No se añadieron tablas ni figuras. SHA-256 de `main.pdf`: `1da82f29a1e8333e07ac6f25f4a3fbc8b97b608517247d57e9a14ea2b6c5de25`. El PDF anotado personal mantiene SHA-256 `369287ee80d4225c4e076e602bc2cc91d54c073895ed1c4b952631696218d398`.
- No se ejecutaron cálculos experimentales, commits ni pushes. La revisión editorial personal es el siguiente paso. §4.3.4 no se inicia y MADES permanece aplazada.
