# Propuesta científica y metodológica de §4.3.6 — Caracterización estadística y espaciotemporal de las series horarias

21 de diciembre de 2026. Propuesta metodológica para discusión científica con el investigador, previa a cualquier ejecución de análisis o redacción definitiva del manuscrito. Parte obligatoriamente de `ESTADO_DEL_ARTE/EA6/CARACTERIZACION_DATOS/CODEX/` (`INVESTIGACION_CARACTERIZACION_DATOS.md`, `MATRIZ_PROCEDIMIENTOS.tsv`, `REGISTRO_FUENTES.tsv`), de los fundamentos consolidados en `C1`–`C7` (Capítulo 2) y de las decisiones ya adoptadas sobre el producto horario (`CONSOLIDACION_PRODUCTO_HORARIO_FIUNA.md`) y las particiones temporales 2A (`CONSOLIDACION_PARTICIONES_2A.md`). No se ejecutan análisis, no se entrenan modelos, no se modifica el manuscrito ni se realizan commits o pushes.

---

## 1. Justificación estructural y ubicación en el Capítulo 4

La recuperación documental previa identificó una laguna estructural en `PROPUESTA_ESTRUCTURA_CAPITULO_4.md`: mientras §§4.3.1–4.3.5 cubren la reconstrucción temporal, la integridad estructural, la estabilidad instrumental, el contraste de soporte espacial y la construcción del producto horario ($\ge 6$ lecturas/hora en UTC), y §4.6 pasa directamente a la definición de la tarea predictiva y la construcción de covariables, **no se asignó un espacio metodológico a la caracterización estadística y espaciotemporal de las series horarias de $\text{PM}_{2{,}5}$ ya construidas**, pese a que `EA6/CARACTERIZACION_DATOS` (6 dic 2026) había remitido explícitamente estos diagnósticos a Metodología.

La incorporación de **§4.3.6** inmediatamente después de §4.3.5 cumple una función articuladora para los tres ejes de investigación aprobados (§4.1):

- **Eje I (Caracterización observacional y física):** describe la estructura temporal (ciclos diarios y estacionales, persistencia y duración de episodios) y espacial (coherencia horaria intra-red y desfases entre receptores urbanos y el nodo rural Cerrito) de las concentraciones horarias de $\text{PM}_{2{,}5}$.
- **Eje II (Predicción horaria mediante aprendizaje automático):** fundamenta, sin reemplazar la validación empírica, las candidaturas de longitudes de ventana histórica $L$, retardos, variables de calendario y espaciales, líneas base de comparación (persistencia, ciclo diario, ARX) y la dificultad intrínseca de cada horizonte $h \in \{1, 3, 6, 12, 24\}\text{ h}$.
- **Eje III (Integración físico-estadística con WRF–CHIMERE):** cuantifica la coherencia espacial entre estaciones que comparten celda de malla (9 km) y la relación entre variabilidad puntual y promedio de red, preparando los operadores y cotas de representatividad de §4.7.

---

## 2. Criba crítica de `EA6/CARACTERIZACION_DATOS` y deslinde con §§4.3.1–4.3.5

No se incorporan procedimientos por exhaustividad estadística. Cada entrada de `MATRIZ_PROCEDIMIENTOS.tsv` (`CD-01` a `CD-09`) se clasifica según su estado real (ya ejecutado, pertinente para §4.3.6 o descartado):

| Bloque / ID de `EA6` | Decisión | Justificación y deslinde (sin duplicaciones) |
|---|---|---|
| **CD-01a, CD-04a/c** (CDF marginal, momentos, cuantiles de niveles) | **Ya ejecutado en §§4.3.3 y 4.3.5** | Cubierto exhaustivamente en `ESTABILIDAD_INSTRUMENTAL_RAW` y `PRODUCTO_HORARIO_EXPLORATORIO_V1` (P1–P99,9, IQR, MAD, DE, extremos $>P_{99,9}$, ceros, HR). **No se repite** en §4.3.6; solo se reutiliza como contexto y se extiende a *incrementos horarios* $\Delta_h c_t$. |
| **CD-06a/b, CD-07a** (soporte, cobertura, faltantes, contraste externo) | **Ya ejecutado en §§4.3.1–4.3.5** | Cubierto en `COBERTURA_RAW`, `EVALUACION_FISICA_B04.md`, `PROPUESTA_4_3_4.md`, `PRODUCTO_HORARIO_EXPLORATORIO_V1` y `EVALUACION_AUSENCIAS_2020`. En §4.3.6 solo se aplica la disciplina de respeto de huecos en tiempo físico (`pm25_cubre_6`) y declaración de población efectiva. |
| **CD-03a** (estacionalidad, ACF y diagnósticos por fase) | **Incorporar en §4.3.6 (Bloques A y B)** | **No ejecutado** para $\text{PM}_{2{,}5}$ horario. Esencial para cuantificar ciclo diario, memoria temporal, decaimiento de autocorrelación y fundamentar referencias de fase y retardos. Se complementa con **PACF** sobre serie original y sobre anomalías por fase. |
| **CD-04a/c extendido a incrementos $\Delta_h c_t$** | **Incorporar en §4.3.6 (Bloque C)** | Solo se examinaron cambios intrahorarios de 5 min en `EVALUACION_AUSENCIAS_2020`. Caracterizar $\Delta_h c_t = c_{t+h} - c_t$ para $h \in \{1,3,6,12,24\}\text{ h}$ equivale exactamente a caracterizar la distribución del error de la referencia de persistencia. |
| **CD-05b** (dependencia y agrupamiento de extremos / episodios) | **Incorporar acotado en §4.3.6 (Bloque D)** | Pertinente para H1 y B05 (persistencia, duración de rachas sobre umbrales fijos y tasas de ascenso/disipación). Se adopta mediante diagnósticos empíricos de rachas y agrupamiento, **sin** estimación paramétrica del índice extremal asintótico $\theta$ salvo que una pregunta futura lo exija. |
| **CD-01b y CD-03b acotado** (dependencia conjunta y coherencia espaciotemporal intra-red) | **Incorporar acotado en §4.3.6 (Bloque E)** | Pendiente explícito de `PROPUESTA_4_3_4.md` (§1 fila 5). Se implementa mediante correlaciones horarias simultáneas (Pearson y Spearman) y correlaciones cruzadas con desfase (CCF) entre los 55 pares FIUNA, diferenciando pares urbanos, pares intra-celda WRF y pares con Cerrito. **Se descarta** el ajuste de variogramas paramétricos para interpolación (*kriging*): con 10 nodos urbanos agrupados + 1 rural, la interpolación continua del campo no es objetivo de la tesis ni posee soporte espacial adecuado. |
| **CD-09** (separación exploración / confirmación y reserva) | **Regla transversal obligatoria de §4.3.6** | Gobierna la separación estricta entre caracterización descriptiva del patrimonio (Eje I) y caracterización diagnóstica para decisiones predictivas (restringida al bloque de desarrollo 2A). |
| **CD-02a/b/c** (verosimilitud paramétrica, KDE multidimensional, regresión parcialmente lineal) | **Descartados** | No responden a las hipótesis H1–H3; el KDE en cero sufre sesgo de frontera (`CD-04`, $f(0+)/2$) y aporta menos transparencia que cuantiles empíricos y CDF. |
| **CD-05a** (ajuste asintótico GEV/GPD y niveles de retorno) | **Descartado** | La tesis no estima niveles de retorno plurianuales ni extrapola fuera del rango observado; las series muestran cambios de régimen e incidencias instrumentales que invalidan la extrapolación de cola asintótica. |
| **CD-07b/c** (imputación múltiple, ponderación IPW, modelos de censura) | **Descartados en §4.3.6** | Se aprobó no imputar horas ausentes (`cubre_6`) y no presuponer censura instrumental no acreditada; los diagnósticos operan sobre pares/secuencias válidos en tiempo físico declarando sus denominadores. |
| **CD-08** (información mutua condicional no paramétrica / filtrado por correlación) | **Descartado en §4.3.6** | `CD-08` y C7 demuestran que la correlación alta o nula no decide el valor predictivo incremental y que la información mutua continua es frágil bajo dependencia. El valor incremental se evalúa directamente mediante ablaciones pareadas en §4.6.4 y §4.8.3. |
| **Análisis espectral clásico (FFT / periodograma / PSD)** | **Descartado como eje principal** | Requiere malla completa sin huecos (forzando interpolación artificial en `Estacion7`/`Estacion10` durante oct–dic 2020, en contradicción con `CD-07`) y se distorsiona por episodios agudos no estacionarios. La periodicidad de interés físico (diurna de 24 h y estacional anual) queda mejor caracterizada por perfiles por fase horaria/mensual y ACF en tiempo físico. *(Si el investigador deseara un contraste espectral puntual, solo sería admisible mediante periodograma de Lomb–Scargle como nota diagnóstica subordinada, nunca como método rector).* |

---

## 3. Procedimientos propuestos para §4.3.6: preguntas, fundamentos, supuestos y vínculo predictivo

Todos los procedimientos operan sobre `fiuna_horario_exploratorio_v1` (retícula horaria UTC, criterio `pm25_cubre_6 == True`, sin imputación ni interpolación, respetando el tiempo físico exacto).

### Bloque A — Ciclos diarios y estacionales por fase (`CD-01a`, `CD-03a`)

- **Pregunta científica:** ¿Cuál es la magnitud, forma y estabilidad estacional del ciclo diario de $\text{PM}_{2{,}5}$ en cada estación (tráfico urbano, fondo urbano Ñu Guasu y fondo rural Cerrito), y qué fracción de la varianza horaria explica la fase horaria y mensual?
- **Procedimiento:** perfiles horarios por hora del día (presentados en hora local de referencia para lectura física, manteniendo el alineamiento UTC en el cálculo), estratificados por estación y trimestre/estación del año, reportando mediana, IQR (P25–P75) y P95 junto con el soporte de horas válidas por fase. Complementariamente, proporción de varianza explicada por la media de fase (diurna y diurna×mes) como referencia descriptiva.
- **Supuestos y limitaciones:** conforme a `CD-03` y C1 (`eq:periodicidad_estandarizacion`), restar la media por fase no garantiza estacionariedad en varianza ni en autocovarianzas, y la cobertura desigual entre estaciones/meses altera los pesos de mezcla (`CD-01a`). El perfil diurno mezcla simultáneamente el ciclo de emisiones urbanas y el ciclo de la capa límite atmosférica.
- **Vínculo con el diseño predictivo:** fundamenta la inclusión de codificaciones cíclicas de hora del día y mes (y su interacción), justifica el rendimiento esperado de la referencia estacional (*Seasonal Naive*, C3 `eq:c3_homologo`) frente a persistencia según el horizonte ($h = 12\text{ h}$ en oposición de fase frente a $h = 24\text{ h}$ en fase homóloga), y orienta si conviene evaluar modelado de anomalías respecto del perfil diurno.

### Bloque B — Dependencia temporal: ACF y PACF en tiempo físico (`CD-03a`, C1, C3)

- **Pregunta científica:** ¿Hasta qué desfases temporales persiste la dependencia lineal de $\text{PM}_{2{,}5}$ horario una vez descontado el ciclo diario–estacional, y cómo varían esas escalas de memoria entre estaciones urbanas y rurales?
- **Procedimiento:** estimación de la ACF muestral (`eq:estimador_autocorrelacion_desfase`) y de la PACF (mediante ecuaciones de Yule–Walker / regresión parcial sobre pares completos en tiempo físico) para desfases $\ell = 1, \dots, 168\text{ h}$ (hasta 7 días), calculadas en **dos versiones**:
  1. sobre la serie horaria original $c_t$ (refleja dependencia total, incluido el ciclo de 24 h), y
  2. sobre los residuos centrados por fase horaria–mensual (aísla la memoria de las perturbaciones sinópticas y de episodios respecto del ciclo determinista, conforme a `CD-03`).
  Adicionalmente, estimación ilustrativa del tamaño efectivo $N_{\mathrm{ef}}$ (`eq:c3_tamano_efectivo`) para las medias de bloque.
- **Supuestos y limitaciones:** solo mide dependencia lineal de segundo orden; requiere momentos finitos (sensible a extremos severos, por lo que se recomienda comprobar robustez en escala $\log(1+c_t)$ o con correlación por rangos de Spearman por desfase). Como establece C1 (`D14`), las bandas clásicas $\pm 1{,}96/\sqrt{N}$ corresponden a ruido blanco i.i.d. y **no** proveen intervalos simultáneos ni validez bajo heterocedasticidad o colas pesadas. Además, una ACF decaimiento lento puede reflejar cambios lentos de régimen y no solo memoria autorregresiva estacionaria.
- **Vínculo con el diseño predictivo:** delimita el rango físicamente plausible de retardos y longitudes de ventana histórica $L$ candidatas a someter a validación en 2A (p. ej., verificar si los retardos significativos en PACF se concentran en $1\text{--}6\text{ h}$ más múltiplos de $24\text{ h}$ y en qué horizonte decae la memoria de las anomalías, evitando grillas arbitrarias o sobreparametrización por ventanas excesivamente largas). No fija $L$ por sí sola (C3).

### Bloque C — Distribución de incrementos horarios $\Delta_h c_t$ por horizonte (`CD-04a/c`, C3)

- **Pregunta científica:** ¿Cómo se distribuyen los cambios de concentración $\Delta_h c_t = c_{t+h} - c_t$ para cada horizonte $h \in \{1, 3, 6, 12, 24\}\text{ h}$ (magnitud típica, asimetría entre ascensos y descensos, colas extremas), y cómo varía la dificultad base de la persistencia con el horizonte y el nivel inicial?
- **Procedimiento:** sobre todos los pares válidos $(c_t, c_{t+h})$ con separación física exacta $h$, calcular mediana, MAE y RMSE de $\Delta_h c_t$ (que coinciden exactamente con el error de la referencia de persistencia), cuantiles P5, P25, P75, P95, P99 de $\Delta_h c_t$ y de $|\Delta_h c_t|$, y desglose condicional al nivel inicial $c_t$ y a la hora del día.
- **Supuestos y limitaciones:** requiere emparejamiento exacto en tiempo físico (`pm25_cubre_6` en origen y destino); las colas de $\Delta_h c_t$ pueden verse dominadas por pocos eventos agudos o picos de humedad del OPC–N2.
- **Vínculo con el diseño predictivo:** proporciona una referencia cuantitativa exacta de la variabilidad que debe superar cualquier modelo en cada horizonte $h$; orienta la elección entre predecir nivel directo $Y_{s,n,h}$ frente a incremento residual $\Delta_h Y_{s,n}$, así como la elección de funciones de pérdida (L1/MAE frente a L2/RMSE ante colas pesadas en $\Delta_h c_t$).

### Bloque D — Persistencia, agrupamiento de excedencias y duración de episodios horarios (`CD-05b`, B05)

- **Pregunta científica:** ¿Con qué frecuencia, duración y ritmo de ascenso/disipación ocurren las rachas horarias de $\text{PM}_{2{,}5}$ elevado en las estaciones FIUNA, y cuánto se agrupan temporalmente las excedencias respecto de su tasa marginal?
- **Procedimiento:** fijando umbrales descriptivos explícitos **a priori** (sin selección por error de pronóstico, conforme a `CONSOLIDACION_FINAL_BRECHAS.md` y B05; p. ej., referencias sanitarias/operativas fijas como $15$, $25$ y $35\,\mu\text{g}\,\text{m}^{-3}$, y/o percentiles P90/P95 calculados exclusivamente en el bloque de desarrollo 2A), contabilizar:
  - tasa marginal de excedencia por estación y mes;
  - distribución empírica de duraciones de rachas continuas (en horas, interrumpidas por huecos `cubre_6 = False` declarados aparte);
  - número efectivo de episodios independientes separados por un retorno mínimo por debajo del umbral;
  - tasas horarias de ascenso previo y disipación posterior en torno a los picos de episodio.
- **Supuestos y limitaciones:** las rachas dependen del umbral elegido y de los huecos de cobertura; como advierte `CD-05b`, no sustituye una caracterización física causal del mecanismo del episodio (que corresponde a §4.4).
- **Vínculo con el diseño predictivo:** fundamenta directamente la definición operativa de transiciones (inicio, permanencia y disipación) para §4.6.5 y §4.8.4 (evitando circularidad tipo Liou et al., 2020), y permite verificar el número efectivo de eventos independientes disponibles en desarrollo y prueba (C7 / `EA6/COMPLEJIDAD_MUESTRAL`).

### Bloque E — Coherencia espacial horaria y correlaciones cruzadas con desfase (CCF) intra-red (`CD-01b`, `CD-03b` acotado, B04, §4.3.4)

- **Pregunta científica:** ¿Qué proporción de la variabilidad horaria de $\text{PM}_{2{,}5}$ es compartida entre las estaciones metropolitanas y respecto del nodo rural Cerrito, cómo decrece la coherencia con la distancia y la clase funcional, y existen desfases sistemáticos aprovechables en escala horaria?
- **Procedimiento:** sobre el soporte horario común de cada par de los 55 pares FIUNA (`Estacion1`–`Estacion11`):
  1. matriz de correlación simultánea horaria ($\ell = 0$, Pearson y Spearman), tanto sobre niveles $c_t$ como sobre anomalías respecto del ciclo diario–estacional (para evitar correlaciones infladas por el ciclo diurno compartido, conforme a `EVALUACION_FISICA_B04.md` §4);
  2. relación empírica entre correlación horaria y distancia geodésica Haversine (distinguiendo los 45 pares metropolitanos, $2{,}0\text{--}14{,}4\text{ km}$, de los 10 pares con Cerrito, $32{,}5\text{--}43{,}1\text{ km}$);
  3. funciones de correlación cruzada (CCF) para desfases $\ell \in \{-12, \dots, +12\}\text{ h}$ sobre anomalías, evaluando si el máximo ocurre en $\ell = 0$ (respuesta simultánea) o en desfases reproducibles $\ell \neq 0$, especialmente entre Cerrito y el área metropolitana;
  4. dispersión intra-celda entre estaciones FIUNA que caen en la misma celda WRF–CHIMERE de 9 km (puente hacia Eje III).
- **Supuestos y limitaciones:** conforme a C1 (`eq:covarianza_correlacion_desfase`) y `EVALUACION_FISICA_B04.md`, una correlación cruzada alta o desfasada indica asociación de segundo orden, **nunca** advección física ni ganancia predictiva garantizada; las discrepancias de escala entre nodos (incluidos posibles sesgos de calibración o las compresiones de `Estacion2`/`Estacion4` en 2020) afectan a Pearson y a las diferencias absolutas, por lo que Spearman y el control sobre anomalías son indispensables.
- **Vínculo con el diseño predictivo:** determina si conviene incorporar historia de estaciones vecinas o un estado regional resumido en §4.6.2 (reducción de ruido local vs. anticipación espacial), informa la decisión entre modelos independientes por estación frente a modelos compartidos/globales en §4.6.3 (incluida la transferencia hacia `Estacion1`), y cuantifica la varianza irreducible de sub-celda para §4.7.

---

## 4. Separación de poblaciones y respeto estricto de la reserva experimental 2A (`CD-09`)

Conforme a `CD-09` (`INVESTIGACION_CARACTERIZACION_DATOS.md`, §CD-09) y a la adopción preliminar de la Alternativa 2A (`CONSOLIDACION_PARTICIONES_2A.md`), cualquier ejecución futura de §4.3.6 debe respetar una **separación estricta en dos modalidades no mezclables**:

| Modalidad | Población temporal permitida | Propósito científico | Regla de no contaminación |
|---|---|---|---|
| **Modalidad 1 — Diagnóstico para diseño predictivo (Eje II)** | **Exclusivamente `desarrollo_completo` de 2A (`2019-04-01` a `2020-05-01` UTC)** — 96.423 est.-h `c6` (93.523 en núcleo 10 est. + 2.900 en `Estacion1`). | Fundamentar grillas candidatas de ventanas $L$ y retardos, codificación de ciclos, elección de referencias comparativas, umbrales de episodios y uso de covariables vecinas. | **Prohibido** consultar `prueba_principal` (`2020-05-01..2021-01-01`) o `reserva_complementaria_2021` para tomar o ajustar decisiones de diseño, selección de retardos, umbrales o modelos. Los cuantiles o umbrales derivados para episodios se fijan estrictamente con esta población. |
| **Modalidad 2 — Caracterización descriptiva del patrimonio observacional (Eje I)** | **Período principal completo (`2019-04-01` a `2020-12-31` UTC)** — 158.983 est.-h `c6` (y, si se autoriza aparte en Eje I, 2021 separado por Grupo I vs. Grupo III). | Documentar la variabilidad climática, estacional y espaciotemporal de $\text{PM}_{2{,}5}$ en Paraguay como contribución científica propia del Capítulo de Resultados (Eje I). | Declarada explícitamente como **descripción retrospectiva del archivo completo**. Sus hallazgos sobre `2020-05..2020-12` **no pueden retroalimentar** la especificación de predictores, ventanas, arquitecturas ni hiperparámetros del Eje II; además, se ejecutará o consultará idealmente después de congelar las decisiones de diseño del Eje II (o aislada documentalmente de estas). |

---

## 5. Fundamentos matemáticos y referencias bibliográficas ya disponibles

No se requieren búsquedas bibliográficas nuevas para sustentar §4.3.6. Todos los fundamentos centrales ya existen en el manuscrito o en `EA6/CARACTERIZACION_DATOS`:

### Ecuaciones ya consolidadas en el Capítulo 2 (reutilizables por remisión, sin re-derivar)

- **C1 (`capitulos/02_procesos_estocasticos.tex`):** operador de registro (`eq:operador_registro_temporal`), núcleo de covarianza (`eq:nucleo_covarianza_registros`), estacionariedades (`eq:estacionariedades_registro`), covarianza y correlación cruzada con desfase (`eq:covarianza_correlacion_desfase`), autocovarianza admisible (`eq:autocovarianza_admisible`), efecto de ventanas solapadas (`eq:autocovarianza_ventanas_solapadas`), periodicidad y estandarización por fase (`eq:periodicidad_estandarizacion`), límite ergódico (`eq:limite_ergodico_observable`), varianza de medias temporales (`eq:media_temporal_varianza`) y estimadores de covarianza y autocorrelación muestral (`eq:estimadores_covarianza_desfase`, `eq:estimador_autocorrelacion_desfase`).
- **C3 (`capitulos/02_generalizacion_modelos_referencia.tex`):** tamaño muestral efectivo (`eq:c3_tamano_efectivo`), factor AR(1) (`eq:c3_factor_ar1`), referencia estacional homóloga (`eq:c3_homologo`), estructura autorregresiva con exógenas (`eq:c3_arx`) y balance de caja discreto con memoria (`eq:c3_caja_discreta`, `eq:c3_caja_promedio`).
- **C7 (`capitulos/02_integracion_validacion.tex`):** elegibilidad causal (`eq:c7_elegibilidad`), valor informativo MSE (`eq:c7_valor_mse`) y varianza pareada (`eq:c7_varianza_pareada`).
- **Capítulo 4 (`capitulos/03_metodologia.tex`):** cobertura y separación granulométrica (`§4.3.3`, ecs. 4.8–4.10) y soporte horario objetivo (`§4.6.1`, ec. 4.13).

### Referencias bibliográficas ya disponibles

- **Claves ya incorporadas en `bibliografia/referencias.bib`:**
  - `shumway2011` y `brockwell2016` / `brockwell1987`: ACF, PACF, CCF, estacionariedad, procesos lineales y series temporales.
  - `wilks2006`: estacionariedad atmosférica, persistencia, climatología por fase y tamaño muestral efectivo $N_{\mathrm{ef}}$.
  - `hsieh2023`: dependencia temporal y promediado en datos ambientales.
  - `tashman2000c7` y `bergmeir2018c7`: separación cronológica, evaluación progresiva y límites de validez en series temporales.
  - `recalde2021eamono`, `recalde2026eadatos`, `crilley2018eaopc`, `crilley2020eaopc`: contexto de la red FIUNA y respuesta higroscópica/óptica del OPC–N2.
  - `liou2020eatransiciones`, `perezcarrasquilla2023eaprediccion`: motivación de evaluación de transiciones y eventos súbitos sin circularidad.
- **Fuentes adicionales ya verificadas en `EA6/CARACTERIZACION_DATOS/CODEX/REGISTRO_FUENTES.tsv` (respaldo documental disponible si el investigador autoriza añadir alguna clave al redactar §4.3.6):**
  - *Hyndman y Fan (1996)* (convenciones de cuantiles muestrales), *Leadbetter (1983)* (agrupamiento local de extremos en series estacionarias), *Diggle, Menezes y Su (2010)* (selección espacial y densificación de redes), *Rubin (1976)* (mecanismos de ausencia MCAR/MAR/MNAR) y *Dwork et al. (2015)* (contaminación por reutilización adaptativa del conjunto de evaluación). En una primera versión de §4.3.6, las claves ya presentes en `referencias.bib` son suficientes para los Bloques A–E sin necesidad de ampliar inmediatamente la bibliografía.

---

## 6. Decisiones abiertas para discusión con el investigador

1. **Alcance de los cinco bloques (A–E):** confirmar si los cinco bloques propuestos (ciclos por fase, ACF/PACF sobre serie y anomalías, distribución de incrementos $\Delta_h c_t$, persistencia/duración de episodios horarios, y coherencia espacial/CCF intra-red) cubren adecuadamente la brecha identificada, y si se mantiene descartado el análisis espectral clásico (FFT/periodograma) así como GEV/GPD y *kriging*.
2. **Orden de ejecución respetando 2A:** confirmar si se autoriza ejecutar en una siguiente etapa únicamente la **Modalidad 1** (sobre `desarrollo_completo` `2019-04-01..2020-05-01` UTC) para fundamentar §4.6.2–§4.6.3 antes de tocar `prueba_principal`, posponiendo la **Modalidad 2** (patrimonio completo 2019–2020 para Eje I) hasta haber congelado el diseño predictivo.
3. **Ubicación editorial en el Capítulo 4:** confirmar si esta unidad se incorpora formalmente como **§4.3.6** (cerrando §4.3 inmediatamente tras el producto horario §4.3.5) o si parte del Bloque E (coherencia espacial horaria intra-red) se articula con §4.3.4 cuando esta se incorpore definitivamente.
4. **Umbrales de episodios en el Bloque D:** acordar si los umbrales descriptivos fijos de partida serán umbrales sanitarios/físicos estándar (p. ej. 15, 25 y 35 $\mu\text{g}\,\text{m}^{-3}$) complementados por percentiles P90/P95 fijados únicamente sobre `desarrollo_completo` 2A.

Se detiene aquí la intervención para discusión científica con el investigador. No se ejecutaron análisis, no se entrenaron modelos, no se modificó el manuscrito ni se realizaron commits o pushes.
