# Propuesta de redacción de §4.3.5. Construcción del producto horario y admisibilidad de observaciones

21 de diciembre de 2026. Propuesta para revisión editorial del investigador. No se incorpora a `capitulos/03_metodologia.tex`. Parte de la base de la memoria `main` (`cf28150`), cuyo capítulo 4 termina hoy en §4.3.3 y §4.6.1, con §4.3.4 pendiente de incorporación y §4.2.2 reservada a MADES.

Fuentes recuperadas: [CONSOLIDACION_PRODUCTO_HORARIO_FIUNA.md](CONSOLIDACION_PRODUCTO_HORARIO_FIUNA.md), [CONSOLIDACION_4_3_5_PRELIMINAR_COBERTURA.md](CONSOLIDACION_4_3_5_PRELIMINAR_COBERTURA.md), [PROPUESTA_PERIODO_EXPERIMENTAL_FIUNA.md](PROPUESTA_PERIODO_EXPERIMENTAL_FIUNA.md), los expedientes [PRODUCTO_HORARIO_EXPLORATORIO_V1](../CARACTERIZACION_DATOS/FIUNA/PRODUCTO_HORARIO_EXPLORATORIO_V1/INFORME.md) y [EVALUACION_AUSENCIAS_2020](../CARACTERIZACION_DATOS/FIUNA/EVALUACION_AUSENCIAS_2020/INFORME.md), la fila 4.3.5 de [PROPUESTA_ESTRUCTURA_CAPITULO_4.md](PROPUESTA_ESTRUCTURA_CAPITULO_4.md) y el texto aprobado de §4.3.2, §4.3.3 y §4.6.1. No se repitieron experimentos ni se abrieron concentraciones adicionales.

---

## 1. Decisiones aprobadas que la sección debe reflejar

| Decisión | Estado | Fuente |
|---|---|---|
| Retícula horaria UTC con intervalo $[t-\Delta t,\,t)$ y etiqueta de cierre $t$, compatible con la ecuación 4.13 | Aprobada | §4.6.1; consolidación del producto horario |
| Media aritmética de las lecturas finitas disponibles de cada variable, con denominador propio y sin interpolación | Aprobada | consolidación del producto horario |
| Cobertura mínima de seis lecturas por hora, sin extensión temporal mínima obligatoria; variantes de nueve y doce lecturas conservadas como sensibilidad | Aceptación **preliminar** | consolidación preliminar de cobertura |
| Preservación íntegra de indicadores de cobertura, procedencia y descriptores contextuales, sin exclusión automática | Aprobada | ambas consolidaciones |
| Conservación separada de la cola UTC de 2022 y de las observaciones sin marca asignada | Aprobada | informe del producto horario |
| Período principal de abril de 2019 a diciembre de 2020 (UTC) y reserva condicional de 2021 | Aprobada (Estrategia 3) | consolidación del producto horario |
| Política de ceros persistentes, igualdades granulométricas, extremos y segmentos de adquisición discontinua | **Abierta** | consolidación preliminar, §4 |
| Tratamiento de PM₁₀ en `Estacion2` y `Estacion4` para configuraciones multifracción | **Abierta** | consolidación del producto horario, §2 |
| Disponibilidad temporal al emitir | **Abierta** (la base es retrospectiva) | informe del producto horario |

---

## 2. Deslinde entre procedimiento y resultado

**Corresponde a §4.3.5 (procedimiento):** el calendario horario, la definición de la media y del indicador de cobertura, el tratamiento de variables con distinta disponibilidad, la preservación de metadatos y procedencia, el diseño de la evaluación de sensibilidad a las ausencias, la regla de admisibilidad adoptada y las decisiones que permanecen abiertas.

**Se reserva para Resultados (cuantitativo):**

- Cobertura anual por umbral (≥6, ≥9, ≥12 lecturas y ≥6 con extensión ≥30 min) y su contraste con las horas del intervalo.
- El patrón periódico de julio a septiembre de 2020 (seis lecturas presentes seguidas de cuatro ausentes, ciclo de 50 min) y el inventario de máscaras de 2020.
- Los errores de submuestreo por régimen, número de lecturas y extensión, y la fracción de masa retenida por cada requisito.
- El resumen de conteos de procedencia (copias vinculadas, compensaciones horarias, dos anclas, normalizaciones de PM₁₀, observaciones sin marca).
- Las doce figuras de cobertura y niveles (`RED_COBERTURA_PM25.png` y `Estacion1.png`–`Estacion11.png`) y las tablas mensuales y anuales del producto.

**Corresponde a otras secciones:** la delimitación de entrenamiento, validación y prueba (§4.8, manifiesto 2A), el análisis de episodios (§4.4) y la elección de predictores (§4.6.2).

---

## 3. Redacción propuesta

### Construcción del producto horario y admisibilidad de observaciones

La tarea predictiva de la Sección 4.6 se define sobre series de concentración media horaria referidas a una retícula UTC (ecuación~\eqref{eq:intervalo_objetivo_horario}). Estas series se construyeron a partir del producto intermedio de la Sección 4.3.2, sin modificar los valores originales ni suprimir ningún registro. Para cada estación \(s\) se definió el calendario completo de intervalos \([t-\Delta t,\,t)\), con \(\Delta t=1\,\mathrm{h}\) y \(t\) como marca de cierre, desde el 1 de enero de 2019 hasta el 1 de enero de 2022 (UTC, extremo excluido). Las últimas observaciones de los archivos de 2021, cuyas marcas corresponden al 1 de enero de 2022, se conservaron en horas adicionales identificadas por separado, de modo que el calendario de 2019 a 2021 no se altera. Cada intervalo distingue las horas anteriores al inicio o posteriores al final del tramo registrado por la estación de las horas que pertenecen a ese tramo, de modo que la ausencia de registro de un emplazamiento no se confunda con una ausencia dentro de su período de operación.

Cada intervalo comprende como máximo doce posiciones de la retícula de cinco minutos \(\mathcal{G}_s\) (ecuación~\eqref{eq:reticula_cinco_minutos_fiuna}). Sea \(P_{s,t}\) el conjunto de las posiciones de \(\mathcal{G}_s\) contenidas en \([t-\Delta t,\,t)\), y sea \(O_{s,t,j}\subseteq P_{s,t}\) el subconjunto de posiciones con un valor numérico finito de la variable \(j\), con \(n_{s,t,j}=|O_{s,t,j}|\). Cada posición contiene a lo sumo un representante, de modo que las copias exactas vinculadas no intervienen en el recuento. La media horaria observada y el indicador de cobertura con soporte mínimo \(m\) son

\begin{equation}
  \bar{c}_{s,t,j}=\frac{1}{n_{s,t,j}}\sum_{i\in O_{s,t,j}} v_{i,j},
  \qquad
  \omega^{(m)}_{s,t,j}=\mathbf{1}\{n_{s,t,j}\ge m\},
  \label{eq:media_horaria_cobertura_fiuna}
\end{equation}

donde \(v_{i,j}\) es el valor decimal de la variable \(j\) en la posición \(i\). La serie horaria con soporte mínimo \(m\) toma el valor \(\bar{c}_{s,t,j}\) cuando \(\omega^{(m)}_{s,t,j}=1\) y permanece ausente en caso contrario. Cada variable tiene su propio denominador, por lo que la falta de una variable no invalida las demás en la misma hora. Esta condición es relevante en Cerrito, que no registra temperatura, humedad relativa ni presión. No se interpolaron las horas ausentes ni se ponderaron las lecturas por su posición dentro de la hora. En lo que sigue, \(c_{s,t}\) designa la serie de \(\mathrm{PM}_{2{,}5}\) con \(m=6\), definida cuando \(\omega^{(6)}_{s,t,\mathrm{PM}_{2{,}5}}=1\). Las variantes con \(m=9\) y \(m=12\) y la media con cualquier soporte positivo se conservaron para los análisis de sensibilidad.

Además de la media, el producto conserva por variable y por hora todos los campos necesarios para reconstruir su soporte y su origen (Tabla~\ref{tab:campos_producto_horario_fiuna}): el número de lecturas, la máscara de las doce posiciones, los minutos de la primera y la última lectura, la extensión entre ambas, las rachas máximas de posiciones válidas y ausentes, los valores mínimo y máximo, y los recuentos de ceros y de valores negativos. El identificador de cada observación presente permite remontarse hasta el archivo y la línea originales mediante los componentes A y B del producto intermedio (Tabla~\ref{tab:componentes_intermedio_fiuna}). Las horas que contienen posiciones afectadas por compensación horaria, anclaje doble de la marca temporal, normalización de \(\mathrm{PM}_{10}\) o copias vinculadas se identifican con sus recuentos y máscaras, y se conservan también los descriptores de consistencia contextual calculados sobre las lecturas simultáneas. Por tratarse de un producto construido con posterioridad a la adquisición, las horas se asignan según las marcas reconstruidas en la Sección~\ref{sec:referencia_temporal_fiuna} y no según el instante de recepción de cada lectura, información que no está disponible. La disponibilidad de los datos en un instante de emisión real no queda representada por el producto.

\begin{table}[!t]
  \centering
  \caption{Familias de campos conservadas en el producto horario de FIUNA.}
  \label{tab:campos_producto_horario_fiuna}
  \small
  \renewcommand{\arraystretch}{1.15}
  \begin{tabular}{@{}p{3.2cm} p{5.0cm} p{4.6cm}@{}}
    \toprule
    Familia & Contenido por hora y variable & Función \\
    \midrule
    Cobertura & Número de lecturas, máscara de doce posiciones, primera y última lectura, extensión, rachas máximas válida y ausente, indicadores de soporte mínimo de 6, 9 y 12 lecturas, estado respecto del intervalo registrado & Evaluar el soporte de cada media y la continuidad intrahoraria \\
    Valor & Media observada, medias con soporte mínimo 6, 9 y 12, mínimo, máximo, recuentos de ceros y de valores negativos & Conservar la información de cada variable sin transformarla \\
    Procedencia & Identificadores de las observaciones, copias vinculadas, compensación horaria, anclaje doble, normalización de \(\mathrm{PM}_{10}\), hora adicional posterior a 2021 & Remontarse al registro original y a la regla aplicada \\
    Calidad contextual & Inversiones entre fracciones, igualdades positivas, ceros simultáneos, pares \(\mathrm{PM}_{2{,}5}\)--humedad relativa y pares con humedad superior al 80\,\% & Describir la consistencia sin definir exclusiones \\
    \bottomrule
  \end{tabular}

  \begin{minipage}{0.93\textwidth}
    \footnotesize
    \vspace{3pt}
    Los campos se almacenan por estación y hora UTC. Los descriptores de calidad contextual no constituyen reglas de exclusión. Elaboración propia.
  \end{minipage}
\end{table}

El requisito de cobertura define el soporte de la media, no la plausibilidad física del valor. Para examinar el efecto de una hora parcialmente observada sobre la media se evaluó la sensibilidad a las ausencias. Se tomaron las horas con las doce lecturas de \(\mathrm{PM}_{2{,}5}\), a las que se aplicó cada máscara de ausencia observada en las mismas estaciones, y se calculó el error de submuestreo

\begin{equation}
  e_{s,t}(\mathcal{M})=\frac{1}{|\mathcal{M}|}\sum_{i\in\mathcal{M}} v_{i}-\frac{1}{12}\sum_{i=1}^{12} v_{i},
  \label{eq:error_submuestreo_horario_fiuna}
\end{equation}

donde \(\mathcal{M}\subseteq\{1,\dots,12\}\) es el conjunto de posiciones conservadas por la máscara. Se consideraron dos familias de máscaras, el patrón periódico de ausencias identificado en los metadatos de cobertura y el conjunto de todas las máscaras parcialmente observadas del año. Cada hora completa aportó peso total unitario, repartido entre las máscaras de su estación según su frecuencia. Las horas se estratificaron por el máximo cambio absoluto entre lecturas consecutivas, con los cuantiles 25 y 75\,\% de cada estación como límites entre regímenes estable, intermedio y de cambio rápido. Se resumieron el sesgo, el error absoluto medio y los percentiles del error absoluto, y se compararon los requisitos de seis, nueve y doce lecturas con y sin una extensión mínima de 30 minutos entre la primera y la última lectura, contrastando el error con la fracción de máscaras retenida. La referencia es la media de las doce lecturas del propio sensor y no una medición externa. Las concentraciones se leyeron únicamente en los períodos de desarrollo anteriores al 1 de mayo de 2020. Los metadatos de ausencia posteriores se consultaron solo para reproducir el patrón periódico y no constituyen una evaluación de las concentraciones de esos meses.

Se adopta preliminarmente el requisito de al menos seis lecturas finitas por hora, sin extensión temporal mínima. La elección equilibra el error de submuestreo con el soporte disponible, porque exigir nueve o doce lecturas elimina las horas del trimestre con ausencias periódicas, y la extensión mínima descarta una fracción apreciable de los casos a cambio de una reducción moderada del error durante los cambios rápidos (Sección~\ref{sec:resultados_producto_horario}). Una hora con seis lecturas en un régimen de cambio rápido puede diferir apreciablemente de la media completa, por lo que la cobertura declarada acompaña a cada valor y las configuraciones experimentales pueden elevar el requisito como análisis de sensibilidad.

La admisibilidad de las observaciones para el cálculo de la media se limita a que el valor sea numérico y finito. El producto conserva los ceros, los valores negativos, los extremos y las igualdades entre fracciones como lecturas del instrumento. No se aplican límites de rango, restricciones sobre los cocientes granulométricos ni exclusiones basadas en percentiles retrospectivos. Los percentiles empleados en la caracterización de la Sección 4.3.3 son descriptivos y no intervienen en la construcción del producto. La evaluación de estabilidad de esa sección identifica estaciones y períodos con ceros persistentes, igualdades entre fracciones o cambios de nivel cuya interpretación, ambiental o instrumental, permanece abierta. Estos segmentos permanecen en el producto con sus indicadores, y su tratamiento se define al delimitar el período de estudio y al diseñar los experimentos.

El período principal de estudio se extiende de abril de 2019 a diciembre de 2020 (UTC), desde el inicio efectivo de cada estación hasta el cierre de 2020. `Estacion1` se incorpora desde su primera observación, el 1 de enero de 2020, de modo que la red cuenta con diez estaciones en 2019 y once en 2020. Dentro de este período se conservan sin imputación las ausencias de `Estacion7` y `Estacion10` del último trimestre de 2020. La compresión de la fracción gruesa en `Estacion4` y `Estacion2` durante 2020 se señala mediante indicadores de seguimiento, y su efecto sobre \(\mathrm{PM}_{10}\) y los cocientes granulométricos se evaluará en las configuraciones que los empleen. Cerrito se mantiene como estación rural de fondo para \(\mathrm{PM}_{2{,}5}\), sin meteorología propia. El año 2021 queda fuera del período principal. Los cambios persistentes de nivel y de composición granulométrica documentados en varias estaciones durante ese año se examinarán, sin compromiso previo de uso, como experimento complementario de estabilidad y generalización que distingue las estaciones sin cambio de las que presentan deterioro severo.

---

## 4. Fundamentos y trazabilidad bibliográfica

No se proponen nuevas referencias. Las citas se mantienen mínimas porque los procedimientos son diseño propio del producto, sustentados en los resultados de las secciones anteriores.

| Afirmación | Fundamento | Estado |
|---|---|---|
| Respuesta del OPC‑N2 a la humedad y su efecto sobre el \(\mathrm{PM}_{2{,}5}\) | `crilley2018eaopc` (ya citada en §4.3.3) | Pertinente si se menciona el descriptor de humedad superior al 80 %; verificar localizador al redactar |
| Umbral de humedad relativa del 80 % del conjunto publicado | `recalde2026eadatos` (ya citada en §4.3.3) | Pertinente; verificar localizador |
| Retícula \(\mathcal{G}_s\), marcas asignadas, copias vinculadas, componentes A–E | `eq:reticula_cinco_minutos_fiuna`, `eq:balance_conservacion_fiuna`, `tab:componentes_intermedio_fiuna` y `sec:producto_intermedio_fiuna` | Referencia cruzada interna |
| Convención de cierre y soporte de la etiqueta | `eq:intervalo_objetivo_horario` (ecuación 4.13, §4.6.1) | Referencia cruzada interna |
| Error de submuestreo, estratificación por cambio rápido y regla de seis lecturas | Evaluación propia, `EVALUACION_AUSENCIAS_2020` | Diseño propio; sin fuente externa |
| Mecanismos de ausencia (MCAR, MAR, MNAR) | Rubin (1976), registrado en `EA6/CARACTERIZACION_DATOS/CODEX/REGISTRO_FUENTES.tsv` | **No se incorpora** en esta versión; disponible si el investigador desea formalizar el supuesto de ausencia independiente del valor |

Las fuentes citadas no se reabrieron en esta intervención. Antes de redactar la versión definitiva corresponde confirmar páginas o secciones, conforme a `AGENTS.md`.

---

## 5. Decisiones editoriales y pendientes

1. **Ubicación del período principal.** Los párrafos finales sobre el período de estudio podrían residir en §4.3.5 (versión propuesta) o en la apertura de §4.8, junto con las particiones 2A. Mantenerlos en §4.3.5 cierra la subsección con el alcance temporal de los datos; trasladarlos evita anticipar decisiones de diseño. Se recomienda conservarlos aquí en forma breve y remitir las particiones a §4.8.
2. **Tabla de familias de campos.** Se propone como única tabla de la subsección por su función de inventario. Puede suprimirse si se prefiere describir los campos en el texto.
3. **Nivel de detalle de la evaluación de sensibilidad.** El párrafo de diseño es extenso y podría reducirse a las comparaciones esenciales, trasladando la especificación completa al expediente.
4. **Remisión a Resultados.** La etiqueta `sec:resultados_producto_horario` es provisional hasta que exista la subsección correspondiente del capítulo de Resultados.
5. **Ecuaciones.** Se proponen dos ecuaciones nuevas (`eq:media_horaria_cobertura_fiuna` y `eq:error_submuestreo_horario_fiuna`) y se remite a `eq:reticula_cinco_minutos_fiuna` y `eq:intervalo_objetivo_horario` (4.13). La numeración final depende de que se incorpore §4.3.4.
6. **Notación.** \(c_{s,t}\) en esta sección designa la media horaria con \(m=6\), distinta de \(c_{i,d}\) de §4.3.3, que es la concentración del registro \(i\) para la fracción \(d\). Se indica en el texto. \(\omega^{(m)}\) se eligió para no confundirse con \(\mathbf{R}_k\) de `eq:operador_registro_temporal` (capítulo 2).
7. **Decisiones sin cerrar.** Política de admisibilidad física, tratamiento de PM₁₀ en `Estacion2` y `Estacion4`, disponibilidad al emitir, uso definitivo de 2021 y confirmación formal de la regla de seis lecturas tras la revisión del investigador. No se aplican exclusiones nuevas.
8. **Validación independiente.** Pendiente, tanto para el producto horario como para la redacción.

No se modificó el manuscrito, la bibliografía ni `ESTADO_TESIS.md` por la elaboración de este documento. Su registro se efectúa en [CONSOLIDACION_EXPEDIENTE_CARACTERIZACION_2A.md](CONSOLIDACION_EXPEDIENTE_CARACTERIZACION_2A.md).
