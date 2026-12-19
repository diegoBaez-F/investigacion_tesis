# Consolidación científica y editorial de §4.3.1

**Ingestión y reconstrucción de la referencia temporal**

19 de diciembre de 2026. El investigador aprueba los fundamentos científicos, las cuatro ecuaciones y las decisiones metodológicas tras su discusión personal y la validación independiente. Se autoriza la incorporación provisional para revisión personal del texto y de la composición, sin publicación todavía. La base de la memoria es `c3c3564107cfc4fc7e8f1ce577ea5a26ba14cbce`. Se conserva la organización previamente aprobada y el expediente de §4.3.1.

## 1. Documentos y alcance de la validación

| Original preservado | SHA-256 |
|---|---|
| [PROPUESTA_4_3_1.md](PROPUESTA_4_3_1.md) | bc287453898280653ef2a7c3d415564091fbd837a76814873c4314d9645d354d |
| [DICTAMEN_4_3_1.md](DICTAMEN_4_3_1.md) | 327a41336ffa3c0bdf25d2780a35d0b0739b3e2c1c45b7500f4ba4b35b378757 |

Se preservan íntegros los dos originales. El dictamen independiente, preservado por el investigador en el expediente de metodología, declara la correspondencia de las cuatro ecuaciones y la tabla de cortes con los procedimientos archivados. Las precisiones P1–P6 se resuelven conforme a las decisiones posteriores del investigador, que prevalecen sobre las sugerencias del dictamen. En particular, se corrige el alcance de la afirmación sobre causalidad de la reconstrucción de hora entera de P5 y del eje 8: aplicar desplazamientos por tramos ya conocidos puede ser secuencial, pero la identificación de los cortes y de las ventanas compensatorias se efectuó retrospectivamente. La asignación por dos anclas requiere además la observación posterior. Ninguna de estas operaciones demuestra por sí sola disponibilidad operativa al emitir.

La validación independiente del producto estructural v1 fue realizada por Antigravity mediante [validar_independiente.py](../CARACTERIZACION_DATOS/FIUNA/ANTIGRAVITY/VALIDACION_PRODUCTO_INTERMEDIO_PROPIO/validar_independiente.py) y tiene su informe y resultado JSON preservados en el [expediente](../CARACTERIZACION_DATOS/FIUNA/ANTIGRAVITY/VALIDACION_PRODUCTO_INTERMEDIO_PROPIO/README.md). Es ese validador el que recalculó de manera independiente las marcas temporales originales, candidatas y asignadas desde fecha, hora y tablas rectoras, verificando las cuatro rachas autorizadas. Se distingue del verificador interno del constructor, que cotejó correspondencias persistidas, bytes y valores. El dictamen actual examina la redacción y las ecuaciones, una validación de alcance diferente a la anterior. Los agentes se identifican en el expediente según corresponda; en la memoria se utiliza una exposición científica impersonal.

## 2. Decisiones editoriales y científicas implementadas

| Decisión del investigador | Incorporación y trazabilidad |
|---|---|
| 1. Ingestión | Se mantiene archivo y línea, orden físico, ID, marcas escritas, vínculo al contenido original, comprobación de integridad y exclusión de líneas terminales vacías. Se reservan formatos de fecha, claves, desplazamientos de bytes, longitudes y herramientas del lector a la propuesta, esquema y especificación de v1 (D01–D02). |
| 2. Discrepancia temporal | Se conserva \(d_i=(r_i-r_{i-1})-\delta(I_i-I_{i-1})\), con \(\delta=5\,\mathrm{min}\) y unidad explícita de \(d_i\) en minutos. Se mantiene el examen de la secuencia y sus límites interpretativos (P2). |
| 3. Hipótesis y UTC | Se mantienen los seis mapas temporales, la ecuación \(t_i^{\mathrm c}=r_i+(k_i-b_i)(1\,\mathrm h)\) y la tabla de los cinco cambios estacionales con las firmas de diferencias. La sexta hipótesis incorpora los 22 bloques compensatorios de marzo, y el producto v1 añade posteriormente E052 (seis filas de Cerrito del 8/10/2019), preservando el corte estacional posterior. Se distingue esta secuencia en la prosa. Se mantienen las 54 líneas de corte exactas y las referencias E052 en el expediente, sin ID internos en el manuscrito (P1, S1, S3). |
| 4. Coherencia meteorológica | Se conservan las referencias y períodos, umbral de presión para el contraste, soporte común de filas e hipótesis, diferencias horarias, centrado por estación y período y RMSE de anomalías. La identidad de la lectura previa se exige en el control de las diferencias puntuales de las ventanas de cambio; no se presenta como requisito del contraste global (P4). El procedimiento coteja coherencia y no certifica el reloj (L1, L5). |
| 5. Desplazamientos subhorarios | Se mantienen intervalo de búsqueda de −60 a +80 min con paso de 5 min, signo, horas comunes y contrastes de sensibilidad. Se conserva el efecto de etiquetar la media de doce marcas y la decisión de mantener incertidumbre subhoraria sin corrección general. La cantidad mínima de 80 horas comunes por perfil, bloques de 3/7 y 7/14 días y 399 réplicas, nuevo centrado, criterio exploratorio de anchura del 1 % y envolvente aproximada se conservan en la propuesta y registros técnicos; perfiles y comparaciones cuantitativas se reservan a Resultados (L2). |
| 6. Dos anclas | Se conservan las ecuaciones desde ancla anterior y posterior y la exigencia de coincidencia, paso nominal y ausencia de colisiones externas y entre rachas. Se declara el carácter retrospectivo de la asignación y de la determinación de las reglas de hora entera, diferenciándola de la posible aplicación prospectiva. Las implicaciones predictivas se reservan a las secciones correspondientes (P5). |
| 7. Representación temporal | Se distingue marca original, UTC candidata y asignada. Se mantienen las demás rachas con hora asignada nula, mediciones, orden y ambas propuestas temporales. No se aplica corrección subhoraria ni imputación de tiempo. Se registra la comprobación independiente de las asignaciones (P6, L4, L6). |
| 8. Bibliografía | La frecuencia nominal conserva la cita existente `recalde2026eadatos`, §7.3, p. 8, verificada en los expedientes. El localizador exacto de §7.4, paso 1, p. 9 del intermedio publicado queda pendiente de cotejo independiente (P3); el pasaje no se utiliza en esta redacción. No se añade un localizador de Shumway–Stoffer sin cotejo (S2). La fundamentación sobre dependencia temporal ya está desarrollada en el capítulo 2; no se agregan referencias nuevas para operaciones propias. |
| 9. Validación y atribución | Se conserva el dictamen de la unidad, la revisión independiente de la referencia temporal y el validador del producto v1. Se consigna el papel de Antigravity en la recomputación de marcas y se distingue de las comprobaciones internas. La exposición del manuscrito utiliza «validación independiente» sin mencionar agentes. |

## 3. Procedencia de resultados y controles conservados

- [REFERENCIA_TEMPORAL](../CARACTERIZACION_DATOS/FIUNA/CODEX/REFERENCIA_TEMPORAL/README.md) contiene los cortes, bloques, contraste inicial de seis hipótesis, procedimientos meteorológicos, referencias y salidas registradas. La [revisión posterior](../CARACTERIZACION_DATOS/FIUNA/CODEX/REFERENCIA_TEMPORAL/REVISION_CODEX/README.md) conserva los controles de soporte, las sensibilidades, perfiles, remuestreos y matices interpretativos. No se atribuyen a la ejecución inicial resultados globales sin modelo o exclusivamente sinópticos no materializados. No se atribuye el desfase al mecanismo RTC sin evidencia instrumental. Las series Meteorológicas de 2021 requieren comprobación adicional de procedencia.
- [E052](../CARACTERIZACION_DATOS/FIUNA/CODEX/DUPLICADOS_RESIDUALES/E052/README.md) documenta las seis filas y el ancla estacional conservada. Los 22 bloques iniciales incluyen 528 filas y la versión final incluye 534 filas en 23 bloques. Las 627 filas descartadas al localizar directamente según hora civil y las 264 colisiones y vacíos locales resueltos en los 22 bloques se conservan como resultados, no como supuestos de una biyección global.
- [MARCAS_TEMPORALES_REPETIDAS](../CARACTERIZACION_DATOS/FIUNA/CODEX/MARCAS_TEMPORALES_REPETIDAS/README.md), sus tablas y [BATERIA](../CARACTERIZACION_DATOS/FIUNA/CODEX/MARCAS_TEMPORALES_REPETIDAS/BATERIA/README.md) documentan los 40 grupos y las comparaciones de plausibilidad, sin identificar la duración física exacta. D09 de v1 autoriza M021, M023, M028 y M030 (33 filas) por compatibilidad de dos anclas. Las otras 36 rachas preservan 2247 filas temporalmente indeterminadas. Las comparaciones de continuidad y batería no se usan como regla adicional de asignación.
- [PRODUCTO_INTERMEDIO_PROPIO](../CARACTERIZACION_DATOS/FIUNA/CODEX/PRODUCTO_INTERMEDIO_PROPIO/ESPECIFICACION_METODOLOGICA.md), D01–D02, D04–D05 y D09–D10 establecen las reglas aplicadas. `construir_producto.py` (add_clock, apply_runs y comprobaciones), `verificar_producto.py` y `validar_independiente.py` preservan su ejecución y validación. Mantener diferenciados los conteos de duplicados de la reconstrucción previa (3866 excedentes y 39 retrocesos por archivo) y los de la consolidación de v1. La normalización decimal, coincidencias, faltantes y organización detallada de la retícula se reservan para §4.3.2.
- Se mantiene abierta la causa de las doce posiciones intermedias sin registro por estación del 23/03/2020 (salto de cinco minutos y 13 ID). El centrado meteorológico es descriptivo. Los intervalos de perfiles y remuestreos no se interpretan como precisión de reloj ni como intervalos calibrados de la hora física. La reconstrucción se apoya localmente en la hipótesis de cinco minutos por unidad de ID, sin presuponer que se cumple en todas las interrupciones.

Pendientes: cotejo de los localizadores exactos indicados arriba; bitácoras de sincronización, adquisición y recepción; banderas de Meteostat y segunda referencia absoluta disponible para 2021; caracterización del alcance de la reconstrucción y sus implicaciones temporales para los futuros experimentos. La adopción metodológica de v1 aquí no implica que todos los experimentos históricos hayan utilizado esta versión. La discusión predictiva queda fuera del bloque.

## 4. Figura metodológica vectorial

La figura utiliza exclusivamente dos filas previamente verificadas de `MARCAS_TEMPORALES_REPETIDAS/GRUPOS.tsv` (SHA-256 `b5f5caa0594eb6d5a7cf91781f170a440443450ff91dd41296722ca453386b7d`).

| Caso | Fecha y anclas UTC candidatas | Propuestas archivadas | Decisión |
|---|---|---|---|
| M030 | 03/11/2020. ID 152171: 22:50; ID 152182: 23:45 | Los diez ID internos de 152172 a 152181 coinciden en 22:55–23:40. Sin colisiones. | Asignada |
| M005 | 27/04/2020. ID 110089: 06:10; ID 110201: 07:10 | ID 110090–110200. Desde anterior: 27/04 06:15–15:25; desde posterior: 26/04 21:55–27/04 07:05. Diferencia constante de 500 min y cien colisiones desde cada propuesta. | Indeterminada |

Se representan únicamente la marca candidata repetida, las dos propuestas y las anclas. El eje horizontal es el incremento del ID respecto al anterior y el eje vertical expresa minutos respecto de su UTC candidata, con escalas distintas por panel. Las fechas y horas de las anclas se muestran en la figura. Las líneas unen las asignaciones propuestas de la secuencia de identificadores. Los valores de origen están archivados y el generador comprueba los extremos contra las propuestas existentes; no se recalculó ningún análisis de las observaciones.

| Recurso (repositorio de la memoria) | SHA-256 |
|---|---|
| `figuras/fig_04_reconstruccion_anclas.pdf` | a1303ae9853c2101972f5720d91e3dc8fea9a11568ab43660dd32605956d6076 |
| `scripts/generar_fig_04_anclas.py` | 0d3d0cbe2a2347f3bbd195a7f233f1eed7b1459eb8d560211cc60812a920992b |
| `scripts/datos_fig_04_anclas/casos.tsv` | e62ec8b955ce12ae29a198ea350a8170d4d4dfde67f49d96d048aac2ec766a7a |

Reproducción desde la raíz de la memoria (Python y Matplotlib):

~~~bash
MPLCONFIGDIR=/tmp/fiuna_anclas_mpl python3 scripts/generar_fig_04_anclas.py --output /tmp/fig_04_reconstruccion_anclas.pdf
~~~

El archivo se reprodujo byte a byte empleando el subconjunto congelado de las dos filas. Se verificó el carácter vectorial, sin imágenes rasterizadas. Los datos de la figura se mantienen junto al generador en el repositorio de la memoria. El archivo completo de grupos y la figura de procedencia de cada caso permanecen en investigación.

## 5. Redacción incorporada provisionalmente

~~~latex

\section[Tratamiento y caracterización de las observaciones]{Tratamiento y caracterización de las\\observaciones}

\subsection{Ingestión y reconstrucción de la referencia temporal}
\label{sec:referencia_temporal_fiuna}

Los registros originales de FIUNA se incorporaron conservando el archivo y la línea de procedencia, el orden de las filas, los identificadores secuenciales y las marcas de fecha y hora. Cada registro quedó vinculado a su contenido original, cuya integridad se verificó mediante huellas digitales de los archivos. Las líneas terminales completamente vacías se conservaron en el registro de procedencia y se excluyeron de las observaciones.

La frecuencia nominal de adquisición es de cinco minutos \cite{recalde2026eadatos}. Para estudiar la consistencia temporal se calcularon las diferencias entre marcas consecutivas y entre sus identificadores en el orden original de cada archivo. Sean \(r_i\) la marca escrita en la fila \(i\), \(I_i\) su identificador y \(\delta=5\,\mathrm{min}\) el intervalo nominal. Se definió la discrepancia \(d_i\), expresada en minutos, mediante
\begin{equation}
  d_i=(r_i-r_{i-1})-\delta(I_i-I_{i-1}).
  \label{eq:discrepancia_temporal_fiuna}
\end{equation}
La secuencia de marcas e identificadores permite reconocer cambios de una hora, retrocesos y repeticiones. Su interpretación se apoya en la cadencia nominal por unidad de identificador y en la continuidad de los registros anteriores y posteriores a cada acontecimiento. Los saltos de identificador no determinan por sí solos la duración física de los intervalos.

Se evaluaron seis hipótesis de conversión a UTC. Las primeras cuatro suman dos, tres, cuatro y cinco horas respectivamente a las marcas originales. La quinta aplica las reglas históricas de la hora civil de Asunción. La sexta utiliza desplazamientos por tramos definidos a partir de las discontinuidades de cada estación y sus ajustes transitorios. La reconstrucción finalmente aplicada en el producto propio se expresa como
\begin{equation}
  t_i^{\mathrm c}=r_i+(k_i-b_i)(1\,\mathrm h),
  \label{eq:utc_candidata_fiuna}
\end{equation}
donde \(t_i^{\mathrm c}\) es la UTC candidata, \(k_i\) toma valores de tres o cuatro según el régimen horario de la estación, y \(b_i\) vale uno durante los bloques con adelanto transitorio de una hora y cero en los demás registros.

Los cambios estacionales se aplicaron desde la primera fila del nuevo régimen, identificada por archivo, línea e identificador (Tabla~\ref{tab:regimenes_temporales_fiuna}). La asignación inicial suma cuatro horas a las marcas del archivo de 2019 y tres horas a las de los archivos de 2020 y 2021. En el cambio de marzo de 2020, una diferencia escrita de cinco minutos con incremento de trece identificadores es compatible con un retroceso de una hora y deja doce posiciones intermedias sin registro en la reconstrucción candidata.

\begin{table}[htbp]
  \centering
  \caption{Cambios de régimen horario utilizados en la reconstrucción temporal de FIUNA.}
  \label{tab:regimenes_temporales_fiuna}
  \small
  \setlength{\tabcolsep}{6pt}
  \renewcommand{\arraystretch}{1.15}
  \begin{tabular}{@{}lrrc@{}}
    \toprule
    Fecha del cambio & \(\Delta r\) (min) & \(\Delta I\) & Cambio de \(k_i\) \\
    \midrule
    8 de octubre de 2019 & \(+65\) & \(+1\) & \(4\to3\) \\
    23 de marzo de 2020 & \(+5\) & \(+13\) & \(3\to4\) \\
    2--6 de octubre de 2020 & \(+65\) & \(+1\) & \(4\to3\) \\
    29 de marzo de 2021 & \(-55\) & \(+1\) & \(3\to4\) \\
    4 de octubre de 2021 & \(+65\) & \(+1\) & \(4\to3\) \\
    \bottomrule
  \end{tabular}

  \begin{minipage}{0.93\textwidth}
    \footnotesize
    \vspace{3pt}
    \(\Delta r\) y \(\Delta I\) son las diferencias de la marca escrita, en minutos, y del identificador entre las filas que delimitan el cambio. Las posiciones exactas de los cortes se conservan por estación en los registros de investigación. Elaboración propia.
  \end{minipage}
\end{table}

Los ajustes transitorios se identificaron por una entrada de \(+65\) minutos y una salida de \(-55\) minutos, ambas con incremento unitario de identificador. Se restó una hora a las 24 filas comprendidas en cada uno de los 22 bloques de marzo de 2020 y 2021. Estas compensaciones formaron parte de la sexta hipótesis evaluada. Posteriormente se identificó un bloque análogo de seis filas en Cerrito el 8 de octubre de 2019, que se corrigió con el mismo criterio conservando el corte estacional posterior. La ecuación~\eqref{eq:utc_candidata_fiuna} incluye también esta compensación adicional.

La coherencia temporal de las seis hipótesis se evaluó mediante las series horarias de temperatura y presión de Asunción obtenidas de Meteostat para 2019--2021, y del reanálisis de superficie ERA5 para 2019--2020. Se utilizaron las estaciones FIUNA 1 a 10, con registros de ambas variables. Las series de ERA5 se extrajeron en la celda más cercana a cada estación y se examinó también la interpolación espacial bilineal. En la comparación de presión se emplearon las lecturas FIUNA comprendidas entre 900 y 1060 hPa. En Cerrito, donde no se dispone de registros meteorológicos originales, la reconstrucción se basó en la secuencia de marcas e identificadores.

El contraste principal se realizó sobre las observaciones FIUNA correspondientes a horas en punto, conservando las mismas filas y exigiendo disponibilidad de la referencia bajo las seis hipótesis. Si varias filas tenían la misma marca bajo una hipótesis, se retuvo la primera aparición en el archivo para este contraste y se examinó la sensibilidad a la media de esas filas. Se compararon las anomalías de nivel de cada variable y sus cambios respecto de la hora anterior, calculados cuando existían ambos extremos separados exactamente una hora. En el análisis específico de las ventanas de cambio de régimen, las diferencias puntuales se cotejaron además manteniendo la identidad de la observación anterior entre hipótesis.

Para las comparaciones de nivel se calculó el RMSE de las anomalías, centradas por estación y período. Sean \(x_i\) la lectura FIUNA, \(y_i^{(h)}\) la referencia emparejada bajo la hipótesis \(h\), \(\mathcal S\) el conjunto de observaciones del soporte común, \(N=|\mathcal S|\) su tamaño y \(s(i)\) la estación correspondiente a la fila \(i\). Se calculó
\begin{equation}
  R_h=\left[
    \frac{1}{N}\sum_{i\in\mathcal S}
    \left((x_i-\overline{x}_{s(i)})-
    (y_i^{(h)}-\overline{y}_{s(i)}^{(h)})\right)^2
    \right]^{1/2},
  \label{eq:rmse_anomalias_fiuna}
\end{equation}
donde las medias de ambas series se calculan dentro del período examinado sobre el soporte común. El centrado permite comparar su evolución ante las diferencias medias de nivel relacionadas con la altitud, la reducción de la presión al nivel del mar y las condiciones locales de temperatura. Para las diferencias horarias se evaluaron directamente los cambios de las series. Se utilizaron también el error absoluto medio y los coeficientes de correlación de Pearson y Spearman en el contraste global. La concordancia meteorológica aportó evidencia sobre la coherencia temporal de las hipótesis de reconstrucción.

Sobre la UTC candidata se estudiaron desplazamientos residuales entre \(-60\) y \(+80\) minutos, con incrementos de cinco minutos. Se comparó la referencia en la hora \(u\) con la lectura FIUNA en \(u-\ell\), de modo que un desplazamiento positivo \(\ell\) asignaría a dicha lectura una hora UTC posterior. Los perfiles de error se calcularon por estación, variable, mes y régimen horario sobre un conjunto común de horas de referencia. Como controles se utilizaron Meteostat sin relleno por modelo en 2019--2020 y la estación 10 como referencia relativa para las demás estaciones metropolitanas.

Se compararon las lecturas puntuales con las medias de doce marcas consecutivas de cinco minutos. Para una media calculada con las marcas comprendidas entre los minutos 0 y 55, el centro de las marcas está en el minuto 27,5. Asignar a la media la hora de la primera lectura introduce un desplazamiento respecto de ese centro temporal. El control aproximadamente centrado utilizó las marcas desde el minuto \(-30\) hasta el \(+25\). Se examinó además la sensibilidad a la interpolación de la referencia entre horas consecutivas y la estabilidad de los perfiles mediante remuestreo de bloques consecutivos de días. Las diferencias entre alineaciones estimadas según variable, referencia y período impiden establecer una corrección subhoraria generalizada con suficiente precisión. Se conservó esta variación temporal como incertidumbre observacional.

La reconstrucción por tramos deja secuencias de observaciones consecutivas con una misma UTC candidata, identificadores distintos y diferencias entre las mediciones. Para cada racha se calcularon dos propuestas temporales mediante las observaciones inmediatamente anterior y posterior, denominadas anclas. Sean \((t_a^{\mathrm c},I_a)\) y \((t_b^{\mathrm c},I_b)\) las marcas e identificadores de ambas anclas. Para una fila de identificador \(I_i\), las propuestas fueron
\begin{equation}
  \begin{aligned}
    t_{i,a}&=t_a^{\mathrm c}+\delta(I_i-I_a),\\
    t_{i,b}&=t_b^{\mathrm c}+\delta(I_i-I_b).
  \end{aligned}
  \label{eq:reconstruccion_dos_anclas_fiuna}
\end{equation}
Se asignaron marcas cuando las dos propuestas coincidían, mantenían la sucesión de cinco minutos y no producían colisiones con los registros externos ni con otras rachas asignadas. La Figura~\ref{fig:reconstruccion_anclas_fiuna} muestra dos casos de Cerrito. Se examinaron además la continuidad de las mediciones, el nivel de batería y las condiciones meteorológicas de las estaciones hermanas como elementos de comparación de las duraciones propuestas.

\begin{figure}[H]
  \centering
  \includegraphics[width=\textwidth]{figuras/fig_04_reconstruccion_anclas.pdf}
  \caption{Reconstrucción retrospectiva de marcas repetidas mediante dos anclas en Cerrito. (a) Las propuestas coinciden y las posiciones están libres de colisiones. (b) Las propuestas difieren en 500 minutos y colisionan con registros externos, por lo que la hora permanece indeterminada. Las líneas se representan en función del incremento del identificador y el tiempo respecto del ancla anterior. Los rombos indican las anclas con sus marcas UTC candidatas. Elaboración propia a partir de los registros originales.}
  \label{fig:reconstruccion_anclas_fiuna}
\end{figure}

La asignación mediante dos anclas es retrospectiva, pues requiere la observación posterior a la racha. Las reglas de reconstrucción de hora entera también se determinaron retrospectivamente sobre los registros disponibles. Su eventual aplicación prospectiva requiere identificar qué reglas y anclas pueden establecerse con la información disponible en cada instante.

El producto intermedio propio conserva la marca original, la UTC candidata y la marca temporal asignada. Esta última coincide con la UTC candidata en las observaciones ordinarias y con la propuesta compatible en las rachas reconstruibles. En las demás rachas se mantienen las mediciones, el orden, la marca candidata y ambas propuestas, dejando nula la marca asignada. Se verificaron la unicidad, el orden creciente y la pertenencia a la retícula de las marcas asignadas, dentro de cada archivo y entre años. La validación independiente reprodujo estas asignaciones a partir de los archivos originales y los registros de reconstrucción.
~~~

## 6. Verificación del bloque y cierre provisional

Se compiló el manuscrito en una copia aislada con `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex` (XeLaTeX/Biber). Resultado: 209 páginas, frente a 205 de la base, con las mismas 129 referencias; main.bbl coincide byte a byte con la compilación de la Figura 4.2 aprobada. Numeración automática resuelta: ecuaciones 4.1–4.4, Tabla 4.2 y Figura 4.3. Persisten 5 avisos Overfull, 69 Underfull y el aviso anterior de xdvipdfmx, sin nuevos avisos relevantes ni referencias indefinidas. Se inspeccionaron PDF 190–194 (páginas impresas 189–193). La figura aparece en la p. 193, con sus dos paneles, leyenda y texto de cierre.

Se verificó que el capítulo de metodología conserva exactamente el prefijo de la versión aprobada hasta §4.2.1 y que el nuevo bloque contiene las cuatro ecuaciones, una tabla y una figura. El PDF anotado personal conserva su huella. No se ha modificado ninguna sección anterior, referencia bibliográfica o figura aprobada. La adición de §4.3 permite resolver la referencia textual previamente indicada a esa sección, conservando la numeración futura de las unidades de §4.2.

- PDF actualizado SHA-256 `5ad8932c081ac1eb0a13027ee5e19f39f68bdef2e83297450f88b717a4323fe9`.
- PDF anotado personal intacto SHA-256 `369287ee80d4225c4e076e602bc2cc91d54c073895ed1c4b952631696218d398`.

La aprobación científica se encuentra registrada. La sección y su figura se incorporan provisionalmente para la revisión editorial personal del investigador. MADES permanece aplazada. No se inicia §4.3.2 ni se realizan nuevos análisis, commits o pushes.
