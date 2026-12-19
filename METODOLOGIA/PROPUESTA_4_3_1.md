# §4.3.1. Ingestión y reconstrucción de la referencia temporal

19 de diciembre de 2026. Propuesta para discusión con el investigador y posterior validación independiente. Se desarrolla únicamente la unidad 4.3.1 de la estructura aprobada. El acceso a cluster permanece pendiente; se recuperan los procedimientos, resultados y decisiones archivados en la copia local de investigación. Esta propuesta describe lo ejecutado en la caracterización y en la construcción de `fiuna_intermedio_propio_v1`. Su incorporación definitiva al manuscrito y la adopción del producto para todos los experimentos quedan sujetas a revisión.

## 1. Propuesta conceptual

La referencia temporal es una propiedad de las observaciones que condiciona tanto la interpretación de la evolución atmosférica como el emparejamiento con insumos y verificadores de pronóstico. Los archivos FIUNA contienen la marca escrita y un identificador secuencial, con adquisición nominal de cinco minutos y variaciones del reloj que se pueden estudiar a partir de la secuencia original. La estructura del problema exige determinar qué reconstrucciones admiten las marcas y qué resolución temporal puede atribuirse a las observaciones.

| Contenido | Propósito y fundamento | Desarrollo propuesto |
|---|---|---|
| Ingestión con procedencia | Conservar la evidencia original de cada fila y su secuencia. El identificador exportado y el número de línea son atributos diferentes. | Describir identificación de fuente, lectura, huellas y recuperación del texto original. |
| Discontinuidades del reloj | Comparar intervalos escritos con incrementos del identificador bajo la cadencia nominal documentada por Recalde et al. (2026), §7.3, p. 8. | Definir diferencias consecutivas y su discrepancia; reconocer patrones de cambio de una hora y bloques transitorios. |
| Reconstrucción candidata | Las reglas históricas civiles no reproducen necesariamente las marcas escritas; los cortes se determinaron por estación y línea. | Distinguir reloj original, hora UTC candidata y asignación temporal en el producto propio. Formalizar el desplazamiento por tramos y la compensación local. |
| Contraste meteorológico | La temperatura y presión pueden compartir variaciones temporales en receptores cercanos, con diferencias de soporte y nivel medio. El marco teórico ya desarrolla dependencia temporal y asociación con desfase. | Comparar hipótesis de referencia temporal mediante nivel centrado, cambio horario y soporte común; evaluar desplazamientos subhorarios y sensibilidad de fase. |
| Marcas repetidas y asignabilidad | La igualdad de marcas no determina por sí misma si varias lecturas corresponden a un mismo instante. La sucesión de identificadores proporciona una relación temporal candidata cuando se verifica la cadencia. | Describir hipótesis desde las anclas anterior y posterior, compatibilidad, ausencia de colisiones y conservación de instantes indeterminados. |
| Alcance de la reconstrucción | La evidencia estructural y los contrastes de señales no identifican por sí solos la hora física precisa. | Conservar la incertidumbre subhoraria y explicar el uso del producto estructural v1, dejando la deduplicación, representación de faltantes y construcción de la retícula para §4.3.2. |

### Fundamentos científicos y bibliográficos

- **Configuración y datos originales.** La referencia existente `recalde2026eadatos` sustenta la adquisición nominal cada cinco minutos, la transmisión y la estructura de variables (Tablas 1–2, pp. 5–6; §7.3, p. 8). La descripción del intermedio publicado corresponde al §7.4, paso 1, p. 9. Los procedimientos propios de reconstrucción por identificadores y cortes son elaboraciones de nuestra investigación.
- **Dependencia temporal, soporte y fase.** El capítulo 2, sección «Procesos estocásticos, series temporales y formulación matemática del pronóstico», desarrolla la covarianza en función del desfase y advierte que una asociación estadística a determinado desfase no identifica por sí sola causalidad o transporte. Sus fuentes ya consolidadas incluyen Brockwell y Davis (2016, 3.ª ed., §2.1, pp. 41–42, teorema 2.1.1, para la estructura de covarianza) y Shumway y Stoffer. Este fundamento permite distinguir el desplazamiento que alinea señales meteorológicas de una determinación instrumental del reloj. La definición de asociación por desfase y el efecto de etiquetar una media se emplean aquí como herramientas de análisis, sin repetir la teoría. El efecto de fase de la etiqueta se deduce directamente de las doce posiciones de cinco minutos usadas en el procedimiento.
- **Referencias meteorológicas.** El expediente de procedencia documenta la extracción horaria de Meteostat y ERA5, sus coordenadas, variables y unidades, las propias llamadas a la API, versiones y huellas. La referencia horaria de Meteostat permite relleno por modelo; se dispone de una variante sin modelo para 2019–2020. ERA5 aporta temperatura a 2 m y presión superficial en celda de 0,25° durante 2019–2020. La presión FIUNA es barométrica local y se interpreta en hPa conforme a §4.2.1. El centrado por estación y período elimina diferencias medias de nivel para estudiar la coincidencia de la evolución, con alcance descriptivo. La caracterización íntegra de las fuentes externas corresponde a §4.2.3.
- **Comparación y estabilidad.** La retícula y el criterio de soporte común, las hipótesis a comparar, límites del barrido y reglas de asignación son procedimientos propios ya ejecutados. Las métricas de error y las medidas de asociación no requieren una nueva fundamentación bibliográfica en esta sección. Se emplea el remuestreo de bloques consecutivos como control de estabilidad de la alineación. Sus supuestos para inferencia nominal no fueron verificados, por lo que no se presenta como intervalo calibrado del desfase físico.

No se incorporan referencias bibliográficas nuevas. Los localizadores de Meteostat y ERA5 se conservan en `REFERENCIA_TEMPORAL/INVENTARIO_Y_PROCEDENCIA.md` y en sus tablas, para la posterior composición de §4.2.3. La cita principal de la propuesta es Recalde et al. (2026), con la clave ya existente. Las ecuaciones siguientes formalizan los procedimientos archivados y no son fórmulas atribuidas a una publicación anterior.

## 2. Propuesta de redacción

### Ingestión y reconstrucción de la referencia temporal

Los datos originales de FIUNA se incorporaron conservando el orden físico de las filas de cada archivo. Cada registro se identificó por el archivo de procedencia y su número de línea, manteniendo el identificador secuencial escrito por el sistema de adquisición. Para garantizar la recuperación de la información original, se registraron la longitud y la huella digital de los archivos y la posición y longitud en bytes de cada fila. La estación y el año se obtuvieron de la organización del depósito. Los campos de fecha y hora se interpretaron según su formato de origen, conservando la marca escrita sin asignarle inicialmente un huso horario. Las líneas terminales completamente vacías se conservaron en el registro de procedencia y se excluyeron de las observaciones.

La frecuencia nominal de adquisición de FIUNA es de cinco minutos (Recalde et al., 2026). Para estudiar la consistencia temporal se calcularon, en el orden original de los registros de cada estación y archivo anual, las diferencias entre marcas consecutivas y entre sus identificadores. Sea \(r_i\) la marca escrita en la fila \(i\), \(I_i\) su identificador y \(\delta=5\,\mathrm{min}\) el intervalo nominal. Se definió la discrepancia

\[
d_i=(r_i-r_{i-1})-\delta(I_i-I_{i-1}).
\tag{1}
\]

La comparación permite reconocer discontinuidades de una hora, retrocesos, marcas repetidas y saltos de identificador. Su interpretación se fundamenta en la hipótesis de cadencia nominal por unidad de identificador, junto con el examen de la secuencia anterior y posterior al acontecimiento. La separación entre identificadores por sí sola no establece el tiempo transcurrido ni la causa de la ausencia de registros.

Se ensayaron seis hipótesis de conversión a UTC. Cuatro aplican desplazamientos constantes de dos, tres, cuatro y cinco horas a la marca escrita, respectivamente. Una aplica las reglas históricas del huso civil `America/Asuncion`. La sexta reconstruye el desfase de la red a partir de las discontinuidades observadas en cada estación. Para esta última se definió

\[
t_i^{\mathrm c}=r_i + h_i\,\mathrm{h} - b_i\,\mathrm{h},
\tag{2}
\]

donde \(h_i\) toma valores de tres o cuatro según el tramo horario de la estación, y \(b_i\) vale uno en los bloques con adelanto transitorio de una hora y cero en los restantes registros. Los cambios de tramo se aplicaron desde la primera fila del nuevo régimen, identificada por archivo, línea e identificador. La corrección transitoria se limita a las filas incluidas en cada bloque.

La Tabla propuesta recoge los cambios de régimen utilizados en la reconstrucción. La asignación inicial suma cuatro horas a las marcas del archivo de 2019 y tres horas a las de los archivos de 2020 y 2021. Los adelantos y retrocesos de una hora determinan los cortes posteriores según la secuencia de cada estación. También se identificaron grupos de marcas comprendidos entre un adelanto de 65 minutos y un retroceso de 55 minutos, ambos con incremento unitario de identificador. En los bloques de marzo de 2020 y 2021 se restó una hora a las 24 filas comprendidas entre estas transiciones. El mismo criterio se aplicó posteriormente al bloque transitorio de seis filas de Cerrito del 8 de octubre de 2019, conservando el corte estacional posterior. Cada modificación se contrastó con las marcas vecinas y con las posiciones ocupadas por otros registros.

La reconstrucción por tramos se contrastó con series horarias de temperatura y presión de Asunción obtenidas mediante Meteostat y con el reanálisis de superficie ERA5 para 2019–2020. Se emplearon las estaciones FIUNA 1 a 10, con observaciones de ambas variables. En ERA5 se extrajeron series en la celda más próxima a cada receptor y se examinó también la interpolación espacial bilineal. En Cerrito la reconstrucción se apoyó en las marcas e identificadores, dada la ausencia de registros meteorológicos originales. Para el contraste de presión se utilizaron los valores FIUNA comprendidos entre 900 y 1060 hPa, conservando íntegros los valores originales en la ingestión.

La comparación principal de las seis hipótesis se realizó sobre las observaciones FIUNA correspondientes a horas en punto y cuya identidad y disponibilidad de referencia podían mantenerse en todas las alternativas. Cuando varias filas tenían la misma marca bajo una hipótesis, el contraste exploratorio retuvo la primera aparición en el archivo. Se examinó además la sensibilidad a la media de esas filas. Se evaluaron tanto las variaciones de nivel de cada variable alrededor de su media por estación y período como sus diferencias respecto de la hora anterior. Estas últimas se calcularon solo cuando existían ambos extremos temporales separados exactamente una hora. En las ventanas de cambio de régimen se añadió un control que exigía también la identidad de la lectura anterior entre hipótesis. El contraste global empleó la raíz del error cuadrático medio, el error absoluto medio y las correlaciones de Pearson y Spearman. La revisión de las ventanas empleó la raíz del error cuadrático medio.

Para una serie de niveles \(x_i\) de FIUNA y una referencia \(y_i^{(h)}\) emparejada bajo la hipótesis horaria \(h\), la raíz del error cuadrático medio de las anomalías se calculó como

\[
R_h=\left[\frac{1}{N}\sum_{i\in\mathcal S}
\left((x_i-\overline{x}_{s(i)})-
(y_i^{(h)}-\overline{y}_{s(i)}^{(h)})\right)^2\right]^{1/2},
\tag{3}
\]

donde \(\mathcal S\) es el soporte común de las alternativas, \(N=|\mathcal S|\) su tamaño, \(s(i)\) identifica la estación de la observación y las medias se calculan dentro del período examinado sobre ese soporte. El centrado permite comparar la evolución de la presión ante diferencias de altitud y de reducción al nivel del mar, así como la evolución de la temperatura entre emplazamientos. En las diferencias horarias se aplicaron las métricas directamente a los cambios de ambas series.

Se estudiaron además los desplazamientos residuales de fase sobre la reconstrucción por tramos, explorados cada cinco minutos desde −60 hasta +80 minutos. Para una hora \(u\) de referencia y un desplazamiento \(\ell\), se comparó la referencia en \(u\) con la lectura FIUNA candidata en \(u-\ell\). Un valor positivo de \(\ell\) representa, por tanto, un desplazamiento hacia una hora UTC posterior de la lectura FIUNA. Se construyeron perfiles completos del error por estación, variable, mes y tramo estacional, utilizando las mismas horas de referencia para todos los desplazamientos de cada perfil. La comparación incluyó la serie Meteostat disponible sin relleno de modelo en 2019–2020 y la estación FIUNA 10 como referencia relativa para las otras estaciones metropolitanas. Se exigieron al menos 80 horas comunes para evaluar cada perfil.

Para examinar la influencia del soporte temporal se comparó la lectura puntual con medias de doce marcas consecutivas completas. Una media formada por las marcas comprendidas entre los minutos 0 y 55 tiene su centro en el minuto 27,5. Si se etiqueta la media con la primera marca se introduce una diferencia de fase respecto al instante representado; el control aproximadamente centrado utilizó las marcas desde el minuto −30 hasta el minuto +25. Se examinó también la sensibilidad al mantener las mismas filas FIUNA e interpolar linealmente la referencia entre horas consecutivas disponibles en los contrastes de nivel seleccionados. La estabilidad de los perfiles se estudió mediante remuestreo apareado de bloques consecutivos de días. Se emplearon bloques de tres y siete días para los perfiles mensuales y de siete y catorce días para los regímenes, con 399 réplicas por combinación y nuevo centrado en cada réplica. Los óptimos se interpretaron como alineaciones estimadas entre señales, conservando la incertidumbre subhoraria en la referencia temporal de FIUNA.

Una vez reconstruidos los desplazamientos de hora entera se examinaron las rachas de observaciones consecutivas con una misma marca UTC candidata, identificadores distintos y diferencias entre sus mediciones. Para las filas de cada racha se construyeron dos propuestas a partir de las observaciones vecinas. Sean \((t_a^{\mathrm c},I_a)\) y \((t_b^{\mathrm c},I_b)\) las marcas e identificadores inmediatamente anterior y posterior a la racha. Las propuestas correspondientes a una fila de identificador \(I_i\) fueron

\[
t_{i,a}=t_a^{\mathrm c}+\delta(I_i-I_a),\qquad
t_{i,b}=t_b^{\mathrm c}+\delta(I_i-I_b).
\tag{4}
\]

Se asignaron marcas a las rachas cuyas dos propuestas coincidían, cuya sucesión interna mantenía el intervalo de cinco minutos y cuyas posiciones estaban libres de colisiones con los registros externos y con las demás rachas asignadas. En el producto intermedio propio v1 se aplicó esta regla exclusivamente a los grupos M021, M023, M028 y M030 de Cerrito, identificados en el expediente de marcas repetidas. En los demás grupos se conservaron las lecturas con su orden, marca candidata y ambas propuestas, manteniendo indeterminada su hora asignada. La continuidad de las mediciones, el nivel de batería y las condiciones meteorológicas de las estaciones hermanas se emplearon para examinar la plausibilidad relativa de las duraciones propuestas, sin convertirlas en un criterio adicional de asignación.

El producto estructural conserva así la marca original, la UTC candidata reconstruida mediante la ecuación (2) y la marca temporal asignada. Esta última toma la UTC candidata en las observaciones ordinarias, la propuesta compatible en las rachas reconstruibles y un valor nulo cuando no fue posible fijar una posición temporal admisible. Los ajustes subhorarios permanecen fuera de esta versión del producto. La consistencia de las marcas asignadas se verificó en el orden de adquisición dentro de cada archivo y entre archivos anuales de una estación. Su organización en la retícula y el tratamiento de las coincidencias se desarrollan en el apartado siguiente.

---

**Nota editorial de la propuesta.** Las ecuaciones están numeradas de manera provisional. Los códigos M021, M023, M028 y M030 aseguran la reproducibilidad del procedimiento; se podrá trasladar esta lista a la nota de la figura o a un registro interno si el investigador prefiere una exposición continua. El contraste por hora entera de las seis hipótesis precedió a la incorporación de E052, que afecta exclusivamente a Cerrito, fuera del contraste meteorológico. La ecuación (2) describe la versión finalmente ejecutada del producto v1. La revisión subhoraria opera sobre la reconstrucción candidata previa a la asignación de rachas, y no se aplica como transformación adicional.

## 3. Tabla y figuras necesarias

### Tabla propuesta. Cambios de referencia horaria utilizados en la reconstrucción

| Acontecimiento en archivos | Diferencia de marca escrita | Incremento de ID | Cambio de \(h_i\) desde la nueva fila |
|---|---:|---:|---|
| 8 octubre 2019 | +65 min | +1 | 4 → 3 |
| 23 marzo 2020 | +5 min | +13 | 3 → 4 |
| 2–6 octubre 2020 | +65 min | +1 | 4 → 3 |
| 29 marzo 2021 | −55 min | +1 | 3 → 4 |
| 4 octubre 2021 | +65 min | +1 | 4 → 3 |

Fuente: `REFERENCIA_TEMPORAL/tablas/ajustes_estacionales_red.tsv`, `SPECS` de `auditar_estructura.py` y `reconstruct` de `estudiar_duplicados.py`. Los intervalos de fechas designan los días en que ocurrieron los cortes de estación. Los cortes exactos se preservan en archivo, línea e ID. En Cerrito, el 8/10/2019 se usa el segundo adelanto como ancla estacional; el primero pertenece a E052. En la tabla, el 23/03/2020 presenta la firma de un retroceso enmascarado: con el nuevo régimen horario, la diferencia candidata es de 65 minutos para un avance de 13 ID. La interpretación física de los doce registros intermedios permanece abierta.

Esta tabla es necesaria para especificar el mapa temporal por tramos y separar la regla de las filas efectivamente afectadas. Las 54 líneas de corte por estación y año (10 en 2019 y 11 en cada uno de los cuatro acontecimientos siguientes) quedan en el TSV; una tabla extensa por estación no mejora la comprensión del método. Los bloques transitorios se describen en la prosa. El año inicial de cada archivo y el signo de Eq. (2) se indican explícitamente.

### Figura candidata. Reconstrucción a partir de dos anclas

Propongo una única ilustración metodológica compacta con dos casos de la estación 11 recuperados de las figuras archivadas. Los paneles mostrarían exclusivamente reloj escrito, marca candidata, ambas propuestas por ID, posiciones de las anclas y colisiones cuando existan. Conectarían directamente las ecuaciones (2) y (4) con el procedimiento.

- Caso M030, reconstruible. Las anclas candidatas son 22:50 UTC (ID 152171) y 23:45 UTC (ID 152182) del 3 de noviembre de 2020. Las propuestas para los diez ID internos coinciden en el intervalo 22:55–23:40. El primer panel de [02_dos_anclas.pdf](../CARACTERIZACION_DATOS/FIUNA/CODEX/MARCAS_TEMPORALES_REPETIDAS/figuras/02_dos_anclas.pdf) contiene esta evidencia.
- Caso M005, indeterminado. Las anclas candidatas son 06:10 UTC (ID 110089) y 07:10 UTC (ID 110201) del 27 de abril de 2020; las propuestas no coinciden y existen colisiones. El panel temporal de [01_estacion11.pdf](../CARACTERIZACION_DATOS/FIUNA/CODEX/MARCAS_TEMPORALES_REPETIDAS/figuras/01_estacion11.pdf) documenta el caso.

Se propone recuperar exclusivamente esos elementos temporales mediante el generador existente, tras aprobación editorial. Las figuras originales completas incluyen concentraciones, batería y paneles meteorológicos vacíos de Cerrito. Su incorporación íntegra en metodología resultaría innecesaria. La ilustración de dos casos puede sustituirse por las ecuaciones y el índice de archivos si se prefiere una sección más breve. No se genera una figura en esta sesión.

### Figuras de resultados que se reservan

| Figura previamente elaborada | Uso propuesto |
|---|---|
| `REFERENCIA_TEMPORAL/REVISION_CODEX/figuras/02f_agregacion.pdf` | Evidencia de la sensibilidad empírica a la etiqueta de la media. La figura no prueba una corrección universal. Corresponde a resultados. |
| `REFERENCIA_TEMPORAL/REVISION_CODEX/figuras/03_desplazamientos_y_perfiles.pdf` | Resultados de desplazamientos estimados y perfiles de error que sustentan la decisión de mantener incertidumbre subhoraria. Preferirla frente a la interpretación categórica del RTC de la figura inicial. |
| `REFERENCIA_TEMPORAL/figuras/04_foco_marzo_abril_y_octubre_2020.pdf` y `05_ventanas_divergencia_asuncion_vs_efectiva.pdf` | Ejemplos de divergencias de reloj civil y candidato, a seleccionar junto con los controles apareados. Las curvas y sus soportes requieren las precisiones de la revisión posterior. |
| `MARCAS_TEMPORALES_REPETIDAS/BATERIA/figuras/` | Resultados de plausibilidad de duraciones, especialmente M005. No establecen la duración real de un registro. |

No es necesaria una figura adicional de arquitectura de archivos. La descripción de procedencia por fila y la ecuación (2) bastan para esta unidad; la representación de las tablas del producto pertenece a §4.3.2.

## 4. Decisiones metodológicas ejecutadas y estado de adopción

| Decisión | Estado documentado |
|---|---|
| Registrar fuentes, líneas y bytes, preservar marcas escritas y excluir filas completamente vacías de las observaciones | Ejecutada en v1. D01–D02 del registro de decisiones. |
| Aplicar correcciones de hora entera por los cortes y bloques archivados, incluido E052 | Ejecutada en v1 (D04–D05). El campo UTC conserva carácter candidato, no hora física certificada. La adopción en los análisis posteriores requiere aprobación del investigador. |
| Asignar M021, M023, M028 y M030 por ambas anclas sin colisiones | Rachas autorizadas e implementadas en v1 (D09). No es una regla universal para registros de tiempo indeterminado. |
| Conservar las otras rachas con hora asignada nula y ambas hipótesis | Ejecutada en v1 (D10). No se imputan tiempos. |
| No aplicar desplazamiento subhorario continuo | Decisión del expediente de revisión y ejecutada en v1. Los perfiles de alineación se conservan para discusión y sensibilidad posterior. |
| Construir el intermedio propio desde originales y retener trazabilidad | Encargo del investigador registrado en D11–D12. La organización exacta y los criterios de igualdad se reservan para §4.3.2. |

La metodología se apoya en D01–D02, D04–D05, D09–D10. El cambio de la interpretación de la presión a hPa ya fue aprobado en §4.2.1; el producto conserva su escala original. La hipótesis de cadencia de cinco minutos por unidad de ID se utiliza localmente con controles estructurales, sin extenderla a las interrupciones de adquisición, almacenamiento o transmisión.

## 5. Resultados verificados que se reservan al capítulo de resultados

Los valores siguientes son recuperados de informes ya ejecutados, no resultados nuevos. Se documentan aquí para orientar la posterior exposición y comprobar que la redacción no sobrepasa la evidencia.

- Aplicar directamente `America/Asuncion` con horas inexistentes y ambiguas convertidas en nulas descartó 627 filas fechadas. La reconstrucción por tramos conservó las filas fechadas antes de resolver las coincidencias. La corrección de los 22 bloques de marzo afecta 528 filas y elimina localmente 264 colisiones y 264 posiciones vacías. La adición E052 afecta seis filas más. Tras la reconstrucción inicial todavía existían duplicados y retrocesos, por lo que la consistencia local no equivale a una biyección global.
- Los cortes de octubre y marzo presentan evidencia estructural de cambios efectivos en las marcas; el salto +5 min/+13 ID del 23/03/2020 es compatible con un retroceso y con doce posiciones candidatas sin registro, sin que ello determine el mecanismo de ausencia.
- El contraste en ERA5 de celda cercana durante 2019–2020 favoreció descriptivamente al candidato frente a la hora civil en las métricas globales evaluadas. Por ejemplo, el RMSE en anomalías de presión fue 0,5643 frente a 0,5659 hPa. En DINAC/Meteostat para 2019–2021 el nivel de presión y temperatura favorece ligeramente +4 h constante. En ventanas particulares hay resultados tanto favorables como contrarios al candidato. No se afirma superioridad uniforme ni que la meteorología demuestre el instante UTC.
- La sensibilidad subhoraria varía según la variable, período, referencia y etiquetado. En las comparaciones mensuales archivadas la mediana de la diferencia absoluta de óptimos entre DINAC y ERA5 fue 10 min y entre lectura puntual y media etiquetada a la izquierda 25 min. La envolvente aproximada obtenida por bloques de siete días para niveles de presión alcanzó anchuras medianas de 60 y 50 minutos con DINAC y ERA5, respectivamente. La búsqueda cada cinco minutos no establece una precisión de cinco minutos. Estos resultados sustentan mantener el desfase residual como incertidumbre.
- Se identificaron 40 rachas de marcas repetidas en Cerrito. Las cuatro asignadas por ambas anclas comprenden 33 filas; las otras 36 conservan 2247 filas físicas sin UTC asignada. Se preservan en el producto v1 y no se pierden sus valores. Los resultados de batería y vecindad son evidencia de plausibilidad relativa, no certifican la duración de cada racha.
- Las validaciones documentaron la reconstrucción temporal, incluidas las 534 filas compensadas en los 23 bloques, las 33 asignaciones por anclas y la conservación íntegra de las filas originales. El constructor se ejecutó dos veces con huellas idénticas de sus salidas y el producto recibió validación independiente. La presentación completa del balance, representantes, coincidencias, posiciones de retícula y celdas nulas queda para la unidad 4.3.2 y los resultados correspondientes.

## 6. Trazabilidad documental y reproducibilidad

Rutas relativas al directorio `CARACTERIZACION_DATOS/FIUNA/` del repositorio de investigación. El expediente está preservado en el historial (consolidación del producto v1 en `bce973e` y expedientes antecedentes). Se consultaron los archivos de documentación y código en modo de lectura.

| Paso | Documentos, scripts y tablas efectivamente usados |
|---|---|
| Procedencia y lector | `CODEX/REFERENCIA_TEMPORAL/INVENTARIO_Y_PROCEDENCIA.md`; `tablas/insumos_fuentes.tsv`; `REVISION_CODEX/auditar_estructura.py` (raw, hashfile); `PRODUCTO_INTERMEDIO_PROPIO/construir_producto.py` (references, original_bytes, ingestión de fuente); `ESQUEMA_DATOS.md`; D01–D02. El lector detecta delimitador en la primera línea, interpreta fecha de 2019 con día-mes-año y de 2020–2021 con día/mes/año. Se conserva el registro físico incluso para líneas terminales vacías. |
| Fechas ausentes | `CODEX/FECHAS_AUSENTES/README.md`, `FILAS_SIN_FECHA.tsv`, `ANCLAS.tsv`, `BLOQUES_TERMINALES.tsv`, `estudiar_fechas_ausentes.py`. Las 72 filas carecen de los diez campos y no ofrecen ID reconstruible; en 2020 las anclas entre años están separadas cinco minutos y un ID. |
| Identificación de eventos | `CODEX/REFERENCIA_TEMPORAL/auditar_procedencia_y_relojes.py`; `tablas/ajustes_estacionales_red.tsv`, `bloques_compensatorios_22.tsv`, `perdidas_localizacion_asuncion.tsv`; `REVISION_CODEX/auditar_estructura.py` (SPECS, reticula, cálculo de diferencias y selección por línea); `REVISION_CODEX/tablas/cortes_verificados.tsv`, `bloques_verificados.tsv`, `marzo2020_id.tsv`, `integridad_insumos.tsv`. |
| Conversión efectivamente aplicada | `CODEX/DUPLICADOS_IDENTICOS/estudiar_duplicados.py` (reconstruct); `PRODUCTO_INTERMEDIO_PROPIO/construir_producto.py` (add_clock). Tabla de bloques, cortes y `DUPLICADOS_RESIDUALES/E052/COLISIONES_Y_HUECOS_E052.tsv`, con `FILAS_E052.tsv`, `README.md`, `verificar_e052.py`. D04–D05. |
| Contraste inicialmente ejecutado | `CODEX/REFERENCIA_TEMPORAL/evaluar_hipotesis_temporales.py` (HYPOTHESES, REGIMES, load_dinac_references, load_era5_station_series, build_station_hypotheses_df, prepare_common_support_exact_hourly, compute_metrics_block, evaluate_windowed_aggregation_sensitivity); `tablas/contraste_global_hipotesis.tsv`, `contraste_mensual_red.tsv`, `contraste_por_estacion_regimen.tsv`, `contraste_ventanas_cambio.tsv`, `sensibilidad_agregacion_duplicados.tsv`. |
| Revisión de soporte y subhora | `CODEX/REFERENCIA_TEMPORAL/REVISION_CODEX/README.md`, `CONTINUIDAD.md`, `cotejar_ventanas.py`, `contrastar_subhora.py`, `resumir_y_graficar.py`; `tablas/ventanas_2020_pareadas.tsv`, `soporte_por_lag.tsv`, `sensibilidades_resumen.tsv`, `perfiles_E01.tsv.gz` a `perfiles_E10.tsv.gz`, `minimos_E01.tsv` a `minimos_E10.tsv` y tablas de remuestreos. La revisión corrige la incompatibilidad de etiquetado UTC de la referencia sin modelo del expediente inicial e interpreta de forma prudente los perfiles. El contraste temporal original no produjo un intermedio. |
| Marcas consecutivamente repetidas y anclas | `CODEX/MARCAS_TEMPORALES_REPETIDAS/README.md`, `estudiar_marcas.py`, `GRUPOS.tsv`, `REGISTROS.tsv`, `COLISIONES_ENTRE_PROPUESTAS.tsv`, `CONTINUIDAD_MEDICIONES.tsv`, `CONTRASTE_METEOROLOGICO.tsv`; subexpediente `BATERIA/`, particularmente `README.md`, `estudiar_bateria.py` y `M005_REFERENCIAS.tsv`. Aplicación en `PRODUCTO_INTERMEDIO_PROPIO/construir_producto.py` (apply_runs, constante ASSIGN); D09–D10. |
| Verificación de marcas y alcance de v1 | `CODEX/RETROCESOS_RESIDUALES/README.md`, `RETROCESOS_39.tsv`, `BALANCE.tsv`, `estudiar_retrocesos.py`; `PRODUCTO_INTERMEDIO_PROPIO/ESPECIFICACION_METODOLOGICA.md`, `REGISTRO_DECISIONES.tsv`, `ESQUEMA_DATOS.md`, `RESULTADOS_VERIFICACION.md`, `MANIFIESTO_PRODUCTO.json`, `SHA256SUMS_DATOS.txt`, `construir_producto.py`, `verificar_producto.py`; `ANTIGRAVITY/VALIDACION_PRODUCTO_INTERMEDIO_PROPIO/README.md`, `validar_independiente.py`, `VERIFICACION_INDEPENDIENTE.json`. La validación independiente recalculó las marcas desde los textos y tablas rectoras. |

Los scripts fueron ejecutados históricamente en el entorno `env_asu` de cluster. El manifiesto de v1 documenta Python 3.11.14, pandas 2.3.3, NumPy 2.4.1 y PyArrow 18.1.0. Se preservan las fuentes por huella y las reglas en tablas rectoras. Las instrucciones existentes de ejecución de cada expediente y sus SHA-256 constituyen la referencia para reproducir los procedimientos en una etapa autorizada. Esta sesión no ejecuta scripts científicos ni vuelve a leer los conjuntos de datos.

### Precisiones del contraste que deben preservarse en el expediente

- El contraste de niveles usa centrado por estación dentro del bloque evaluado. En diferencias horarias del contraste global, la identidad de la fila anterior puede variar alrededor de los cortes; `cotejar_ventanas.py` exige también esa identidad para sus controles puntuales. Las medias completas en las ventanas pueden cambiar las filas integrantes bajo hipótesis distintas. La definición de soporte común debe acompañar las métricas cuando se presenten.
- El contraste de referencias horarias en el expediente inicial incluía propuestas de variante sin modelo y variante sinóptica de tres horas, pero el TSV global no contiene sus resultados. La revisión posterior comprobó la incompatibilidad de la etiqueta de zona de la referencia sin modelo, la corrigió para los perfiles subhorarios y constató que una intersección de las seis hipótesis con referencia limitada estrictamente a múltiplos de tres horas queda vacía. No atribuir a la ejecución inicial resultados de esos contrastes no materializados.
- El control inicial utilizó remuestreo diario con 1000 réplicas y centrado fijo. La revisión posterior empleó bloques consecutivos y refijó el centrado. Su criterio exploratorio de equivalencia es RMSE no mayor que 1,01 veces el mínimo, y la envolvente aproximada del perfil usa la máxima desviación remuestreada de sus diferencias. Estas comparaciones caracterizan estabilidad, sin interpretar el intervalo del argmínimo como incertidumbre física del reloj.
- Las referencias horarias son heterogéneas en soporte y procedencia. La diferencia de presión local/reducida se trata mediante el centrado en los contrastes de nivel. Los reportes horarios de Meteostat presentan diferencias de procedencia y cuantización; la explicación específica por mezcla de QFF/QNH permanece hipotética. La revisión retiró la atribución categórica de las alineaciones al oscilador RTC. No se debe reproducir esa atribución de la primera versión del informe.
- Los perfiles mensuales sin 80 horas comunes permanecen ausentes. La rejilla de 29 desplazamientos de cinco minutos expresa la resolución de búsqueda. El contraste con estación 10 es relativo. El control de identidad FIUNA fija utiliza una referencia lineal interpolada únicamente entre horas consecutivas válidas como sensibilidad, no como observación meteorológica de cinco minutos. Cerrito carece de meteorología cruda.

## 7. Cuestiones pendientes y decisiones para la aprobación

1. **Adopción temporal.** Confirmar que la UTC candidata y las cuatro rachas asignadas de v1 serán la referencia inicial para caracterización y experimentos horarios, preservando la marca escrita y la incertidumbre residual. La ejecución estructural y su validación ya existen. No se presume que todos los experimentos históricos previos utilizaron esta versión.
2. **Alcance de incertidumbre subhoraria.** Confirmar la decisión de conservar los perfiles como análisis de estabilidad y de evaluar posteriormente, cuando resulte pertinente, la sensibilidad de emparejamientos, agregaciones y episodios. No aplicar corrección subhoraria sin nueva evidencia que la justifique. La hora real de recepción sigue sin estar documentada.
3. **Documentación operativa pendiente.** Las bitácoras de sincronización, funcionamiento y recepción podrían aclarar los cambios de hora, saltos de ID y duración de las rachas. La falta de esas bitácoras impide atribuir mecanismo específico. La procedencia por hora de la referencia Meteostat de 2021 y una referencia absoluta adicional de temperatura y presión en ese año permanecen pendientes. No bloquean la exposición del procedimiento ejecutado.
4. **Composición.** Aprobar la tabla de cortes y decidir si se incluye la ilustración breve de las dos anclas. Las demás figuras y los recuentos diagnósticos pertenecen al capítulo de resultados.
5. **Validación independiente de la propuesta.** Cotejar la ecuación de reconstrucción con los scripts y las tablas de cortes, el requisito de soporte y el signo del desfase con la implementación, y la distinción entre UTC candidata y asignada con el producto v1. Comprobar que los resultados de Carbon y de su revisión posterior quedan representados con su alcance. Verificar la pertinencia de las referencias existentes y de la separación entre §4.3.1 y §4.3.2. La validación previa de v1 no se presenta como aprobación de esta redacción.

§4.2.2 se aplaza hasta recuperar el acceso a cluster y poder cotejar los archivos y metadatos históricos de MADES. No se inicia la unidad 4.3.2. No se modificó el manuscrito ni se realizaron experimentos, commits o pushes. La propuesta queda detenida para discusión con el investigador.
