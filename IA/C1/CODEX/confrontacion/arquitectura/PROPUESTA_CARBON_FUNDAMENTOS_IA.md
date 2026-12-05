# Propuesta científica independiente — Fundamentación matemática y computacional (Maestría en Ciencias de la Inteligencia Artificial, FIUNA)

- **Repositorio de referencia (solo lectura):** `/home/dbaez/tesis_maestria`
- **Commit consolidado de referencia:** `a38dfcf56ce5f2c6cf22205a50828b128966624f` («Consolidar Bloque 6 de la sección 2.3»)
- **Condición de concurrencia:** redacción simultánea del Bloque 7 atmosférico por Codex; cero modificaciones en el repositorio, cero operaciones Git con escritura y cero ejecuciones de compilación.
- **Fuentes internas inspeccionadas en modo de solo lectura en `a38dfcf`:** `AGENTS.md`, `ESTADO_TESIS.md`, `main.tex`, `README.md`, `capitulos/00_resumen.tex`–`06_conclusiones.tex`, `capitulos/02_marco_teorico.tex` (ecs. `2.1`–`2.107`), `bibliografia/referencias.bib`, `notas/derivacion_balance_masa_fracciones.md`, propuestas de los Bloques 4–6 y `antecedentes/anteproyecto_v5.odt` (como antecedente histórico).
- **Biblioteca externa inspeccionada en modo de solo lectura:** `/home/dbaez/biblioteca_tesis/`.

---

## 1. Interpretación del problema científico de la tesis

### 1.1. De la ley de conservación atmosférica al problema de inferencia y predicción bajo observación parcial

Los desarrollos consolidados en las Secciones 2.1, 2.2 y 2.3 (`ecs. 2.1–2.107` en `a38dfcf`, más el cierre integrador del Bloque 7 en curso) demuestran que la concentración másica superficial de $\text{PM}_{2{,}5}$ en un punto receptor $\mathbf x_0$ no constituye una respuesta estática ni puramente local al estado meteorológico instantáneo, sino el resultado observable de un funcional dinámico, disipativo y parcialmente observado que acopla múltiples escalas espaciales y temporales:

1. **Magnitud objetivo y naturaleza del operador observacional (Secciones 2.1 y 2.2):**
   - La magnitud física de interés primario es la concentración másica ambiental de material particulado fino $\text{PM}_{2{,}5}$ en aire ($\mu\text{g}\,\text{m}^{-3}$), integrada sobre ventanas temporales discretas de duración $\Delta t$ conforme a `(2.6)`–`(2.7)` (con énfasis de trabajo en escala horaria según el título provisional, sin excluir horizontes ni agregaciones derivadas cuando corresponda).
   - De forma derivada —no como propiedad física independiente, según quedó sentado en la Sección 2.1 (`p. 13`, líneas 131–137)— pueden definirse transformaciones deterministas no lineales por tramos (índices de exposición tipo $\text{AQI}_{2{,}5}$) o indicadores binarios/ordinales de superación de niveles de referencia y de ocurrencia de episodios de deterioro.
   - Según las ecuaciones `(2.25)`–`(2.41)` de la Sección 2.2, el dato efectivamente registrado $Y_t$ **no** coincide con el corte granulométrico ideal $\rho_{\text{PM}_{2{,}5}}^{\text{id}}(\mathbf x_0, t)$, sino con la salida de un operador instrumental $\mathcal H_{\text{inst}}$ que incorpora una curva de penetración gradual ($D_{50} = 2{,}5\,\mu\text{m}$), pérdidas de línea, efectos del estado hídrico (histéresis de delicuescencia/cristalización) y de compuestos semivolátiles, ruido de cuantificación y eventuales derivas o discontinuidades de calibración. En términos estadísticos, el problema se formula sobre **observaciones ruidosas, agregadas y potencialmente censuradas o incompletas** de un sistema dinámico continuo de dimensión infinita.

2. **Naturaleza temporal multiescala y no estacionariedad estructural (Secciones 2.1 y 2.3):**
   - La serie receptora superpone: (a) fluctuaciones turbulentas subhorarias parcialmente filtradas pero no anuladas por el promediado `(2.6)`–`(2.8)`; (b) ciclos cuasiperiódicos diurnos y semanales cuya amplitud y fase están moduladas multiplicativamente por la estabilidad, la altura de mezcla $h(t)$ y la incorporación en el tope `(2.92)`–`(2.96)` (por lo que el calendario por sí solo es insuficiente, `Sección 2.1, línea 99`); (c) persistencia sinóptica de horas a varios días controlada por la ventilación horizontal, las inversiones y los regímenes de circulación `(2.64)`–`(2.75)`; (d) **transiciones abruptas y asimétricas de régimen** asociadas a intrusiones de plumas regionales de quema de biomasa, fumigación matinal desde capas residuales o frentes precipitantes que activan sumideros húmedos intensos; y (e) posibles cambios estructurales instrumentales o de emisiones de baja frecuencia.
   - Matemáticamente, esto invalida tratar el proceso generador como gaussiano lineal estacionario homocedástico: coexisten asimetría positiva marcada (colas derechas pesadas durante episodios), heterocedasticidad condicional dependiente del régimen, no linealidades de umbral (p. ej., acoplamiento o desacoplamiento respecto de $h(t)$, delicuescencia, inicio de precipitación) y memoria temporal variable.

3. **Papel físico y límites informativos de las variables exógenas (Sección 2.3, Bloques 3–7):**
   La teoría atmosférica consolidada explica a la vez **por qué** las variables meteorológicas, de actividad ígnea y de transporte son físicamente pertinentes y **por qué** su relación estadística con $Y_{t+h}$ es indirecta, retardada, no lineal y ruidosa:
   - *Variables meteorológicas locales y de capa límite:* viento, temperatura, humedad, presión, precipitación y diagnósticos de capa límite ($h(t)$, estabilidad) actúan como aproximaciones parciales a la dilución volumétrica `(2.95)`–`(2.96)`, la advección local, la partición higroscópica/semivolátil y la remoción seca/húmeda. Sin embargo, como demostró el Bloque 5, la altura diagnosticada en un reanálisis no coincide necesariamente con la altura física de mezcla del aerosol, y el incremento de $h(t)$ puede diluir o incrementar la concentración superficial según la carga de la capa residual ($C_e \gtrless C_m$).
   - *Descriptores de actividad ígnea y transporte regional:* focos activos o potencia radiativa del fuego (FRP), espesor óptico o retrotrayectorias lagrangianas son proyecciones incompletas del término de acoplamiento fuente–receptor. Según los Bloques 6 y 7, que un foco activo emita humo aguas arriba **no** garantiza impacto en superficie en $\mathbf x_0$: el impacto efectivo depende conjuntamente del desfase temporal de tránsito $T_{\text{tr}}$, del perfil vertical de inyección (combustión latente frente a ascenso piroconvectivo por encima de $h$), del solapamiento vertical concentración–viento $\mathbf U_{f,\text{ef}}$, de la dispersión turbulenta y por cizalladura `(2.101)`–`(2.107)`, del entrampamiento posterior en la capa límite receptora y de la supervivencia frente a deposición seca y captura húmeda $e^{-\mathcal E_f}$.
   - *Salidas de modelos numéricos eulerianos (`WRF–CHIMERE`):* resuelven explícitamente una versión discretizada y parametrizada de los balances conservativos `(2.80)`–`(2.81)`, pero arrastran incertidumbres estructurales en inventarios de emisiones pirógenas y urbanas, altura de inyección, cierres de capa límite, resolución de malla `(2.84)` y campos meteorológicos impulsores.

4. **Problema computacional central e hipótesis científicas a contrastar:**
   Bajo observación parcial del estado tridimensional atmosférico y muestras temporales finitas (con posibles huecos o cambios de régimen), el problema de aprendizaje automático consiste en aproximar, para uno o varios horizontes futuros, funcionales de la distribución condicional del objetivo futuro dado el conjunto de información efectivamente disponible en el instante de emisión del pronóstico $\mathcal I_t$.
   De ello se desprenden tres principios rectores que conectan el marco teórico con la validación posterior:
   - **Principio de suficiencia parcial de la historia endógena:** dado que $Y_t, Y_{t-1}, \dots$ ya integran físicamente el efecto pasado de emisiones, mezcla y transporte sobre el receptor, la historia reciente de la propia serie contiene una fracción sustancial de la información predictiva en horizontes cortos (persistencia e inercia del inventario local $I_f$).
   - **Distinción entre relevancia física y capacidad predictiva incremental:** que un mecanismo físico influya causalmente sobre $\rho_{\text{PM}_{2{,}5}}$ no implica que un descriptor observacional o numérico imperfecto $\mathbf X_t^{\text{exo}}$ reduzca el riesgo de generalización fuera de muestra respecto de un modelo endógeno o meteorológico base; la ganancia incremental depende de la relación señal/ruido del descriptor, de su alineación espaciotemporal, del horizonte de pronóstico, del régimen atmosférico (fondo urbano frente a intrusión episódica) y de la varianza de estimación adicional inducida al ampliar la dimensión de entrada con tamaño muestral finito.
   - **Complementariedad entre enfoques inductivos y físico-químicos:** los modelos de aprendizaje automático y las simulaciones deterministas tipo `WRF–CHIMERE` operan bajo compromisos epistémicos opuestos (inferencia estadística condicionada a datos observados frente a integración numérica de leyes de conservación con emisiones y cierres prescritos), cuya comparación rigurosa —y eventual hibridación futura— exige un lenguaje matemático común libre de fugas de información.

---

## 2. Estado de las decisiones computacionales actualmente establecidas

Para evitar fijar prematuramente en el marco teórico decisiones experimentales aún abiertas o heredadas acríticamente del anteproyecto histórico, se clasifica con precisión el estado documental verificado en `a38dfcf`:

| Dimensión | Consolidado en la memoria (`a38dfcf`) | Ejecutado / en análisis (`ESTADO_TESIS.md`) | Antecedente histórico (`anteproyecto_v5.odt`, no vinculante por sí solo) | Abierto / pendiente de definición o verificación |
| :--- | :--- | :--- | :--- | :--- |
| **Magnitud objetivo y escala** | Concentración másica de $\text{PM}_{2{,}5}$ ($\mu\text{g}\,\text{m}^{-3}$), promediado por bloques `(2.6)`–`(2.8)` y distinción conceptual frente a índices (`AQI`) y umbrales (`Sección 2.1`) y frente al proceso instrumental (`Sección 2.2`). | Predicción horaria de $\text{PM}_{2{,}5}$ como eje de la línea ML; evaluaciones frente a observaciones en la línea `WRF–CHIMERE`. | Promedios horarios de $\text{PM}_{2{,}5}$ y $\text{AQI}_{2{,}5}$ (tabla EPA) a partir de lecturas cada $5\text{ min}$. | Horizontes exactos de pronóstico ($h = 1$, multihorizonte $1\dots H$, agregaciones móviles o clasificación de episodios) que se reportarán definitivamente en Metodología y Resultados. |
| **Conjuntos observacionales** | No fijados en el Capítulo 2 (deliberadamente reservado a Metodología; `ESTADO_TESIS.md`, líneas 147 y 153: protocolos e instrumentos paraguayos pendientes de documentación). | Experimentos ejecutados sobre series observacionales disponibles y simulaciones de episodios `2019–2020` y `septiembre de 2024`. | Red urbana compacta `LME–FIUNA` (`10` estaciones de bajo costo, radio $\sim 8\text{ km}$, acotada a `2019–2020` por quiebre estructural en `2021`) y estación de referencia `MADES Costanera` (`2023–2025`, $\sim 20$ meses efectivos con huecos y gases traza). | Inventario definitivo de estaciones, períodos exactos, tratamiento final de datos faltantes, documentación metrológica de los sensores paraguayos y particiones cronológicas definitivas. |
| **Variables exógenas y fuentes auxiliares** | Fundamentados físicamente los procesos meteorológicos, de capa límite, dispersión, trayectorias, actividad ígnea y remoción (`Sección 2.3`). | Variables exógenas de meteorología, actividad ígnea y transporte ya ensayadas en gran parte de los experimentos ML (*con resultados que en algunos casos no confirmaron las hipótesis iniciales*). | Superficie (`DINAC`), $h$ de reanálisis (`ERA5`, $0{,}25^\circ$, $1\text{ h}$), retrotrayectorias `HYSPLIT` impulsadas por `GDAS1` ($1{,}0^\circ$, $3\text{ h}$) y focos/FRP `VIIRS/S-NPP` (`FIRMS`, $375\text{ m}$). | Conjunto definitivo de predictores, ventanas de agregación espacial/temporal, latencia real de publicación frente a uso retrospectivo (reanálisis frente a pronóstico operativo) y repetición selectiva de experimentos clave. |
| **Familias de modelos computacionales** | Ninguna fijada aún en el manuscrito (`Capítulos 1 y 3–6` pendientes de redacción). | Línea 1: modelos ML sobre series temporales con variables exógenas. Línea 2: simulaciones `WRF–CHIMERE` (`2019–2020`, `sep. 2024`, trabajo en `ARGENCON 2026`). | Árboles de decisión ensamblados (*Random Forest*, *Gradient Boosting*) entrenados por estación con ingeniería tabular de retardos y ventanas. | Amplitud definitiva del banco comparativo en la memoria: modelos estadísticos base, ensambles de árboles, redes neuronales secuenciales / *Transformers*, modelos fundacionales preentrenados (inferencia *zero-shot*, *few-shot* o ajuste fino) y predicción puntual frente a probabilística. |
| **Acoplamiento `WRF–CHIMERE` + IA** | Separación teórica entre transporte resuelto y flujos subrejilla parametrizados (`Sección 2.3, Bloque 4`, ec. `2.84`). | Simulaciones `WRF–CHIMERE` ejecutadas y evaluadas como línea complementaria; **prohibición expresa** (`ESTADO_TESIS.md`, línea 30) de presentar la corrección estadística de `CHIMERE` con IA como experimento realizado (actualmente en discusión con colaboradores). | Mención general en el estado del arte a sistemas acoplados (`WRF–SMOKE–CMAQ`), sin experimentos propios `WRF–CHIMERE` en aquella etapa. | Estructura definitiva de capítulos a acordar con el tutor (`ESTADO_TESIS.md`, línea 309) y papel exacto de `WRF–CHIMERE` dentro de la comparación o discusión de la memoria. |


---

## 3. Arquitectura de contenidos propuesta

Siguiendo la estructura modular y el estilo de prosa continua por unidades temáticas ya consolidados en las Secciones 2.1, 2.2 y 2.3 de `capitulos/02_marco_teorico.tex`, se propone organizar la fundamentación matemática y computacional en **siete bloques conceptuales secuenciales (`C1`–`C7`)**, agrupados naturalmente en **tres nuevas secciones del Capítulo 2 (`Secciones 2.4, 2.5 y 2.6`)**. Esta organización mantiene proporciones equilibradas frente a la mitad atmosférica (`§§2.1–2.3`) y permanece invariante si posteriormente el investigador y el tutor deciden mantener un único capítulo teórico o desdoblar el estado del arte aplicado *(decisión sometida a aprobación en la Sección 10)*.

### Sección 2.4 — Procesos estocásticos, series temporales y formulación matemática del pronóstico

- **Bloque C1 — Representación estocástica de series observacionales y dependencia temporal multivariada**
  - Variables y vectores aleatorios, distribuciones conjuntas y condicionales, y esperanza condicional $\mathbb E[Y \mid \mathcal G]$ como operador de proyección (recuperando y contrastando las propiedades algebraicas de `(2.76)` y `(2.101)`).
  - Paso del campo físico continuo filtrado por el instrumento `(2.6)–(2.8)` y `(2.34)–(2.41)` al proceso estocástico multivariado en tiempo discreto $\{(\mathbf Y_t, \mathbf X_t)\}_{t \in \mathbb Z}$.
  - Matrices de autocovarianza, autocorrelación y correlación cruzada con desfase; estacionariedad estricta y débil; condiciones de ergodicidad temporal para la estimación muestral a partir de una única realización.
  - Desviaciones propias de series reales de $\text{PM}_{2{,}5}$: cicloestacionariedad modulada (diurna/estacional), heterocedasticidad condicional, asimetría y colas pesadas, cambios de régimen (fondo urbano frente a intrusión regional o lavado frontal) y quiebres estructurales instrumentales.

- **Bloque C2 — Conjuntos de información, formulación del problema predictivo y funciones de pérdida**
  - Formalización de la filtración / conjunto de información disponible en el instante de emisión del pronóstico $t$: historia endógena observada $\mathbf Y_{\le t}$, covariables exógenas observadas hasta $t$ ($\mathbf X_{\le t}^{\text{obs}}$), covariables futuras deterministas conocidas ($\mathbf U_{t+1:t+H}^{\text{det}}$, p. ej. geometría solar y calendario), pronósticos numéricos emitidos hasta $t$ ($\widehat{\mathbf X}_{t+1:t+H \mid t}^{\text{num}}$) frente a estados futuros no observados ($\mathbf X_{t+1:t+H}^{\text{exo}}$) y campos retrospectivos (reanálisis, retrotrayectorias con campos consolidados), definiendo formalmente la condición de **no anticipación (ausencia de fuga de información)**.
  - Taxonomía matemática de los objetivos predictivos sobre $\mathcal I_t$: distribución predictiva conjunta y marginal a horizonte simple ($h$) y múltiple ($1,\dots,H$); predicción puntual óptima bajo funciones de pérdida cuadrática (media condicional), absoluta (mediana condicional) y asimétrica *pinball* (cuantiles condicionales); transformación no lineal a índices ($\text{AQI}_{2{,}5}$ y desigualdad de Jensen); probabilidad condicional de excedencia de umbral $\mathbb P(Y_{t+h} > u \mid \mathcal I_t)$ y detección/anticipación de episodios de deterioro.
  - Distinción formal entre condicionamiento estadístico predictivo $P(Y_{t+h} \mid \mathcal I_t)$ e intervención causal.
  - Reglas de puntuación estrictamente propias (*strictly proper scoring rules*: log-verosimilitud negativa, `CRPS`, puntuación de intervalos/cuantiles) para predicción probabilística y efecto de doble penalización (*double penalty*) de normas cuadráticas puntuales ante errores de fase en picos agudos.

- **Bloque C3 — Teoría de generalización en series dependientes y modelos estadísticos de referencia**
  - Riesgo esperado, riesgo empírico, descomposición sesgo–varianza / aproximación–estimación–optimización–incertidumbre irreducible, regularización estructural y reducción del tamaño muestral efectivo $T_{\text{ef}} < T$ bajo autocorrelación positiva.
  - Modelos base elementales y su significado físico-estadístico: persistencia ($\hat Y_{t+h\mid t} = Y_t$), persistencia estacional/diurna, climatología condicional y alisamiento exponencial.
  - Modelos lineales autorregresivos con entradas exógenas (`ARX`, `ARMAX`/`SARIMAX`, `VARX`) y representación en **espacio de estados** ($\mathbf s_t = F(\mathbf s_{t-1}, \mathbf u_t, \boldsymbol\eta_t)$, $Y_t = H(\mathbf s_t, \boldsymbol\nu_t)$): correspondencia estructural con la discretización del balance de caja `(2.95)`–`(2.96)` y demostración de por qué la ventilación e incorporación dependientes del estado inducen coeficientes multiplicativos variables que exceden la linealidad estacionaria.

---

### Sección 2.5 — Aprendizaje automático, arquitecturas profundas y modelos preentrenados para series temporales

- **Bloque C4 — Aprendizaje supervisado sobre ventanas temporales y ensambles de árboles de decisión**
  - Inmersión por coordenadas de retardo y operadores causales de ventana deslizante $\mathbf \Phi_t = \Psi(\mathcal I_t) \in \mathbb R^d$ (desfases, diferencias, estadísticos móviles retrospectivos y agregaciones espaciotemporales de predictores atmosféricos).
  - Estrategias de formulación multihorizonte: recursiva (iterada), directa, conjunta multi-salida (*MIMO*) e híbrida (*DirRec*), con análisis del compromiso entre acumulación de errores e incoherencia entre horizontes.
  - Árboles de regresión y clasificación particionados, agregación por *bagging* (*Random Forest*: descomposición de varianza en función de la correlación entre árboles) y potenciación funcional por gradiente (*Gradient Boosted Decision Trees*: expansión aditiva sobre pseudoresiduos, aproximación de segundo orden y regularización estructural).
  - Propiedades frente al problema atmosférico: captura natural de interacciones de umbral e invariancia ante transformaciones monótonas de predictores, frente a la **acotación estricta en la envoltura del rango de entrenamiento** (incapacidad de extrapolar niveles extremos inéditos).

- **Bloque C5 — Aprendizaje profundo secuencial, mecanismos de atención y *Transformers* para series temporales**
  - Aprendizaje de representaciones jerárquicas mediante composición diferenciable, optimización estocástica de primer orden con diferenciación automática y propagación de gradientes en el tiempo (condicionamiento espectral del producto de jacobianos y pérdida de memoria efectiva en dependencias largas).
  - Sesgos inductivos secuenciales clásicos: recurrencia con compuertas (`LSTM`/`GRU` como transiciones no lineales de estado oculto con caminos aditivos de memoria) y convoluciones temporales causales dilatadas (`TCN`, crecimiento exponencial del campo receptivo sin fuga futura).
  - Mecanismos de atención: atención por producto escalar escalado, estabilización de varianza por $1/\sqrt{d_k}$, atención multicabeza, **autoatención** frente a **atención cruzada**, **enmascaramiento temporal causal**, necesidad de **codificación posicional** (absoluta, aprendida o relativa) ante la equivariancia por permutación, conexiones residuales, normalización y topologías *encoder*, *decoder* y *encoder–decoder*.
  - Adaptaciones específicas de *Transformers* a series temporales continuas y límites frente a arquitecturas alternativas: pobreza semántica del *token* puntual y deriva de nivel; *tokenización* por parches o subseries (`PatchTST`), normalización reversible por instancia (`RevIN`), atención sobre canales/variables (`iTransformer`), fusión híbrida con selección de covariables estáticas, pasadas observadas y futuras conocidas (`TFT`) y contraste crítico con proyecciones lineales/multiescala descompuestas (`DLinear`, `N-BEATS`/`NHITS`) en regímenes de muestra moderada y alto ruido.

- **Bloque C6 — Preentrenamiento, transferencia de aprendizaje y modelos fundacionales para series temporales**
  - Formulación matemática del preentrenamiento multi-dominio sobre corpus heterogéneos y paradigmas de adaptación al dominio objetivo: inferencia *zero-shot* (condicionamiento en contexto sin actualización de pesos), adaptación *few-shot*, ajuste eficiente de parámetros / adaptadores (*PEFT* / *LoRA*, sondeo lineal) y ajuste fino completo (*full fine-tuning*, riesgo de sobreajuste y olvido catastrófico en series cortas).
  - Estrategias de representación en modelos fundacionales temporales publicados: cuantización en vocabulario discreto frente a parches continuos, enmascaramiento reconstructivo frente a autorregresión causal y cabezales probabilísticos (mezclas paramétricas, cuantiles, muestras autorregresivas).
  - Análisis crítico para calidad del aire con datos limitados: potencial para transferir regularidades temporales generales a series breves o discontinuas, frente a tres restricciones verificables por arquitectura: (i) soporte real o ausencia de **covariables exógenas** pasadas/futuras y de acoplamiento multivariado; (ii) desajuste distribucional (*out-of-distribution*) entre corpus de preentrenamiento (dominados por series suaves económicas, energéticas o meteorológicas) y picos asimétricos de quema de biomasa; y (iii) diferencia entre modelos abiertos reproducibles y servicios cerrados de pesos propietarios.

---

### Sección 2.6 — Integración físico-computacional y fundamentos teóricos de la validación predictiva

- **Bloque C7 — Taxonomía de acoplamiento física–IA, evaluación bajo dependencia temporal y capacidad predictiva incremental**
  - Clasificación matemática rigurosa de cinco niveles de integración entre física atmosférica y aprendizaje automático: (1) aprendizaje estadístico con predictores observacionales o diagnósticos físicamente motivados; (2) acoplamiento unidireccional con salidas de modelos meteorológicos o químico-atmosféricos (`NWP`/`CTM`) como entradas; (3) posprocesamiento estadístico (*MOS*) y aprendizaje de residuos de un modelo físico *(delimitado expresamente como marco conceptual y línea futura/en discusión según `ESTADO_TESIS.md`, línea 30)*; (4) emuladores o modelos sustitutos (*surrogates*); y (5) aprendizaje con restricciones físicas suaves o duras en el operador o la función de pérdida (`PINNs`, capas conservativas), demostrando por qué la predicción en estaciones puntuales dispersas sin campos 3D diferenciables **no** constituye un problema de `PINN`.
  - Fundamentos matemáticos de validación fuera de muestra en series temporales: invalidez de particiones aleatorias i.i.d., evaluación cronológica, validación con origen móvil (*rolling/expanding origin*) con separación de purga, estructura de autocorrelación `MA(h-1)` de los errores óptimos a horizonte $h$ y efecto de los cambios de distribución entre entrenamiento y prueba.
  - Evaluación rigurosa de eventos extremos/poco frecuentes (asimetría de costos, calibración frente a nitidez probabilística y falacia de selección condicional / *forecaster's dilemma* al evaluar solo sobre episodios observados ignorando falsas alarmas) y formalización matemática de los **estudios de ablación** y de la **capacidad predictiva incremental** $\Delta\mathcal R(\mathcal I_t^{\text{exo}} \mid \mathcal I_t^{(0)})$, cerrando la tesis teórica central: la pertinencia mecanística de una variable física es condición motivadora, nunca demostración a priori de ganancia predictiva fuera de muestra.

---

## 4. Justificación del orden conceptual

La secuencia `C1 → C2 → C3 → C4 → C5 → C6 → C7` obedece a una relación de precedencia lógica estricta que impide introducir herramientas antes de definir los objetos matemáticos sobre los cuales operan:

1. **`C1` precede a todos los demás bloques** porque define el espacio probabilístico, la esperanza condicional $\mathbb E[\cdot \mid \mathcal G]$ y la estructura de dependencia temporal de una serie discreta generada por agregación de un campo continuo ruidoso `(2.6)–(2.8)`. Sin `C1`, nociones como estacionariedad, autocorrelación, heterocedasticidad o distribución condicional carecen de definición.
2. **`C2` debe seguir inmediatamente a `C1` y preceder a cualquier familia de modelos (`C3–C6`)** porque el problema predictivo —el conjunto de información admisible $\mathcal I_t$, la distinción entre predictores observados, futuros conocidos, pronosticados y retrospectivos (fuga de información), y la relación entre función de pérdida y funcional óptimo de la distribución predictiva— es **independiente de la arquitectura elegida** y gobierna por igual a una persistencia, un `ARMAX`, un `GBDT`, un `Transformer` o un modelo fundacional.
3. **`C3` precede a `C4–C6`** por doble motivo: introduce formalmente el riesgo esperado, el riesgo empírico, la regularización y la reducción del tamaño muestral efectivo bajo dependencia serial, e instala los modelos estadísticos clásicos y de espacio de estados que constituyen tanto la referencia mínima obligatoria (*baselines*) como el puente analítico exacto con la ecuación diferencial linealizada de caja `(2.95)`–`(2.96)`.
4. **`C4` precede a `C5`** porque formaliza la conversión del problema temporal en aprendizaje supervisado mediante inmersión en ventanas deslizantes $\mathbf \Phi_t = \Psi(\mathcal I_t)$, las cuatro estrategias de extensión multihorizonte y los ensambles no lineales de árboles sobre representaciones diseñadas explícitamente, dejando nítidamente planteada la pregunta que motiva el aprendizaje profundo: ¿qué ocurre cuando la representación temporal se aprende de extremo a extremo en lugar de fijarse manualmente?
5. **`C5` precede a `C6`** porque los modelos fundacionales para series temporales se construyen casi universalmente sobre bloques *Transformer* (*encoder-only*, *decoder-only* o *encoder–decoder*), *tokenización* por parches o cuantización, enmascaramiento, codificación posicional, normalización por instancia (`RevIN`) y cabezales probabilísticos o cuantílicos; sería conceptualmente inviable analizar transferencia *zero-shot* o *fine-tuning* en `C6` sin haber establecido primero dichas operaciones y sus sesgos inductivos en `C5`.
6. **`C7` cierra la arquitectura** porque integra simultáneamente los balances físicos de `§§2.1–2.3` con todas las familias de `C3–C6` (evitando confundir ingeniería de variables físicas, acoplamiento con `WRF–CHIMERE`, corrección de residuos y `PINNs`) y establece las leyes teóricas de validación temporal, extremos y ganancia predictiva incremental que conectan directamente el Capítulo 2 con el diseño experimental del Capítulo 3.

---

## 5. Mapa de dependencias matemáticas y articulación con la parte atmosférica

### 5.1. Recuperación selectiva de desarrollos de las Secciones 2.1–2.3 y distinción conceptual

| Objeto matemático previo en `§§2.1–2.3` | Ecuación / pasaje consolidado | Qué se reutiliza sin rederivar en `§§2.4–2.6` | Diferencia conceptual crítica que debe explicitarse |
| :--- | :--- | :--- | :--- |
| Promediado temporal por bloques y cotas de extremos | `§2.1`, ecs. `(2.6)`–`(2.8)` y `§2.2`, ecs. `(2.34)`–`(2.41)` | Definición de serie discreta agregada $\langle\rho\rangle_{\Delta t, k}$, pérdida irreversible de fluctuaciones subintervalares, atenuación de picos y diferencia entre bloques disjuntos ($\Delta t = \Delta t_{\text r}$) y medias móviles ($\Delta t > \Delta t_{\text r}$). | En `§2.4`, las medias móviles crean dependencia serial inducida y solo son admisibles como predictores en $t$ si su soporte temporal está contenido en $(-\infty, t]$. |
| Distribución lognormal y cambio de variable | `§2.2`, ecs. `(2.9)`–`(2.12)` | Densidad lognormal sobre $(0, \infty)$, asimetría positiva y jacobiano de transformación logarítmica. | En `(2.12)` describe el espectro determinista de diámetros $D_{\text p}$ en un volumen de aire; en `§2.4` caracteriza la distribución marginal o condicional aleatoria de concentraciones $Y_t$ (donde transformar $\ln Y_t$ introduce sesgo de retransformación por Jensen). |
| Operador lineal de promedio, descomposición de fluctuaciones y ergodicidad | `§2.3, Bloque 4`, ecs. `(2.76)`–`(2.79)`, `p. 59` (`líneas 999–1018`) | Linealidad, idempotencia, ortogonalidad entre proyección y fluctuación, bilinealidad de la covarianza e insuficiencia de la estacionariedad por sí sola para garantizar ergodicidad. | En `(2.76)` $\bar A(\mathbf x,t)$ promedia realizaciones turbulentas no condicionadas para cerrar EDPs; en `§2.4` $\mathbb E[Y_{t+h}\mid\mathcal I_t]$ proyecta sobre el subespacio medible respecto de la historia observada $\mathcal I_t$ (propiedad de torre). |
| Matriz de covarianza, autocorrelación, escala integral $T_L$ y no unicidad gaussiana | `§2.3, Bloque 6`, ecs. `(2.101)`–`(2.105)` y `(2.107)`, `líneas 1376–1470` | Semidefinición positiva de $\operatorname{Cov}$, autocovarianza exponencial $e^{-|\tau|/T}$, escala integral de correlación y contraejemplo telegráfico (segundos momentos iguales con leyes distintas). | En `(2.102)` $V_i(t)$ es la velocidad lagrangiana no observada de una parcela que controla la anchura de una pluma; en `§2.4` $\{Y_t\}$ es una serie euleriana observada en un receptor fijo cuya autocorrelación muestral mezcla ciclos, sinóptica, episodios y ruido en una sola realización finita. |
| Filtrado convolucional en escala $\Delta$ | `§2.3, Bloque 4`, ec. `(2.84)` | Convolución lineal con núcleo integrable y separación entre modos resueltos y residuales. | El filtro espacial `[A]_\Delta` es simétrico; en `§2.5` toda convolución temporal predictiva debe tener núcleo estrictamente causal ($w_\tau = 0$ para $\tau < 0$). |
| Balance de caja con espesor variable e incorporación y desigualdad de Jensen | `§2.3, Bloque 5`, ecs. `(2.95)`–`(2.96)` y `Bloque 7` | Estructura diferencial de primer orden con dilución/ventilación dependientes de $h(t)$ y convexidad de $x \mapsto e^{-x}$. | Discretizar `(2.95)` en pasos horarios produce un sistema autorregresivo con coeficientes estocásticos modulados por variables exógenas, motivando modelos no lineales frente a `ARMAX` de coeficientes fijos. |

### 5.2. Grafo dirigido de dependencias matemáticas entre los bloques `C1`–`C7`

```
[§§2.1–2.2: Promediado Δt (2.6–2.8) + Operador instrumental (2.34–2.41)]
[§2.3 B4/B6: Proyección lineal (2.76), Covarianza/Autocorrelación (2.101–2.105), Ergodicidad]
        │
        ▼
  ┌───────────────────────────────────────────────────────────────────┐
  │ C1: Espacio probabilístico, E[Y|G], procesos discretos,           │
  │     autocovarianza/estacionariedad vs cicloestacionariedad/colas  │
  └───────────────────────────────┬───────────────────────────────────┘
                                  │
                                  ▼
  ┌───────────────────────────────────────────────────────────────────┐
  │ C2: Filtración causal I_t (no-fuga), distribución predictiva      │
  │     P(Y_{t+1:t+H}|I_t), pérdidas puntuales/cuantílicas, reglas    │
  │     propias (CRPS/log-score), excedencia P(Y>u|I_t) y causalidad  │
  └───────────────┬───────────────────────────────────┬───────────────┘
                  │                                   │
                  ▼                                   ▼
  ┌───────────────────────────────┐   ┌───────────────────────────────┐
  │ C3: Riesgo esperado/empírico, │   │ [§2.3 B5/B7: Caja (2.95–2.96),│
  │     T_ef bajo dependencia,    │◄──┤  solapamiento U_{f,ef},       │
  │     regularización, baselines,│   │  inyección y supervivencia]   │
  │     ARMAX y espacio de estados│   └───────────────┬───────────────┘
  └───────┬───────────────┬───────┘                   │
          │               │                           │
          ▼               ▼                           │
  ┌───────────────┐ ┌─────────────────────────────┐   │
  │ C4: Ventanas  │ │ C5: Representaciones, BPTT, │   │
  │ Φ_t=Ψ(I_t),   │ │ Jacobianos, RNN/TCN,        │   │
  │ multihorizonte│ │ Atención QKV, máscara causal│   │
  │ RF y GBDT     │ │ PatchTST / RevIN / iTransf. │   │
  └───────┬───────┘ └─────────────┬───────────────┘   │
          │                       │                   │
          │                       ▼                   │
          │         ┌─────────────────────────────┐   │
          │         │ C6: Preentrenamiento multi- │   │
          │         │ dominio, zero/few-shot,     │   │
          │         │ PEFT/fine-tuning, límites   │   │
          │         │ de covariables y OOD        │   │
          │         └─────────────┬───────────────┘   │
          │                       │                   │
          └───────────┬───────────┴───────────────────┘
                      ▼
  ┌───────────────────────────────────────────────────────────────────┐
  │ C7: Taxonomía física–IA (features vs NWP/CTM vs MOS vs surrogate  │
  │     vs PINN), validación cronológica/origen móvil, errores MA(h-1)│
  │     dilema de extremos, ablación y ganancia incremental ΔR        │
  └───────────────────────────────────────────────────────────────────┘
```

---

## 6. Desarrollos matemáticos prioritarios frente a definiciones breves

Para preservar el rigor de una Maestría en Ciencias de la Inteligencia Artificial sin inflar el capítulo con demostraciones de manual estándar, se distingue qué requiere **deducción explícita** en el texto y qué debe introducirse mediante **definición precisa con referencia**:

### 6.1. Desarrollos que merecen formulación y deducción matemática explícita en el manuscrito

1. **Optimalidad de Bayes de los predictores puntuales y cuantílicos condicionados a $\mathcal I_t$ (`Bloque C2`):**
   Demostración concisa de que minimizar $\mathbb E[L(Y_{t+h}, \hat y) \mid \mathcal I_t]$ conduce a $\hat y^* = \mathbb E[Y_{t+h}\mid \mathcal I_t]$ para $L(y,\hat y) = (y-\hat y)^2$ (con descomposición ortogonal $\mathbb E[(Y_{t+h} - f(\mathcal I_t))^2] = \mathbb E[\operatorname{Var}(Y_{t+h}\mid \mathcal I_t)] + \mathbb E[(\mathbb E[Y_{t+h}\mid\mathcal I_t] - f(\mathcal I_t))^2]$), a una mediana condicional para $|y-\hat y|$ y al cuantil condicional $F_{Y_{t+h}\mid\mathcal I_t}^{-1}(\tau)$ para la pérdida *pinball* $\rho_\tau(u) = u(\tau - \mathbb I_{u<0})$, más la regla de decisión de umbral óptimo $\mathbb P(Y_{t+h} > u \mid \mathcal I_t) > c_{\text{FP}}/(c_{\text{FP}} + c_{\text{FN}})$. *Justificación:* fundamenta directamente la predicción puntual, probabilística y de episodios asimétricos de $\text{PM}_{2{,}5}$.
2. **Estructura formal del conjunto de información $\mathcal I_t$ y condición de no anticipación (`Bloque C2`):**
   Partición explícita $\mathcal I_t = \sigma(\mathbf Y_{\le t}, \mathbf X_{\le t}^{\text{obs}}, \mathbf U_{t+1:t+H}^{\text{det}}, \widehat{\mathbf X}_{t+1:t+H\mid t}^{\text{num}})$, distinguiendo matemáticamente $\widehat{\mathbf X}_{t+h\mid t}^{\text{num}}$ (medible en $t$) de $\mathbf X_{t+h}^{\text{rean}}$ o de retrotrayectorias/estadísticos calculados con campos posteriores a $t$ (no medibles en $t$). *Justificación:* previene formalmente las fugas de información temporales e hidrometeorológicas más frecuentes en la literatura de calidad del aire.
3. **Reglas de puntuación estrictamente propias (`CRPS` y puntuación logarítmica) (`Bloque C2`):**
   Definición integral $\operatorname{CRPS}(F, y) = \int_{-\infty}^\infty (F(z) - \mathbb I_{y \le z})^2\,\mathrm dz = 2\int_0^1 \rho_\tau(y - F^{-1}(\tau))\,\mathrm d\tau$ y condición de propiedad estricta $\mathbb E_{Y\sim G}[S(G, Y)] < \mathbb E_{Y\sim G}[S(F, Y)]$ para $F \ne G$, mostrando su reducción al error absoluto medio cuando $F$ degenera en una delta puntual. *Justificación:* unifica evaluación puntual, cuantílica y distribucional.
4. **Puente exacto entre el balance físico discretizado `(2.95)` y `ARX` / espacio de estados no lineal (`Bloque C3`):**
   Integración de `(2.95)` en $[t, t+\Delta t]$ mostrando cómo la persistencia, el término autorregresivo variable $a_t = \exp(-\int_t^{t+\Delta t}\lambda_{\text{ef}}(s)\,\mathrm ds)$ y el forzamiento integrado conducen a una transición en espacio de estados con ruido de proceso y error observacional `(2.34)–(2.41)`. *Justificación:* conecta orgánicamente toda la Sección 2.3 con `ARMAX`, el filtro de Kalman y las arquitecturas recurrentes sin saltos ad hoc.
5. **Varianza de la media bajo correlación serial y tamaño muestral efectivo (`Bloque C3`):**
   Deducción breve de $\operatorname{Var}(\bar Z_T) = \frac{\sigma^2}{T}\bigl[1 + 2\sum_{k=1}^{T-1}(1 - k/T)\rho(k)\bigr] \equiv \frac{\sigma^2}{T_{\text{ef}}}$, ilustrando con $\rho(k) = \phi^{|k|}$ que $T_{\text{ef}} \approx T\frac{1-\phi}{1+\phi} \ll T$ cuando $\phi \to 1^-$. *Justificación:* explica rigurosamente por qué miles de registros horarios altamente autocorrelacionados equivalen a muchos menos grados de libertad efectivos al entrenar modelos complejos o contrastar errores.
6. **Ensambles de árboles: descomposición de varianza en *bagging* y paso funcional de segundo orden en *Gradient Boosting* (`Bloque C4`):**
   Fórmula exacta $\operatorname{Var}(\frac{1}{B}\sum_{b=1}^B T_b(\mathbf x)) = \rho(\mathbf x)\sigma^2(\mathbf x) + \frac{1-\rho(\mathbf x)}{B}\sigma^2(\mathbf x)$, aproximación aditiva de Taylor de segundo orden del riesgo regularizado en *GBDT* y demostración en dos líneas de la cota de rango $\hat f_{\text{árbol}}(\mathbf x) \in [\min_i y_i, \max_i y_i]$. *Justificación:* sustenta teóricamente los modelos tabulares de la tesis y su comportamiento en picos extremos.
7. **Propagación temporal de gradientes, atención escalada con máscara causal y normalización por instancia (`Bloque C5`):**
   - Regla de la cadena temporal $\frac{\partial \mathcal L_T}{\partial \mathbf h_t} = \frac{\partial \mathcal L_T}{\partial \mathbf h_T}\prod_{k=t+1}^T \frac{\partial \mathbf h_k}{\partial \mathbf h_{k-1}}$ para motivar compuertas aditivas y caminos directos de atención;
   - Atención escalada $\operatorname{Attn}(\mathbf Q, \mathbf K, \mathbf V) = \operatorname{softmax}\bigl(\frac{\mathbf Q\mathbf K^\top}{\sqrt{d_k}} + \mathbf M\bigr)\mathbf V$, demostrando que si $q_i, k_j$ tienen media nula, varianza unitaria e independencia mutua, $\operatorname{Var}(\mathbf q^\top\mathbf k) = d_k$ (justificando $1/\sqrt{d_k}$ para evitar saturación del *softmax*), el papel exacto de la máscara triangular $\mathbf M$ ($M_{ij} = 0$ si $j \le i$, $-\infty$ si $j > i$), la equivariancia por permutación sin codificación posicional y la distinción algebraica entre autoatención ($\mathbf Q, \mathbf K, \mathbf V$ de la misma secuencia) y atención cruzada ($\mathbf Q$ de consultas destino, $\mathbf K, \mathbf V$ de contexto fuente/exógeno);
   - Formulación de *tokenización* por parches de longitud $P$ y paso $S$ (reduciendo el número de *tokens* de $L$ a $\lfloor(L-P)/S\rfloor + 1$ y el costo de atención de $O(L^2)$ a $O((L/S)^2)$) y normalización reversible por ventana (`RevIN`) para series con deriva de nivel.
8. **Formulación matemática de transferencia / preentrenamiento y de ganancia predictiva incremental (`Bloques C6 y C7`):**
   Distinción formal entre inferencia condicionada en contexto $p_{\theta_{\text{pre}}}(\mathbf y_{t+1:t+H} \mid \mathbf y_{t-L+1:t}, \mathbf x)$, optimización en subespacio de bajo rango ($\theta = \theta_{\text{pre}} + \mathbf B\mathbf A$ en adaptadores) y minimización regularizada sobre $\mathcal D_{\text{obj}}$; más la definición exacta de ganancia predictiva incremental $\Delta\mathcal R = \mathcal R(\hat f_{\mathcal I^{(0)}}) - \mathcal R(\hat f_{\mathcal I^{(0)}\cup\mathcal I^{\text{exo}}})$ y la falacia de evaluación truncada en extremos ($\mathbb E[S(F, Y)\mid Y > u]$ no conserva propiedad estricta de $S$, `Lerch et al., 2017`).

### 6.2. Conceptos que bastan con definición concisa y referencia bibliográfica (sin derivaciones extensas)

- Axiomática de medida de Kolmogorov y construcción formal de integrales de Lebesgue–Stieltjes (basta enunciar existencia y unicidad de la proyección $\mathbb E[Y\mid\mathcal G]$ en $L^2$).
- Teorema de descomposición de Wold, ecuaciones de Yule–Walker, algoritmo de Durbin–Levinson y deducción matricial completa de las ganancias del filtro de Kalman.
- Cotas uniformes de capacidad `VC`, complejidad de Rademacher o cotas `PAC-Bayes` (que en su forma estándar suponen muestras i.i.d. y solo requieren citarse conceptualmente al discutir complejidad frente a muestra efectiva bajo mezcla débil / $\beta$-mixing).
- Deducción paso a paso de las ecuaciones internas completas de todas las compuertas de `LSTM` y `GRU` o catálogo de variantes de optimizadores (`Adagrad`, `RMSProp`, `Adam`, `AdamW`): basta formular el principio de compuerta aditiva en estado oculto y el esquema general de descenso estocástico con momentos adaptativos y decaimiento de pesos desacoplado.

### 6.3. Análisis crítico de los ejes predictivos, arquitectónicos y físico-computacionales

#### A. Disponibilidad temporal efectiva de las fuentes y matriz de riesgo de fuga de información

Una aportación metodológico-matemática central del Bloque C2 debe consistir en clasificar cada familia de covariables según su **medibilidad respecto de $\mathcal I_t$** en el instante de emisión $t$ para pronosticar $Y_{t+h}$ ($h \ge 1$):

| Fuente / tipo de información | Latencia y soporte temporal real | ¿Pertenece a $\mathcal I_t^{\text{op}}$ (pronóstico operativo ex ante)? | Riesgo específico de fuga de información (*data leakage*) y distinción experimental |
| :--- | :--- | :--- | :--- |
| **Observaciones in situ de $\text{PM}_{2{,}5}$, gases y meteorología superficial** | Disponible para $\tau \le t - \delta_{\text{lat}}^{\text{obs}}$ ($\delta_{\text{lat}}^{\text{obs}} \ge 0$). | **Sí**, únicamente para retardos $\tau \le t - \delta_{\text{lat}}^{\text{obs}}$. | Usar $\mathbf X_{t+h}^{\text{obs}}$ convierte el problema de *pronóstico* en *estimación contemporánea / sensor virtual*; interpolar huecos con datos de $(t, t+k]$ filtra el futuro hacia $t$. |
| **Covariables deterministas futuras** ($\mathbf U_{t+1:t+H}^{\text{det}}$: hora solar, ángulo cenital, día semanal/anual) | Exactas y conocidas para todo $t + h$. | **Sí**, sin restricción. | Ninguno, siempre que no incorporen estadísticos calculados sobre la muestra de prueba (p. ej., codificación por media objetivo global *target encoding* sin corte temporal). |
| **Detecciones satelitales de fuego / FRP** (`VIIRS`, `MODIS`, `GOES`) | Órbita polar: pasos discretos ($\sim 2/\text{día}$ por satélite), ocultamiento por nubes y latencia `NRT` de $1\text{--}3\text{ h}$. Geoestacionario: $\sim 10\text{--}15\text{ min}$, menor resolución espacial. | **Solo** detecciones con instante de adquisición y recepción $\le t$. | Agregar focos o FRP por **día calendario completo** `[00:00, 24:00]` e inyectarlos en pronósticos matutinos del mismo día introduce **fuga intradiaria** de incendios ocurridos por la tarde. |
| **Pronósticos meteorológicos o químicos numéricos** ($\widehat{\mathbf X}_{t+h \mid t_0}^{\text{NWP/CTM}}$ con ciclo $t_0 \le t - \delta_{\text{cómputo}}$) | Emitidos en ciclos discretos (`00, 06, 12, 18 UTC`) con retardo de ejecución y diseminación. | **Sí**, si se indexan estrictamente por ciclo de emisión $t_0$ ya concluido en $t$. | Sustituir pronósticos de ciclo $t_0$ por análisis `00 h` de ciclos posteriores ($t_0' > t$) subestima la degradación real del error meteorológico con el horizonte $h$. |
| **Reanálisis atmosféricos (`ERA5`, `GDAS`) y retrotrayectorias / `WRF–CHIMERE` guiados por reanálisis** | Publicación diferida (horas a días) y ventanas de asimilación `4D-Var` (en `ERA5`, ventanas de $12\text{ h}$ que asimilan observaciones futuras dentro de la ventana). | **No** para valores en $(t, t+h]$ ni para retrotrayectorias con llegada en $t+h$. | Usar $\mathbf X_{t+h}^{\text{rean}}$ o retrotrayectorias que llegan en $t+h$ define un experimento de **predictibilidad condicionada (*perfect-prog* / *hindcast*)**, útil para evaluar vínculo físico bajo meteorología observada/asimilada, pero **inadmisible como métrica de pronóstico operativo en tiempo real**. |

#### B. Relación entre métodos estadísticos, aprendizaje supervisado y aprendizaje profundo

- **No presunción de superioridad del aprendizaje profundo:** en series temporales tabulares de longitud moderada ($10^3\text{--}10^4$ pasos horarios por estación), alta relación ruido/señal y fuertes no linealidades de umbral o interacciones heterogéneas entre variables de distinta naturaleza física (concentraciones pasadas, dirección angular del viento, $h(t)$, indicadores espaciotemporales de fuego), la literatura teórica y empírica reciente documenta que los ensambles potenciados de árboles (*GBDT*) e incluso modelos lineales regularizados o con descomposición multiescala compiten de igual a igual —y con frecuencia superan— a arquitecturas neuronales profundas sobreparametrizadas (`Grinsztajn et al., 2022`; `Zeng et al., 2023`). El marco teórico debe explicar **por qué**: invarianza a escalas marginales heterogéneas, particiones no suaves adaptadas a regímenes de umbral y menor varianza de optimización frente a redes profundas cuando el tamaño muestral efectivo $T_{\text{ef}}$ es reducido.
- **Papel insustituible de los modelos base (*baselines*):** la persistencia $\hat Y_{t+h\mid t} = Y_t$ (para $h$ pequeño), la persistencia diurna $Y_{t+h-24}$ y un modelo lineal regularizado / `ARX` cuantifican cuánta variabilidad queda explicada exclusivamente por la inercia del inventario local y el ciclo medio; ningún modelo complejo queda justificado si no supera de manera consistente a dichas referencias bajo el mismo conjunto de información $\mathcal I_t^{(0)}$.
- **Adaptaciones de *Transformers* a series temporales frente al *Transformer* original de lenguaje (`Vaswani et al., 2017`):** un instante escalar o vectorial aislado $\mathbf z_t \in \mathbb R^C$ carece de la riqueza semántica de una palabra, y la autoatención canónica es invariante ante permutaciones si se altera el orden temporal; por ello el marco teórico debe diferenciar con nitidez la formulación general `QKV` con máscara causal de las adaptaciones específicas para series temporales: (i) **parches subseriales** (`PatchTST`, `Nie et al., 2023`) que capturan forma local (pendiente, curvatura, pulso); (ii) **normalización reversible por instancia** (`RevIN`, `Kim et al., 2022`) frente a cambios de nivel medio; (iii) **atención invertida entre variables** (`iTransformer`, `Liu et al., 2024`) frente a independencia de canales; y (iv) **arquitecturas híbridas codificador–decodificador con compuertas de selección de covariables pasadas y futuras conocidas** (`TFT`, `Lim et al., 2021`).

#### C. Matriz crítica de capacidades en modelos fundacionales de series temporales

Para impedir atribuciones erróneas sobre modelos preentrenados, el Bloque C6 debe distinguir capacidades verificadas en las publicaciones originales (con fecha y versión explícitas):

| Familia / versión publicada | Arquitectura y *tokenización* | Salida probabilística nativa | Soporte nativo de covariables exógenas | Pesos y código abiertos | Observación crítica para $\text{PM}_{2{,}5}$ |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`Chronos` v1** (`Ansari et al., TMLR 2024`) | `T5` *encoder–decoder* sobre valores escalados y cuantizados en *bins* discretos. | Sí (muestreo categórico autorregresivo). | **No** (estrictamente univariado). | Sí | Útil solo como referencia *zero-shot*/*fine-tuned* endógena pura; la cuantización acota valores extremos fuera del rango escalado. |
| **`Chronos-2`** (`Ansari et al., 2025`) | Arquitectura con atención de grupo (*group attention*) para aprendizaje en contexto. | Sí (cuantiles). | **Sí** (multivariado y covariables pasadas/futuras). | Sí | Permite contrastar directamente si el condicionamiento *zero-shot* con covariables meteorológicas aporta señal frente a su versión univariada. |
| **`TimesFM` v1** (`Das et al., ICML 2024`) | *Decoder-only* con parches de entrada/salida de distinta longitud. | Puntual en base v1 (extensiones posteriores cuantílicas / `XReg`). | **No** en núcleo base v1 (requiere regresor externo o versiones posteriores). | Sí | Diseño limpio para explicar *patching* causal preentrenado a escala de cientos de millones de puntos. |
| **`MOIRAI`** (`Woo et al., ICML 2024`, corpus `LOTSA`) | *Masked encoder* universal con proyecciones multiescala y atención *any-variate* aplanada. | Sí (mezcla paramétrica de distribuciones: Student-$t$, lognormal, etc.). | **Sí** (admite número arbitrario de canales y covariables). | Sí | Su cabezal de mezcla asimétrica/colas pesadas (incluida lognormal y Student-$t$) es conceptualmente afín a concentraciones ambientales positivas y sesgadas. |
| **`Lag-Llama`** (`Rasul et al., arXiv 2023/2024`) | *Decoder-only* estilo `LLaMA` con *tokens* construidos mediante vector de retardos multiescala y calendario. | Sí (cabeza Student-$t$). | **No** exógenas arbitrarias en formulación base (solo retardos propios + calendario). | Sí | *Preprint*; útil conceptualmente por conectar *tokens* de retardos explícitos con cabezal de colas pesadas. |
| **`Tiny Time Mixers` (`TTM`)** (`Ekambaram et al., NeurIPS 2024`) | Arquitectura ligera `MLP-Mixer` multirresolución sin atención cuadrática. | Puntual por defecto (adaptable en *fine-tuning*). | **Sí** (canal explícito de mezcla exógena en ajuste fino). | Sí | Relevante bajo cómputo y datos locales limitados por su bajo número de parámetros ($\sim 1\text{--}5\text{ M}$). |
| **`Time-MoE`** (`Shi et al., ICLR 2025`, `Time-300B`) | *Decoder-only* disperso con mezcla de expertos (*Mixture-of-Experts*) punto a punto / multirresolución. | Puntual / cabezales adaptables. | Univariado en preentrenamiento base. | Sí | Ilustra leyes de escalado y especialización de expertos en regímenes temporales distintos. |
| **`TimeGPT-1`** (`Garza et al., arXiv 2023`) | *Encoder–decoder Transformer* propietario accesible solo vía API. | Sí (intervalos conformes / cuantiles vía API). | Sí (vía interfaz comercial). | **No** (pesos y corpus cerrados). | **Precaución científica:** al no ser auditables sus pesos ni su corpus (riesgo de contaminación de datos de prueba e irreproducibilidad offline), no debe emplearse como pilar metodológico primario sin advertencia explícita. |

#### D. Taxonomía rigurosa de integración físico-computacional

El Bloque C7 establecerá cinco categorías excluyentes de confusión terminológica:

1. **Aprendizaje estadístico con ingeniería de predictores físicamente motivados ($\mathbf \Phi_t^{\text{fis}}$):** el operador aprendido $f_\theta$ minimiza exclusivamente un riesgo empírico de datos $\widehat{\mathcal R}_T(f_\theta)$, pero las entradas codifican invariantes o diagnósticos sugeridos por la Sección 2.3 (p. ej., factores de ventilación $U h$, descomposición vectorial del viento respecto de sectores fuente, integrales retrospectivas de exposición a focos a lo largo de trayectorias, indicadores de estabilidad o precipitación acumulada). **Corresponde directamente a la Línea 1 de la tesis.**
2. **Acoplamiento secuencial unidireccional Modelo Físico $\to$ IA:** las salidas de un modelo meteorológico (`WRF`) o de transporte químico (`WRF–CHIMERE`) ingresan como covariables dinámicas de un predictor estadístico/neuronal.
3. **Posprocesamiento estadístico (*Model Output Statistics*, `MOS`) y aprendizaje de residuos:** sea $\widehat Y_{t+h}^{\text{CTM}}$ la concentración pronosticada por el modelo físico-químico; el modelo de IA aprende $\hat r_\theta(\mathcal I_t) \approx Y_{t+h} - \widehat Y_{t+h}^{\text{CTM}}$ o calibra la distribución completa $P(Y_{t+h}\mid \widehat Y_{t+h}^{\text{CTM}}, \mathcal I_t)$ para corregir sesgos sistemáticos de emisiones, capa límite o representatividad espacial de celda `(2.84)`. **En cumplimiento estricto de `ESTADO_TESIS.md` (línea 30), esta categoría se formulará únicamente como clase teórica dentro de la taxonomía general y como línea futura/en discusión, jamás como experimento ejecutado en la tesis.**
4. **Emulación neuronal / modelos sustitutos (*surrogates*):** aproximación $\widehat{\mathcal M}_\theta \approx \mathcal M_{\text{fís}}$ entrenada sobre simulaciones para reemplazar o acelerar el integrador numérico.
5. **Aprendizaje con restricciones físicas explícitas en la arquitectura o en la pérdida (`PINNs`, capas de conservación/positividad):** incorpora residuos diferenciales $\mathcal L_{\text{EDP}} = \|\partial_t\hat\rho_\theta + \nabla\cdot\widehat{\mathbf F}_\theta - \hat s_\theta\|^2$ (`Raissi et al., 2019`) o proyecciones estructurales duras (como capas de salida no negativas $\hat y \ge 0$ o cuantiles monótonos no cruzados). Se precisará expresamente que alimentar un `GBDT` o un `Transformer` con variables meteorológicas o trayectorias **no** convierte al modelo en una `PINN`, y que la ecuación 3D `(2.80)` no es evaluable diferencialmente solo con mediciones puntuales en estaciones aisladas; en cambio, imponer no negatividad de concentración ($\hat Y_{t+h} \ge 0$) sí constituye una restricción estructural elemental pertinente al problema.

---

## 7. Contenidos que conviene excluir del marco teórico

Para evitar convertir la memoria en un manual enciclopédico de inteligencia artificial desconectado del problema científico (`AGENTS.md`, líneas 38 y 96), se recomienda **excluir expresamente**:

1. **Historia general de la inteligencia artificial, perceptrón biológico, lógica simbólica, búsqueda heurística, aprendizaje no supervisado genérico (`k-means`, `DBSCAN`) y aprendizaje por refuerzo.** Ninguno interviene en el problema de inferencia predictiva de $\text{PM}_{2{,}5}$.
2. **Arquitecturas de visión por computadora 2D/3D (`ResNet`, `ViT`, `U-Net`, segmentación) y modelos generativos de lenguaje o difusión de propósito general (`LLMs` conversacionales, `DDPM` de imágenes)**, salvo mención estrictamente acotada cuando un principio específico (como parches 1D o cuantización de escalares) haya sido adaptado formalmente en un modelo publicado de series temporales.
3. **Catálogo comercial o zoológico exhaustivo de decenas de variantes menores de *Transformers* temporales** (`Informer`, `Autoformer`, `FEDformer`, `Pyraformer`, `Crossformer`, etc.) descritas como fichas descriptivas sucesivas: deben tratarse únicamente los **mecanismos matemáticos fundamentales** (atención puntual frente a parches, atención temporal frente a atención entre variables, descomposición estacional-tendencia, normalización reversible y selección de covariables) respaldados por sus artículos seminales.
4. **Teoría espectral de grafos y redes neuronales de grafos espaciotemporales (`ST-GNN`, `GCN`, `GraphWaveNet`)**, *salvo que* en el inventario definitivo de experimentos realizados por el autor exista efectivamente un modelo `GNN` multieestación que vaya a reportarse en Resultados (en el anteproyecto histórico el modelado sobre la red `LME–FIUNA` se planteó explícitamente por estación individual sin imponer grafo espacial, `anteproyecto_v5.odt`, §4.4).
5. **Desarrollo de ecuaciones diferenciales parciales en redes informadas por física (`PINNs`), operadores neuronales de Fourier/`DeepONet` o asimilación variacional `4D-Var` híbrida**, más allá de su delimitación taxonómica concisa en el Bloque C7 para explicar rigurosamente por qué difieren del enfoque de la tesis.
6. **Documentación de bibliotecas de software (`scikit-learn`, `LightGBM`, `PyTorch`, `HuggingFace`), hiperparámetros concretos, particiones de fechas o limpieza específica de estaciones**, que pertenecen íntegramente a Metodología (`Capítulo 3`).

---

## 8. Delimitación entre Marco Teórico, Estado del Arte y Metodología

Una de las mayores fuentes de desorden en memorias de maestría en IA aplicada es mezclar principios matemáticos generales, revisión empírica de antecedentes publicados y decisiones operativas del estudio propio. Se propone la siguiente frontera estricta:

| Componente del documento | Qué **SÍ** debe contener | Qué **NO** debe contener |
| :--- | :--- | :--- |
| **Marco Teórico (`Capítulo 2`, Secciones `2.1–2.6`)** | Definiciones matemáticas, teoremas, ecuaciones gobernantes, propiedades estructurales de las familias de modelos, condiciones de validez, sesgos inductivos, mecanismos de atención/preentrenamiento, taxonomía formal física–IA y teoría matemática de funciones de pérdida, validación temporal y ganancia predictiva incremental. Fuentes rectoras: libros consolidados y artículos seminales de cada formulación. | Listados cronológicos de artículos aplicados («Autor X en 2023 obtuvo RMSE = 8,4 en Pekín...»), inventarios de estaciones paraguayas, fechas concretas de partición, limpieza específica de `LME–FIUNA` o `MADES`, ni hiperparámetros de entrenamiento. |
| **Estado del Arte / Antecedentes aplicados** *(como subsección diferenciada al cierre del Capítulo 1 o 2, o capítulo propio según se acuerde con el tutor)* | Síntesis crítica y comparativa de investigaciones empíricas recientes sobre predicción de $\text{PM}_{2{,}5}$ con ML/DL, integración de actividad ígnea/transporte (`FRP`, `AOD`, `HYSPLIT`, `CTM`), desempeño relativo árboles vs redes profundas/modelos preentrenados en calidad del aire y antecedentes regionales en Sudamérica / Asunción (`Crinó et al.`, `Recalde`, trabajo propio `ARGENCON 2026`), culminando en la **brecha científica concreta** que aborda la tesis. | Deducciones matemáticas de ecuaciones fundamentales ni descripción paso a paso del protocolo propio. |
| **Metodología (`Capítulo 3`)** | Descripción exacta y reproducible del estudio propio: dominios observacionales efectivos, instrumentación documentada, control de calidad (p. ej., corte temporal por cambio estructural si aplica), tratamiento exacto de faltantes, definición operativa exacta de cada variable construida y de su latencia/corte en $\mathcal I_t$, arquitecturas concretas seleccionadas, protocolo exacto de validación cronológica/origen móvil, métricas adoptadas, diseño de ablaciones y configuración de `WRF–CHIMERE`. | Rederivación de qué es un árbol de *boosting*, qué es la autoatención o qué es la ecuación de continuidad atmosférica (se remite por referencia cruzada al Capítulo 2). |


---

## 9. Inventario preliminar de fuentes disponibles y propuesta de biblioteca científica

### 9.1. Inspección en modo de solo lectura de `/home/dbaez/biblioteca_tesis/`

Se inventariaron los **26 elementos** actualmente alojados en `/home/dbaez/biblioteca_tesis/`:

- **`ciencias_atmosfericas/` (16 archivos PDF):** `Seinfeld & Pandis`, `Vallero`, `Holton`, `Wallace & Hobbs`, `Stull`, `Jacobson`, `Vallis`, `Finlayson-Pitts & Pitts`, `Jacob`, `Hanna, Briggs & Hosker`, `BARC`, `Aluie (2013)` y subcarpeta `circulacion_regional/` (`Vera et al., 2006`; `Wang & Fu, 2004`; `Insel et al., 2010`; `Freitas et al., 2007`).
  - *Aprovechamiento transversal para `§§2.4–2.6` (fuentes ya verificadas localmente):* `Stull (1988, Cap. 2)` para herramientas estadísticas de promediado y autocorrelación física; `Jacobson (2005)` y `Seinfeld & Pandis (Cap. 25)` como respaldo del integrador físico-químico euleriano al contrastarlo con operadores de aprendizaje automático en el Bloque C7.
- **`medicion_atmosferica/` (3 archivos):** `FINAL_GAW_227.pdf`, `mthd-1-3.pdf`, `FUENTES_MEDICION.md` (respaldan el operador observacional ruidoso invocado en `C1` y `C3`).
- **`normativa_calidad_aire/` (3 archivos):** `CFR-2025-title40-vol2-part50-appL.html`, `FR-2016-08-24-2016-18768.htm`, `FUENTES_NORMATIVAS.md`.
- **Hallazgo documental clave:** actualmente **no existe ningún libro ni artículo de probabilidad, estadística, series temporales, aprendizaje estadístico, optimización, aprendizaje profundo, *Transformers*, modelos fundacionales ni validación predictiva** en `/home/dbaez/biblioteca_tesis/`. Conforme a `AGENTS.md` (`líneas 45–51`), **no se declara haber consultado páginas internas de ninguna de las fuentes externas propuestas a continuación**; sus metadatos y estado editorial se consignan como propuesta sujeta a archivo local y cotejo directo antes de redactar cada bloque. Asimismo, las 20 referencias del `anteproyecto_v5.odt` tampoco están archivadas aún en la biblioteca y no deben trasladarse automáticamente sin depuración crítica.

### 9.2. Propuesta de biblioteca científica organizada por áreas (`/home/dbaez/biblioteca_tesis/inteligencia_artificial/`)

Siguiendo el principio de `AGENTS.md` (*una fuente rectora consolidada por fundamento + artículos seminales estrictamente necesarios, evitando acumulación ornamental*), se propone crear una jerarquía temática limpia acompañada de un registro `FUENTES_IA.md` (con edición, DOI/ISBN, procedencia, bytes y `SHA-256`):

#### Área 1 — Probabilidad y estadística matemática (`01_probabilidad_estadistica/`)
- **Libro de referencia rector:**
  - Wasserman, L. (2004). *All of Statistics: A Concise Course in Statistical Inference*. Springer (ISBN `978-0-387-40272-7`). *(Variables aleatorias, esperanza condicional, desigualdades, convergencia, inferencia y bootstrap con notación compacta afín a aprendizaje estadístico).*
- **Complemento de respaldo riguroso (solo si se requiere citar teoremas de esperanza condicional respecto de $\sigma$-álgebras):**
  - Durrett, R. (2019). *Probability: Theory and Examples* (5.ª ed.). Cambridge University Press *(edición académica con PDF oficial abierto del autor)*, o Grimmett, G. y Stirzaker, D. (2020). *Probability and Random Processes* (4.ª ed.). Oxford University Press.

#### Área 2 — Procesos estocásticos y series temporales (`02_series_temporales/`)
- **Libro de referencia rector (teoría estocástica, `ARMAX` y espacio de estados):**
  - Shumway, R. H. y Stoffer, D. S. (2017, 4.ª ed.; o 2025, 5.ª ed.). *Time Series Analysis and Its Applications*. Springer. *(Cubre estacionariedad, autocovarianza multivariada, `ARMA`/`ARMAX` y formulación completa en espacio de estados / filtro de Kalman).*
- **Libro complementario para formulación operativa del pronóstico y *baselines*:**
  - Hyndman, R. J. y Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3.ª ed.). OTexts. *(Referencia estándar para estrategias multihorizonte, modelos ingenuos/estacionales, alisamiento exponencial y validación con origen móvil).*
- **Complemento opcional avanzado (cambios de régimen y correlación serial en regresiones):**
  - Hamilton, J. D. (1994). *Time Series Analysis*. Princeton University Press *(consulta puntual si se formalizan regímenes markovianos o matrices `HAC`)*.

#### Área 3 — Aprendizaje estadístico y ensambles de árboles (`03_aprendizaje_estadistico/`)
- **Libro de referencia rector:**
  - Hastie, T., Tibshirani, R. y Friedman, J. (2009). *The Elements of Statistical Learning: Data Mining, Inference, and Prediction* (2.ª ed., reimpresión corregida 2017). Springer. *(PDF oficial abierto de los autores; fuente rectora para teoría del riesgo, regularización, árboles `CART`, *bagging*, *Random Forests* [Cap. 15] y *Gradient Boosting* [Cap. 10]).*
- **Artículos fundacionales e investigaciones de referencia:**
  - Breiman, L. (2001). «Random Forests». *Machine Learning*, 45(1), 5–32. *(Fundacional: cota de generalización y papel de la correlación entre árboles).*
  - Friedman, J. H. (2001). «Greedy Function Approximation: A Gradient Boosting Machine». *The Annals of Statistics*, 29(5), 1189–1232. *(Fundacional: descenso funcional en espacio de predictores y pérdida *pinball*/*Huber*).*
  - Chen, T. y Guestrin, C. (2016). «XGBoost: A Scalable Tree Boosting System». *Proceedings of the 22nd ACM SIGKDD*, pp. 785–794. *(Objetivo regularizado de segundo orden).*
  - Ke, G. et al. (2017). «LightGBM: A Highly Efficient Gradient Boosting Decision Tree». *Advances in Neural Information Processing Systems (NeurIPS)*, 30 *(incluir si `LightGBM` integra el banco experimental).*
  - Grinsztajn, L., Oyallon, E. y Varoquaux, G. (2022). «Why do tree-based models still outperform deep learning on typical tabular data?». *NeurIPS 2022 Datasets and Benchmarks Track*. *(Investigación reciente clave para sustentar sin sesgos la comparación árboles frente a redes profundas).*

#### Área 4 — Optimización y aprendizaje profundo (`04_optimizacion_deep_learning/`)
- **Libros de referencia rectores:**
  - Goodfellow, I., Bengio, Y. y Courville, A. (2016). *Deep Learning*. MIT Press. *(Representaciones distribuidas, diferenciación automática, optimización estocástica y Cap. 10 sobre modelado de secuencias, `BPTT` y compuertas).*
  - Prince, S. J. D. (2023). *Understanding Deep Learning*. MIT Press. *(PDF oficial abierto del autor; tratamiento matemático moderno de redes residuales, normalización, regularización implícita, `Adam` y *Transformers*).*
- **Artículos fundacionales puntuales:**
  - Bengio, Y., Simard, P. y Frasconi, P. (1994). «Learning long-term dependencies with gradient descent is difficult». *IEEE Transactions on Neural Networks*, 5(2), 157–166. *(Análisis espectral del desvanecimiento/explosión de gradientes).*
  - Hochreiter, S. y Schmidhuber, J. (1997). «Long Short-Term Memory». *Neural Computation*, 9(8), 1735–1780. *(Fundacional de memoria aditiva con compuertas).*
  - Bai, S., Kolter, J. Z. y Koltun, V. (2018). «An Empirical Evaluation of Generic Convolutional and Recurrent Networks for Sequence Modeling». `arXiv:1803.01271` *(informe técnico de referencia estándar para `TCN` causales dilatadas; consignar expresamente su condición de `preprint`).*
  - Loshchilov, I. y Hutter, F. (2019). «Decoupled Weight Decay Regularization» (`AdamW`). *ICLR 2019*.

#### Área 5 — Mecanismos de atención y *Transformers* (`05_transformers/`)
- **Artículos fundacionales de atención y arquitectura general:**
  - Bahdanau, D., Cho, K. y Bengio, Y. (2015). «Neural Machine Translation by Jointly Learning to Align and Translate». *ICLR 2015*.
  - Vaswani, A. et al. (2017). «Attention Is All You Need». *NeurIPS 2017*, 30, 5998–6008.
- **Investigaciones seminales y críticas para series temporales (revisadas por pares):**
  - Lim, B., Arık, S. Ö., Loeff, N. y Pfister, T. (2021). «Temporal Fusion Transformers for interpretable multi-horizon time series forecasting». *International Journal of Forecasting*, 37(4), 1748–1764. *(Covariables estáticas, observadas pasadas y futuras conocidas + cuantiles).*
  - Kim, T. et al. (2022). «Reversible Instance Normalization for Accurate Time-Series Forecasting against Distribution Shift» (`RevIN`). *ICLR 2022*.
  - Zeng, A., Chen, M., Zhang, L. y Xu, Q. (2023). «Are Transformers Effective for Time Series Forecasting?» (`DLinear`). *AAAI 2023*, 37(9), 11121–11128. *(Contrapeso crítico indispensable).*
  - Nie, Y., Nguyen, N. H., Sinthong, P. y Kalagnanam, J. (2023). «A Time Series is Worth 64 Words: Long-term Forecasting with Transformers» (`PatchTST`). *ICLR 2023*.
  - Liu, Y. et al. (2024). «iTransformer: Inverted Transformers Are Effective for Time Series Forecasting». *ICLR 2024*.

#### Área 6 — Modelos fundacionales para series temporales y transferencia (`06_modelos_fundacionales_ts/`)
- **Fundamentos de transferencia y adaptación eficiente:**
  - Pan, S. J. y Yang, Q. (2010). «A Survey on Transfer Learning». *IEEE Transactions on Knowledge and Data Engineering*, 22(10), 1345–1359.
  - Hu, E. J. et al. (2022). «LoRA: Low-Rank Adaptation of Large Language Models». *ICLR 2022* *(si se aborda ajuste eficiente de parámetros).*
  - Liang, Y. et al. (2024). «Foundation Models for Time Series Analysis: A Tutorial and Survey». *Proceedings of the 30th ACM SIGKDD (`KDD 2024`)*.
- **Publicaciones primarias de familias `TSFM` (con trazabilidad de versión y estado editorial):**
  - Ansari, A. F. et al. (2024). «Chronos: Learning the Language of Time Series». *Transactions on Machine Learning Research (`TMLR`)*, 2024 *(revisado por pares; versión univariada)*; y documentación/manuscrito de `Chronos-2` (2025, extensión multivariada y con covariables, verificando estado de publicación al archivar).
  - Das, A., Kong, W., Sen, R. y Zhou, Y. (2024). «A decoder-only foundation model for time-series forecasting» (`TimesFM`). *Proceedings of the 41st International Conference on Machine Learning (`ICML 2024`)*, PMLR 235.
  - Woo, G. et al. (2024). «Unified Training of Universal Time Series Forecasting Transformers» (`MOIRAI`). *Proceedings of the 41st International Conference on Machine Learning (`ICML 2024`)*, PMLR 235.
  - Ekambaram, V. et al. (2024). «Tiny Time Mixers (TTMs): Fast Pre-trained Models for Enhanced Zero/Few-Shot Forecasting of Multivariate Time Series». *NeurIPS 2024*.
  - Shi, X. et al. (2025). «Time-MoE: Billion-Scale Time Series Foundation Models with Mixture of Experts». *ICLR 2025*.
  - *Referencias secundarias con reserva explícita de estado:* Rasul, K. et al. (`Lag-Llama`, `arXiv:2310.08278`, *preprint*) y Garza, A. et al. (`TimeGPT-1`, `arXiv:2310.03589`, *preprint* de modelo comercial cerrado).

#### Área 7 — Aprendizaje automático informado por física y sistemas terrestres (`07_fisica_ia/`)
- **Artículos de síntesis y taxonomía científica:**
  - Reichstein, M. et al. (2019). «Deep learning and process understanding for data-driven Earth system science». *Nature*, 566, 195–204.
  - Karniadakis, G. E. et al. (2021). «Physics-informed machine learning». *Nature Reviews Physics*, 3, 422–440.
  - Willard, J., Jia, X., Xu, S., Steinbach, M. y Kumar, V. (2022). «Integrating Scientific Knowledge with Machine Learning for Engineering and Environmental Systems». *ACM Computing Surveys*, 55(4), Art. 66.
- **Artículos fundacionales de contraste metodológico:**
  - Glahn, H. R. y Lowry, D. A. (1972). «The Use of Model Output Statistics (MOS) in Objective Weather Forecasting». *Journal of Applied Meteorology*, 11(8), 1203–1211 *(y/o Vannitsem, S. et al., 2021, BAMS, posprocesamiento estadístico moderno).*
  - Raissi, M., Perdikaris, P. y Karniadakis, G. E. (2019). «Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations». *Journal of Computational Physics*, 378, 686–707. *(Citado específicamente para deslindar `PINNs` de modelos con covariables físicas).*

#### Área 8 — Evaluación de pronósticos, causalidad vs predicción y calidad del aire (`08_evaluacion_y_calidad_aire/`)
- **Libro de referencia rector (estadística atmosférica y verificación de pronósticos):**
  - Wilks, D. S. (2019). *Statistical Methods in the Atmospheric Sciences* (4.ª ed.). Academic Press. *(Conecta tamaño muestral efectivo bajo persistencia, `MOS` y verificación rigurosa de pronósticos deterministas, probabilísticos y de eventos raros).*
- **Artículos teóricos fundamentales de evaluación y delimitación causal:**
  - Diebold, F. X. y Mariano, R. S. (1995). «Comparing Predictive Accuracy». *Journal of Business & Economic Statistics*, 13(3), 253–263.
  - Tashman, L. J. (2000). «Out-of-sample tests of forecasting accuracy: an analysis and review». *International Journal of Forecasting*, 16(4), 437–450 *(junto con Bergmeir, C. y Benítez, J. M., 2012, Information Sciences, o Cerqueira et al., 2020, Machine Learning).*
  - Gneiting, T. y Raftery, A. E. (2007). «Strictly Proper Scoring Rules, Prediction, and Estimation». *Journal of the American Statistical Association*, 102(477), 359–378.
  - Shmueli, G. (2010). «To Explain or to Predict?». *Statistical Science*, 25(3), 289–310 *(distinción formal entre modelado causal explicativo y modelado predictivo).*
  - Gneiting, T. (2011). «Making and Evaluating Point Forecasts». *Journal of the American Statistical Association*, 106(494), 746–762.
  - Lerch, S., Thorarinsdottir, T. L., Ravazzolo, F. y Gneiting, T. (2017). «Forecaster's Dilemma: Extreme Events and Forecast Evaluation». *Statistical Science*, 32(1), 106–127. *(Esencial para evitar sesgos de selección al evaluar episodios de alta concentración).*
- **Documentación técnica y antecedentes especializados en calidad del aire (para Estado del Arte y Metodología, sujetos a depuración individual):**
  - Stein, A. F. et al. (2015, *BAMS*, `HYSPLIT`); documentación oficial de `WRF` y `CHIMERE` (`Menut et al., 2021`, *Geosci. Model Dev.*, si corresponde a la versión empleada); `Ichoku & Ellison (2014)` o documentación oficial `NASA FIRMS VIIRS` para `FRP`; antecedentes locales verificados (`Crinó et al., 2014`, artículo propio `ARGENCON 2026`) y selección depurada de estudios de predicción horaria de $\text{PM}_{2{,}5}$ con ablación rigurosa de variables de humo/transporte.

---

## 10. Preguntas científicas y decisiones sometidas a aprobación del investigador antes de redactar

Antes de iniciar cualquier borrador del marco teórico computacional, es indispensable resolver con el investigador las siguientes cuestiones científicas y someter formalmente cinco decisiones estructurales a su aprobación:

### 10.1. Preguntas científicas abiertas sobre el alcance experimental real de la tesis

1. **Alcance efectivo de las familias de modelos evaluadas o previstas:** En los experimentos ya ejecutados (`ESTADO_TESIS.md`, líneas 19–22) y en las repeticiones selectivas previstas, ¿qué familias se contrastan empíricamente en la memoria? ¿Solo modelos de referencia + ensambles de árboles (`Random Forest`, `Gradient Boosting`), o también redes profundas entrenadas desde cero (`LSTM`/`TCN`, `PatchTST`/`iTransformer`/`TFT`) y/o modelos fundacionales preentrenados (`Chronos`, `MOIRAI`, `TimesFM`, `TTM`)? *La respuesta calibra el peso relativo exacto de los Bloques `C4`, `C5` y `C6`.*
2. **Formulación exacta de las salidas y horizontes de predicción:** ¿Se evalúa un único horizonte ($h = 1\text{ h}$) o múltiples horizontes ($h = 1,\dots,H$)? ¿Las salidas reportadas son exclusivamente puntuales sobre $\text{PM}_{2{,}5}$ (y su transformación a $\text{AQI}_{2{,}5}$ / excedencias), o incluyen intervalos cuantílicos / distribuciones predictivas?
3. **Régimen de información temporal de los predictores meteorológicos y de transporte:** En los experimentos que utilizan `ERA5` y retrotrayectorias `HYSPLIT` (`GDAS1`), ¿los predictores están restringidos estrictamente a información anterior o igual a $t$ (pronóstico ex ante $\mathcal I_t^{\text{op}}$), o incluyen variables reanalizadas/trayectorias evaluadas en $t+h$ bajo un diseño de predictibilidad condicionada (*hindcast* / *perfect-prog*, $\mathcal I_t^{\text{hind}}$)?
4. **Estructura espacial del entrenamiento en redes multiestación:** Cuando se utiliza más de una estación (como la red urbana `LME–FIUNA`), ¿se entrenan únicamente modelos locales independientes por estación o también algún modelo global compartido entre estaciones?
5. **Articulación con la línea `WRF–CHIMERE` y con el trabajo de `ARGENCON 2026`:** ¿Cómo se integrará `WRF–CHIMERE` en la narrativa global de la memoria (comparación física independiente en episodios, diagnóstico de procesos regionales, o capítulo/sección complementaria), manteniendo intacta la regla de no presentar el posprocesamiento híbrido `CHIMERE + IA` como experimento ejecutado?

### 10.2. Decisiones estructurales sometidas a aprobación del investigador

1. **Aprobación de la macroestructura en Capítulo 2:** adoptar las **tres secciones propuestas (`2.4`, `2.5` y `2.6`) compuestas por siete bloques secuenciales (`C1`–`C7`)** (o indicar si se prefiere compactarlas en dos secciones `2.4` y `2.5`).
2. **Aprobación de la delimitación tripartita (Sección 8):** mantener el Marco Teórico libre de reseñas cronológicas de artículos aplicados y de detalles particulares de las estaciones paraguayas, reservando los primeros a una sección/capítulo de Estado del Arte y los segundos al Capítulo 3 (Metodología).
3. **Aprobación de las exclusiones explícitas (Sección 7):** confirmar la exclusión de historia general de IA, visión/LLMs genéricos, aprendizaje por refuerzo, redes de grafos espaciotemporales (salvo que exista un experimento propio con `GNN`) y deducciones extensas de `PINNs`.
4. **Aprobación del núcleo mínimo de fuentes rectoras para archivar en `/home/dbaez/biblioteca_tesis/inteligencia_artificial/`** antes de preparar la propuesta del Bloque `C1` (en primera instancia: `Wasserman 2004`, `Shumway & Stoffer 2017/2025`, `Hyndman & Athanasopoulos 2021`, `Hastie, Tibshirani & Friedman 2009`, `Wilks 2019`, `Gneiting & Raftery 2007`, `Gneiting 2011` y `Shmueli 2010` para la Sección 2.4).
5. **Confirmación de convenciones notacionales unificadas entre la parte atmosférica y la parte computacional:** reservar $Y_t$ para la observación escalar objetivo en tiempo discreto $t$ (evitando confundirla con el desplazamiento lagrangiano $Y_i(t)$ del Bloque 6 o con el campo continuo $\rho_f(\mathbf x, t)$), $\mathbf X_t$ para covariables observadas, $\mathcal I_t$ para la filtración/conjunto de información disponible en $t$ y $\mathcal R$ para el funcional de riesgo estadístico (distinguiéndolo del tensor de Reynolds $\mathcal R_{ij}$ del Bloque 4 mediante tipografía o subíndice explícito, p. ej. $\mathcal R_L(f)$).

---

## 11. Propuesta de procedimiento de investigación y validación independiente

Para mantener en las Secciones `2.4–2.6` exactamente el mismo estándar de rigor matemático, trazabilidad bibliográfica y control editorial alcanzado en las Secciones `2.1–2.3`, se propone el siguiente protocolo en cinco fases por bloque:

1. **Fase 0 — Alineación de alcance y archivo verificable del lote bibliográfico:**
   - Una vez que Codex concluya y se consolide el Bloque 7 atmosférico (y se sincronicen los repositorios conforme a `AGENTS.md`), el investigador resuelve las cinco preguntas de la Sección 10.1, valida junto con la revisión independiente de Codex esta arquitectura general, y se archivan en `/home/dbaez/biblioteca_tesis/inteligencia_artificial/` únicamente las fuentes rectoras y artículos seminales aprobados para la sección inmediata, registrando su procedencia, tamaño y `SHA-256` en `FUENTES_IA.md`.
2. **Fase 1 — Propuesta conceptual y matemática localizada por bloque (`notas/propuesta_bloque_C1_...md`):**
   - Antes de escribir una sola línea en `capitulos/02_marco_teorico.tex`, el agente redactor inspecciona directamente los ejemplares locales archivados (texto + cotejo visual a `200 dpi` de las páginas exactas) y presenta la ficha del bloque con: definiciones y ecuaciones numeradas propuestas, demostraciones completas de las identidades propias, localizadores exactos (edición, capítulo, sección, página impresa y página PDF), erratas o convenciones ambiguas detectadas en las fuentes, contraejemplos ilustrativos y diseño reproducible en Python de cualquier figura estrictamente necesaria.
3. **Fase 2 — Auditoría científica independiente cruzada (Carbon $\leftrightarrow$ Codex):**
   - El otro agente audita de manera independiente todas las deducciones algebraicas, comprueba numéricamente en Python los ejemplos o contraejemplos (p. ej., pérdida de grados de libertad efectivos bajo `AR(1)`, optimalidad cuantílica, fuga de información en normalización o `MA(h-1)` de errores multihorizonte, saturación de varianza en atención sin $1/\sqrt{d_k}$, desigualdad de evaluación truncada de `Lerch et al.`), coteja visualmente las páginas citadas y verifica que no se introduzcan símbolos en conflicto con `ecs. (2.1)–(2.115+)` ni se anticipen resultados experimentales.
4. **Fase 3 — Revisión crítica del investigador y autorización de redacción:**
   - El autor revisa las páginas prioritarias de las fuentes y aprueba la arquitectura, ecuaciones y figuras candidatas del bloque antes de tocar `capitulos/02_marco_teorico.tex` ni `bibliografia/referencias.bib`.
5. **Fase 4 — Redacción en prosa continua, verificación de compilación/integridad y consolidación atómica:**
   - Redacción sobria y directa en español académico (`AGENTS.md`), verificación byte a byte de todo el prefijo previamente aprobado de `capitulos/02_marco_teorico.tex`, compilación limpia `XeLaTeX + Biber`, inspección visual página por página del PDF maquetado, registro de decisiones en `ESTADO_TESIS.md` y commit descriptivo en `main`.
