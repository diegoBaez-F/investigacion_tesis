# Propuesta de redacción de §4.3.6. Caracterización estadística y espaciotemporal de las series horarias

21 de diciembre de 2026. Propuesta para revisión editorial del investigador. No se incorpora a `capitulos/03_metodologia.tex`. Sustituye, como texto candidato, la formulación de [PROPUESTA_4_3_6.md](PROPUESTA_4_3_6.md) con las correcciones de [DICTAMEN_4_3_6.md](DICTAMEN_4_3_6.md) consolidadas en [CONSOLIDACION_METODOLOGICA_4_3_6.md](CONSOLIDACION_METODOLOGICA_4_3_6.md), y recoge el procedimiento efectivamente ejecutado en [CARACTERIZACION_HORARIA_DESARROLLO_2A](../CARACTERIZACION_DATOS/FIUNA/CARACTERIZACION_HORARIA_DESARROLLO_2A/README.md), cuya aceptación preliminar por el investigador y cuya validación independiente pendiente se registran en [CONSOLIDACION_EXPEDIENTE_CARACTERIZACION_2A.md](CONSOLIDACION_EXPEDIENTE_CARACTERIZACION_2A.md).

Fuentes recuperadas: `EA6/CARACTERIZACION_DATOS/CODEX` (`INVESTIGACION_CARACTERIZACION_DATOS.md`, `MATRIZ_PROCEDIMIENTOS.tsv`, `REGISTRO_FUENTES.tsv`), los fundamentos de C1, C3 y C7, [CONSOLIDACION_PARTICIONES_2A.md](CONSOLIDACION_PARTICIONES_2A.md), `EVALUACION_FISICA_B04.md` y el texto aprobado de §4.3.3 y §4.6.1. No se ejecutaron análisis nuevos para esta redacción.

---

## 1. Función de la subsección y deslinde

§4.3.6 llena la laguna detectada entre el producto horario (§4.3.5) y el diseño de predictores y modelos (§4.6): la memoria describe cómo se construyen las series, pero no cómo se caracteriza su estructura temporal y espacial antes de definir ventanas, retardos y referencias. La subsección es metodológica. Describe cuatro diagnósticos, el soporte sobre el que se calculan, las reglas que preservan la reserva experimental y las limitaciones de interpretación.

| Se incluye en §4.3.6 | Se excluye | Destino |
|---|---|---|
| Definiciones, estimadores, reglas de soporte y reglas de higiene temporal de los cuatro diagnósticos | Cifras, cuantiles, correlaciones, soporte numérico | Capítulo de Resultados |
| Convenciones de umbrales, rachas, desfases y signo de la CCF | Las cuatro figuras principales y las siete tablas | Resultados (figuras) y expediente (tablas completas) |
| Reglas para reestimar parámetros dentro de los pliegues | Elección de ventanas, retardos y referencias | §4.6.2–§4.6.4 |
| Reserva del bloque de prueba y de 2021 | Definición de los pliegues y tamaños muestrales | §4.8 y manifiesto 2A |
| Coherencia espacial entre estaciones FIUNA | Dispersión entre estaciones de una misma celda WRF–CHIMERE | §4.7.1 |
| Descripción de la serie horaria | Dinámica física de episodios (E01–E15) | §4.4 |

Se descartaron, con la justificación de la matriz `CD-01` a `CD-09`, el análisis espectral clásico (requiere malla completa), la estimación asintótica GEV/GPD, el *kriging*, la imputación múltiple y la información mutua continua. Los argumentos se conservan en la propuesta original y el dictamen. No se reiteran en la prosa de la memoria.

---

## 2. Redacción propuesta

### Caracterización estadística y espaciotemporal de las series horarias

Las series horarias de \(\mathrm{PM}_{2{,}5}\) de FIUNA se caracterizaron antes de diseñar los experimentos predictivos, con el propósito de identificar sus escalas de memoria, sus ciclos, la magnitud de sus cambios y su coherencia entre estaciones. Los diagnósticos reutilizan las series de la Sección 4.3.5, \(c_{s,t}\), y respetan los huecos de cobertura. Un valor existe solo cuando la hora cumple el requisito de seis lecturas, y todo estadístico se calcula sobre los pares o las secuencias de horas realmente observadas, sin imputación ni interpolación. Cada resultado se acompaña del soporte efectivo en que se basa. La caracterización no pretende reproducir los procedimientos de las Secciones 4.3.3 y 4.3.5, que ya describen la distribución marginal, la cobertura y la sensibilidad a las ausencias. Se limita a las propiedades temporales y espaciales que condicionan el diseño predictivo.

Los cálculos se restringieron al bloque de desarrollo (1 de abril de 2019 a 1 de mayo de 2020, UTC), de modo que ninguna concentración del bloque reservado para la prueba principal ni de 2021 interviene en las decisiones de diseño (Sección 4.8). Las cantidades estimadas con el bloque completo, como los perfiles de fase o los umbrales cuantílicos, se emplean solo como descripción. Cualquier parámetro que se use dentro de un pliegue temporal de validación se reestima exclusivamente con el entrenamiento correspondiente a ese pliegue. La estabilidad de los perfiles y de los cuantiles frente a los cortes de entrenamiento se examina con ese fin. La caracterización descriptiva del período completo, que sirve al primer eje de la investigación, se realizará después de fijar las decisiones del diseño predictivo y no las modifica. `Estacion1` solo dispone de observaciones de enero a abril de 2020 en el bloque de desarrollo. Se analiza por separado, o se compara con las demás estaciones restringidas a esa ventana común, de modo que su estacionalidad no se confunda con la de los doce meses restantes.

**Estructura temporal, ciclos y dependencia.** Para cada estación, sea \(u(t)\in\{0,\dots,23\}\) la hora UTC de inicio del intervalo y \(g(t)\) el semestre, frío (abril a septiembre) o cálido (octubre a marzo). Se calcularon la mediana y los cuartiles de \(c_{s,t}\) para cada combinación de hora y semestre, y se definió la anomalía horaria

\begin{equation}
  \tilde{c}_{s,t}=c_{s,t}-\operatorname{med}_{s}\bigl(u(t),g(t)\bigr),
  \label{eq:anomalia_fase_fiuna}
\end{equation}

donde \(\operatorname{med}_{s}\) es la mediana de las horas observadas de la estación en esa fase. Esta estratificación cuenta con 48 celdas de soporte amplio y resulta menos sensible que una estratificación por hora y mes a los episodios regionales prolongados, que de otro modo serían absorbidos por el perfil. La fracción de varianza explicada por la hora y por la interacción hora–semestre se calculó con las medias de fase como referencia descriptiva. El mes de abril aparece dos veces en el bloque de desarrollo, por lo que se verificó que ponderar cada mes calendario por igual no modifica apreciablemente los perfiles. Los ciclos se presentan en hora UTC y se indica su equivalencia con la hora fija UTC−4, que difiere de la hora civil de Paraguay durante el horario de verano.

La dependencia lineal se describió mediante la autocorrelación muestral con desfases de 1 a 168 horas. Con la máscara de cobertura \(\omega_{s,t}\) de la serie, el estimador emplea el conjunto de pares observados \(\mathcal{T}_{s,\ell}=\{t:\omega_{s,t}=\omega_{s,t+\ell\Delta t}=1\}\),

\begin{equation}
  \widehat{r}_{s}(\ell)=\operatorname{Corr}\bigl(z_{s,t},\,z_{s,t+\ell\Delta t}\bigr)_{t\in\mathcal{T}_{s,\ell}},
  \qquad z\in\{c,\tilde{c}\},
  \label{eq:acf_pares_observados_fiuna}
\end{equation}

es decir, la correlación de Pearson muestral entre los extremos de los pares, de modo que \(|\widehat{r}_{s}(\ell)|\le 1\) y se informa el número de pares \(|\mathcal{T}_{s,\ell}|\). Con huecos, este estimador no garantiza una matriz de autocovarianza semidefinida positiva, por lo que se emplea como descripción y no como entrada de ecuaciones de Yule–Walker. Se aplicó a los niveles y a las anomalías, y se complementó con la correlación de rangos de Spearman en desfases seleccionados. La autocorrelación parcial se obtuvo mediante regresión lineal por mínimos cuadrados con intercepto de \(z_{s,t}\) sobre sus \(k\) valores anteriores, con \(k\le 48\) horas y exclusivamente sobre ventanas contiguas completas, con el soporte de ventanas informado para cada orden. Este límite cubre dos ciclos diurnos sin sacrificar muestra en las estaciones con huecos. Las bandas asintóticas del ruido blanco no se emplean como intervalos de confianza, pues no son válidas bajo heterocedasticidad ni colas pesadas. Las ecuaciones de autocorrelación y de estandarización por fase del capítulo 2 (`eq:estimador_autocorrelacion_desfase`, `eq:periodicidad_estandarizacion`) fundamentan estas definiciones.

**Distribución de incrementos multihorizonte.** Para cada horizonte \(h\in\{1,3,6,12,24\}\) se definió el incremento

\begin{equation}
  D^{(h)}_{s,t}=c_{s,t+h\Delta t}-c_{s,t},
  \label{eq:incremento_horizonte_fiuna}
\end{equation}

cuyo opuesto es el error de la referencia de persistencia. Se resumieron su sesgo, su error absoluto medio, su raíz del error cuadrático medio y sus cuantiles empíricos, tomados como la inversa generalizada de la función de distribución empírica, y los cuantiles del valor absoluto. Los cálculos se realizaron sobre los orígenes comunes a los cinco horizontes, para que las diferencias entre horizontes no mezclen cambios de población. En los mismos orígenes se contrastó el incremento con la diferencia respecto de la hora homóloga de las 24 horas anteriores (`eq:c3_homologo`), \(c_{s,t+h\Delta t}-c_{s,t+(h-24)\Delta t}\), que coincide con \(D^{(24)}_{s,t}\) para \(h=24\). El contraste es necesario porque a las 12 horas el incremento compara fases opuestas del ciclo diurno, mientras que a las 24 horas compara la misma fase, y la dispersión de \(D^{(h)}\) por sí sola mezcla ambos efectos. Como la concentración no es negativa, \(D^{(h)}_{s,t}\ge -c_{s,t}\), restricción algebraica que impide interpretar la asimetría condicional al nivel inicial como diferencia entre formación y remoción.

**Persistencia y duración de excedencias.** Para cada estación se definieron umbrales relativos, los cuantiles 0,90 y 0,95 de la concentración horaria observada en el bloque de desarrollo, que priman en el análisis porque la escala de los sensores difiere entre estaciones. Se conservaron además tres cortes fijos de 15, 25 y 35 \(\mu\mathrm{g\,m}^{-3}\) como referencias numéricas secundarias, expresadas en la escala del sensor y sin interpretación sanitaria ni regulatoria, ya que las guías correspondientes se refieren a medias de 24 horas determinadas con instrumentación de referencia. Una racha local de excedencia horaria es una secuencia maximal de horas observadas consecutivas con \(c_{s,t}>u\). La denominación evita la confusión con los episodios regionales E01 a E15 de la Sección 4.4. Una racha se clasifica como verificada cuando la hora anterior y la posterior pertenecen al bloque y están observadas con \(c_{s,t}\le u\). Si limita con un hueco o con el borde del bloque, la duración queda censurada y se contabiliza aparte, de modo que un hueco horario no fragmente una racha continua ni acorte artificialmente las duraciones. Como análisis de sensibilidad se agruparon las rachas separadas por menos de \(\tau_{\mathrm{sep}}=6\) horas observadas por debajo del umbral, sin cruzar huecos, y se comparó con \(\tau_{\mathrm{sep}}=0\). Se informaron la tasa marginal de excedencia, el número de rachas verificadas y censuradas y sus duraciones.

**Dependencia espacial entre estaciones.** Para cada par de estaciones de FIUNA se calcularon las correlaciones de Pearson y de Spearman entre las horas simultáneas, sobre los niveles y sobre las anomalías de la ecuación~\eqref{eq:anomalia_fase_fiuna}, y se relacionaron con la distancia geodésica entre los emplazamientos. La comparación sobre anomalías evita que el ciclo diurno compartido infle la correlación. Se distinguieron los pares entre estaciones urbanas, los que incluyen la estación de fondo urbano de Ñu Guasu y los que incluyen la estación rural de Cerrito, así como el comportamiento en la ventana de enero a abril de 2020, cuando coexisten las once estaciones, y la sensibilidad a los cambios de `Estacion4` posteriores al 19 de abril de 2020. La correlación cruzada con desfase sigue la convención del capítulo 2 (`eq:covarianza_correlacion_desfase`),

\begin{equation}
  \widehat{\rho}_{s,r}(\ell)=\operatorname{Corr}\bigl(\tilde{c}_{s,t+\ell\Delta t},\,\tilde{c}_{r,t}\bigr)_{t\in\mathcal{T}_{s,r,\ell}},
  \label{eq:ccf_anomalias_fiuna}
\end{equation}

con \(\mathcal{T}_{s,r,\ell}=\{t:\omega_{r,t}=\omega_{s,t+\ell\Delta t}=1\}\), de modo que \(\ell>0\) indica que \(r\) antecede a \(s\). Se evaluó entre \(-6\) y \(+6\) horas en los pares urbanos y entre \(-12\) y \(+12\) horas en los pares con Cerrito. Una correlación cruzada incondicional mide sincronía y asociación de segundo orden. No identifica transporte ni garantiza ganancia predictiva. La posición de Cerrito respecto de Asunción varía con la dirección del viento, de modo que flujos opuestos pueden compensarse al promediar todo el período, y la humedad relativa y la capa límite pueden inducir correlación común. Un desfase dirigido solo podría reconocerse tras condicionar por régimen meteorológico, lo que corresponde al análisis de la Sección 4.4 y a las hipótesis del eje predictivo.

Los diagnósticos describen dependencia lineal de segundo orden y órdenes de magnitud de las variaciones. No identifican mecanismos ni determinan por sí solos las ventanas, los retardos o las referencias, que se contrastan con validación temporal progresiva en las Secciones 4.6 y 4.8.

---

## 3. Tabla propuesta (opcional)

| Diagnóstico | Pregunta | Estimador y soporte | Uso posterior |
|---|---|---|---|
| Estructura temporal | ¿Qué fracción de la variabilidad corresponde a la fase y hasta qué desfase persiste la dependencia lineal? | Medianas por hora y semestre; ACF por pares observados hasta 168 h; PACF por regresión contigua hasta 48 h | Codificación de fase, familias de ventanas y retardos |
| Incrementos | ¿Cuál es la escala de variación que debe superar un modelo en cada horizonte? | \(D^{(h)}\) sobre orígenes comunes, con contraste homólogo de 24 h | Referencias ingenuas, función de pérdida, forma de la variable objetivo |
| Rachas de excedencia | ¿Cuánto duran y con qué frecuencia ocurren las superaciones locales? | Cuantiles 0,90 y 0,95 por estación; rachas verificadas y censuradas; \(\tau_{\mathrm{sep}}\in\{0,6\}\) h | Definición de transiciones y evaluación de eventos |
| Dependencia espacial | ¿Cuánto se comparte entre estaciones y existen desfases? | Pearson y Spearman simultáneas; CCF de anomalías | Covariables vecinas y modelos compartidos frente a locales |

La tabla resume el diseño sin cifras y puede suprimirse si el texto resulta suficiente.

---

## 4. Elementos reservados para el capítulo de Resultados

- **Figuras principales (ya generadas, aprobadas preliminarmente):**
  1. `01_estructura_temporal_ciclos_memoria.png` (ciclo diurno, ACF y PACF).
  2. `02_incrementos_multihorizonte.png` (error de persistencia y de la referencia homóloga, distribución de incrementos).
  3. `03_persistencia_rachas_excedencia.png` (umbrales por estación y duración de rachas).
  4. `04_dependencia_espacial_red.png` (correlación frente a distancia y CCF).
- **Tablas del expediente:** siete archivos TSV con los valores completos. Para el capítulo de Resultados se sugieren, como máximo, tablas compactas de varianza explicada por fase, error de persistencia frente a la referencia homóloga, y rachas por umbral, dejando el resto en el expediente.
- **Hallazgos cuantitativos:** los resultados numéricos del [INFORME.md](../CARACTERIZACION_DATOS/FIUNA/CARACTERIZACION_HORARIA_DESARROLLO_2A/INFORME.md), incluidas sus limitaciones (cobertura de `Estacion1`, escala de los sensores, colas pesadas, carácter incondicional de la CCF), se presentan como resultados y no se anticipan en la metodología.

---

## 5. Fundamentos y trazabilidad bibliográfica

Solo se usan claves ya presentes en `bibliografia/referencias.bib`. Las asignaciones provienen de la propuesta, del dictamen y de los expedientes C1–C7. Las fuentes no se reabrieron en esta intervención. Antes de la redacción definitiva debe verificarse que cada referencia respalde la afirmación indicada y fijarse el localizador.

| Afirmación | Fundamento | Observación |
|---|---|---|
| Autocorrelación, autocorrelación parcial y correlación cruzada de series temporales | `shumway2011`, `brockwell2016` | Verificar capítulos y páginas |
| Persistencia, climatología por fase y dependencia en variables atmosféricas | `wilks2006` | Verificar secciones |
| Dependencia temporal y promediado en datos ambientales | `hsieh2023` | Verificar pertinencia para la afirmación sobre bandas de confianza |
| Separación cronológica y evaluación progresiva en series temporales | `tashman2000c7`, `bergmeir2018c7` | Cita para la regla de reestimación dentro de los pliegues |
| Respuesta higroscópica del OPC‑N2 y escala del sensor | `crilley2018eaopc`, `crilley2020eaopc` | Cita para el carácter instrumental de los cortes fijos |
| Evaluación de transiciones sin circularidad | `liou2020eatransiciones`, `perezcarrasquilla2023eaprediccion` | Cita solo si se desarrolla la relación con la evaluación de eventos |
| Estimadores de autocorrelación, estandarización por fase, covarianza cruzada, referencia homóloga | `eq:estimador_autocorrelacion_desfase`, `eq:periodicidad_estandarizacion`, `eq:covarianza_correlacion_desfase`, `eq:c3_homologo` | Remisión interna al capítulo 2 |
| Reglas de rachas verificadas y censuradas, umbrales relativos y cortes secundarios | Diseño propio, derivado de `CD-05b` y `CD-07c` | Sin fuente externa; se explica en el texto |

No se incorporan Hyndman y Fan (1996), Leadbetter (1983), Diggle, Menezes y Su (2010), Rubin (1976) ni Dwork et al. (2015), registrados en `REGISTRO_FUENTES.tsv`.

---

## 6. Decisiones pendientes registradas (sin fijar)

Los diagnósticos orientan, pero **no deciden**, los siguientes elementos del diseño predictivo, que quedan abiertos para §4.6 y §4.8 y se resolverán con validación temporal progresiva en los pliegues de la alternativa 2A:

1. **Ventanas de entrada.** Longitudes candidatas por contrastar (por ejemplo, 24, 72 y 168 horas). Los diagnósticos sugieren una dependencia lineal directa corta y una cola sinóptica débil, pero la longitud efectiva depende de cada modelo.
2. **Retardos y resúmenes.** Combinación de retardos cercanos, retardos homólogos diurnos, diferencias recientes y estadísticos móviles. No se fija una lista.
3. **Referencias predictivas.** Persistencia, referencia estacional homóloga de 24 h y modelo autorregresivo lineal con término homólogo. La inclusión de cada una por horizonte se confirma en §4.6.4.
4. **Variable objetivo y pérdida.** Nivel directo frente a incremento o anomalía, transformaciones estabilizadoras y funciones de pérdida (MAE, RMSE, Huber o cuantílica), por decidir en validación.
5. **Información espacial y meteorológica.** Agregados de estaciones vecinas y modelos compartidos o locales, así como su condicionamiento por viento, incendios y campos regionales, por contrastar mediante ablaciones pareadas.
6. **Umbrales de evaluación de transiciones.** Los cuantiles por estación empleados en §4.6.5 y §4.8.4 se estimarán con el entrenamiento de cada pliegue.
7. **Momento de la caracterización del período completo.** Ejecutarla sobre mayo a diciembre de 2020 solo después de dejar registradas en el control de versiones las decisiones anteriores.
8. **Uso de 2021.** Sin compromiso de utilización. Quedan fuera de §4.3.6.

---

## 7. Decisiones editoriales para el investigador

1. **Extensión.** La redacción propuesta es amplia. Puede condensarse trasladando a una nota o al expediente los detalles de la ACF por pares y de la ponderación de abril.
2. **Notación.** Se emplean \(D^{(h)}_{s,t}\) para el incremento (para evitar el conflicto con \(\Delta_{i,2{,}5}\) y \(\Delta_{i,10}\) de §4.3.3 y con \(\Delta t\) de la ecuación 4.13), \(\tilde{c}_{s,t}\) para la anomalía (para evitar el conflicto con \(a_k\) y \(a_{i,j}\)) y \(\omega_{s,t}\) para la máscara de cobertura (para evitar el conflicto con \(\mathbf{R}_k\) del capítulo 2).
3. **Hora de fase.** La etiqueta horaria de los perfiles es la hora UTC de inicio del intervalo \([\text{inicio},\text{fin})\), no la de cierre.
4. **Ubicación de la regla de higiene temporal.** El segundo párrafo de la redacción depende de que §4.8 defina el bloque de desarrollo y los pliegues. Mientras tanto, la remisión es provisional.
5. **Tabla.** Se propone una sola tabla de diseño, opcional.
6. **Referencias bibliográficas.** Confirmar el conjunto mínimo de citas y los localizadores.
7. **Validación independiente.** Pendiente para el expediente y para esta redacción.

No se modificó el manuscrito ni la bibliografía.
