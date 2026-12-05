# C1 · Unidad 02 — Momentos, dependencia temporal y estacionariedad

**Estado.** Investigación para revisión científica y validación independiente. Se conserva \(Y_t\) como variable aleatoria escalar del registro procesado de PM₂,₅ de un receptor y un intervalo especificado. En los desarrollos de desfases \(t\) es un índice entero de trabajo. Su equivalencia con una duración física requiere una cadencia regular documentada. La observación efectiva, sus ventanas y el significado de los faltantes se fijarán con la documentación de los datos. Los ejemplos son analíticos o sintéticos y las propiedades que exhiben quedan como hipótesis de contraste para la tesis. [Unidad 01](/home/dbaez/investigacion_tesis/IA/C1/CODEX/INVESTIGACION_C1_UNIDAD_01.md) · [Adenda de la Unidad 01](/home/dbaez/investigacion_tesis/IA/C1/CODEX/ADENDA_C1_UNIDAD_01.md)

**Notación de fuentes.** Se indican páginas impresas y físicas del PDF, contadas desde 1. Las expresiones atribuidas a libros se distinguen de deducciones propias, contraejemplos y recomendaciones de interpretación. Las pruebas de consistencia muestral, la teoría de predicción y el análisis espectral quedan fuera de esta unidad.

## C1-U02-01 · Existencia de momentos y covarianza entre dos tiempos

**Pregunta.** ¿Qué parte de las leyes finito-dimensionales permite definir una estructura de segundo orden?

**Resultado.** La media finita en \(t\) requiere \(Y_t\in L^1(\mathbb P)\), y se calcula como \(\mu_t=\int y\,\mu_{\{t\}}(\mathrm dy)\), donde \(\mu_{\{t\}}\) es la ley marginal de la Unidad 01. La fórmula con densidad exige que exista una densidad respecto de la medida de referencia. Para estudiar todos los pares a la vez se adopta \(Y_t\in L^2(\mathbb P)\) para todo \(t\). En un par concreto basta que existan las dos medias y el producto centrado sea integrable. La hipótesis \(L^2\) garantiza la última condición por Cauchy–Schwarz y asegura una varianza finita en cada tiempo. La integrabilidad temporal del producto caudal–concentración en la adenda garantiza la existencia trayectoria por trayectoria de ese agregado. Por sí sola no garantiza \(L^1(\mathbb P)\) ni \(L^2(\mathbb P)\) para el registro.

Para observaciones reales y centrado por su media,

\[
 K_Y(s,t)=\mathbb E[(Y_s-\mu_s)(Y_t-\mu_t)],\qquad
 K_Y(t,t)=\operatorname{Var}(Y_t),\qquad
 |K_Y(s,t)|^2\le K_Y(s,s)K_Y(t,t).
\]

La covarianza se obtiene de la ley conjunta de \((Y_s,Y_t)\). En un receptor tiene unidades de concentración al cuadrado. \(K_Y(s,t)=K_Y(t,s)\) por conmutatividad de la multiplicación de escalares. Para todo número finito de índices \(t_1,\ldots,t_n\) y coeficientes reales \(a_1,\ldots,a_n\),

\[
 \sum_{i,j=1}^n a_i K_Y(t_i,t_j)a_j
 =\mathbb E\!\left[\left(\sum_{i=1}^n a_i(Y_{t_i}-\mu_{t_i})\right)^2\right]\ge 0 .
\]

La deducción establece semidefinición positiva del núcleo, incluso cuando un conjunto de observaciones tiene combinaciones lineales de varianza cero. Un valor aislado \(K_Y(s,t)\) fuera de la diagonal puede ser negativo.

**Cotejo bibliográfico y límite.** Shumway–Stoffer, *Time Series Analysis and Its Applications*, 3.ª ed., 2011, §1.4, pp. **17–21 / PDF 30–34**, ecs. (1.8)–(1.11), (1.14) y nota 4, relaciona distribuciones conjuntas, media y covarianza. La prueba anterior expresa para dos tiempos arbitrarios el argumento de la varianza que usan Brockwell–Davis, *Introduction to Time Series and Forecasting*, 3.ª ed., 2016, §2.1, p. **41 / PDF 55**. Una marginal Pareto con \(\mathbb P(Y>y)=y^{-3/2}\) para \(y\ge1\) tiene media finita y segundo momento infinito. En general \(\mathbb E[Y^p]=p\int_0^\infty y^{p-1}\mathbb P(Y>y)\,\mathrm dy\) para \(Y\ge 0\), por integrar la identidad \(Y^p=\int_0^Y p\,y^{p-1}\mathrm dy\). El ejemplo separa ambos momentos, sin asignar esa ley a PM₂,₅. [Shumway–Stoffer, definiciones 1.1–1.2](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/Shumway2011_PDF032.png) · [Brockwell–Davis, teorema 2.1.1](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/Brockwell2016_PDF055.png)

**Validación.** Comprobar la diferencia entre integrabilidad del promedio físico y bajo \(\mathbb P\), y entre un producto integrable y la estructura completa en \(L^2\). La codificación de ausencia, censura o invalidez del registro debe estar definida antes de atribuir momentos a una serie numérica.

## C1-U02-02 · Estacionariedad estricta, de segundo orden y gaussianidad conjunta

**Pregunta.** ¿Cuándo puede trasladarse una aseveración sobre media y covarianza a la ley del proceso?

**Resultado e hipótesis.** La estacionariedad estricta requiere que, para cualquier colección finita y todo desplazamiento entero común compatible con el dominio,

\[
 \mathcal L(Y_{t_1+h},\ldots,Y_{t_m+h})=\mathcal L(Y_{t_1},\ldots,Y_{t_m}).
\]

La estacionariedad de segundo orden requiere \(L^2\) en todos los tiempos, media constante y \(K_Y(s+h,t+h)=K_Y(s,t)\). Sobre una cuadrícula entera completa esto equivale a que la covarianza dependa solo de \(s-t\). Un proceso estrictamente estacionario con segundo momento finito en un tiempo tiene ese momento finito en los demás porque las marginales coinciden. La invariancia de las leyes de un tiempo y de los pares implica entonces invariancia de los momentos. Una secuencia independiente con la misma ley Pareto de la ficha 01 es estrictamente estacionaria y carece de segundo momento.

La implicación inversa vale para un proceso **conjuntamente gaussiano**. Cada vector de dimensión finita tiene ley normal multivariante, determinada por su vector de medias y matriz de covarianzas. Esto incluye el caso singular: su función característica \(\exp(i a^\mathsf T\mu-a^\mathsf T\Sigma a/2)\) sigue determinando la ley. La densidad con \(\Sigma^{-1}\) exige que \(\Sigma\) sea invertible. Marginales normales univariadas no garantizan que los vectores sean normales.

**Contraejemplo propio.** Sean pares \((G_j,S_j)\) independientes e idénticamente distribuidos, \(G_j\) normal estándar y \(S_j\) un signo equiprobable independiente de \(G_j\). Defínase \(U_{2j}=G_j\) y \(U_{2j+1}=S_jG_j\). Cada \(U_t\) es normal estándar. Dentro de un bloque, \(\mathbb E[G_j(S_jG_j)]=\mathbb E S_j\,\mathbb E G_j^2=0\). Entre bloques hay independencia, de modo que la covarianza es cero en cada desfase no nulo y el proceso es estacionario de segundo orden. Los módulos coinciden casi seguramente en \((U_0,U_1)\), mientras que en \((U_1,U_2)\) son independientes con leyes continuas y su igualdad tiene probabilidad cero. El desplazamiento de una unidad cambia la ley del par. Esto prueba conjuntamente que la estacionariedad débil no implica la estricta, que la gaussianidad marginal no es conjunta y que una covarianza nula puede coexistir con dependencia.

**Fuentes, interpretación y validación.** Shumway–Stoffer, §1.5, pp. **22–24 y 27–28 / PDF 35–37 y 40–41**, defs. 1.6–1.7 y 1.13, ecs. (1.18)–(1.23) y (1.31), explicita la hipótesis sobre todas las distribuciones finitas. El ejemplo 1.19, p. **24 / PDF 37**, menciona normalidad al describir ruido blanco gaussiano e iid; la conclusión exige la lectura conjunta que fija la def. 1.13. Hamilton, *Time Series Analysis*, 1.ª ed., 1994, §3.1, p. **46 / PDF 60**, da el mismo contraste entre invariancia de ley y de covarianza. Wilks, *Statistical Methods in the Atmospheric Sciences*, 2.ª ed., 2006, §8.1.1, pp. **337–338 / PDF 356–357**, lo relaciona con observaciones atmosféricas. La apariencia de una sola trayectoria puede motivar contrastes, pero una excursión o un cambio visible no decide la estacionariedad de la ley, ni la semejanza visual la demuestra. Validar por separado cada implicación y la probabilidad de igualdad de módulos del contraejemplo. Si los tiempos físicos son irregulares, declarar si el desfase opera sobre el índice o sobre las marcas de validez. [Shumway–Stoffer, estacionariedad y gaussianidad](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/Shumway2011_PDF036.png) · [Definición 1.13](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/Shumway2011_PDF040.png) · [Hamilton, p. 46](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/Hamilton1994_PDF060.png)

## C1-U02-03 · Autocovarianza admisible, autocorrelación y persistencia

**Pregunta.** ¿Qué restricciones debe satisfacer una función de desfase y qué puede afirmarse cuando crece el desfase?

**Resultado.** Bajo estacionariedad de segundo orden, \(\gamma_Y(h)=K_Y(t+h,t)\) es una función real par, \(\gamma_Y(0)\ge 0\), y \(|\gamma_Y(h)|\le\gamma_Y(0)\). Para \(\gamma_Y(0)>0\), \(\rho_Y(h)=\gamma_Y(h)/\gamma_Y(0)\) es la autocorrelación adimensional de la serie y \(\rho_Y(0)=1\). Sin estacionariedad, la correlación entre dos tiempos puede definirse con \(\sqrt{K_Y(s,s)K_Y(t,t)}\) en el denominador, si ambas varianzas son positivas. En el caso de una varianza nula, la variable en ese tiempo es constante casi seguramente y su correlación queda indefinida. Si \(\gamma_Y(0)=0\) en el caso estacionario, toda la autocovarianza es nula.

**Caracterización y reconstrucción.** Brockwell–Davis (2016), §2.1, teorema **2.1.1**, pp. **41–42 / PDF 55–56**, exige paridad y semidefinición positiva de \([\kappa(i-j)]_{i,j=1}^n\) para todo \(n\). Esto equivale a exigirlo para cualquier colección finita en \(\mathbb Z\): por traslación se incluye esa colección en un bloque de índices consecutivos y se usa una submatriz, o se agrupan coeficientes cuando algún índice se repite. El libro demuestra la necesidad y remite el recíproco a Brockwell y Davis (1991), teorema 1.5.1. Como reconstrucción propia, cada matriz propuesta \([\kappa(t_i-t_j)]\) define una ley normal centrada, admitiendo degeneración. La marginal de esa normal sobre una sublista tiene la matriz correspondiente a esa sublista, por lo que las leyes son compatibles. La extensión para un producto numerable, aplicada tras enumerar \(\mathbb Z\), produce un proceso gaussiano con la autocovarianza indicada. Tiene además ley invariante por traslación. Para una ACF se añade \(\kappa(0)=1\), como indica la observación 1 de p. 42. Es una caracterización en el espacio real de valores, sin imponer soporte positivo u otras restricciones de un producto instrumental. [Brockwell–Davis, pp. 41–42](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/Brockwell2016_PDF055.png) · [Durrett, ap. A.3, teorema A.3.1, p. 464 / PDF 472, cotejo de la Unidad 01](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Durrett2019_PDF472.png)

**Control y discrepancia bibliográfica.** Los límites por pares y la paridad no bastan. En el ejemplo 2.1.1 de p. **42 / PDF 56**, la función con \(\kappa(0)=1\), \(\kappa(\pm1)=3/5\) y cero en los demás desfases cumple ambas propiedades, pero en siete tiempos consecutivos y con coeficientes alternantes la forma cuadrática vale \(7-2(6)(3/5)=-1/5\). También comprobé la frase que sigue a **(10.5.5)** en Hamilton, §10.5, p. **279 / PDF 293**. El texto invoca que las autocovarianzas a desfases grandes tienden a cero para un proceso estacionario en covarianza. Tomada con esa sola hipótesis, la afirmación es falsa. En el ejemplo (3.1.16) del propio Hamilton, p. **47 / PDF 61**, \(Y_t=A+\varepsilon_t\) con \(A\) independiente del ruido y varianza \(\lambda^2>0\) conserva \(\gamma_Y(h)=\lambda^2\) para todo \(h\ne0\). La Proposición **10.5** de p. 279 exige expresamente autocovarianzas absolutamente sumables, lo cual sí implica su decaimiento. La discrepancia corresponde a la frase de enlace; la identidad finita (10.5.5) y las hipótesis de la proposición permanecen tal como están. Aquí se examina solo el supuesto de decaimiento. [Ejemplo 2.1.1](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/Brockwell2016_PDF056.png) · [Hamilton, frase y proposición](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/Hamilton1994_PDF293.png) · [Hamilton, contraejemplo (3.1.16)](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/Hamilton1994_PDF061.png)

**Relación con PM₂,₅ y validación.** Una autocovarianza que decae lentamente o aparenta no decaer en un registro finito tiene varias interpretaciones posibles. La estacionariedad por sí sola no le da una escala de memoria ni autoriza una deducción física. Validar la construcción gaussiana de suficiencia y la diferencia entre condiciones de admisibilidad, de decaimiento y de un resultado asintótico posterior.

## C1-U02-04 · Covarianzas cruzadas, matrices de desfase y orientación

**Pregunta.** ¿Qué simetría se conserva al reunir canales y cómo se interpreta el signo temporal de una correlación cruzada?

**Resultado.** Para un vector real \(\mathbf Z_t\) que reúne PM₂,₅ y covariables, todas de segundo momento finito, el núcleo matricial es \(K_{\mathbf Z}(s,t)=\mathbb E[(\mathbf Z_s-\boldsymbol\mu_s)(\mathbf Z_t-\boldsymbol\mu_t)^\mathsf T]\). Se verifica \(K_{\mathbf Z}(s,t)=K_{\mathbf Z}(t,s)^\mathsf T\). Bajo estacionariedad conjunta de segundo orden se adopta

\[
 \Gamma(h)=K_{\mathbf Z}(t+h,t),\qquad
 \Gamma_{ij}(h)=\operatorname{Cov}(Z_{t+h,i},Z_{t,j}),\qquad
 \Gamma(-h)=\Gamma(h)^\mathsf T.
\]

El vector es estacionario de segundo orden si su media es constante y todas las entradas de \(\Gamma\) son independientes del tiempo de referencia. La estacionariedad de cada canal por separado solo controla las entradas diagonales. Por ejemplo, sea \(X_t=\xi_t\) con \(\xi_t\) iid centrado de varianza unitaria y \(V_{2j}=\xi_{2j+1}\), \(V_{2j+1}=\xi_{2j}\). Cada canal es iid, pero \(\operatorname{Cov}(X_{t+1},V_t)\) alterna entre 1 y 0 según la fase de \(t\).

**Semidefinición y normalización.** La matriz de covarianza del vector apilado \((\mathbf Z_{t_1}^\mathsf T,\ldots,\mathbf Z_{t_n}^\mathsf T)^\mathsf T\) tiene bloques \(\Gamma(t_i-t_j)\). Es simétrica y semidefinida positiva porque la forma cuadrática asociada es la varianza de \(\sum_i a_i^\mathsf T\mathbf Z_{t_i}\). \(\Gamma(0)\) es por sí misma una matriz de covarianza. \(\Gamma(h)\) con \(h\ne0\) es un bloque cruzado y puede carecer incluso de simetría. Para \(\mathbf Z_t=(\xi_t,\xi_{t-1})^\mathsf T\),

\[
 \Gamma(1)=\begin{pmatrix}0&0\\1&0\end{pmatrix},
 \qquad
 \Gamma(-1)=\begin{pmatrix}0&1\\0&0\end{pmatrix}.
\]

La forma de \(\Gamma(1)\) en \((1,-1)^\mathsf T\) vale \(-1\), sin contradicción con la semidefinición del conjunto de bloques. Las correlaciones cruzadas se definen dividiendo cada entrada por \(\sqrt{\Gamma_{ii}(0)\Gamma_{jj}(0)}\) cuando ambas varianzas son estrictamente positivas. Con \(D=\operatorname{diag}(\Gamma_{ii}(0))\) de canales válidos, \(R(h)=D^{-1/2}\Gamma(h)D^{-1/2}\), y \(R(-h)=R(h)^\mathsf T\).

**Orientación y cotejo.** \(\gamma_{XY}(h)=\operatorname{Cov}(X_{t+h},Y_t)\) compara el primer canal más tarde si \(h>0\) y más temprano si \(h<0\). Con \(Y_t=X_{t-\ell}\) y \(X_t\) blanco de varianza positiva, el término no nulo de \(\gamma_{XY}\) está en \(-\ell\); el de \(\gamma_{YX}\) está en \(+\ell\). Shumway–Stoffer, §1.5, pp. **25–27 / PDF 38–40**, ecs. (1.26)–(1.28), y §1.7, pp. **33–35 / PDF 46–48**, ecs. (1.41)–(1.47) y Fig. 1.14, mantiene esa convención. Su ejemplo 1.22 escribe \(\gamma_{yx}\) y por ello formula el signo opuesto al de una gráfica que etiqueta \(x\) primero. Brockwell–Davis (2016), §8.2, pp. **232–234 / PDF 242–244**, ecs. (8.2.1)–(8.2.8), define el núcleo y demuestra la propiedad de varianza de combinaciones. El cálculo de matrices anterior es propio y se comprobó exactamente. [Shumway–Stoffer, Fig. 1.14 y transposición](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/Shumway2011_PDF047.png) · [Brockwell–Davis, §8.2](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/Brockwell2016_PDF244.png) · [Controles](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/resultado_comprobaciones.txt)

**Relación con PM₂,₅ y validación.** El pico de una correlación cruzada depende del orden de canales, sus propias autocorrelaciones, las ventanas y la regla que asocia fechas. Un forzante común, una fase de calendario o un desfase de etiquetas también pueden producir asociaciones. Una correlación cruzada aislada no establece causalidad, advección, atribución de fuentes ni utilidad predictiva incremental. Verificar cada convención con un retardo conocido, especialmente al intercambiar funciones de software, y distinguir desfase estadístico de validez y disponibilidad.

## C1-U02-05 · Incorrelación, independencia y dependencia no lineal

**Pregunta.** ¿Qué dependencia queda fuera de la autocorrelación?

**Resultado bibliográfico.** Para variables de segundo momento finito, independencia implica covarianza cero. La recíproca se cumple para un par conjuntamente gaussiano. Para un proceso conjuntamente gaussiano, una covarianza diagonal en todos los vectores finitos además garantiza independencia conjunta de sus componentes temporales. La mera gaussianidad marginal es insuficiente, como en la ficha 02. Brockwell–Davis (2016), §1.4, p. **14 / PDF 29**, ejemplos 1.4.1–1.4.2, distingue ruido iid de ruido blanco, entendido como una secuencia centrada, de varianza constante y finita e incorrelacionada entre tiempos distintos. Shumway–Stoffer, §1.4, p. **19 / PDF 32**, tras (1.10), distingue explícitamente el caso bivariado normal. [Brockwell–Davis, ruido blanco](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/Brockwell2016_PDF029.png) · [Shumway–Stoffer, dependencia e incorrelación](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/Shumway2011_PDF032.png)

**Contraejemplo y comprobación.** Sea \(A\) equiprobable en \(\{1,2\}\), común a todos los tiempos, y sean \(\varepsilon_t\) signos iid, independientes de \(A\). Para \(U_t=A\varepsilon_t\), la media es cero, la varianza es \(5/2\) y \(\operatorname{Cov}(U_s,U_t)=0\) si \(s\ne t\), porque \(\mathbb E[\varepsilon_s\varepsilon_t]=0\). El proceso es estrictamente estacionario por invariancia de las secuencias de signos mezcladas por una misma ley de \(A\). Sin embargo, \(|U_t|=A\) en todos los tiempos. Para dos tiempos distintos, la probabilidad de \(|U_s|=|U_t|=2\) es \(1/2\) y el producto de las probabilidades marginales es \(1/4\). Detectar esta dependencia requiere estudiar algo más que los productos centrados de primer grado. El caso de ventanas disjuntas que comparten \(A\) se comprueba en la ficha 07.

**Interpretación y validación.** Evitar transferir las propiedades de independencia que se suponen en una construcción iid a todo ruido blanco o a una serie cuyas estimaciones de ACF son pequeñas. Los ejemplos de escala común y de módulos gaussianos son controles matemáticos. No identifican procesos físicos particulares ni prueban dependencia no lineal en el registro de la tesis.

## C1-U02-06 · Estimadores de la ACF y bandas de referencia

**Pregunta.** ¿Qué distingue a la función poblacional de un correlograma y qué hipótesis respaldan sus bandas?

**Resultado.** Para una realización completa \(y_1,\ldots,y_N\) en una cuadrícula regular, y solo como definición de referencia,

\[
 \widehat\gamma(h)=N^{-1}\sum_{t=1}^{N-h}(y_{t+h}-\bar y)(y_t-\bar y),
 \quad 0\le h<N,\qquad
 \widehat\rho(h)=\widehat\gamma(h)/\widehat\gamma(0)
\]

si \(\widehat\gamma(0)>0\), con extensión par. Ambos son estadísticos de esa realización y el denominador es cero cuando todos los valores son iguales. La normalización común por \(N\) preserva la admisibilidad al prolongar la secuencia centrada por ceros: la forma cuadrática se escribe como \(N^{-1}\sum_u(\sum_i a_i z_{u+t_i})^2\), donde \(z_t=y_t-\bar y\) dentro de la muestra y cero fuera. Con normalización por \(N-h\) no hay garantía equivalente. Para \(y=(-1,0,1)\), la ACF estimada en \(h=2\) es \(-1/2\) con denominador común y \(-3/2\) con \(N-h\). El ejemplo verifica la pérdida de una propiedad del núcleo y no establece cuál estimador es adecuado para un protocolo específico con faltantes.

**Cotejo de las bandas.** Shumway–Stoffer, §1.6, pp. **28–30 / PDF 41–43**, defs. 1.14–1.16 y propiedad 1.1, ecs. (1.34)–(1.38), da una banda puntual aproximada \(\pm2/\sqrt N\) para el correlograma bajo el nulo de ruido blanco con condiciones adicionales. Su nota 5, p. **29 / PDF 42**, especifica **iid con cuarto momento finito** como condición usada para ese caso. Con varianza finita positiva, desfases positivos fijos y \(N\) grande, \(\sqrt N\,\widehat\rho(h)\) tiene aproximación normal estándar en ese nulo. El teorema **A.7**, ap. A.3, pp. **524–525 / PDF 535–536**, y su condición de momento (A.49), p. **520 / PDF 531**, sitúan el resultado en un marco más general con hipótesis adicionales. Con \(\rho(0)=1\) y los otros coeficientes poblacionales nulos, (A.54) se reduce a \(w_{pq}=\mathbf1_{\{p=q\}}\) para \(p,q>0\) fijos. Se usa este caso de la fuente y no se reconstruye la teoría asintótica general.

La banda corresponde a cada desfase y no controla simultáneamente la búsqueda de picos. Tampoco se extrapola a residuos de un modelo estimado, datos irregulares o imputados, observaciones filtradas con solapamiento, ni a la CCF entre dos series autocorrelacionadas. Para esta última la propiedad 1.2, p. **30 / PDF 43**, presenta un nulo y condiciones distintos. No encontrar un pico que cruce una banda no demuestra independencia, ruido blanco ni ausencia de estructura. [Shumway–Stoffer, nota 5 y propiedad 1.1](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/Shumway2011_PDF042.png) · [Teorema A.7](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/Shumway2011_PDF535.png) · [Fórmula (A.54)](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/Shumway2011_PDF536.png)

**Relación con PM₂,₅ y validación.** Verificar qué desfase físico representa cada par, si el registro usado está completo y cómo el preprocesamiento altera el nulo. C1 necesita distinguir la función poblacional de su estimador y el alcance de esas bandas. La coherencia de estimadores temporales y su validación estadística detallada quedan para sus unidades.

## C1-U02-07 · Dependencia producida por ventanas de agregación

**Pregunta.** ¿Cuánta dependencia de segundo orden aparece exclusivamente por reutilizar muestras en promedios sucesivos?

**Hipótesis y derivación.** Sea \(U_i\) una entrada real de segundo orden, con \(i\) el índice de muestras de una cuadrícula base. Sea \(W_n=M^{-1}\sum_{j=0}^{M-1}U_{nd+j}\) el promedio uniforme de \(M\ge1\) muestras consecutivas, con avance \(d\ge1\) muestras y sin huecos en cada ventana. La fórmula representa una reducción del operador de la Unidad 01 con pesos uniformes y regla fija. Para ruido blanco centrado con varianza \(0<\sigma_U^2<\infty\),

\[
 \gamma_W(k)
 =\frac{1}{M^2}\sum_{j,l=0}^{M-1}
       \operatorname{Cov}(U_{(n+k)d+j},U_{nd+l})
 =\frac{\sigma_U^2}{M^2}(M-d|k|)_+ .
\]

El único término que se conserva para cada par de posiciones es el de índices iguales. El número de coincidencias es la longitud discreta de la intersección de las ventanas. Así, \(\gamma_W(0)=\sigma_U^2/M\) y

\[
 \rho_W(k)=\frac{(M-d|k|)_+}{M},\qquad (x)_+=\max(0,x).
\]

El mismo resultado vale para una entrada de media constante distinta de cero tras el centrado. El desfase \(k\) cuenta **registros de salida**, separados \(d\) muestras base. La etiqueta centrada o de cierre cambia la interpretación temporal, pero un desplazamiento fijo y común de los índices de ventana no cambia el solapamiento.

**Casos, controles y contraste.**

- Con \(d|k|<M\) y \(k\ne0\), la covarianza positiva de los promedios es consecuencia de compartir muestras y descarta independencia de esos dos resultados bajo las hipótesis declaradas. Para ventanas disjuntas hay covarianza cero. La independencia de esos promedios requiere independencia de los bloques base, como en el caso iid. El ejemplo de escala común de la ficha 05 da para \(M=d=2\) dos promedios disjuntos con covarianza cero, pero con \(\mathbb P(|W_0|=|W_1|=2)=1/8\) frente al producto marginal \(1/16\).
- Para una entrada débilmente estacionaria con autocovarianza general \(\gamma_U\), la bilinealidad da \(M^{-2}\sum_{j,l}\gamma_U(kd+j-l)\). Pueden contribuir simultáneamente el solapamiento y la dependencia previa. Si \(U_i=\varepsilon_i+\varepsilon_{i-1}\) con ruido blanco de varianza unitaria, el submuestreo \(U_{2n}\) tiene covarianza cero a un paso de salida. Los promedios disjuntos \(W_n=(U_{2n}+U_{2n+1})/2\) tienen covarianza \(1/4\) a ese mismo paso porque comparten una contribución de la entrada subyacente. Promediar combina valores y cambia la magnitud; submuestrear solo selecciona posiciones y da \(\gamma_U(kd)\). La fórmula de solapamiento no debe aplicarse a pesos variables, faltantes o soportes instrumentales desconocidos sin reconstruir su efecto.
- Se conserva la comprobación de Carbon para \(M=24,d=1,\sigma_U^2=1\), con \(\gamma_W(0)=1/24\), \(\rho_W(1)=23/24\), \(\rho_W(12)=1/2\) y \(\rho_W(24)=0\). En esta unidad se verificó por productos de pesos el caso \(M=5,d=2\), con \(\rho_W(1)=3/5\), \(\rho_W(2)=1/5\), y los casos \(d=3,5,6\). Los controles exactos también enumeran el caso dependiente de escala común y verifican el contraste con submuestreo. Los números comprueban los ejemplos; la suma anterior demuestra la fórmula.

**Fuentes, aplicación y validación.** Shumway–Stoffer, §§1.4–1.5, pp. **20 y 24–25 / PDF 33 y 37–38**, ejemplos 1.17 y 1.20, ec. (1.13) y Fig. 1.12, deduce el caso de tres puntos y paso unitario. Su p. **27 / PDF 40**, ec. (1.30), muestra la misma lógica de productos de pesos en un contexto más amplio. Hsieh, *Introduction to Environmental Data Science*, 2023, §11.6.1, p. **402 / PDF 423**, ecs. (11.94)–(11.96), distingue media uniforme centrada y pesos de borde distintos. La Fig. 11.14, p. **403 / PDF 424**, muestra respuestas frecuenciales de filtros y no es un gráfico de la ACF de salida. El avance \(d\), los controles y la comparación con submuestreo son extensiones propias. Para PM₂,₅ se debe conocer primero qué se promedia, cómo se manejan los faltantes y cuánto avanzan las ventanas. La ACF inducida por esas operaciones no demuestra memoria de los procesos atmosféricos. [Shumway–Stoffer, ec. (1.13)](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/Shumway2011_PDF033.png) · [Hsieh, media móvil](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/Hsieh2023_PDF423.png) · [Registro original de Carbon](/home/dbaez/investigacion_tesis/IA/C1/CARBON/comprobaciones/comprobacion_identidades_c1.txt)

## C1-U02-08 · Periodicidad, cicloestacionariedad y ajustes por fase

**Pregunta.** ¿Qué tipo de periodicidad sugiere una trayectoria y cuándo basta retirar una media o reescalar por fase?

**Definiciones y jerarquía.** Para un período entero \(T>0\), se distinguen una trayectoria que repite valores, una media con \(\mu_{t+T}=\mu_t\), la **cicloestacionariedad de segundo orden** con \(L^2\), media periódica y \(K_Y(s+T,t+T)=K_Y(s,t)\), y la **invariancia de las leyes finito-dimensionales** ante un desplazamiento de \(T\). Esta última implica periodicidad de segundo orden si existen los segundos momentos, y puede coexistir con dependencia que varía entre fases. Un proceso estacionario de segundo orden satisface la condición de segundo orden para cualquier \(T\). Una trayectoria periódica no requiere una media poblacional variable. Si \(J\) es uniforme en \(\{0,\dots,T-1\}\) y \(U_t=f((t+J)\bmod T)\) para una pauta fija \(f\), cada trayectoria es periódica, pero un desplazamiento de cualquier entero solo permuta la fase uniforme. El proceso es estrictamente estacionario.

**Reconstrucción y contraejemplos.** Retirar una media determinista altera \(\mu_t\) y deja intacta \(K_Y(s,t)\). La media periódica sola ni siquiera garantiza periodicidad de la covarianza. Por ejemplo, \(Y_t=m_{t\bmod 2}+s_t\xi_t\), con \(\xi_t\) signos iid centrados, tiene media periódica y varianza \(s_t^2\), que puede ser no periódica. Si se emplean las medias y desviaciones poblacionales exactas por fase, positivas y finitas, para definir \(Z_t=(Y_t-\mu_t)/\sigma_t\), entonces

\[
 \mathbb E Z_t=0,\qquad \operatorname{Var}(Z_t)=1,\qquad
 K_Z(s,t)=K_Y(s,t)/(\sigma_s\sigma_t).
\]

La estandarización produce estacionariedad de segundo orden **si y solo si** \(K_Z(s,t)\) depende únicamente de \(s-t\) bajo la cuadrícula de trabajo. Esto es una condición sobre todos los pares y es más fuerte que igualar las varianzas por fase. Si se logra con una estructura de correlaciones común por desfase, todavía queda por determinar si se estabilizaron las leyes finito-dimensionales.

Sea \(B_j\) una secuencia iid de signos simétricos y \(Z_{2j}=Z_{2j+1}=B_j\). Este proceso tiene media 0, varianza 1 e invariancia de ley bajo desplazamientos de dos unidades. \(K_Z(t+1,t)=1\) para \(t\) par y 0 para \(t\) impar. Si \(Y_t=\mu_{t\bmod2}+\sigma_{t\bmod2}Z_t\) con \(\mu_0=20,\mu_1=35,\sigma_0=2,\sigma_1=4\) en unidades ilustrativas de concentración, la estandarización recupera \(Z_t\) exactamente y conserva la alternancia. Con un período fijo de dos se puede modelar esa segunda estructura por una covarianza dependiente de fase y desfase. Ni un promedio sobre fases ni un único \(K(h)\) describe por completo el contraejemplo.

**Cotejo bibliográfico.** Wilks, §8.1.1, pp. **337–338 / PDF 356–357**, propone retirar ciclos de media o escala y estratificar para aproximar un régimen estacionario. Su descripción aplicada se interpreta como estrategia que requiere comprobación de la covarianza residual, no como un teorema de suficiencia. Von Storch–Zwiers, *Statistical Analysis in Climate Research*, 1.ª ed., 1999, edición electrónica local de 2003, §15.4, pp. **346–347 / PDF 357–358**, introduce momentos dependientes de un ciclo externo y un modelo POP con coeficientes periódicos, def. 15.4.1 y ec. (15.24). La periodicidad de los coeficientes por sí sola no impone periodicidad de la ley si la inicialización o el forzamiento son incompatibles con ella. Las condiciones de invariancia por desplazamiento de esta ficha son la formalización adoptada y los contraejemplos son propios. [Wilks, p. 338](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/Wilks2006_PDF357.png) · [Von Storch–Zwiers, §15.4](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/VonStorch1999_PDF358.png)

**Relación con PM₂,₅ y validación.** La evolución de la capa límite, las emisiones y otros mecanismos de 2.3 motivan estudiar la fase diurna. La unidad deja separadas la modulación de la media, la de la variabilidad y la de la dependencia entre tiempos. Antes de diagnosticar una de ellas debe fijarse el calendario y la fila observacional, comprobar la cobertura por fase y considerar la contribución de ventanas de adquisición o agregación. Los números del ejemplo no representan Paraguay ni las series de la tesis. Validar la igualdad de ley por período y la diferencia de covarianza a desfase uno.

## Evidencia y controles reproducibles

Se inspeccionaron visualmente **35 páginas**. El manifiesto registra la procedencia y las huellas de los ejemplares y de las imágenes. Corresponden a 31 comparaciones textuales con las extracciones de Carbon y tres PNG de Hamilton reproducidos byte a byte. La página PDF 242 de Brockwell–Davis (2016) se obtuvo del ejemplar local. Los controles nuevos son exactos y conservan separados los ejemplos analíticos de los diagnósticos empíricos. [Manifiesto del cotejo](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/manifest_cotejo.tsv) · [Herramientas](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/registro_herramientas.txt) · [Resultados de los controles](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/resultado_comprobaciones.txt)

**Figura de investigación.** El panel (a) representa únicamente desfases discretos de salida de la ACF de promedios de cinco muestras de ruido blanco para \(d=1,2,5\). Los símbolos concéntricos indican valores coincidentes. El panel (b) muestra \(K_Z(s,t)\) para los índices \(0,\ldots,7\) del ejemplo de dos fases tras estandarizar. Las celdas enmarcadas son \(K_Z(1,0)\) y \(K_Z(2,1)\), con igual desfase y valores diferentes. Se verificó la legibilidad del renderizado y la reproducción byte a byte del PDF en dos escrituras del generador. Esta figura documenta los contraejemplos de trabajo. [Figura PDF](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/ejemplos_dependencia_temporal.pdf) · [Vista PNG](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/ejemplos_dependencia_temporal.png) · [Generador](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/generar_figura.py)

~~~bash
cd /home/dbaez/investigacion_tesis/IA/C1/CODEX
python3 unidad02/reproducir_cotejo.py
python3 unidad02/comprobar_resultados.py
PYTHONDONTWRITEBYTECODE=1 PYTHONNOUSERSITE=1 python3 unidad02/generar_figura.py
~~~

[Script del cotejo](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/reproducir_cotejo.py) · [Script de controles exactos](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/comprobar_resultados.py)

## Dictamen independiente solicitado

| Prioridad | Ficha y comprobación | Fuente o evidencia mínima |
|---|---|---|
| Alta | **01–02.** Verificar las exigencias \(L^1\) y \(L^2\), la implicación estricta a débil, el caso gaussiano incluso degenerado y el contraejemplo de módulos. | Shumway–Stoffer, pp. **18–19, 22–23 y 27–28 / PDF 31–32, 35–36 y 40–41**, defs. 1.1–1.2, 1.6–1.7 y 1.13. |
| Alta | **03.** Paridad, admisibilidad y reconstrucción gaussiana; comprobar el valor \(-1/5\). Separar la frase incorrectamente generalizada de la condición formal en Hamilton. | Brockwell–Davis (2016), **41–42 / PDF 55–56**, teorema 2.1.1 y ejemplo 2.1.1. Durrett, **464 / PDF 472**, A.3.1. Hamilton, **47 y 279 / PDF 61 y 293**, (3.1.16), texto tras (10.5.5) y prop. 10.5. |
| Alta | **04.** Comprobar \(\Gamma(-h)=\Gamma(h)^\mathsf T\), el signo del retardo de un canal y la semidefinición del conjunto de bloques. | Brockwell–Davis (2016), **232–234 / PDF 242–244**, (8.2.1)–(8.2.8). Shumway–Stoffer, **25–27 y 34–35 / PDF 38–40 y 47–48**, (1.26)–(1.28) y (1.42)–(1.47). |
| Alta | **05 y 07.** Verificar la dependencia con escala común y el caso de medias de ventanas disjuntas. Comprobar el recuento \((M-d|k|)_+\) y su contraste con una entrada dependiente o un submuestreo. | Brockwell–Davis (2016), **14 / PDF 29**, ejemplos 1.4.1–1.4.2. Shumway–Stoffer, **20 / PDF 33**, (1.13). Hsieh, **402 / PDF 423**, (11.94)–(11.96). Registro de Carbon y controles nuevos de esta unidad. |
| Alta | **06.** Alcance puntual del nulo de referencia, cuarto momento, desfases fijos y contraejemplo de normalización variable. | Shumway–Stoffer, **29–30 / PDF 42–43**, nota 5 y propiedades 1.1–1.2, **520 / PDF 531**, (A.49), y **524–525 / PDF 535–536**, A.7 y (A.54). |
| Alta | **08.** Periodicidad de ley frente a periodicidad observada. Verificar la equivalencia sobre \(K_Z\) y el contraejemplo después de estandarizar. | Wilks, **337–338 / PDF 356–357**, §8.1.1. Von Storch–Zwiers, **346–347 / PDF 357–358**, §15.4 y (15.24). Control exacto de las dos fases. |
| Para la etapa de datos | Estructura observacional, significados de los huecos, relojes y soportes de las variables; compatibilidad de la regla de agregación y la interpretación de desfases. | Unidad 01 y adenda; cotejo con la documentación de las fuentes cuando esté establecida. |

La decisión pendiente es cuáles contraejemplos pasarán a la futura exposición. El mínimo distingue cambios de ley, asociación lineal y dependencia inducida por el operador observacional. Quedan abiertas la caracterización empírica de las series, la representación temporal de los productos disponibles y la validez de sus estimadores a partir de una realización.
