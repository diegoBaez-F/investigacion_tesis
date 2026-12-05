# C1 · Unidad 01 — Del registro observacional a la representación estocástica

**Estado.** Investigación científica para revisión. Se toma como base el manuscrito consolidado en 7ac98756e9775573120bcac75fe9dafeb9acb660 y el programa comparativo aceptado provisionalmente. Las fórmulas que se introducen aquí son fichas de trabajo. Los parámetros de adquisición, agregación, instrumentación y disponibilidad de las series de la tesis siguen abiertos. [Programa comparativo](/home/dbaez/investigacion_tesis/IA/C1/CODEX/REVISION_COMPARATIVA_C1.md) · [Fuente LaTeX del manuscrito](/home/dbaez/tesis_maestria/capitulos/02_marco_teorico.tex)

La unidad establece una cadena de objetos: **campo ambiental → magnitud seleccionada y respuesta instrumental → lectura → registro procesado → variable aleatoria e historia de registros**. La información efectivamente disponible se define con una cronología propia. Los términos «bibliográfico», «manuscrito», «deducción» e «interpretación» que se usan en las fichas indican de dónde proviene cada afirmación. «PDF» designa la página física, contada desde 1.

## C1-U01-01 · Magnitud física, magnitud instrumental, lectura y registro

**Pregunta.** ¿Qué representa el número designado como PM₂,₅ para un receptor y un intervalo?

**Resultado y definiciones.** La concentración física de interés corresponde a un campo de masa por volumen de aire, con una referencia de volumen, una condición del aerosol y una definición granulométrica especificadas. En el receptor \(\mathbf x_0\), la fracción ideal se obtiene mediante el corte adoptado en 2.2. La concentración seleccionada \(\rho_{\mathrm{PM}_{2,5}}^{\mathrm{sel}}\) pondera la distribución de masa según la penetración del selector. La **magnitud instrumental** es aquello a lo que responde el sistema de medida bajo un procedimiento concreto, como la masa recogida o la variación de una señal asociada a ella. La **lectura** es el valor efectivamente adquirido de esa señal o el valor ya convertido que entrega el equipo. El **registro procesado** es el valor publicado o archivado para un intervalo, con su referencia, marca y estado de calidad. Un equipo puede integrar varias etapas internamente. En ese caso solo serán observables las salidas que conserve.

**Manuscrito y fuente bibliográfica.** La ec. (2.26) de 2.2, p. **33 / PDF 34**, define la concentración seleccionada mediante la distribución de masa. Las pp. **35–36 / PDF 36–37**, ec. (2.31) y Fig. 2.7, distinguen el corte ideal de la penetración gradual. Las pp. **39–42 / PDF 40–43**, ecs. (2.34)–(2.41), muestran qué se mide con gravimetría, atenuación beta y TEOM, y cómo se obtiene una concentración. Vallero, *Fundamentals of Air Pollution*, 4.ª ed., 2008, cap. 16, §III, pp. **463–464 / PDF 488–489**, y cap. 17, §II, pp. **488–489 / PDF 513–514**, respalda la distinción física entre muestreo, clasificación y respuesta de cuantificación. [Manuscrito, selección](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Tesis_PDF034.png) · [Manuscrito, conversión instrumental](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Tesis_PDF042.png) · [Vallero, gravimetría](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Vallero2008_PDF513.png)

**Deducción y casos límite.** Si \(n_M(D,\mathbf x_0,s)\) es la distribución de masa de (2.26), con \(D=D_{\mathrm{ca}}\), la diferencia entre la concentración seleccionada y la ideal es

\[
\int_0^\infty
  [\eta(D)-\mathbf 1_{\{D\le D_c\}}]\,
  n_M(D,\mathbf x_0,s)\,\mathrm dD.
\]

La expresión exige comparar el mismo estado del aerosol y la misma referencia de volumen. Los pesos carecen de dimensión y la integral es masa por volumen. La diferencia puede tener ambos signos. Para dos bandas con contenidos 10 y 20 en la misma unidad de concentración, por debajo y por encima del corte, la selección ideal da 10. Las penetraciones \((0{,}8,0{,}2)\) dan 12 y \((0{,}5,0{,}1)\) dan 7. Esos números controlan el signo y carecen de interpretación instrumental particular. Incluso con \(\eta\) conocida, un escalar ideal generalmente resulta insuficiente para recuperar la respuesta a una distribución granulométrica. [Control exacto](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/resultado_comprobaciones.txt)

**Interpretación y validación.** La concentración física es no negativa. El soporte de una salida corregida o una señal convertida debe deducirse de su procesamiento. La p. **42 / PDF 43** del manuscrito recoge posibles lecturas TEOM negativas en circunstancias específicas, sin atribuirlas a las estaciones de la tesis. Para validar la conexión con PM₂,₅ se requiere identificar el entregable efectivo del equipo, la referencia de volumen, el tratamiento del agua y de semivolátiles, el soporte espacial de la medida y los indicadores que acompañan al registro. El nombre de la columna de datos solo identifica la magnitud nominal.

## C1-U01-02 · Operador físico de observación y procesamiento

**Pregunta.** ¿Qué aplicaciones permiten pasar del estado físico al dato sin imponer un modelo instrumental universal?

**Resultado e hipótesis.** Sea \(I_k\) el intervalo nominal del registro \(k\). Denótese por \(S\) la trayectoria del estado físico pertinente y por \(U\) la trayectoria de configuración, estado del dispositivo y otras entradas necesarias para describir la medida y el procesamiento. En una representación determinista dadas estas entradas, \(\mathbf R_k=\mathsf H_k(S,U)\) reúne las lecturas necesarias y \(Y_{k,v}=\mathsf P_{k,v}(\mathbf R_k,U)\) designa el registro de versión \(v\). Si el procesamiento usa lecturas de otros intervalos o metadatos adicionales, estos deben quedar en el argumento correspondiente. Las aplicaciones \(\mathsf H_k\) y \(\mathsf P_{k,v}\) son una descomposición funcional propia. El soporte efectivo de \(\mathsf H_k\) puede abarcar más que \(I_k\) si la respuesta instrumental tiene memoria. El modelo general admite aspiración, selección, respuesta, calibración, cuantificación y procesamiento con unidades distintas en cada etapa. Una suma de concentración y error aditivo solo corresponde a una simplificación con ambos términos definidos en la misma escala.

**Manuscrito y fuente bibliográfica.** La gravimetría de 2.2, pp. **39–40 / PDF 40–41**, ecs. (2.34)–(2.37), da un caso con masa y volumen medidos. Las ecs. (2.38)–(2.41), pp. **40–41 / PDF 41–42**, aportan contraejemplos a una relación lineal universal entre lectura bruta y masa. En Vallero, cap. 17, §II, pp. **488–489 / PDF 513–514**, se distinguen gravimetría, movilidad y dispersión óptica. Los ejemplos bibliográficos describen procedimientos de cuantificación. La composición de aplicaciones y su separación de la publicación son reconstrucciones de esta unidad. [Manuscrito, ecuaciones de gravimetría](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Tesis_PDF040.png) · [Vallero, distintas respuestas](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Vallero2008_PDF514.png)

**Reconstrucción matemática.** Para el caso gravimétrico idealizado ya consolidado, sea \(c(s)=\rho_{\mathrm{PM}_{2,5}}^{\mathrm{sel}}(\mathbf x_0,s)\) y \(q_a(s)\geq 0\) el caudal expresado en la referencia de volumen coherente con \(c\). Con muestra representativa, selección caracterizada, captación íntegra, masa de interés conservada durante el procedimiento y cuantificación válida, se recupera

\[
 V_{a,k}=\int_{I_k}q_a(s)\,\mathrm ds\in(0,\infty),
 \qquad
 \widehat\rho_{\mathrm{grav},k}
 =\int_{I_k} w_k(s)c(s)\,\mathrm ds,\qquad
 w_k(s)=\frac{q_a(s)}{V_{a,k}},\quad \int_{I_k}w_k(s)\,\mathrm ds=1 .
\]

El numerador original \(\int_{I_k}q_a c\,\mathrm ds\) es masa, \(w_k\) tiene dimensión de tiempo inverso y el resultado es concentración. Para \(q_a=q_0>0\) constante, \(w_k=1/|I_k|\), con lo que se recupera el promedio temporal de la concentración seleccionada. Si \(q_a\) varía y también afecta la selección, \(c\) debe responder al selector en cada condición. La aplicación es lineal en la trayectoria de \(c\) a pesos fijos. Su dependencia conjunta de concentración y caudal incluye un cociente. Dos tramos de igual duración con concentraciones 10 y 30 y caudales relativos 1 y 3 dan 25 por masa/volumen y 20 por media temporal. El esquema también muestra la pérdida de información: \((0,40)\) y \((20,20)\) dan la misma media uniforme. [Comprobaciones exactas](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/resultado_comprobaciones.txt)

**Interpretación y validación.** \(\mathsf H_k\) describe la producción de la lectura, \(\mathsf P_{k,v}\) su transformación y la disponibilidad depende de cuándo ese producto llega al usuario. El condicionamiento opera sobre una variable o ley respecto de información especificada y pertenece a otro nivel del modelo. Revisar que el ejemplo ponderado conserva todas las hipótesis de (2.34)–(2.37), que la notación no lo presenta como un modelo de cualquier sensor y que las correcciones de una versión tienen soporte temporal documentado.

## C1-U01-03 · Escalas de adquisición, agregación, registro y marca

**Pregunta.** ¿Qué tiempo identifica físicamente una observación y qué significan las separaciones entre sus fechas?

**Resultado y definiciones.** Para las adquisiciones elementales se distinguen el instante de lectura \(s_j\), la separación \(s_{j+1}-s_j\) y, cuando exista, el intervalo efectivo que contribuye a esa lectura. Una cadencia \(1/\delta t\) corresponde a separaciones regulares \(\delta t\). Para el registro \(k\) se distinguen \(I_k=[a_k,b_k)\), duración nominal de agregación \(\Delta_k=b_k-a_k>0\), marca temporal \(t_k\) y, para etiquetas sucesivas y ordenadas, separación \(\Delta_{\mathrm r,k}=t_{k+1}-t_k\). A esas magnitudes puede añadirse la cobertura válida, que depende de los datos incluidos en el intervalo. La marca puede representar el comienzo, el centro o el final, según convención. Si un registro se identifica por un punto, hay que indicar de qué intervalo o respuesta procede. El instante de disponibilidad \(A_{k,v}\) se asigna por versión y usuario o sistema de interés, según la ficha 07.

**Manuscrito y fuente bibliográfica.** La distinción entre cadencia, promediado y separación y el caso de bloques alineados figuran en 2.1, pp. **11–12 / PDF 12–13**, ecs. (2.6)–(2.8). Vallero, cap. 8, §I, pp. **268–269 / PDF 293–294**, Fig. 8.3, distingue respuesta temporal, interrogación discreta e integración de la medida. Shumway–Stoffer, *Time Series Analysis and Its Applications*, 3.ª ed., 2011, §1.3, pp. **11–12 / PDF 24–25**, motiva la representación discreta y muestra, en (1.1), un filtro centrado con un término posterior al tiempo de referencia. Es un ejemplo de suavizado, con un objetivo distinto de documentar cuándo se puede emitir el agregado. [Manuscrito, promediado temporal](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Tesis_PDF013.png) · [Vallero, Fig. 8.3](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Vallero2008_PDF294.png) · [Shumway–Stoffer, ec. (1.1)](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Shumway2011_PDF025.png)

**Deducción y controles.** Con ventanas de duración fija que avanzan regularmente y una misma convención de etiquetado, la comparación de \(\Delta\) y \(\Delta_{\mathrm r}\) distingue ventanas contiguas, solapadas o separadas. Para duraciones variables el criterio es la intersección o separación de los intervalos efectivos y las marcas deben cotejarse con sus bordes. Si los subintervalos \(J_j\) son disjuntos salvo extremos y cubren \(I_k\), la aditividad de la integral da

\[
 \overline c_{I_k}=\sum_j \frac{|J_j|}{|I_k|}\,\overline c_{J_j}.
\]

El promedio aritmético de agregados es exacto en el caso de igual duración de (2.7). Para tramos de duración 1 y 2 y concentraciones medias 10 y 30 se obtiene \(70/3\). Para promedios gravimétricos coherentes se usarían volúmenes acumulados como pesos. Una media de valores puntuales regulares es una cuadratura: en un intervalo \([0,1]\), \(c(s)=s^2\) tiene integral media \(1/3\) y la media de las muestras de los extremos es \(1/2\). Cobertura incompleta o intervalos irregulares requieren una definición del estimando. La media sobre los periodos válidos y la media del intervalo nominal pueden diferir.

**Precisión de regularidad y validación.** La notación \(\min_t,\max_t\) de (2.8) es aplicable si esos extremos se alcanzan, por ejemplo para una trayectoria continua en un intervalo compacto. Con integrabilidad sola, las cotas naturales del promedio continuo son \(\operatorname{ess\,inf}\) y \(\operatorname{ess\,sup}\) respecto del tiempo, eventualmente extendidas. Es una precisión para la generalización de C1. Validar de manera independiente qué instante etiqueta cada producto, cómo se tratan extremos y huecos y qué combinación de ventanas y pesos se aplicaría al comparar dos fuentes. Los ejemplos no fijan una frecuencia de la tesis.

## C1-U01-04 · Variable aleatoria, proceso y realización

**Pregunta.** ¿Cómo se pasa del dato de una estación a un modelo probabilístico?

**Resultado e hipótesis.** Sea \((\Omega_{\mathrm{prob}},\mathscr F,\mathbb P)\) un espacio de probabilidad. \(\Omega_{\mathrm{prob}}\) denota el espacio muestral, separado del dominio espacial \(\Omega(t)\) de los balances atmosféricos. Con procedimiento, canal y versión definidos de manera explícita, \(Y_k\) es una aplicación medible a su espacio de valores. El proceso es la familia \((Y_k)_{k\in\mathcal K}\) definida sobre el mismo espacio. Para un \(\omega\) fijo, el registro modelado es \(y_k=Y_k(\omega)\), y el archivo disponible es normalmente solo un segmento o una selección de esa trayectoria. La discretización del índice carece de implicaciones por sí sola sobre si los valores tienen densidad, si las fechas forman una cuadrícula regular o si las lecturas son independientes.

**Cotejo bibliográfico.** Shumway–Stoffer, §§1.2–1.3, pp. **3–4 y 11–12 / PDF 16–17 y 24–25**, pasa de los ejemplos de datos a la familia de variables y su realización, aunque utiliza la misma notación para ambas. Brockwell–Davis, *Introduction to Time Series and Forecasting*, 3.ª ed., 2016, §1.3, pp. **6–7 / PDF 21–22**, def. 1.3.1 y texto de p. 6, distingue realización y modelo, y presenta la especificación conjunta. Grimmett–Stirzaker, *Probability and Random Processes*, 3.ª ed., 2001, §8.1, p. **360 / PDF 371**, separa explícitamente los índices, el espacio de valores y los dos planos, leyes y trayectorias. [Shumway–Stoffer, p. 11](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Shumway2011_PDF024.png) · [Brockwell–Davis, definición 1.3.1](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Brockwell2016_PDF021.png) · [Grimmett–Stirzaker, §8.1](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Grimmett2001_PDF371.png)

**Formalización propia y límites.** Si \(S,U\) son elementos aleatorios y las aplicaciones de la ficha 02 son medibles para las σ-álgebras elegidas, la composición produce \(Y_{k,v}\). Su ley es la imagen de \(\mathbb P\) por esa aplicación. Para el ejemplo integral basta especificar conjuntamente \((s,\omega)\mapsto c(s,\omega),q_a(s,\omega)\) medibles, con integrales finitas y denominador positivo casi seguramente. Así las integrales y su cociente definen un registro medible en las realizaciones válidas. Si puede fallar la validez, se debe definir la salida en esos casos, por ejemplo incorporando un estado de dato ausente, en vez de convertir la ausencia en concentración cero. Esta construcción tampoco identifica la ley a partir de una sola trayectoria, ni hace de la interpolación de un gráfico una recuperación del campo continuo.

**Relación con PM₂,₅ y validación.** El corte de C1 será el producto elegido como blanco, con versiones y marcas explícitas cuando se conozcan. Para validar, comprobar qué parte de la incertidumbre pertenece al estado físico y qué parte se introduce al construir la observación. Revisar la medibilidad en el caso de medición integrada y la coherencia de usar \(Y_k\) para la variable y \(y_k\) para su valor.

## C1-U01-05 · Leyes finito-dimensionales y consistencia

**Pregunta.** ¿Qué distribuciones especifica el proceso y qué exige su compatibilidad?

**Resultado y definiciones.** Para índices distintos \(i_1,\ldots,i_m\), la ley \(\mu_{i_1,\ldots,i_m}\) es la distribución conjunta de \((Y_{i_1},\ldots,Y_{i_m})\) en el espacio producto con su σ-álgebra producto. Si \(J\) es una sublista de \(I\) y \(\pi_{I\to J}\) extrae las coordenadas en el orden de \(J\), la consistencia equivale a

\[
 \mu_J(B)=\mu_I\bigl(\pi_{I\to J}^{-1}(B)\bigr)
\]

para todo conjunto medible \(B\) del espacio de la sublista. Los cambios de orden exigen aplicar la correspondiente permutación a los argumentos. La ley de pares no se puede sustituir por el producto de marginales sin hipótesis de independencia.

**Bibliografía y deducción.** Brockwell–Davis, §1.3, p. **6 / PDF 21**, describe la especificación por leyes de prefijos en una secuencia real. Grimmett–Stirzaker, §8.1, p. **360 / PDF 371**, usa conjuntos finitos arbitrarios de índices. Para un proceso ya definido, la igualdad de consistencia es una deducción directa: el vector menor es la proyección del mayor en cada resultado y ambos definen el mismo evento al tomar preimagen. Para construir un proceso real numerable desde leyes dadas, Durrett, *Probability: Theory and Examples*, 5.ª ed., versión de autor del 11-01-2019, ap. A.3, teorema A.3.1, p. **464 / PDF 472**, establece la extensión y la unicidad en la σ-álgebra producto para prefijos compatibles. Los vectores euclídeos de dimensión fija se pueden tratar por bloques de coordenadas reales numerables. La demostración de existencia y la extensión a espacios de trayectorias con requisitos de regularidad quedan fuera de esta unidad. [Brockwell–Davis, leyes de prefijos](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Brockwell2016_PDF021.png) · [Grimmett–Stirzaker, leyes finito-dimensionales](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Grimmett2001_PDF371.png) · [Durrett, teorema A.3.1](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Durrett2019_PDF472.png)

**Controles y límites.** Dos binarias marginalmente equiprobables pueden ser independientes o idénticas y tienen probabilidades conjuntas distintas. Incluso una colección de leyes por parejas compatible en las marginales simples puede fallar a escala de tres tiempos: si tres binarias fueran distintas dos a dos con probabilidad uno, no habría una configuración posible. La prueba usa solo la intersección de tres eventos de probabilidad uno y se verificó por enumeración. Las leyes finito-dimensionales determinan la ley en la σ-álgebra generada por cilindros. Cualquier afirmación sobre funcionales de trayectoria requiere que estén en el espacio medible correspondiente. [Controles de compatibilidad](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/resultado_comprobaciones.txt)

**Relación con PM₂,₅ y validación.** Conocer las leyes de contaminante y forzantes por separado no fija la ley de sus historias conjuntas. Validar que la consistencia se establece sobre toda sublista y su orden, distinguirla de un ajuste separado de marginales y comprobar el alcance exacto del teorema de extensión antes de citarlo. La unidad solo necesita el enunciado para distinguir la existencia de una ley coherente de su identificación con datos.

## C1-U01-06 · Observaciones escalares, vectoriales y alineación

**Pregunta.** ¿Cuándo tiene sentido agrupar la concentración y las covariables en un vector?

**Resultado, hipótesis y deducción.** Para un blanco escalar se puede escribir \(Y_k\). Con \(d\) canales definidos se puede formar \(\mathbf Z_k=(Y_k,X_k^{(1)},\ldots,X_k^{(d)})\) en el producto de sus espacios de valores y con cada componente medible. El subíndice común identifica una regla de asociación. Para cada componente deben mantenerse el significado físico, unidad, soporte temporal o espacial y origen. Por ejemplo, una concentración integrada y un viento válido en un instante pueden situarse en una misma fila mediante una regla explícita. El viento sigue representando su propio soporte. Si los canales llegan con distinta cadencia, se puede conservar una familia de series con índices propios hasta definir el emparejamiento. Si se adopta una cuadrícula, un registro ausente puede representarse con un valor distinguido o con una máscara, y un dato ausente no pasa a ser una observación numérica por compartir la fila.

**Fuentes e interpretación.** Grimmett–Stirzaker, §8.1, p. **360 / PDF 371**, define separadamente índice y estado. Brockwell–Davis, §1.3, p. **6 / PDF 21**, muestra vectores que apilan tiempos de una sola variable. Shumway–Stoffer, §1.2, pp. **3–4 / PDF 16–17**, introduce datos registrados en distintos contextos y escalas temporales. Ninguno de esos pasajes prescribe cómo alinear varias fuentes físicas. La construcción vectorial anterior resulta de agrupar aplicaciones medibles y debe distinguir dos operaciones: reunir canales de una fila y reunir filas de varios tiempos en una ley finito-dimensional. Una fila conjunta tampoco implica que el vector sea enteramente accesible en el momento que figura como marca. [Grimmett–Stirzaker, índice y valores](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Grimmett2001_PDF371.png) · [Brockwell–Davis, vectores de tiempos](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Brockwell2016_PDF021.png) · [Manuscrito, comparabilidad de registros](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Tesis_PDF043.png)

**Relación con PM₂,₅ y validación.** Puede adoptarse un blanco escalar por receptor y covariables genéricas sin decidir una red multisitio ni un conjunto de predictores. La elección posterior de índices, agregación, faltantes y referencia espacial requiere metadatos reales. Validar que la covariable conserve su validez y soporte a lo largo del emparejamiento. Separar la construcción de la observación, la alineación y la verificación de disponibilidad.

## C1-U01-07 · Historia observacional, filtración natural y disponibilidad

**Pregunta.** ¿Qué σ-álgebra genera una historia y cuándo puede interpretarse como información disponible?

**Resultado bibliográfico y definiciones.** Williams, *Probability with Martingales*, 1991, reimpresión de 2010, §§10.1–10.2, p. **93 / PDF 107**, define una filtración como una familia creciente de sub-σ-álgebras y presenta el proceso adaptado y la filtración natural. Para una secuencia fijada de registros \(\mathbf Z_0,\ldots,\mathbf Z_k\),

\[
 \mathscr H_k=\sigma(\mathbf Z_0,\ldots,\mathbf Z_k)
    =\sigma\bigl(\{\mathbf Z_j\in B\}:0\le j\le k,\ B\text{ medible}\bigr),
 \qquad \mathscr H_k\subseteq\mathscr H_{k+1}\subseteq\mathscr F .
\]

Es la menor σ-álgebra que hace medibles esas observaciones. El crecimiento sigue por inclusión de generadores. Para una historia finita euclídea, una variable real medible respecto de esa historia puede escribirse como función boreliana del vector de historia, en los términos ilustrados por Williams. Si la σ-álgebra se completa con nulos, la factorización se expresa para una versión casi segura. La fórmula toma como argumento la historia que se eligió realmente. Un conjunto de datos final, un subconjunto deslizante y todas las observaciones disponibles son elecciones diferentes. [Williams, §§10.1–10.2](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Williams1991_PDF107.png)

**Deducción de disponibilidad.** Si \(Y_k\) refiere a un intervalo de validez \(I_k\) y \(A_{k,v}\) es el momento de acceso efectivo a su versión \(v\), la marca \(t_k\) y \(A_{k,v}\) pueden diferir. En un ejemplo mínimo, supóngase que los avisos de llegada son conocidos y que, tras publicarse, el sistema conserva los valores y sus tiempos de acceso. Para un registro real \(Y\) con llegada \(A\), el mensaje al tiempo \(u\) puede representarse por \((M_u,M_uY)\), con \(M_u=\mathbf 1_{\{A\le u\}}\). El primer componente distingue ausencia de un cero informado. La historia de todos los mensajes hasta \(u\) genera una σ-álgebra creciente. Guardar solo la última fotografía puede hacer que se pierda la hora de llegada o una versión anterior. La historia operativa puede incluir otras fuentes y puede omitir registros de un archivo final aún no disponibles. En general no hay una inclusión automática en ningún sentido entre ambas historias tomadas al mismo tiempo nominal.

**Caso idealizado y límite de la unidad.** Un promedio de PM₂,₅ corresponde a \([0,2)\), se etiqueta a 2 y se entrega a 4, en unidades temporales arbitrarias. Una covariable se entrega a 2. Con dos concentraciones posibles y dos valores de covariable que no distinguen por sí solos la concentración, el evento \(\{Y=10\}\) pertenece a la historia de PM₂,₅ alineada por validez en 2. El evento aún no es medible respecto de los mensajes accesibles en 2 y sí lo es al llegar el registro en 4. Se verificó por particiones en un espacio muestral de cuatro resultados. Para una revisión posterior del registro, el argumento se repite por versión. Esta construcción solo muestra el significado de disponibilidad. C2 se ocupará de cómo documentarla y utilizarla al emitir un pronóstico. [Comprobación de historias](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/resultado_comprobaciones.txt)

**Relación con PM₂,₅ y validación.** El operador físico responde al estado y el procesamiento produce un registro. La filtración especifica qué eventos se distinguen con la historia elegida. El condicionamiento estadístico, cuando se introduzca, actúa respecto de esa información. Verificar la inclusión \(\mathscr H_k\subseteq\mathscr H_{k+1}\), la composición del vector que genera cada historia y la distinción entre validez, adquisición, procesamiento, publicación y acceso efectivo. Las latencias, identificadores de versión y políticas de captura o revisión de las fuentes de la tesis siguen pendientes de documentación.

## Evidencias y reproducción

Se inspeccionaron visualmente 25 páginas renderizadas, limitadas a los pasajes que sustentan las fichas. Se cotejaron nueve extractos o imágenes de Carbon con los PDF locales. En siete páginas textuales hubo identidad al ignorar blancos. Las imágenes de Williams, PDF 107, y Grimmett–Stirzaker, PDF 371, fueron idénticas byte a byte a los renderizados de Carbon generados a 150 dpi. Poppler 22.02.0 se usó para ambos tipos de cotejo. El manifiesto registra la ruta, la página física y los SHA-256 del ejemplar y de cada imagen. [Manifiesto](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/manifest_cotejo.tsv) · [Registro de herramientas](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/registro_herramientas.txt)

Los ejemplos de selección, pesos, compatibilidad marginal y disponibilidad son sintéticos. El control utiliza aritmética exacta y enumeración finita. Para reproducirlos y regenerar las evidencias desde el directorio de trabajo:

~~~bash
cd /home/dbaez/investigacion_tesis/IA/C1/CODEX
python3 unidad01/reproducir_cotejo.py
python3 unidad01/comprobar_afirmaciones.py
~~~

[Script de cotejo](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/reproducir_cotejo.py) · [Script de controles matemáticos](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/comprobar_afirmaciones.py) · [Resultados registrados](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/resultado_comprobaciones.txt)

## Validación independiente prioritaria

| Ficha | Afirmación que conviene comprobar y localizador mínimo |
|---|---|
| **C1-U01-01** | Diferencia entre corte ideal, selector, señal, concentración que se infiere y registro. Manuscrito, 2.2, p. **33 / PDF 34**, (2.26), pp. **35–36 / PDF 36–37** y p. **42 / PDF 43**. Vallero, cap. 16 §III, p. **464 / PDF 489**, y cap. 17 §II, pp. **488–489 / PDF 513–514**. Comprobar los signos posibles de la diferencia y la referencia de volumen. |
| **C1-U01-02** | Composición física–procesamiento y reducción gravimétrica, con pesos y unidades. Manuscrito, pp. **39–41 / PDF 40–42**, (2.34)–(2.41), en especial (2.36)–(2.37). Comprobar cuándo son lineales las aplicaciones y cuándo la ponderación uniforme es justificable. |
| **C1-U01-03** | Separación de adquisición, duración, marca y separación de registros, y alcance de la agregación exacta y de (2.8). Manuscrito, pp. **11–12 / PDF 12–13**, (2.6)–(2.8). Vallero, cap. 8 §I, pp. **268–269 / PDF 293–294**, Fig. 8.3. Shumway–Stoffer, §1.3, p. **12 / PDF 25**, (1.1), para el caso centrado. |
| **C1-U01-04** | Distinción entre proceso, ley y valor, con medibilidad de las integrales cuando se introduzcan como variables aleatorias. Shumway–Stoffer, §1.3, p. **11 / PDF 24**. Brockwell–Davis, §1.3, p. **6 / PDF 21**, def. 1.3.1. Grimmett–Stirzaker, §8.1, p. **360 / PDF 371**. |
| **C1-U01-05** | Consistencia por proyección y permutación, diferencia entre leyes marginales y conjuntas, y alcance de la extensión numerable. Brockwell–Davis, p. **6 / PDF 21**. Grimmett–Stirzaker, p. **360 / PDF 371**. Durrett, ap. A.3, p. **464 / PDF 472**, teorema A.3.1. |
| **C1-U01-06** | Diferencia entre apilar canales y apilar tiempos, y coherencia de soportes antes de formar una fila. Grimmett–Stirzaker, p. **360 / PDF 371**. Brockwell–Davis, p. **6 / PDF 21**. Manuscrito, p. **42 / PDF 43**, para la comparabilidad. La regla de alineación es una propuesta propia y requiere documentación de datos. |
| **C1-U01-07** | Filtración natural y versión operacional de una historia. Williams, §§10.1–10.2, p. **93 / PDF 107**. Usar el control discreto de llegada a tiempos 2 y 4 para separar fecha válida y acceso. Verificar que la expresión de filtración se refiera a una historia acumulada. |

El primer resultado que requiere dictamen del investigador es la definición del objeto observado que se conservará como hilo conductor de C1. La validación de la unidad puede usar una observación escalar de PM₂,₅ con configuración y duración simbólicas. Identificar el protocolo real será necesario para aplicar el modelo a datos, y la prueba general de extensión o la formalización operativa completa solo se incorporarán si la pregunta científica posterior las exige.
