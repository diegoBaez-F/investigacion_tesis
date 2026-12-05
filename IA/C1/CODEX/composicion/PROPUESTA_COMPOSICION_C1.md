# C1 · Propuesta de composición del manuscrito

## Estado de la investigación · 4 de diciembre de 2026

El investigador aprobó U01–U04 y sus adendas, la confrontación Codex–Carbon, la adenda de consolidación y la matriz de estado de validación. Se incorpora CE27 al registro científico vigente por remisión a la adenda y se cierran D06, D07, D13 y D18 con las precisiones aceptadas. Los documentos de origen conservan su condición de versiones históricas. La revisión de Carbon fue focalizada y enumeró once afirmaciones originales en sus alcances formales, con grados distintos de comprobación. El límite general sin ergodicidad, la salvedad de uniformidad y las rectificaciones y comprobaciones adicionales corresponden a Codex. El investigador aprobó el cierre científico con ese alcance y sin exigir evaluación independiente de las 60 afirmaciones ni una nueva intervención de Carbon.

Este encabezado registra el cambio de estado de la investigación. Lo que sigue propone **selección y composición editorial** para aprobación. La matriz separa este cierre de la futura aprobación del manuscrito, y distingue el destino de una afirmación del destino de su demostración. Los localizadores I-A a IV-D son referencias de planificación y no fijan numeración de ecuaciones. [Matriz de selección](MATRIZ_SELECCION_EDITORIAL_C1.tsv) · [Confrontación aprobada](../confrontacion/CONFRONTACION_CODEX_CARBON_C1.md) · [Rectificaciones vigentes y CE27](../confrontacion/ADENDA_CONSOLIDACION_C1.md) · [Cobertura efectiva de Carbon](../confrontacion/MATRIZ_ESTADO_VALIDACION_C1.tsv) · [Dictamen original](../../CARBON/validacion/DICTAMEN_INDEPENDIENTE_C1.md)

**Base de composición.** Manuscrito en HEAD **7ac98756e9775573120bcac75fe9dafeb9acb660**. Se aplican las rectificaciones posteriores sobre el registro original, con prioridad de la adenda de confrontación. El criterio de extremos esenciales de (2.8) está aprobado científicamente y su aplicación localizada sigue sujeta a autorización editorial. Las referencias nuevas que resulten seleccionadas se incorporarían al archivo bibliográfico al redactar. [Registro de discrepancias](../consolidacion/REGISTRO_DISCREPANCIAS_C1.md) · [Manuscrito §2.1–2.3](/home/dbaez/tesis_maestria/capitulos/02_marco_teorico.tex) · [Consolidación científica](../consolidacion/CONSOLIDACION_CIENTIFICA_C1.md) · [60 afirmaciones](../consolidacion/REGISTRO_AFIRMACIONES_C1.tsv) · [Selección preliminar de referencia](../consolidacion/PROPUESTA_SELECCION_MANUSCRITO_C1.md) · [Propuesta general de Carbon](../confrontacion/arquitectura/PROPUESTA_CARBON_FUNDAMENTOS_IA.md) · [Auditoría general de Codex, §6](../confrontacion/arquitectura/AUDITORIA_CODEX_FUNDAMENTOS_IA.md)

## Orden de exposición

Conservar las cuatro unidades conceptuales. I termina con el reloj de disponibilidad. II define primero el núcleo de dos tiempos, establece la hipótesis que reduce ese núcleo a un desfase y recién entonces introduce ACF y CCF. III separa la información de la clase de predictores antes de llegar al predictor afín. IV reúne las propiedades poblacionales de II y el condicionamiento de III para establecer qué estimadores pueden construirse desde una trayectoria.

En la apertura, partir de la última distinción de §2.3. Los mecanismos de transporte, mezcla y remoción motivan covariables, mientras que el receptor entrega un registro definido por el selector, el instrumento y la ventana. Remitir a §2.1–2.2 para escalas, penetración y métodos de medición. El desarrollo empieza con el registro procesado, su ley y su historial. La tarea horaria que enuncia la memoria se conserva como propósito. La ventana efectiva, procedencia y latencia de cada fuente se documentarán cuando corresponda al diseño experimental. Al cerrar C1 queda preparada la distinción entre fecha válida, origen de emisión del pronóstico e información disponible, junto a las cantidades condicionales que el bloque siguiente podrá convertir en objetivos predictivos. [Últimos dos párrafos de §2.3](/home/dbaez/tesis_maestria/capitulos/02_marco_teorico.tex)

## Convenciones para las cuatro unidades

| En §2.1–2.3 | En C1 y criterio de coexistencia |
|---|---|
| \(\rho_i(\mathbf x,t),\rho_f,\rho(t)\) denotan concentraciones físicas y \(\varrho_{\mathrm a}\) densidad del aire. | \(c(s)\) abrevia, solo cuando se usa el ejemplo gravimétrico, la concentración seleccionada a \(\mathbf x_0\) y tiempo físico \(s\). \(Y_{k,v}\) es la variable del registro procesado y \(y_{k,v}=Y_{k,v}(\omega)\) su observación. Con versión fijada se escribe \(Y_k\). Mantener unidades de concentración cuando el registro representa PM₂.₅. |
| \(\Omega(t)\) es dominio de control y \(\mathcal S\) es espacio de estados internos de partículas. \(\mathbf X(t)\) y \(Y_i(t)\) aparecen en dispersión lagrangiana. | \((\Omega_{\rm prob},\mathscr F,\mathbb P)\) es el espacio de probabilidad, \(\omega\) su resultado y \(E^{\mathbb N_0}\) o \(E^{\mathbb Z}\) el espacio canónico. Usar \((E,\mathcal E)\) para el espacio medible de valores. \(Y_k\) tiene índice discreto y refiere al registro, y \(\mathbf X\) sin argumento lagrangiano es un vector finito de predictores en III. Declarar ese cambio de ámbito en sus primeras apariciones. |
| \(t\) físico, \(\delta t\) paso elemental regular, \(\Delta t\) promediado y \(\Delta t_{\rm r}\) separación entre registros. \(h\) también significa altura o espesor. | \(k,n\) índices enteros, \(\ell\in\mathbb Z\) desfase y \(N\) tamaño muestral local. \(s,u\) tiempos físicos de adquisición y acceso, \(I_k=[a_k,b_k)\) la ventana nominal, \(t_k\) la marca; su duración es \(b_k-a_k\). Mantener \(\delta t\) para cadencia regular de base. En ventanas comparables con avance \(d\), \(\ell d\delta t\) es desfase temporal firmado y \(\lvert\ell\rvert d\delta t\) su separación. Evitar inferir duración física solo del índice en series irregulares. |
| \(\langle\rho\rangle_{\Delta t,k}\) media integral en §2.1, barras de medias de Reynolds y tildes de Favre en §2.3, \(\mathbb E\) del ensamble lagrangiano y \(\mathbb E_w\) ponderada por masa. | \(\mathbb E\) se conserva para esperanza bajo la ley declarada. \(\bar Y_N\) es promedio muestral, \(\mu=\mathbb E Y_n\) parámetro bajo estacionariedad y sombrero estimador. \(\nu_{q,k}\) es medida temporal de ponderación, distinta de \(\mathbb P\) sobre trayectorias. |
| Negrita para vectores físicos, \(C_{ij}(\tau)\) covarianza de velocidades, \(\boldsymbol\Sigma_{ij}\) covarianza de posiciones y \(\Gamma\) en símbolos termodinámicos. | \(\mathbf Z_n\) apila canales, con vectores columna; \(\Sigma_X\) para covarianza del regresor, \(K_Y(m,n)\) para núcleo escalar y \(\Gamma_{\mathbf Z}(\ell)\) para covarianza de desfase de la fila futura \(n+\ell\) y la columna \(n\). \(\gamma_Y\) covarianza escalar y \(r_Y\) correlación adimensional. En la figura existente \(\rho_W(k)\) equivale al \(r_W(\ell)\) de C1. |
| Operadores de selección, transporte y supervivencia de §2.2–2.3. | \(\mathsf H_k,\mathsf P_{k,v}\) son respuesta y procesamiento. \(\mathsf K_{\mathscr G}\) es núcleo de probabilidad, \(\Pi_{\mathscr L}\) proyección en un subespacio y \(S\) desplazamiento canónico. \(\mathscr H_k\) es historial acumulado, \(\mathscr G\) información condicionante y \(\mathscr G^{\mathrm{disp}}_u\) información accesible al corte \(u\). \(\mathscr I\) queda para la σ-álgebra invariante en IV. Así se evita confundirla con un símbolo de información de emisión en el bloque siguiente. |

En las fichas de ecuaciones, el origen se indica como **fuente**, **adaptación** o **reconstrucción**. Las páginas después de «PDF» se cuentan físicamente desde 1. Los símbolos redefinidos de modo local en los ejemplos, como \(A,\Theta\) y las innovaciones, no pasan a la notación general de C1.

## I · Representación probabilística del registro atmosférico

### I-A. Medición y agregación

**I-A.1 · Respuesta y procesamiento** — U01-01.a, U01-02.a, U01-03.a, U01-04.b. Reconstrucción organizativa.
\[
 \mathbf R_k=\mathsf H_k(\mathcal X,U),\qquad
 Y_{k,v}=\mathsf P_{k,v}(\mathbf R_k,U).
\]
\(\mathcal X\) representa el estado físico pertinente, \(U\) reúne configuración, metadatos y, cuando corresponda, el estado instrumental, \(\mathbf R_k\) contiene las lecturas efectivas y \(v\) la versión. Exigir que las entradas incluyan las lecturas de otros intervalos si el procesamiento las usa y que los mapas sean medibles en la representación aleatoria. Describir en un párrafo concentración física, respuesta, lectura y registro. En otro párrafo, separar cobertura, cadencia, agregación, validez y entrega. El soporte efectivo de la respuesta puede exceder \(I_k\). La ausencia o invalidez requiere una salida distinguida o una máscara; no convertirla automáticamente en cero.

**Base y uso.** Depende de (2.26), (2.31) y el contexto instrumental de (2.34)–(2.41), §2.2, pp. 33, 35–36 y 39–42 / PDF 34, 36–37 y 40–43. Para las escalas usar §2.1, pp. 11–12 / PDF 12–13 y Vallero, 4.ª ed., cap. 8 §I, pp. 268–269 / PDF 293–294, Fig. 8.3. Exposición conceptual sin reproducir las derivaciones físicas. Define los objetos de I-A.2, I-B.1 e I-C.1 y permite que después se establezcan procedencia y disponibilidad.

**I-A.2 · Promedio con caudal** — U01-02.b/c, U01-04.b y adenda U01 A01–A02. (2.36)–(2.37) son del manuscrito; la medida normalizada y la formulación de integrabilidad son la adaptación.
\[
 V_{a,k}=\int_{I_k}q_a(s)\,ds\in(0,\infty),\qquad
 \nu_{q,k}(ds)=q_a(s)\,ds/V_{a,k},\qquad
 \widehat\rho_{{\rm grav},k}=\int_{I_k}c(s)\,\nu_{q,k}(ds).
\]
\(q_a\ge0\) es caudal en la referencia de volumen aplicable a \(c\), y \(\int_{I_k}q_a|c|\,ds<\infty\). Con entradas aleatorias añadir medibilidad conjunta y finitud y positividad casi seguras en registros válidos. La captación y conservación de masa obedecen a los supuestos de §2.2. Caudal constante positivo recupera la ponderación temporal uniforme. Mostrar que la medida es de probabilidad y que la integral tiene unidades de concentración. Las cotas por \(\nu_{q,k}\) se mencionan en prosa; el caso uniforme de (2.8) se trata en la propuesta localizada al final. La existencia de una integral temporal por trayectoria no produce por sí sola un momento bajo \(\mathbb P\).

**Base y uso.** I-A.1, §2.2 pp. 39–40 / PDF 40–41, (2.34)–(2.37), y adenda U01 A01–A02. El ejemplo fija el paso de la observación a los momentos de II. La ley de ponderación utilizada con datos reales se determinará desde su protocolo.

### I-B. Ley de un registro y ley conjunta

**I-B.1 · Compatibilidad** — U01-04.a, U01-05.a/b, U01-06.a. Definición de ley y enunciado bibliográfico, con verificación breve de la proyección.
\[
 Y_k:(\Omega_{\rm prob},\mathscr F,\mathbb P)\to(E,\mathcal E),
 \qquad y_k=Y_k(\omega),\qquad
 \mu_J(B)=\mu_I\!\left(\pi_{I\to J}^{-1}(B)\right)
 \quad(J\subseteq I).
\]
\(I,J\) son colecciones finitas ordenadas de índices, \(\mu_I=\mathcal L((Y_i)_{i\in I})\), \(B\) es medible en el producto para \(J\) y \(\pi_{I\to J}\) mantiene el orden declarado. La igualdad se obtiene al aplicar la proyección al mismo vector. Mencionar coherencia al reordenar y distinguir apilar tiempos de apilar covariables en una fila. Con índices numerables y valores reales o euclídeos finitos, enunciar la extensión de leyes compatibles al producto y su unicidad en la σ-álgebra de cilindros. En el caso de un proceso dado, la ley de trayectorias ya se obtiene por imagen. Mencionar CE05 por la misma marginal binaria con dos leyes de pares distintas, sin desarrollar aquí la prueba de inexistencia de la triple ley.

**Base y uso.** I-A.1. Shumway–Stoffer, 3.ª ed., §§1.2–1.3, pp. 3–4 y 11–12 / PDF 16–17 y 24–25; Brockwell–Davis 2016, 3.ª ed., §1.3, pp. 6–7 / PDF 21–22, def. 1.3.1; Grimmett–Stirzaker, 3.ª ed., §8.1, p. 360 / PDF 371. Para extensión, Durrett, 5.ª ed., versión de autor 11-01-2019, §2.1, p. 53 / PDF 61, y ap. A.3, p. 464 / PDF 472, A.3.1. La prueba de extensión queda en respaldo. Esta ficha permite definir estacionariedad estricta en II-A.2 y la representación canónica en IV-A.1.

### I-C. Historia por validez y por acceso

**I-C.1 · Dos relojes** — U01-03.a, U01-06.a, U01-07.a/b y adenda U01 A04. Definición de filtración de fuente y construcción propia de mensajes.
\[
 \mathbf Z_k=(Y_k,X_{k,1},\ldots,X_{k,d})^\mathsf T,\qquad
 \mathscr H_k=\sigma(\mathbf Z_0,\ldots,\mathbf Z_k),\quad
 \mathscr H_k\subseteq\mathscr H_{k+1},\qquad
 M_{k,v}(u)=\mathbf1_{\{A_{k,v}\le u\}},\quad
 \big(M_{k,v}(u),M_{k,v}(u)Y_{k,v}\big).
\]
\(X_{k,j}\) es una covariable alineada por regla declarada; \(d\) es número de covariables en esta ficha. \(A_{k,v}\) es el tiempo de acceso efectivo. El mensaje aplica a una salida real y separa dato ausente de valor cero. Las σ-álgebras de mensajes acumulados y sus metadatos definen \(\mathscr G_u^{\rm disp}\) en el ejemplo. No se supone que esa información coincida con un historial retrospectivo construido por validez. Exigir medibilidad de reglas de alineación y de ajustes dependientes de datos y mantener procedencia y soporte por canal. La inclusión de \(\mathscr H_k\) se sigue al añadir generadores. Presentar CE06 con un corte entre marca y entrega; no convertir un reloj ilustrativo en una especificación del sistema de la tesis.

**Base y uso.** I-A.1, I-B.1. Williams, 1.ª ed., reimp. 2010, §§10.1–10.2, p. 93 / PDF 107. La adaptación de mensajes y el tratamiento de temporización pertenecen a U01-07 y adenda A04. Prepara \(\sigma(\mathbf X)\) en III y permite formular después el conjunto disponible al emitir. El procedimiento completo de selección e imputación pertenece a Metodología.

## II · Estructura estadística y dependencia temporal

### II-A. Momentos y estacionariedad

**II-A.1 · Núcleo de dos tiempos** — U02-01.a. Definición de fuente con demostración corta de la no negatividad.
\[
 \mu_n=\mathbb E Y_n,\qquad K_Y(m,n)=\mathbb E[(Y_m-\mu_m)(Y_n-\mu_n)],\qquad
 K_Y(n,n)=\operatorname{Var}(Y_n),\qquad
 \sum_{i,j}a_i a_jK_Y(n_i,n_j)
 =\operatorname{Var}\!\left(\sum_i a_iY_{n_i}\right)\ge0 .
\]
Para esperanza finita se usa \(Y_n\in L^1(\mathbb P)\) y para el núcleo completo \(Y_n\in L^2(\mathbb P)\) en cada tiempo. Para un par basta que el producto centrado sea integrable, y Cauchy–Schwarz garantiza esto con segundos momentos. \(a_i\in\mathbb R\). Diferenciar simetría de la matriz y signo de una entrada de covarianza. Unidades de \(K_Y\) son concentración al cuadrado cuando ambos registros miden PM₂.₅. Una expansión de la varianza basta para la prueba.

**Base y uso.** I-B.1. Shumway–Stoffer, §1.4, pp. 17–21 / PDF 30–34, (1.8)–(1.11), (1.14); Brockwell–Davis 2016, §2.1, p. 41 / PDF 55. Sostiene la semidefinición de II-B y de la matriz de III-D.1.

**II-A.2 · Qué se mantiene al desplazar** — U02-02.a/b, U02-05.a. Definiciones de fuente y aplicación al caso gaussiano, con CE08 propio.
\[
 \mathcal L(Y_{n_1+r},\ldots,Y_{n_m+r})=\mathcal L(Y_{n_1},\ldots,Y_{n_m}),\qquad
 \mu_n=\mu,\quad K_Y(m+r,n+r)=K_Y(m,n).
\]
La primera igualdad, para todas las colecciones y todos los desplazamientos admisibles, define estacionariedad estricta. Las dos expresiones de la derecha, junto a \(L^2\), definen estacionariedad de segundo orden. En el caso estricto basta un segundo momento en un tiempo para que las marginales y la ley de los pares justifiquen el segundo orden. Para un proceso conjuntamente gaussiano, la media y covarianza determinan cada ley finita incluso si la matriz es singular. Indicar que esto vale por la función característica, sin usar densidades con inversa. CE08 proporciona en un solo ejemplo márgenes normales e incorrelación a desfases no nulos, con una ley de pares que cambia según la fase. La independencia implica incorrelación cuando son aplicables los momentos; el recíproco requiere, por ejemplo, gaussianidad conjunta del par. Diferenciar estado físico estacionario de §2.1 y esta hipótesis de ley.

**Base y uso.** I-B.1, II-A.1. Shumway–Stoffer, §1.5, pp. 22–24 y 27–28 / PDF 35–37 y 40–41, defs. 1.6–1.7 y 1.13, ej. 1.19; Hamilton, 1.ª ed., §3.1, p. 46 / PDF 60. CE08 corresponde a U02-02.b y su interpretación aprobada. Prepara ACF/CCF, la regla de predicción gaussiana de III-E y el desplazamiento de IV.

### II-B. Desfases, normalización y admisibilidad

**II-B.1 · Convención multivariada** — U02-03.a, U02-04.a/b. Definiciones de fuente y derivación por trasposición.
\[
 \gamma_Y(\ell)=K_Y(n+\ell,n),\quad
 r_Y(\ell)=\frac{\gamma_Y(\ell)}{\gamma_Y(0)},\qquad
 [\Gamma_{\mathbf Z}(\ell)]_{ij}
 =\operatorname{Cov}(Z_{n+\ell,i},Z_{n,j}),\quad
 \Gamma_{\mathbf Z}(-\ell)=\Gamma_{\mathbf Z}(\ell)^\mathsf T,\quad
 r_{ij}(\ell)=
 \frac{[\Gamma_{\mathbf Z}(\ell)]_{ij}}
 {\sqrt{[\Gamma_{\mathbf Z}(0)]_{ii}[\Gamma_{\mathbf Z}(0)]_{jj}}}.
\]
Orientar la **fila** en \(n+\ell\). Exigir segundo orden y varianzas positivas de los canales normalizados. En general se conserva la covarianza de dos tiempos si la ley de segundo orden cambia. Aclarar que \(\Gamma_{\mathbf Z}(0)\) y el bloque apilado \([\Gamma_{\mathbf Z}(n_i-n_j)]_{i,j}\) son semidefinidos positivos; un bloque aislado de desfase no nulo puede ser asimétrico. La identidad de trasposición resulta de trocar tiempos y trasladar ambos índices. Usar solo el retardo conocido de CE10 en una línea si hace falta fijar el signo. Con \(Y_n=X_{n-\ell_0}\), el pico de la covarianza de \(Y_{n+\ell}\) con \(X_n\) se sitúa en \(+\ell_0\) para entrada blanca. Un máximo de CCF no identifica causalidad, transporte ni aporte predictivo.

**Base y uso.** II-A.1–2, I-C.1 para el vector. Shumway–Stoffer, §1.5, pp. 25–27 / PDF 38–40, (1.26)–(1.28), y §1.7, pp. 33–35 / PDF 46–48, (1.41)–(1.47), incluido ejemplo 1.22 en p. 34 / PDF 47. Brockwell–Davis 2016, §8.2, pp. 232–234 / PDF 242–244, (8.2.1)–(8.2.8). La convención gobierna IV-C y la lectura ulterior de asociación temporal.

**II-B.2 · Criterio de admisibilidad escalar** — U02-03.a y precisión aprobada sobre gaussianas degeneradas. Enunciar el teorema y dar la necesidad por II-A.1.
\[
 \kappa\text{ es una autocovarianza real estacionaria en }\mathbb Z
 \ \Longleftrightarrow\
 \kappa(-\ell)=\kappa(\ell)\ \text{y}\
 \sum_{i,j=1}^{m}a_i a_j\,\kappa(n_i-n_j)\ge0
 \quad\text{para toda colección finita y todos los }a_i\in\mathbb R.
\]
\(\kappa\) es una función real candidata. La paridad y positividad del núcleo, además de \(\kappa(0)=1\), dan el criterio normalizado de ACF. Enunciar el recíproco con referencia. La realización gaussiana por \(BZ\) con \(BB^\mathsf T=K\) y normal estándar, identificación de marginales y extensión de Kolmogorov queda en anexo potencial. Conservar CE09 como control de que las cotas de dos tiempos no bastan, sin dedicarle un párrafo en la versión principal.

**Base y uso.** I-B.1 y II-A.1–2. Brockwell–Davis 2016, §2.1, pp. 41–42 / PDF 55–56, teorema 2.1.1; Durrett A.3.1 para la reconstrucción opcional. Delimita el objeto poblacional antes de introducir \(\widehat\gamma\) en IV-C.1.

### II-C. Qué modifica el operador temporal

**II-C.1 · Correlación por solapamiento** — U02-07.a/b. Generalización propia del promedio móvil publicado.
\[
 W_n=\frac1M\sum_{j=0}^{M-1}U_{nd+j},\qquad
 \gamma_W(\ell)=\frac{\sigma_U^2}{M^2}(M-d|\ell|)_+,\qquad
 r_W(\ell)=\frac{(M-d|\ell|)_+}{M}.
\]
\(U_j\) es ruido blanco de segundo orden centrado de varianza \(\sigma_U^2>0\); \(M,d\) son enteros positivos de longitud y avance en muestras base; \((x)_+=\max(x,0)\). Demostrar por bilinealidad y recuento de índices en común, pues solo sobreviven los productos del mismo índice. Con ventanas disjuntas la covarianza es cero y la independencia de bloques es suficiente para independencia de medias. CE14 y CE15 quedan como respaldo de los dos sentidos de esta precisión. Contrastar con simple submuestreo \(U_{nd}\), cuya covarianza bajo segundo orden estacionario es \(\gamma_U(d\ell)\). La igualdad para medias móviles exige pesos uniformes y ventanas completas. No se fija una ventana real de la tesis con el ejemplo de longitud cinco.

**Base y uso.** I-A.2 e I-C.1 para interpretación de agregados e índices, II-B.1 para desfase. Shumway–Stoffer, §§1.4–1.5, pp. 20, 24–25, 27 / PDF 33, 37–38, 40, (1.13), (1.30); Hsieh (2023), §11.6.1, pp. 402–403 / PDF 423–424, (11.94)–(11.96). Derivación propia en U02-07 y CE13. Fundamenta el panel (a) de la primera figura y prepara el efecto de submuestreo en IV-D.

**II-C.2 · Ciclo de media frente a ciclo de dependencia** — U02-08.a/b. Definición y reescalamiento, con CE16 propio.
\[
 \mu_{n+P}=\mu_n,\quad K_Y(m+P,n+P)=K_Y(m,n),\qquad
 Z_n=\frac{Y_n-\mu_n}{\sigma_n},\qquad
 K_Z(m,n)=\frac{K_Y(m,n)}{\sigma_m\sigma_n}.
\]
\(P\ge1\) es un período entero candidato, \(\sigma_n=\sqrt{K_Y(n,n)}>0\). El par de igualdades iniciales caracteriza periodicidad de segundo orden para ese \(P\), con \(L^2\). Si todas las leyes finitas son invariantes por ese desplazamiento y existe segundo momento, se obtienen las igualdades. Usar medias y escalas **poblacionales** en el reescalamiento. La dependencia residual se estabiliza exactamente cuando \(K_Z(m,n)\) depende solo de \(m-n\). Ilustrar con signos independientes por pares \(Z_{2j}=Z_{2j+1}\), que ya tienen media cero y varianza uno pero alternan entre covarianza adyacente 1 y 0. Distinguirlo de una pauta con fase aleatoria en IV-D. Mantener el caso como hipótesis de diagnóstico, sin atribuir periodicidad o estacionariedad a las series de la tesis.

**Base y uso.** II-A.1–2, II-B.1. Wilks (2006), 2.ª ed., §8.1.1, pp. 337–338 / PDF 356–357; von Storch–Zwiers, versión electrónica 2003, §15.4, pp. 346–347 / PDF 357–358, como contraste de covarianza periódica. La identidad de reescalamiento y el CE16 provienen de U02. Cierra la primera figura y evita confundir estandarización con eliminación de dependencia.

## III · Condicionamiento y fundamentos de la predicción

### III-A. De una σ-álgebra a un resumen

**III-A.1 · Esperanza condicional** — U03-01.a. Teorema de fuente.
\[
 m_{\mathscr G}=\mathbb E[Y\mid\mathscr G]\in L^1(\mathscr G),\qquad
 \int_Hm_{\mathscr G}\,d\mathbb P=\int_HY\,d\mathbb P\quad(H\in\mathscr G).
\]
\(Y\in L^1(\mathbb P)\) y \(\mathscr G\subseteq\mathscr F\). La solución es \(\mathscr G\)-medible y única casi seguramente. Enunciar existencia y mencionar Radon–Nikodym sobre \(\mathscr G\), separando las partes positiva y negativa. Preservar la verificación breve de unicidad por eventos donde difieren versiones si cabe como nota. La historia de I-C.1 es un ejemplo de \(\mathscr G\). El teorema no necesita filtración ni un núcleo de covarianza.

**Base y uso.** I-B.1 para el espacio y medibilidad. Durrett, §4.1, pp. 205–207 / PDF 213–215, y Williams, §9.2, p. 84 / PDF 98. Soporta III-B, III-C y el límite invariante de IV-A.2.

**III-A.2 · Torre y extracción** — U03-03.a/b y U03-08.a. Resultados de fuente.
\[
 \mathbb E[\mathbb E(Y\mid\mathscr G_1)\mid\mathscr G_0]
 =\mathbb E[Y\mid\mathscr G_0]\quad(\mathscr G_0\subseteq\mathscr G_1),\qquad
 \mathbb E[HY\mid\mathscr G]=H\,\mathbb E[Y\mid\mathscr G],\qquad
 |\mathbb E[Y\mid\mathscr G]|^2\le\mathbb E[Y^2\mid\mathscr G].
\]
En la torre \(Y\in L^1\); para extraer el factor usar \(H\) real finito c.s. y \(\mathscr G\)-medible, con \(Y,HY\in L^1\). La última es Jensen para el cuadrado con \(Y\in L^2\). Verificar torre con la identidad integral de III-A.1 y extracción primero para indicadores y después con la condición de producto. Enunciar linealidad, identidad sobre variables ya medibles, contracción en \(L^2\) y simplificación a la media bajo independencia. Con \(Y\) real y \(\sigma(\mathbf X)\), expresar \(m_{\sigma(\mathbf X)}=g(\mathbf X)\) por factorización medible, respetando la versión c.s. si se completa la información. Si se usan proyecciones anidadas, la composición en ambos órdenes es la proyección sobre la menor. Se mantendrán para C7 la comparación de riesgos por ampliación de información y sus condiciones de igualdad.

**Base y uso.** III-A.1 e I-C.1 para el ejemplo de historia. Durrett §4.1.2, pp. 210–213 / PDF 218–221, 4.1.9–4.1.14; Williams §§9.7, 10.1–10.2, pp. 88 y 93 / PDF 102 y 107; Brockwell–Davis 1987, 1.ª ed., §2.7, pp. 63–64 / PDF 74–75. Se necesitan producto y segundo momento en III-C, y torre para los bloques posteriores.

### III-B. Una ley condicional en el espacio de valores

**III-B.1 · Distribución regular** — U03-04.a/b y adenda de confrontación §2. Resultado bibliográfico con formulación corregida y versión por casos.
\[
 \mathsf K_{\mathscr G}(\omega,B)
 =\mathbb E[\mathbf1_{\{Y\in B\}}\mid\mathscr G](\omega)\quad\text{c.s. para cada }B\in\mathcal E,\qquad
 \mathbb E[f(Y)\mid\mathscr G](\omega)=
 \begin{cases}
   \int_E f(y)\mathsf K_{\mathscr G}(\omega,dy),&\omega\in D_f,\\
   0,&\omega\notin D_f,
 \end{cases}
 \quad D_f=\left\{\int_E|f|\,d\mathsf K_{\mathscr G}<\infty\right\}.
\]
\(\mathsf K_{\mathscr G}\) es un núcleo elegido con secciones medibles y probabilidad simultánea; se puede completar por una probabilidad fija fuera de un conjunto común medible. Un espacio objetivo boreliano estándar es suficiente para construirlo, en particular el objetivo real del registro. Para integrarlo con un núcleo existente, \(f\) medible e \(\mathbb E|f(Y)|<\infty\) garantizan \(\mathbb P(D_f)=1\), sin invocar de nuevo la condición de existencia. La ley regular distingue simultaneidad sobre conjuntos medibles de versiones de indicadores tomadas aisladamente. Enunciar por cita. La construcción por semiejes racionales, transporte a imagen boreliana, extensión a condicionante arbitrario y casos de densidad o masa discreta quedan como respaldo o anexo. Eliminar del cuerpo los detalles tipográficos del ejemplar.

**Base y uso.** III-A.1–2. Durrett §4.1.3, pp. 214–215 / PDF 222–223, **4.1.16** para integración, **4.1.17** para existencia bajo espacio de llegada adecuado y **4.1.18** para núcleo parametrizado en su formulación local. Definición de *nice* en pp. 53–54 / PDF 61–62, con la precisión de la adenda. Las leyes condicionales reaparecen en III-F, pronóstico probabilístico y evaluación posterior.

### III-C. Proyección en \(L^2\) y pérdida cuadrática

**III-C.1 · Predictor óptimo con una información fijada** — U03-05.a/b. Resultado de fuente con demostración de ortogonalidad y descomposición.
\[
 \begin{gathered}
 \langle U,V\rangle_2=\mathbb E[UV],\qquad
 m_{\mathscr G}=\Pi_{L^2(\mathscr G)}Y,\qquad
 \mathbb E[(Y-m_{\mathscr G})V]=0\quad(V\in L^2(\mathscr G)),\\
 \mathbb E[(Y-V)^2]=\mathbb E[(Y-m_{\mathscr G})^2]
                    +\mathbb E[(m_{\mathscr G}-V)^2].
 \end{gathered}
\]
\(Y\in L^2\); \(L^2(\mathscr G)\) es el subespacio cerrado de clases de equivalencia que admiten representante \(\mathscr G\)-medible. \(\Pi\) denota proyección ortogonal. Declarar cerradura, conservando en un anexo potencial la prueba por subsucesión y representante por casos. Para la prueba en el cuerpo, Jensen da \(m_{\mathscr G}\in L^2\), Cauchy–Schwarz justifica los productos y III-A.2 permite extraer \(V\), por lo que el residuo es ortogonal. Expandir el cuadrado y concluir unicidad c.s. del minimizador. La varianza total se puede citar como consecuencia de \(V=\mathbb E Y\), sin otro bloque. La ortogonalidad no impone independencia del residuo.

**Base y uso.** III-A.1–2 y II-A.1. Durrett §4.1.2, **4.1.15**, p. 213 / PDF 221; Williams §9.4, p. 85 / PDF 99; Shumway–Stoffer, ap. B.1, pp. 527–528 / PDF 538–539, teorema B.1. Justifica III-D–E, da una acción puntual bajo pérdida cuadrática y prepara el argumento de riesgo de C7.

### III-D. Restricción afín y singularidad

**III-D.1 · Normales y selección de pendiente** — U03-06.a/b, precisión de confrontación D1. Normales de fuente; caso singular, prueba y elección de parametrización comprobadas.
\[
 \begin{gathered}
 \mathcal A_X=\operatorname{span}\{1,X_1,\ldots,X_d\},\quad
 \Sigma_X=\mathbb E[(\mathbf X-\mu_X)(\mathbf X-\mu_X)^\mathsf T],\quad
 c_{XY}=\mathbb E[(\mathbf X-\mu_X)(Y-\mu_Y)],\\
 \ell(\mathbf X)=a+b^\mathsf T\mathbf X,\quad
 a=\mu_Y-b^\mathsf T\mu_X,\quad
 \Sigma_Xb=c_{XY},\qquad b^\dagger=\Sigma_X^+c_{XY}.
 \end{gathered}
\]
\(Y\) y las \(d\) coordenadas de \(\mathbf X\) están en \(L^2\); \(\mu_X,\mu_Y\) son sus medias. \(\mathcal A_X\) es lineal cerrado por dimensión finita, y sus elementos son funciones afines del vector. Probar las ecuaciones por ortogonalidad a 1 y a \(\mathbf X-\mu_X\). Si \(v\in\ker\Sigma_X\), la varianza de \(v^\mathsf T(\mathbf X-\mu_X)\) vale cero, de donde \(v^\mathsf Tc_{XY}=0\). Así el sistema es compatible incluso en rango cero y toda diferencia de pendientes en el núcleo produce el mismo predictor c.s. \(\Sigma_X^+\) denota pseudoinversa. Invertible, coincide con la inversa; singular, elige la pendiente de menor norma euclidiana en el problema centrado. La norma conjunta con intercepto exige otro cálculo. Integrar una línea de CE19 sobre el regresor duplicado por transformación afín. Mantener la caracterización del afín mínimo y ejemplos de extrapolación en respaldo o C3/C7. La elección de norma no garantiza estabilidad ante cambios de ley.

**Base y uso.** II-A.1, III-C.1. Brockwell–Davis 1987 §2.7, p. 64 / PDF 75, (2.7.13)–(2.7.15); Shumway–Stoffer ap. B.1, p. 528 / PDF 539, (B.6); Boyd–Vandenberghe, 1.ª ed. 2004, impresión corregida 2009, §A.5.4, p. 649 / PDF 663, para pseudoinversa. Fija la referencia afín de III-E y de C3.

### III-E. Igual información, dos clases de predictores

**III-E.1 · Brecha de aproximación** — U03-07.a/b/c. Deducción por la proyección de fuente, con el ejemplo publicado CE20.
\[
 R(p)=\mathbb E[(Y-p)^2],\quad
 m_{\mathbf X}=\mathbb E[Y\mid\sigma(\mathbf X)],\quad
 \ell_\star=\Pi_{\mathcal A_X}Y,\qquad
 R(\ell_\star)-R(m_{\mathbf X})=\mathbb E[(m_{\mathbf X}-\ell_\star)^2]\ge0.
\]
\(p\in L^2(\sigma(\mathbf X))\), mismas variables y misma ley en ambas comparaciones. Aplicar III-C.1 una vez. Hay igualdad si y solo si \(m_{\mathbf X}\) pertenece a \(\mathcal A_X\) c.s. La gaussianidad conjunta de \((Y,\mathbf X)\) es suficiente aun con regresores singulares, ya que el residuo afín gaussiano y \(\mathbf X\) tienen covarianza cruzada nula e independencia bajo su ley conjunta. Basta una explicación breve en texto. Presentar \(Y=X^2+Z\), normales estándar independientes, \(m_{\mathbf X}=X^2\) y \(\ell_\star=1\) aunque \(\operatorname{Cov}(X,Y)=0\). En la figura y su explicación, los ECM 1 y 3 se integran sobre toda la ley de \(X\), con la brecha 2. La extensión a ruido con media condicional cero y segundo momento finito queda en respaldo. Separar aproximación poblacional de ajuste con datos finitos.

**Base y uso.** III-A.2, III-C.1, III-D.1 y II-A.2 para la afirmación gaussiana. Brockwell–Davis 1987, §2.7, pp. 64–65 / PDF 75–76, ej. 2.7.1; Brockwell–Davis 2016, §2.1, p. 40 / PDF 54, (2.1.1)–(2.1.4). C3 compara referencias estimadas; C7 compara información disponible. Cada problema conserva su propio riesgo.

### III-F. Una ley puede cambiar con la misma media

**III-F.1 · Amplitud común** — U02-05.a y U03-08.a. Reconstrucción y ejemplo CE18, que reutiliza CE11.
\[
 U_n=A\varepsilon_n,\qquad
 \mathcal L(U_{n+1}\mid\mathscr H_n)
 =\tfrac12\delta_{-A}+\tfrac12\delta_A,\qquad
 \mathbb E[U_{n+1}\mid\mathscr H_n]=0=\mathbb E U_{n+1}.
\]
\(A\in\{1,2\}\) equiprobable e independiente de signos iid simétricos \(\varepsilon_j\); en este ejemplo \(\mathscr H_n\) contiene al menos un \(U_j\) previo o actual exacto, con \(|U_j|=A\), y \(\delta_a\) es la masa puntual en \(a\). Sin historia la distribución es una mezcla sobre los cuatro valores. La media igual y la nueva varianza condicional \(A^2\) separan información sobre ley de capacidad para mejorar el predictor cuadrático. Explicar en un párrafo, con una remisión a la incorrelación de II-A si se compara dependencia marginal. Ésta es una propiedad del ejemplo y no una descripción de PM₂.₅.

**Base y uso.** I-C.1, II-A.2, III-A.1–2, III-B.1. U03-08 y CE11/CE18; Durrett §§4.1.2–4.1.3, pp. 212–215 / PDF 220–223, es respaldo del condicionamiento. Este cierre prepara criterios puntuales y probabilísticos posteriores y la reaparición de un régimen invariante en IV.

## IV · Inferencia estadística desde una realización temporal

### IV-A. Desplazamiento, invariancia y promedios

**IV-A.1 · Representación canónica** — U04-01.a y U04-02.a. Adaptación de Durrett.
\[
 (S\mathbf y)_n=y_{n+1},\qquad \pi_n(\mathbf y)=\pi_0(S^n\mathbf y),\qquad
 \mathbb P_Y(S^{-1}B)=\mathbb P_Y(B),\qquad
 \mathscr I=\{B:\mathbb P_Y(S^{-1}B\triangle B)=0\}.
\]
\(\mathbf y=(y_n)_{n\in J}\) es un camino en \(E^J\), con \(J=\mathbb N_0\) o \(\mathbb Z\), \(\mathbb P_Y\) su ley, \(\pi_n\) la coordenada y \(\triangle\) la diferencia simétrica; \(B\) recorre la σ-álgebra producto. La identidad de preservación equivale a estacionariedad estricta del proceso coordenado, pues se comprueba en cilindros y se extiende por unicidad de medidas. En el caso bilateral se permiten también desplazamientos negativos. La fórmula usa \(S^{-1}B\) como preimagen y funciona en el caso unilateral sin pedir invertibilidad. La ergodicidad exige \(\mathbb P_Y(B)\in\{0,1\}\) para todo \(B\in\mathscr I\). Las funciones invariantes son entonces constantes casi seguramente; se comprueba por sus conjuntos de nivel. Se puede trabajar con invariancia módulo nulos. La equivalencia probabilística con la formulación de invariancia exacta queda en respaldo.

**Base y uso.** I-B.1 y II-A.2. Durrett, 5.ª ed., §§6.1–6.2, pp. 331–334 / PDF 339–342, ej. 6.1.4–6.1.5 y ejercicios 6.1.1–6.1.4. Indicar en el cuerpo el paso de cilindros a la ley; reservar las cuestiones de representantes y subespacios fijos para la nota. La ley completa, y no solo el núcleo de segundos momentos, sostiene IV-A.2.

**IV-A.2 · Teorema ergódico aplicado a un observable** — U04-03.a/b. Enunciado bibliográfico y aplicación.
\[
 \frac1N\sum_{j=0}^{N-1}g\circ S^j
 \xrightarrow[N\to\infty]{\mathrm{c.s.},\,L^1}
 \mathbb E_{\mathbb P_Y}[g\mid\mathscr I].
\]
\(g\in L^1(\mathbb P_Y)\) es un observable de camino, \(S\) preserva la probabilidad y \(\mathscr I\) es el campo invariante. Bajo ergodicidad el límite es \(\mathbb E_{\mathbb P_Y}g\). Si \(g\in L^2\) también vale convergencia en \(L^2\). Para sostener el contraste de modos, basta indicar que con \(g\in L^p\), \(1\le p<\infty\), el truncamiento aproxima en \(L^p\) y tanto los promedios como el condicionamiento son contracciones. Con observables acotados se usa convergencia dominada. La ruta equivalente para \(p=2\) por teorema ergódico en media de la isometría queda en la nota. La convergencia casi segura de un observable a su esperanza no acredita ergodicidad del proceso.

**Base y uso.** IV-A.1, III-A.1–2 y III-C.1. Durrett, 5.ª ed., §6.2, teorema 6.2.1 y lema 6.2.2, pp. 335–337 / PDF 343–345, y ejercicio 6.2.1 p. 339 / PDF 347. Enunciar con cita, justificar la extensión en norma en una frase y aplicar. La prueba general de Birkhoff queda en la fuente.

### IV-B. Media muestral y dos vías de consistencia

**IV-B.1 · Varianza exacta de la media y consistencia** — U04-04.a/b y U04-07.a. Reconstrucción de una identidad bibliográfica, criterios propios y CE21.
\[
 \bar Y_N=\frac1N\sum_{n=0}^{N-1}Y_n,\qquad \mathbb E\bar Y_N=\mu,\qquad
 \operatorname{Var}(\bar Y_N)
 =\frac1N\left[\gamma_Y(0)+2\sum_{\ell=1}^{N-1}
                 \left(1-\frac{\ell}{N}\right)\gamma_Y(\ell)\right].
\]
Exigir estacionariedad de segundo orden en la identidad. Contar \(N\) pares en cero y \(N-\ell\) en cada uno de los dos signos del desfase. La condición exacta para \(\bar Y_N\to\mu\) en \(L^2\) es que el miembro derecho tienda a cero. La sumabilidad absoluta es suficiente y da una cota \(O(N^{-1})\). También basta que \(N^{-1}\sum_{\ell=1}^N\gamma_Y(\ell)\to0\), por promediado de sumas parciales en la identidad; por ejemplo basta que \(\gamma_Y(\ell)\to0\). Estos criterios son suficientes. La fase alternante de IV-D da convergencia sin decaimiento. Con estacionariedad estricta, integrabilidad y ergodicidad, la aplicación de IV-A.2 a \(g(\mathbf y)=y_0\) da consistencia casi segura y en \(L^1\). CE21 se incorpora como contraste breve: para \(Y_n=A+\varepsilon_n\), nivel común no degenerado de segundo momento finito e innovaciones iid centradas de varianza finita e independientes, la media temporal converge a \(A\) y los desfases no nulos conservan \(\operatorname{Var}A\), mientras que la media poblacional es \(\mathbb E A\).

**Base y uso.** II-A.1–2, II-B.1 y IV-A.2. Shumway y Stoffer, 3.ª ed., §1.6, p. 28 / PDF 41, (1.33); Hamilton, 1.ª ed., §§3.1 y 10.5, pp. 46–47 y 279–280 / PDF 60–61 y 293–294, (3.1.15)–(3.1.16), (10.5.5), Prop. 10.5, y prueba remitida a §7.2, pp. 186–188 / PDF 200–202. Citar (10.5.5) por la identidad finita. El alcance de la frase de decaimiento y el contraste entre suma absoluta y suma simétrica se documentan en D13. Reservar tasas no estándar, forma espectral, inflación y tamaño muestral efectivo para respaldo o para C3 según su función. [D13 y comprobaciones de G1](../confrontacion/CONFRONTACION_CODEX_CARBON_C1.md)

### IV-C. El producto temporal como observable

**IV-C.1 · Separar centro y divisor** — U02-06.a, U04-05.a y adenda de confrontación §1. Definiciones bibliográficas y expansión propia.
\[
 \begin{aligned}
 Z_n&=Y_n-\mu,\qquad \bar Z_N=\bar Y_N-\mu,\qquad
 C_{N,\ell}=\frac1{N-\ell}\sum_{n=0}^{N-\ell-1}Z_{n+\ell}Z_n,\\
 \widehat C_{N,\ell}
  &=C_{N,\ell}-\bar Z_N(L_{N,\ell}+R_{N,\ell})+\bar Z_N^2,\qquad
 \widehat\gamma_N(\ell)=(1-\ell/N)\widehat C_{N,\ell}.
 \end{aligned}
\]
\(0\le\ell<N\), \(L_{N,\ell},R_{N,\ell}\) son las medias de los segmentos de \(Z\) con índices \(0,\ldots,N-\ell-1\) y \(\ell,\ldots,N-1\), respectivamente. \(C\) usa la media poblacional, \(\widehat C\) el centro muestral y el mismo divisor \(N-\ell\); \(\widehat\gamma_N\) mantiene el centro muestral y cambia el divisor a \(N\). Para el centro conocido y divisor \(N\) se aplica la misma multiplicación a \(C\). Cabe presentar la expansión en dos líneas o incorporarla a la prueba siguiente. Los productos requieren segundo momento para el argumento probabilístico siguiente, aunque la identidad algebraica vale para datos finitos. El divisor \(N\) aplicado a todos los desfases es admisible como núcleo de autocovarianza muestral, por extensión del vector centrado con ceros y suma de cuadrados. Esa propiedad no vale en general para \(N-\ell\); CE12 se reserva para consulta.

**IV-C.2 · Límites del estimador a desfase fijo** — U04-05.a/b, U04-06.a y U04-07.c. Reconstrucción a partir de Birkhoff, incluida la adenda de confrontación §2.
\[
 \begin{aligned}
 m_{\mathscr I}&=\mathbb E[Y_0\mid\mathscr I],&
 q_\ell&=\mathbb E[(Y_\ell-\mu)(Y_0-\mu)\mid\mathscr I],\\
 C_{N,\ell}&\longrightarrow q_\ell,&
 \widehat C_{N,\ell},\ \widehat\gamma_N(\ell)&\longrightarrow
                   q_\ell-(m_{\mathscr I}-\mu)^2 .
 \end{aligned}
\]
Con ley estrictamente estacionaria, \(Y_0\in L^2\) y \(\ell\) fijo, los límites son casi seguros y en \(L^1\). Aplicar IV-A.2 al observable \(Z_\ell Z_0\), integrable por Cauchy–Schwarz. Para centro muestral, las dos medias truncadas y \(\bar Z_N\) tienen el mismo límite por IV-A.2 y por mantener \(\ell\) fijo. Las medias convergen también en \(L^2\), lo que da \(L^1\) de sus productos por Cauchy–Schwarz. La ergodicidad hace \(m_{\mathscr I}=\mu\), \(q_\ell=\gamma_Y(\ell)\). Para convergencia de \(C\) en \(L^2\) basta \(Z_\ell Z_0\in L^2\); para el estimador con centro muestral \(Y_0\in L^4\) es condición suficiente, vía la extensión de IV-A.2 y Hölder sobre productos de medias. No usar segundos momentos del registro para afirmar automáticamente segundos momentos de los estimadores. La variante vectorial se obtiene aplicando el teorema a cada coordenada y producto a desfase fijo, con la orientación de II-B.1 y ergodicidad **conjunta** como condición suficiente para consistencia respecto de los momentos poblacionales. La prueba de consistencia puntual no justifica desplazar \(\ell\) con \(N\).

**IV-C.3 · Correlación y denominador positivo** — U02-06.a, U04-05.b, U04-07.d. Adaptación de la ACF muestral y precisión de la confrontación.
\[
 \widehat r_N(\ell)=
 \begin{cases}
  \widehat\gamma_N(\ell)/\widehat\gamma_N(0),&\widehat\gamma_N(0)>0,\\
  0,&\widehat\gamma_N(0)=0 .
 \end{cases}
\]
Usar \(|\ell|\) para incorporar desfases negativos por simetría. Bajo las hipótesis ergódicas de IV-C.2 y \(\gamma_Y(0)>0\), el denominador es positivo eventualmente casi seguramente y el límite es \(r_Y(\ell)\) de II-B.1. Con divisor \(N\) el cociente tiene módulo \(\le 1\) por Cauchy–Schwarz aplicado a segmentos. Con divisor \(N-|\ell|\) la cota se multiplica por \(N/(N-|\ell|)\), finalmente acotada a desfase fijo. Con extensión acotada, como la escrita, se deduce convergencia en \(L^2\) por convergencia dominada, sin exigir cuarto momento del registro en este argumento sobre el cociente. La extensión es una convención sobre un evento en que el cociente bruto carece de definición. Sin ergodicidad, ni el límite de la covarianza ni el del cociente tienen por qué coincidir con sus objetivos. Añadir una advertencia breve sobre la diferencia entre \(h\) fijo y uniformidad, con CE23b en la nota.

**Base y uso de IV-C.** II-B.1–2, III-A.1–2, III-C.1 y IV-A.2. Shumway y Stoffer, 3.ª ed., §1.6, pp. 28–30 / PDF 41–43, (1.34)–(1.38); Durrett, 5.ª ed., §6.2, pp. 335 y 339 / PDF 343 y 347; Hamilton, 1.ª ed., §3.1, p. 47 / PDF 61. Mostrar en el cuerpo una sola prueba para centro conocido y muestral con la expansión de IV-C.1; trasladar controles de divisores y colas de muestra al respaldo. C3 podrá utilizar los estimadores como diagnósticos, manteniendo aparte las hipótesis inferenciales de bandas y validación.

### IV-D. Límites de la inferencia y efecto del submuestreo

**IV-D.1 · Media y varianza consistentes sin consistencia de la ACF** — CE27, vinculado a U04-05 y U04-07. Propuesto por Carbon, señalado por el investigador y comprobado por Codex.
\[
 \begin{gathered}
 U_n=\varepsilon_n+\Theta\varepsilon_{n-1},\qquad
 \mu_U=0,\quad \gamma_U(0)=5/4,\quad \gamma_U(1)=0,\\
 (\bar U_N,\widehat\gamma_N(0),\widehat\gamma_N(1),\widehat r_N(1))
 \xrightarrow{\mathrm{c.s.}}(0,5/4,\Theta,4\Theta/5).
 \end{gathered}
\]
\(\varepsilon_n\) son signos iid simétricos; \(\Theta\) es independiente y equiprobable en \(\{-1/2,1/2\}\). Cada ley a \(\Theta\) fija es un factor ergódico de la secuencia iid. Su media y varianza no dependen de \(\Theta\), mientras su covarianza a 1 es \(\Theta\); mezclar cancela ese momento poblacional. Demostrarlo por expansión de dos productos y aplicación de IV-C bajo cada ley. El contraste CE22, escala aleatoria común, puede quedar en nota: las autocovarianzas muestrales inconsistentes ahí comparten una escala que se cancela en la ACF, a diferencia de CE27. Discutir \(\mathbb P\) del denominador nulo y los distintos divisores solo en respaldo.

Para cerrar, condensar dos resultados en párrafos breves. En CE24, los dos canales \((\varepsilon_n,B\varepsilon_n)\), con \(B\) signo simétrico independiente de la innovación iid, son ergódicos por separado, pero su producto \(B\) es información conjunta invariante y su promedio no estima la covarianza cruzada poblacional cero. Para CE25, una pauta periódica no constante observada con fase uniforme es estrictamente estacionaria y ergódica bajo el desplazamiento unitario por transitividad sobre la órbita finita. Sus covarianzas a múltiplos del período repiten \(\gamma(0)>0\). El submuestreo por el período fija la fase observable y puede destruir la ergodicidad. Esa pauta distingue el cambio de ley por fase de II-C.2 de la mera periodicidad de una realización. La mezcla cualitativa puede descartarse con un evento no trivial repetido tras un período, como se comprueba en la nota. Para enlazar con II-C, una regla fija y medible de agregación con avance \(d\) observa un factor de \(S^d\). Si ese avance es ergódico, su factor también lo es: la preimagen de un evento invariante del factor es invariante bajo \(S^d\). Esta condición es suficiente; una regla de agregación puede ocultar la información que impedía la ergodicidad del avance.

**Base y uso.** IV-A–C y II-C.2. Durrett, 5.ª ed., §6.1, pp. 331–333 / PDF 339–341, ej. 6.1.2, 6.1.5–6.1.6, y §6.2, p. 335 / PDF 343. Los tres cálculos pertenecen al registro propio y a la adenda. Sirven para distinguir un promedio de serie larga de la adecuación empírica de las hipótesis, incluso cuando se añaden canales exógenos. [Contraejemplos de referencia](../consolidacion/REGISTRO_CONTRAEJEMPLOS_C1.md) · [CE27](../confrontacion/ADENDA_CONSOLIDACION_C1.md)

**Cierre de C1.** I define qué registro y qué historia se tienen. II describe las propiedades de la ley y algunas que induce el procesamiento. III delimita qué cantidad puede predecirse bajo una información y una clase funcional. IV precisa qué información muestral es recuperable y bajo qué hipótesis. El bloque siguiente podrá definir objetivo y horizonte, fijar la información admisible al origen de pronóstico y distinguir objetivos puntuales y distributivos. C3 podrá formular baselines y evaluación muestral. C7 podrá formalizar el valor incremental de información atmosférica y distinguirlo del desempeño estimado. La propia existencia de la historia, la climatología o un mecanismo de transporte no acredita esas conclusiones para la serie de la tesis.

## Cómo tratar las demostraciones

| Resultado | Tratamiento propuesto y razón |
|---|---|
| Compatibilidad de las leyes finito-dimensionales | Mostrar la igualdad de proyección y permutación a partir de variables ya construidas. Enunciar con referencia la existencia recíproca en el ámbito utilizado y mencionar unicidad en la σ-álgebra producto. Conservar la extensión general y sus detalles en respaldo. CE05 ilustra por qué sirve la ley conjunta. |
| Covarianzas admisibles | Mostrar necesidad por varianza de una combinación finita. Enunciar suficiencia para la autocovarianza bajo las condiciones citadas. La construcción gaussiana con matrices PSD singulares es anexo potencial; para el texto basta que puedan existir leyes gaussianas degeneradas. |
| Esperanza condicional | Enunciar existencia y unicidad c.s. en \(L^1\), identificar a Radon–Nikodym como fundamento y usar la definición integral una vez para la torre o la ortogonalidad. Dejar completa la prueba de extracción y la factorización en la nota. |
| Distribuciones condicionales | Enunciar una condición suficiente para el objetivo boreliano estándar y la integración por casos. La construcción simultánea a partir de semiejes racionales, el transporte a partir de una imagen boreliana y las ampliaciones para condicionantes arbitrarios quedan como respaldo o anexo potencial. Distinguir igualdad c.s. por evento y validez simultánea del núcleo. |
| Proyección en \(L^2\) | Citar el teorema de proyección e indicar que el subespacio es cerrado por selección de subsucesión y representante medible. Probar ortogonalidad y Pitágoras en el cuerpo. Conservar el detalle de Markov, Borel–Cantelli y definición por casos como anexo potencial. |
| Ecuaciones normales y singularidad | Derivar la matriz centrada y mostrar \(\ker\Sigma_X\subseteq c_{XY}^{\perp}\). Identificar qué norma minimiza \(\Sigma_X^+c_{XY}\). Ilustrar con dos regresores redundantes, dejando el modelo combinado intercepto–pendientes en respaldo. |
| Predictor condicional frente a afín | Deducir la diferencia de ECM por proyecciones anidadas. Enunciar el contraste gaussiano incluso singular y resumir el argumento del residuo conjuntamente gaussiano e incorrelado. Mantener CE20, cuya diferencia de dos unidades es con la misma información. |
| Varianza finita de la media | Derivar por conteo de pares, conectar con los dos criterios suficientes más simples y la condición necesaria y suficiente. Trasladar los cálculos asintóticos de G1 a respaldo. |
| Teoremas ergódicos y estimación a desfase fijo | Citar Birkhoff; deducir consistencia de medias, productos, recentrado y cocientes. Incluir condiciones de momentos para cada modo de convergencia. Exponer CE24 y CE27 para limitar la extrapolación de escalares a canales y de la media al segundo orden, respectivamente. |

## Selección de contraejemplos

Cada entrada conserva el ID del registro científico. «Integrado» indica que el cálculo contribuye a una exposición única. «Respaldo» conserva su función verificadora. CE27 proviene de la adenda aprobada. [Registro CE01–CE26](../consolidacion/REGISTRO_CONTRAEJEMPLOS_C1.md) · [CE27 y correcciones de atribución](../confrontacion/ADENDA_CONSOLIDACION_C1.md)

| ID | Selección y razón |
|---|---|
| CE01 | Respaldo de I-A. Documenta que una respuesta aerodinámica gradual admite errores de ambos signos respecto de una ideal. La selección física se definió en §2.2. |
| CE02 | Integrar en I-A, en una frase con los dos tramos \(c=10,30\), caudales relativos \(1,3\): promedio temporal 20 frente a gravimétrico 25. Los perfiles distintos con idéntica media permanecen en la nota y §2.1 ya cubre la pérdida de detalle. |
| CE03 | Reservar para la propuesta localizada de (2.8). Un valor alterado en un punto separa muestras de integrales con el menor desarrollo. El cálculo de agregados de distinta duración queda como control. |
| CE04 | Respaldo. El producto \(s^{-1}\) justifica la hipótesis de I-A sin una segunda demostración en el cuerpo. El ejemplo de caudal nulo muestra por qué importa la medida. |
| CE05 | Integrado en I-B. Mantener las dos leyes \(1/2\) y 1 para igualdad de dos valores binarios con iguales marginales. Usar las tres binarias incompatibles solo si hace falta ilustrar compatibilidad. |
| CE06 | Integrado en I-C. El mismo registro cerrado a 2 y accesible a 4 ilustra información por validez, imputación y disponibilidad. Conservar sus controles de particiones en nota. |
| CE07 | Respaldo para II-A y III-A. Pareto de índice \(3/2\) resuelve tres umbrales de momento en una construcción. Las hipótesis de los resultados se pueden formular en el cuerpo sin desarrollar la cola. |
| CE08 | Integrado en II-A. Una construcción separa gaussianidad marginal y conjunta, estacionariedad débil y estricta e incorrelación e independencia. III-E lo reutiliza por referencia. |
| CE09 | Anexo potencial de II-B. El menor negativo, que ejemplifica la condición global, es suficiente como control sin añadir otro cálculo en el cuerpo. |
| CE10 | Integrar signo del retardo en II-B. La matriz asimétrica permite una frase adicional si aclara la orientación; el ejemplo de permutaciones queda en respaldo. CE24 separa una hipótesis conjunta diferente. |
| CE11 | Integrado en III-F con CE18 para ley frente a media. IV puede recordar la amplitud común al presentar CE27; evitar volver a calcular las probabilidades. |
| CE12 | Respaldo de IV-C. La diferencia entre \(N\) y \(N-\ell\) se demuestra mejor con la cota; el caso muestral \(-3/2\) ilustra su alcance. |
| CE13 | Integrado en II-C y figura. El solapamiento de entrada blanca es el cálculo principal. Retener en nota el cálculo con entrada autocorrelacionada. |
| CE14 | Respaldo de II-C. Distingue covarianza nula y dependencia de promedios disjuntos. El texto puede advertirlo sin calcular probabilidades otra vez. |
| CE15 | Respaldo de II-C. Refuta la implicación en la dirección opuesta con bloques dependientes y medias iid. Incluir ambas conclusiones lógicas en una frase. |
| CE16 | Integrado en II-C, panel (b). La estandarización exacta por fase deja dos valores de covarianza al mismo desfase; el ejemplo con varianza no periódica queda en respaldo. |
| CE17 | Respaldo de III-A/B y IV-A. Los subcasos abordan cuatro afirmaciones distintas. El producto repite el cálculo de CE04, y el núcleo mixto y el contraste de convergencias son anexo potencial si se necesita ampliar. |
| CE18 | Integrado en III-F. La misma media con ley distinta y residuo dependiente es el contraste para C2. Se reutiliza CE11 sin construir otro proceso. |
| CE19 | Integrado en III-D. Con dos regresores redundantes, un mismo predictor \(3V\) resulta de pendientes diferentes. Citar la solución de norma mínima, con derivación de las dos normas en respaldo. |
| CE20 | Integrado en III-E y figura. Los errores 1 y 3 cuantifican la restricción funcional con la misma información. La variante con ruido ortogonal y el contraste de gaussianidad marginal se citan brevemente o quedan en nota. |
| CE21 | Integrado en IV-B en una frase. Contrasta \(\mathbb E A\) y el límite \(A\). También precisa el alcance de la frase de Hamilton, cuya discusión textual permanece en respaldo. |
| CE22 | Anexo potencial de IV-C. Si se requiere contraste para CE27, una frase explica la cancelación de \(A^2\) y remite al informe. Conservar probabilidades y casos de divisor sin duplicar la construcción del cuerpo. |
| CE23 | Respaldo de IV-C. Pareto delimita momentos para \(L^2\), y la alternancia al extremo de la muestra refuta uniformidad. Mantener las advertencias breves en el cuerpo. |
| CE24 | Integrado en IV-D. Conserva la construcción original con producto invariante, sin importar la variante bivariada de Carbon. Importa para registros simultáneos de aerosol y otras variables. |
| CE25 | Integrado en IV-D. Una órbita finita da ergodicidad sin decaimiento y explica cuándo el submuestreo cambia la inferencia. Remitir a II-C para distinguirlo de filtrar y agregar. |
| CE26 | Respaldo comparativo. La matriz variable de transiciones y la multimodalidad no son necesarias para C1. Recuperar solo si se justifica una discusión de regímenes en los bloques posteriores. |
| CE27 | Integrado en IV-D. Media y varianza consistentes coexisten con una ACF inconsistente. Demuestra un límite distinto del de CE22 y permite cerrar la unidad con un cálculo breve. |

## Figuras existentes

Se inspeccionaron las dos previsualizaciones PNG y se cotejaron la geometría y las huellas de sus PDF con los registros. Mantener ambas como candidatas, con inclusión próxima al ejemplo que las justifica. No se requieren nuevas construcciones gráficas.

| Figura y verificación | Función y composición | Ubicación y elementos del pie |
|---|---|---|
| [ejemplos_dependencia_temporal.pdf](../unidad02/ejemplos_dependencia_temporal.pdf), 676,8 × 302,4 pt. SHA-256 `18a2be60dc446462661435194076fb064d5781ed74d25604b51d7190346a4e15`. | Mantener los dos paneles a todo el ancho disponible. (a) Visualiza el acortamiento de la asociación medida en desfases de salida cuando aumenta el avance \(d\) a \(M=5\) fijo. (b) Compara posiciones a igual desfase en el núcleo estandarizado y marca la diferencia de fase. El primero modifica la asociación, el segundo muestra un fallo de estacionariedad que persiste tras el ajuste. | Después de II-C antes de pasar a información condicional. En (a), \(k=\ell\) mide desfase en registros de salida y la separación física es \(\lvert k\rvert d\delta t\). En (b), \(0\) y \(1\) son covarianzas adimensionales del proceso estandarizado, destacadas en celdas \((2,1)\) y \((1,0)\). Indicar que son ejemplos analíticos. El mayor ancho favorece la lectura de ejes y anotaciones tras reducir a ~454,5 pt. |
| [prediccion_afin_condicional.pdf](../unidad03/prediccion_afin_condicional.pdf), 576 × 248,4 pt. SHA-256 `29b786306cd57d22dd18057ffc4870b078fed3ac2cde2914bdc2c6a442754d9e`. | Mantener ambos paneles: curvas \(x^2\) y \(1\) en (a), y partición de los ECM 1 y 3 con tramo adicional 2 en (b). La geometría del primer panel explica cómo una asociación no lineal se pierde bajo la restricción afín. El segundo vincula esa diferencia con la identidad de riesgo. | Después de III-E y antes de contrastar cambio de ley sin cambio de media en III-F. El pie debe precisar que (b) integra sobre la normal estándar completa aunque (a) represente un intervalo de \(x\). Ambos predictores son poblacionales del mismo ejemplo y usan el mismo regresor. |

Las figuras nuevas de C1 pueden ir con flotación ordinaria y sin anticipar numeración. Conservar su vínculo con el párrafo y verificar la legibilidad al compilar. Se evita repetir la figura de §2.1 sobre atenuación de picos: II-C explica una estructura de covarianzas inducida y III-E compara predictores poblacionales. Un diagrama adicional de disponibilidad repetiría el ejemplo de dos fechas de I-C.

## Intervención localizada propuesta para la ecuación (2.8)

**Cotejo literal.** La secuencia de §2.1 define un promedio continuo y luego una agregación exacta de \(N\ge2\) subintervalos de igual duración. Distingue más adelante lecturas discretas con huecos o sin integración. Antes de (2.8) aparece «Asimismo, en cualquier partición anidada con \(\delta t<\Delta t\) se verifica». La expresión que sigue es:
\[
  \min_{t \in [t_{k-1}, t_k]} \rho(t) \le \min_{1 \le j \le N} \langle \rho \rangle_{\delta t, k, j} \le \langle \rho \rangle_{\Delta t, k} \le \max_{1 \le j \le N} \langle \rho \rangle_{\delta t, k, j} \le \max_{t \in [t_{k-1}, t_k]} \rho(t).
\]
La ecuación conserva mínimos y máximos finitos de promedios correctamente. Los extremos exteriores tal como están escritos presuponen valores alcanzados. Con solo integrabilidad temporal se trabaja módulo conjuntos nulos y el criterio científicamente aprobado es utilizar extremos esenciales. [Manuscrito, p. impresa 12 / PDF 13](/home/dbaez/tesis_maestria/capitulos/02_marco_teorico.tex:117) · [Adenda U01, A03](../ADENDA_C1_UNIDAD_01.md) · [Adenda U02, C](../ADENDA_C1_UNIDAD_02.md)

**Sustitución propuesta.** Referir de manera explícita a promedios continuos de una partición del intervalo \(I_k=[t_{k-1},t_k]\) por \(N\) subintervalos \(J_j\) de duración positiva, disjuntos salvo bordes y con cobertura salvo conjuntos de medida temporal nula. Exigir \(\rho\in L^1(I_k,dt)\). Para un intervalo \(J\), escribir \(\langle\rho\rangle_J=|J|^{-1}\int_J \rho\,dt\), con \(|J|\) su duración. En la prosa inmediata indicar que la aditividad da \(\langle\rho\rangle_{I_k}=\sum_j (|J_j|/|I_k|)\langle\rho\rangle_{J_j}\). El promedio aritmético previo se recupera con duraciones iguales. Entonces, conservando la etiqueta actual si se autoriza la intervención,
\[
 \underset{t\in I_k}{\operatorname{ess\,inf}}\,\rho(t)
 \ \le\ \min_{1\le j\le N}\langle\rho\rangle_{J_j}
 \ \le\ \langle\rho\rangle_{I_k}
 \ \le\ \max_{1\le j\le N}\langle\rho\rangle_{J_j}
 \ \le\ \underset{t\in I_k}{\operatorname{ess\,sup}}\,\rho(t).
\]
Los extremos esenciales exteriores son respecto de \(dt\), incluidos los casos en que el extremo es infinito. Las desigualdades interiores provienen de la combinación convexa; las exteriores se prueban integrando las cotas que valen casi en todas partes. Si solo se promedian lecturas \(\rho(\tau_{k,j})\), una combinación convexa queda entre el mínimo y máximo de las lecturas. Su relación con el promedio integral y con los extremos esenciales requiere condiciones de representatividad o aproximación de la cuadratura. Cambiar \(\rho\) solo en un punto deja intactas las integrales y puede alterar una lectura cualquiera. Si se menciona atenuación al re-agregar, restringir la monotonía de los máximos a agregaciones anidadas que cubren el mismo dominio y que ponderan por duración. La figura vigente y su explicación del caso de promedios integrales pueden conservarse. Para el caso de ponderación por caudal, remitir a I-A.2 y a la medida pertinente; no trasladar esa medida a (2.8). Esta es una decisión editorial localizada pendiente de autorización para su aplicación.

## Extensión y orden de composición

Estimación bajo el formato vigente `report` de 12 pt, A4, márgenes de 2,5 cm e interlineado de 1,5. La anchura útil es de unos 16 cm. Un grupo matemático puede contener varias relaciones y algunas pueden pasar a línea corrida. Las dos figuras a ancho útil ocuparían en conjunto unos 397 pt de cuerpo gráfico, a los que se añaden pies y márgenes de flotación. Las estimaciones son para C1, al margen de la intervención localizada propuesta en §2.1, del aparato de referencias y de anexos. [Formato del documento](/home/dbaez/tesis_maestria/main.tex)

| Unidad | Densidad científica propuesta | Páginas estimadas |
|---|---|---|
| I | 4 grupos, dos verificaciones cortas sobre agregación y consistencia, y un ejemplo temporal. Sin figura. | 2–2,5 |
| II | 6 grupos, desarrollos compactos de semidefinición, desfases y ventanas; un contraste de fase. Una figura de dos paneles. | 2,5–3,5 |
| III | 7 grupos, pruebas de proyección, ecuaciones normales y diferencia de riesgo, con teoremas de existencia citados. Una figura de dos paneles. | 3–4 |
| IV | 7 grupos, aplicación de Birkhoff, desarrollo de media y covarianza a desfase fijo y tres contrastes concisos. Sin figura. | 2,5–3,5 |
| **Total orientativo** | **24 grupos matemáticos y dos figuras**. Se revisará la composición de flotantes y la conveniencia de convertir algunas ecuaciones en expresiones dentro del texto. | **10–14** |

La extensión crecería desproporcionadamente si se incorporaran pruebas completas de extensión de Kolmogorov, desintegración de medidas o Birkhoff, una discusión bibliográfica de cada discrepancia, tasas asintóticas y bandas de referencia, o los 27 contraejemplos separados. El criterio para integrar una prueba es que se reutilice su argumento o que explicite una hipótesis indispensable para el pronóstico o la inferencia. La futura puesta en página definirá cuántos encabezados hacen falta y cómo quedan las dos figuras. El investigador puede resolver la selección antes de autorizar la redacción y la intervención localizada de (2.8).
