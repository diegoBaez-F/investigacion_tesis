# C1 · Unidad 03 · Esperanza condicional y geometría de la predicción

Informe de investigación para validación independiente. Se conserva el objeto de las Unidades 01 y 02. \(Y\) representa el registro procesado de concentración de PM₂,₅ en un receptor durante un intervalo especificado. \(X\) puede reunir otros registros y covariables. El espacio de probabilidad es \((\Omega_{\mathrm{prob}},\mathscr F,\mathbb P)\), y \(\mathscr G\subseteq\mathscr F\) representa la información elegida. La historia observacional \(\mathscr H_k\) de la Unidad 01 es un caso posible. Su elección como información condicionante requiere identificar qué datos contiene. Los parámetros instrumentales y temporales siguen siendo simbólicos.

El operador de observación vincula el campo atmosférico con la lectura y el registro. El condicionamiento utiliza la ley conjunta de variables ya definidas y una sub-σ-álgebra. El acceso efectivo determina qué registros pueden integrar esa información en un uso determinado. La separación establecida en la [Unidad 01](INVESTIGACION_C1_UNIDAD_01.md) y su [adenda](ADENDA_C1_UNIDAD_01.md) se mantiene aquí. Los ejemplos son poblacionales o idealizados y no caracterizan la serie de la tesis.

## Fuentes y comprobación documental

Cada localizador distingue página impresa y página física del PDF, contada desde 1. Se cotejaron pasajes delimitados. El [manifiesto](unidad03/manifest_cotejo.tsv) identifica los ejemplares originales, páginas y huellas SHA-256. Se contrastaron 20 páginas con materiales existentes de Carbon. Los 8 PNG de Williams y Brockwell–Davis (1987) coinciden byte por byte con renderizados de Carbon. En las otras 12 páginas con contraste, el texto coincide al omitir espacios. La concordancia de texto se utilizó como control de procedencia y la lectura de enunciados y ecuaciones se hizo sobre las páginas renderizadas. Las tres páginas restantes corresponden a Grimmett–Stirzaker y Boyd–Vandenberghe.

| Clave local y edición | Pasajes examinados | Función |
|---|---|---|
| **Durrett2019.** Rick Durrett, *Probability: Theory and Examples*, 5.ª ed., versión de autor fechada el 11 de enero de 2019 | §4.1, pp. **205–207 / PDF 213–215**. §§4.1.2–4.1.3, pp. **210–215 / PDF 218–223** | Existencia, propiedades, proyección y núcleos |
| **Williams1991.** David Williams, *Probability with Martingales*, 1.ª ed., reimpresión 2010 | §§9.2–9.4, pp. **84–85 / PDF 98–99**. §9.7, p. **88 / PDF 102**. §§10.1–10.2, p. **93 / PDF 107** | Versiones, propiedades, geometría e historia natural |
| **Brockwell1987.** Peter J. Brockwell y Richard A. Davis, *Time Series: Theory and Methods*, 1.ª ed. | §2.7, pp. **62–65 / PDF 73–76** | Proyección, predicción afín y ejemplo cuadrático |
| **Brockwell2016.** Brockwell y Davis, *Introduction to Time Series and Forecasting*, 3.ª ed. | §2.1, p. **40 / PDF 54** | Observación única y comparación de predictores en series temporales |
| **Grimmett2001.** Geoffrey Grimmett y David Stirzaker, *Probability and Random Processes*, 3.ª ed. | §4.6, pp. **104–105 / PDF 115–116** | Densidades condicionales y sus hipótesis |
| **Shumway2011.** Robert H. Shumway y David S. Stoffer, *Time Series Analysis and Its Applications: With R Examples*, 3.ª ed. | Ap. B, §B.1, pp. **527–528 / PDF 538–539** | Ampliación puntual para completitud, proyección y ecuaciones normales |
| **Boyd2004.** Stephen Boyd y Lieven Vandenberghe, *Convex Optimization*, 1.ª ed., séptima impresión corregida de 2009 | Ap. A, §A.5.4, p. **649 / PDF 663**, apartado «Pseudo-inverse» | Ampliación puntual para la pseudoinversa y la solución de norma mínima |

Las igualdades entre variables aleatorias y las desigualdades entre versiones se entienden casi seguramente, salvo indicación expresa. Las demostraciones siguientes están reconstruidas con la notación de C1. Se identifican por separado las extensiones y los contraejemplos.

## C1-U03-01 · Definición, existencia y unicidad en \(L^1\)

**Pregunta.** ¿Qué resultado permite resumir \(Y\) mediante la información contenida en \(\mathscr G\)?

**Resultado bibliográfico e hipótesis.** Para \(Y\) real con \(\mathbb E|Y|<\infty\), una versión de \(m=\mathbb E[Y\mid\mathscr G]\) es integrable y \(\mathscr G\)-medible y satisface
\[
 \int_H m\,\mathrm d\mathbb P=\int_H Y\,\mathrm d\mathbb P
 \qquad(H\in\mathscr G).
\]
Existe y es única salvo igualdad casi segura. Durrett, §4.1, pp. **205–207 / PDF 213–215**, condiciones (i)–(ii) y prueba de existencia. Williams, §9.2, p. **84 / PDF 98**, condiciones (a)–(c). [Durrett, inicio de §4.1](unidad03/evidencia/Durrett2019_PDF213.png) · [Williams, definición](unidad03/evidencia/Williams1991_PDF098.png)

**Reconstrucción.** En \((\Omega_{\mathrm{prob}},\mathscr G)\), las medidas positivas finitas \(\nu_\pm(H)=\mathbb E[\mathbf1_H Y^\pm]\) son absolutamente continuas respecto de \(\mathbb P|_{\mathscr G}\). Radon–Nikodym da densidades \(\mathscr G\)-medibles e integrables \(m_\pm\). Su diferencia \(m=m_+-m_-\) verifica la identidad. Para dos versiones \(m,m'\), se prueba con \(H=\{m-m'>1/n\}\) y con el evento de desigualdad inversa. La integral de la diferencia vale cero en cada evento, por lo que ambos deben ser nulos. Una unión numerable da la unicidad casi segura.

**Caso límite y aplicación.** El Pareto de la Unidad 02 con índice \(3/2\) da un \(Y\in L^1\setminus L^2\). Si \(\mathscr G=\sigma(Y)\), su esperanza condicional es \(Y\) y tampoco está en \(L^2\). Si \(\mathscr G\) es trivial, la esperanza condicional es la constante finita \(\mathbb E Y\), que sí está en \(L^2\). El ejemplo delimita el teorema y no asigna colas de Pareto al registro de PM₂,₅. \(Y\) sigue siendo el registro aleatorio de interés. \(m\) es un resumen determinado por la información especificada y por la ley empleada.

**Validación.** Verificar la restricción de las medidas a \(\mathscr G\), la integrabilidad garantizada por la finitud y el alcance de la unicidad. Separar esta existencia en \(L^1\) de la existencia de una ley condicional regular.

## C1-U03-02 · Condicionar respecto de observaciones

**Pregunta.** ¿Cuándo se puede escribir una esperanza condicional como función de los valores observados?

**Resultado bibliográfico e hipótesis.** Para un regresor real o un vector medible \(X\in\mathbb R^d\), se abrevia \(\mathbb E[Y\mid X]=\mathbb E[Y\mid\sigma(X)]\). Todo representante real medible respecto de \(\sigma(X)\) se puede factorizar como \(f(X)\), con \(f\) boreliana. La factorización Doob–Dynkin se usa aquí para una salida real. Williams la ilustra para una historia finita en §§10.1–10.2, p. **93 / PDF 107**. Brockwell–Davis (1987) describen el espacio de funciones borelianas en §2.7, pp. **63–64 / PDF 74–75**, (2.7.10)–(2.7.12). Durrett aplica la factorización en la prueba del teorema 4.1.18, p. **215 / PDF 223**. [Williams](unidad03/evidencia/Williams1991_PDF107.png) · [Brockwell–Davis](unidad03/evidencia/Brockwell1987_PDF074.png) · [Durrett](unidad03/evidencia/Durrett2019_PDF223.png)

**Reconstrucción.** La familia de preimágenes \(X^{-1}(B)\) de borelianos \(B\) ya es una σ-álgebra. Por ello, cada indicador de \(\sigma(X)\) se factoriza mediante un indicador boreliano del valor de \(X\). Las combinaciones finitas dan el resultado para funciones simples. Se aproxima una variable real medible por simples, se toma su límite en el espacio de valores de \(X\) donde exista y sea finito, y se asigna un valor fijo fuera de ese conjunto boreliano. Si se usa la completación por nulos, una variable real medible respecto de ella tiene una versión medible respecto de la σ-álgebra original, por aproximación mediante simples y sustitución de los conjuntos completados por representantes originales. En ese caso la factorización de la variable se afirma casi seguramente.

**Caso límite y aplicación.** Si \(f(X)\) y \(g(X)\) son versiones de la misma esperanza condicional, \(f=g\) solo \(\mathbb P_X\)-casi en todas partes. En particular, en un valor de \(x\) de probabilidad nula, la ley conjunta no fija por sí sola el valor puntual de \(f(x)\). La historia acumulada \(\mathscr H_k\) y un vector de covariables seleccionado pueden generar σ-álgebras distintas. La factorización tampoco establece a qué hora se puede acceder a los registros usados para construir \(X\).

**Validación.** Comprobar la distinción entre factorización de un representante para \(\sigma(X)\), versión para su completación y valores en el espacio de los regresores.

## C1-U03-03 · Propiedades y control de integrabilidad

**Pregunta.** ¿Qué operaciones se pueden realizar antes y después de condicionar?

**Resultado bibliográfico e hipótesis.** Para \(Y,Y_1,Y_2\in L^1\), se aplican linealidad con coeficientes deterministas, positividad, monotonía, conservación de \(\mathbb E Y\) y fijación de variables ya \(\mathscr G\)-medibles. Si \(\sigma(Y)\) es independiente de \(\mathscr G\), se obtiene \(\mathbb E[Y\mid\mathscr G]=\mathbb E Y\). Para \(\mathscr G_0\subseteq\mathscr G_1\),
\[
 \mathbb E[\mathbb E(Y\mid\mathscr G_1)\mid\mathscr G_0]
 =\mathbb E(Y\mid\mathscr G_0)
 =\mathbb E[\mathbb E(Y\mid\mathscr G_0)\mid\mathscr G_1].
\]
Williams, §9.7, p. **88 / PDF 102**, propiedades (a)–(k). Durrett, §4.1.2, pp. **210–213 / PDF 218–221**, teoremas 4.1.9–4.1.14 y (4.1.5). [Williams](unidad03/evidencia/Williams1991_PDF102.png) · [Durrett, torre y factores](unidad03/evidencia/Durrett2019_PDF220.png)

**Comprobación por la definición.** En la combinación lineal y en la fijación se verifican directamente la medibilidad y la igualdad de integrales. Para \(Y\ge0\), tomar el evento donde la versión es negativa contradice la igualdad de integrales si el evento tiene probabilidad positiva. La monotonía resulta al aplicar este argumento a \(Y_2-Y_1\). El evento \(\Omega_{\mathrm{prob}}\) da la esperanza total. La independencia da \(\mathbb E[Y\mathbf1_H]=\mathbb E Y\,\mathbb P(H)\) para todo \(H\in\mathscr G\), como se comprueba primero para indicadores de \(\sigma(Y)\) y luego para \(Y^\pm\). Para la primera igualdad de torre se verifica la identidad integral en eventos de \(\mathscr G_0\), que pertenecen también a \(\mathscr G_1\). La segunda resulta de que la versión interior ya es \(\mathscr G_1\)-medible.

**Factores medibles.** Si \(H\) es real, \(\mathscr G\)-medible y finito casi seguramente, \(Y\in L^1\) y \(HY\in L^1\), entonces
\[
 \mathbb E[HY\mid\mathscr G]=H\,\mathbb E[Y\mid\mathscr G].
\]
Para \(H=\mathbf1_B\), \(B\in\mathscr G\), basta probar la definición en la intersección con \(B\). Se extiende a factores simples y, por aproximación acotada, a factores acotados. Con \(|H|\wedge n\) y \(|Y|\), la convergencia monótona da \(\mathbb E[|H|\mathbb E(|Y|\mid\mathscr G)]=\mathbb E|HY|\). La desigualdad \(|m|\le\mathbb E(|Y|\mid\mathscr G)\) sigue de monotonía. Por ello \(Hm\in L^1\) y la truncación de \(H\) permite pasar a la identidad general por convergencia dominada en las integrales. \(H,Y\in L^1\) por separado no bastan. En \((0,1)\) uniforme, \(H(s)=Y(s)=s^{-1/2}\) da un producto \(s^{-1}\) no integrable.

**Jensen condicional.** Para \(\phi:\mathbb R\to\mathbb R\) convexa finita, \(Y,\phi(Y)\in L^1\), se obtiene \(\phi(m)\le\mathbb E[\phi(Y)\mid\mathscr G]\). Se puede escribir \(\phi\) como supremo de una familia numerable de minorantes afines de soporte. La monotonía y la linealidad aplicadas a cada minorante dan las desigualdades sobre un conjunto común de probabilidad uno. Al tomar su supremo se obtiene el resultado. La integrabilidad de \(\phi(m)\) sigue del minorante afín y de la cota superior integrable. Para \(\phi(v)=v^2\), \(Y\in L^2\) implica \(m^2\le\mathbb E[Y^2\mid\mathscr G]\) y \(\|m\|_2\le\|Y\|_2\). El requisito \(Y\in L^2\) basta para la interpretación geométrica de la ficha 05. [Durrett, Jensen](unidad03/evidencia/Durrett2019_PDF219.png)

**Aplicación y validación.** Antes de extraer un factor calculado a partir de covariables, comprobar su medibilidad y la integrabilidad del producto. Comprobar también la inclusión de las historias al aplicar la torre. Estas son propiedades de la información modelada y no sustituyen la verificación de disponibilidad.

## C1-U03-04 · De probabilidades de eventos a distribuciones condicionales regulares

**Pregunta.** ¿Cuándo se puede representar conjuntamente la incertidumbre condicional de \(Y\)?

**Resultado bibliográfico e hipótesis.** Para cualquier \(B\) medible del espacio de valores \((S,\mathcal S)\) de \(Y\), \(\mathbb P(Y\in B\mid\mathscr G)=\mathbb E[\mathbf1_{\{Y\in B\}}\mid\mathscr G]\) tiene versiones. Una distribución condicional regular organiza esas versiones mediante \(K(\omega,B)\). Para cada \(B\), \(K(\cdot,B)\) es \(\mathscr G\)-medible y satisface la identidad de probabilidad condicional. En un mismo conjunto de probabilidad uno, \(K(\omega,\cdot)\) es una medida de probabilidad. Si \(S\) es no vacío, se puede fijar una medida, por ejemplo una masa puntual, en el conjunto excepcional \(\mathscr G\)-medible para obtener un núcleo definido para todo \(\omega\).

Si el espacio de valores de \(Y\) es boreliano estándar, en particular \(\mathbb R^d\) con su σ-álgebra boreliana, esta condición es suficiente para obtener un núcleo para toda sub-σ-álgebra \(\mathscr G\) del espacio de probabilidad de partida. No se exige aquí que \(\Omega_{\mathrm{prob}}\) sea boreliano estándar. Si \(\mathscr G=\sigma(X)\) para \(X\) euclídeo, se puede elegir una versión \(K_X(x,B)\) como núcleo en el espacio de valores de \(X\). Durrett, §4.1.3, pp. **214–215 / PDF 222–223**, definición, teoremas 4.1.16–4.1.18. El autor formula la condición mediante espacios mediblemente isomorfos a un boreliano de \(\mathbb R\). [Durrett, definición e integración](unidad03/evidencia/Durrett2019_PDF222.png) · [Durrett, existencia](unidad03/evidencia/Durrett2019_PDF223.png)

**Reconstrucción del paso decisivo.** En el caso real se eligen versiones para los eventos \(\{Y\le q\}\), \(q\in\mathbb Q\). La monotonía, las condiciones de límite 0 y 1 en las colas y la regularización por la derecha se obtienen mediante familias numerables y convergencia monótona. Si \(k_q(\omega)\) denota la versión elegida para cada \(q\) racional, se usa \(F_\omega(y)=\inf_{q>y,\ q\in\mathbb Q} k_q(\omega)\). Sobre un único conjunto de probabilidad uno, \(F_\omega\) es función de distribución. La probabilidad que induce conserva las identidades en los semiejes y, por el argumento de clases monótonas o \(\pi\)-\(\lambda\), en todos los borelianos. Si el valor se ha codificado en un subconjunto boreliano de \(\mathbb R\), el núcleo le asigna masa uno casi seguramente y se puede volver al espacio original. La unicidad de dos núcleos se prueba sobre una clase determinante numerable y se extiende a las probabilidades completas fuera de un conjunto nulo común. Para \(\sigma(X)\), se factorizan las versiones de los semiejes y se aplica la misma construcción bajo \(\mathbb P_X\).

**Distinción lógica.** El cotejo de §4.1.3 respalda el dictamen de la [revisión comparativa de C1](REVISION_COMPARATIVA_C1.md) sobre existencia suficiente y versiones simultáneas. La existencia de cada esperanza condicional individual en \(L^1\) no exige la construcción de un núcleo. Elegir versiones por separado para una familia no numerable de eventos no garantiza aditividad numerable en un conjunto común. La condición boreliana estándar tampoco es necesaria para cada par \((Y,\mathscr G)\). Con \(\mathscr G\) trivial, el núcleo constante igual a la ley de \(Y\) funciona en cualquier espacio de valores medible. Si se dispone de un núcleo e \(Y\) es real integrable, \(\mathbb E[Y\mid\mathscr G]=\int y\,K(\omega,\mathrm dy)\) casi seguramente, por extensión desde indicadores a simples y a \(Y^\pm\). La media así obtenida no determina la ley.

**Casos comprobados.**

- Si \(X\) es discreto y \(\mathbb P(X=x)>0\), \(K_X(x,B)=\mathbb P(Y\in B,X=x)/\mathbb P(X=x)\). La ley de \(Y\) condicionada de esta manera puede ser discreta, continua o mixta.
- Si \((X,Y)\) tiene densidad conjunta, para \(0<f_X(x)<\infty\) se usa \(f_{Y\mid X}(y\mid x)=f_{X,Y}(x,y)/f_X(x)\), con \(f_X\) obtenida por integración. La integración del cociente contra \(f_X(x)\) recupera la probabilidad conjunta sobre productos de conjuntos por Fubini–Tonelli. Así se justifica la versión sin necesitar un límite puntual de cocientes de intervalos en cada \(x\). Grimmett–Stirzaker, §4.6, pp. **104–105 / PDF 115–116**, definiciones (1)–(2) y teorema (5). [Densidad condicional](unidad03/evidencia/Grimmett2001_PDF115.png) · [Esperanza total](unidad03/evidencia/Grimmett2001_PDF116.png)
- Como construcción propia de una ley mixta, \(X,V,W\) son uniformes independientes en \((0,1)\) y \(Y=0\) si \(V\le X\), \(Y=W\) en otro caso. \(K_X(x,\cdot)=x\delta_0+(1-x)\operatorname{Unif}(0,1)\) para \(0<x<1\). Los átomos condicionales son compatibles con \(X\) continuo. Aquí \(\mathbb P(Y=0)=1/2\), por lo que la ley conjunta no tiene densidad respecto de la medida de Lebesgue en el plano.

**Aplicación y validación.** El núcleo proporciona probabilidades condicionales de intervalos o excedencias relativas al registro definido. El caso mixto ilustra el tipo de ley que podría aparecer tras un procesamiento instrumental, sin atribuirlo al sistema de la tesis. Verificar el espacio al que se aplica la condición de existencia, el conjunto común de probabilidad uno y la diferencia entre una versión respecto de la ley de \(X\) y una fórmula puntual en todo \(x\).

## C1-U03-05 · Geometría de \(L^2\), residuo y varianza total

**Pregunta.** ¿En qué espacio actúa la esperanza condicional como proyección y qué expresa la ortogonalidad?

**Resultado bibliográfico e hipótesis.** En \(L^2(\mathscr F)\) real se identifican variables iguales casi seguramente. Con \(\langle U,V\rangle=\mathbb E[UV]\) y \(\|U\|_2^2=\mathbb E U^2\) se obtiene un espacio de Hilbert. La clase de variables con representante \(\mathscr G\)-medible, \(L^2(\mathscr G)\), es un subespacio lineal cerrado. El teorema de proyección da una descomposición única en un elemento del subespacio y un residuo ortogonal. Shumway–Stoffer, §B.1, pp. **527–528 / PDF 538–539**, teorema B.1 y (B.3)–(B.5). Durrett, §4.1.2, p. **213 / PDF 221**, teorema 4.1.15 y Fig. 4.1. Williams, §9.4, p. **85 / PDF 99**. [Shumway–Stoffer](unidad03/evidencia/Shumway2011_PDF539.png) · [Durrett](unidad03/evidencia/Durrett2019_PDF221.png) · [Williams](unidad03/evidencia/Williams1991_PDF099.png)

**Cerradura y proyección.** Cualquier sucesión de representantes \(\mathscr G\)-medibles convergente en \(L^2(\mathscr F)\) tiene una subsucesión que converge casi seguramente al límite en \(L^2\). Se obtiene, por ejemplo, eligiendo errores cuadrados sumables y aplicando Markov y Borel–Cantelli a los umbrales \(1/n\) fijos, uno por vez. El conjunto donde la subsucesión converge finitamente es \(\mathscr G\)-medible. El límite allí, extendido por cero en el complemento, es un representante \(\mathscr G\)-medible. La prueba funciona incluso sin completar la σ-álgebra. En el teorema de proyección, la identidad del paralelogramo vuelve de Cauchy a una sucesión minimizante usando que el punto medio de dos candidatos pertenece al subespacio. La cerradura y la completitud dan un minimizador. Variarlo en la dirección de cualquier elemento del subespacio obliga a que el término lineal del error cuadrático sea cero y establece la ortogonalidad.

**Reconstrucción en \(L^2\).** La ficha 03 muestra que \(m=\mathbb E[Y\mid\mathscr G]\) pertenece a \(L^2(\mathscr G)\) si \(Y\in L^2(\mathscr F)\). Cauchy–Schwarz garantiza \(VY\in L^1\) para \(V\in L^2(\mathscr G)\). Extrayendo \(V\) y tomando esperanza se obtiene
\[
 \langle Y-m,V\rangle=0,\qquad
 \mathbb E[(Y-V)^2]=\mathbb E[(Y-m)^2]+\mathbb E[(m-V)^2].
\]
La segunda identidad resulta al expandir \(Y-V=(Y-m)+(m-V)\). \(m\) es el único minimizador en \(L^2\) como clase de igualdad casi segura. Un candidato medible con error cuadrático finito cae en \(L^2\) por \(V=Y-(Y-V)\). Con \(V=\mathbb E Y\) y la esperanza total,
\[
 \operatorname{Var}(Y)
 =\mathbb E[\operatorname{Var}(Y\mid\mathscr G)]
  +\operatorname{Var}\!\bigl(\mathbb E[Y\mid\mathscr G]\bigr),\qquad
 \operatorname{Var}(Y\mid\mathscr G)
 =\mathbb E[(Y-m)^2\mid\mathscr G]
 =\mathbb E[Y^2\mid\mathscr G]-m^2 .
\]
La última igualdad exige los productos integrables ya justificados. Es una descomposición poblacional.

**Límite, aplicación y validación.** Un residuo ortogonal a todo \(L^2(\mathscr G)\) tiene media condicional cero. Su distribución puede seguir dependiendo de la información. La ficha 08 da un residuo que comparte con la historia la misma amplitud aleatoria. Validar la cerradura, el dominio \(L^2\) y la distinción entre media residual condicional nula e independencia. La incertidumbre residual de un registro de PM₂,₅ no queda descrita solo por esta condición sobre su media.

## C1-U03-06 · Predictor afín, ecuaciones normales y singularidad

**Pregunta.** ¿Cómo se proyecta \(Y\) si se admiten solo funciones afines de un vector finito de observaciones?

**Resultado bibliográfico e hipótesis.** Sean \(Y,X_1,\ldots,X_d\in L^2\), con \(X\) un vector columna. \(\mathcal A_X=\operatorname{span}\{1,X_1,\ldots,X_d\}\) es lineal como conjunto de variables de \(L^2\) y cerrado por dimensión finita. Sus elementos son funciones afines de \(X\), incluidos los casos constantes. El teorema de proyección da un predictor \(\ell=a+b^\mathsf T X\). Brockwell–Davis (1987), §2.7, p. **64 / PDF 75**, (2.7.13)–(2.7.15). Shumway–Stoffer, §B.1, p. **528 / PDF 539**, (B.6). Boyd–Vandenberghe, §A.5.4, p. **649 / PDF 663**, pseudoinversa mediante SVD compacta y solución de norma euclidiana mínima. [Brockwell–Davis](unidad03/evidencia/Brockwell1987_PDF075.png) · [Boyd–Vandenberghe](unidad03/evidencia/Boyd2004_PDF663.png)

**Ecuaciones centradas.** La ortogonalidad a \(1\) da \(a=\mu_Y-b^\mathsf T\mu_X\). La ortogonalidad a \(X-\mu_X\) produce
\[
 \Sigma_X b=c_{XY},\qquad
 \Sigma_X=\mathbb E[(X-\mu_X)(X-\mu_X)^\mathsf T],\qquad
 c_{XY}=\mathbb E[(X-\mu_X)(Y-\mu_Y)] .
\]
\(\Sigma_X\) es simétrica semidefinida positiva, pues \(v^\mathsf T\Sigma_Xv=\mathbb E[(v^\mathsf T(X-\mu_X))^2]\). Si es invertible, \(b=\Sigma_X^{-1}c_{XY}\). Si es singular, \(v\in\ker\Sigma_X\) implica \(v^\mathsf T(X-\mu_X)=0\) casi seguramente y \(v^\mathsf T c_{XY}=0\). Así \(c_{XY}\in(\ker\Sigma_X)^\perp=\operatorname{Im}\Sigma_X\). El sistema es compatible incluso cuando todos los regresores son constantes.

**Pseudoinversa y reconstrucción propia.** Para la matriz poblacional simétrica semidefinida positiva, \(\Sigma_X^+\) invierte los autovalores positivos y asigna cero al núcleo. Por compatibilidad, \(b^\dagger=\Sigma_X^+c_{XY}\) resuelve exactamente las ecuaciones normales. Las soluciones son \(b^\dagger+v\) con \(v\in\ker\Sigma_X\). Todas producen la misma variable \(\mu_Y+b^\mathsf T(X-\mu_X)\) casi seguramente. \(b^\dagger\) minimiza la norma euclidiana de las pendientes en el problema centrado, sin que ello establezca la norma mínima del vector conjunto \((a,b)\). La pseudoinversa no requiere invertibilidad. La truncación numérica de autovalores pequeños sería una decisión distinta de la solución exacta tratada aquí.

**Ejemplo exacto.** \(V\) y \(E\) son signos simétricos independientes, \(X=(V,2V+1)^\mathsf T\), \(Y=3V+E\). Se obtiene
\[
 \Sigma_X=\begin{pmatrix}1&2\\2&4\end{pmatrix},\quad
 c_{XY}=\begin{pmatrix}3\\6\end{pmatrix},\quad
 \Sigma_X^+=\Sigma_X/25.
\]
Todas las soluciones cumplen \(b_1+2b_2=3\), \(a=-b_2\), y dan \(\ell=3V\) con error cuadrático medio (ECM) igual a 1. Para la pseudoinversa, \(b^\dagger=(3/5,6/5)^\mathsf T\) y \(a^\dagger=-6/5\). Se verificaron por aritmética exacta las cuatro identidades de Penrose. [Comprobaciones](unidad03/resultado_comprobaciones.txt)

**Aplicación y validación.** Una covariable repetida o una combinación afín exacta de otras puede volver indeterminados los coeficientes sin alterar la proyección poblacional. Verificar el centrado, la orientación de \(c_{XY}\), la compatibilidad y el alcance de la unicidad. Esta deducción no supone redundancias concretas en los datos de la tesis.

## C1-U03-07 · Predicción afín y esperanza condicional con el mismo vector

**Pregunta.** ¿Qué se pierde al restringir la forma del predictor si la información observada es la misma?

**Resultado y comprobación.** Para \(Y,X_1,\ldots,X_d\in L^2\), \(\mathcal A_X\subseteq L^2(\sigma(X))\). En el espacio mayor se admiten todas las funciones borelianas cuadrado-integrables de \(X\), incluidas las no lineales. Es un subespacio lineal cerrado en el sentido de la ficha 05. Sean \(m=\mathbb E[Y\mid X]\) y \(\ell=P_{\mathcal A_X}Y\). Al aplicar la identidad pitagórica con \(V=\ell\),
\[
 \mathbb E[(Y-\ell)^2]-\mathbb E[(Y-m)^2]=\|m-\ell\|_2^2\ge0.
\]
La igualdad exige y basta que \(m\in\mathcal A_X\) como elemento de \(L^2\). La derivación compara dos clases sobre una única σ-álgebra. Brockwell–Davis (1987), §2.7, pp. **64–65 / PDF 75–76**, argumento y ejemplo 2.7.1. Brockwell–Davis (2016), §2.1, p. **40 / PDF 54**, (2.1.1)–(2.1.4), caso de una observación con varianza positiva. [Brockwell–Davis, 1987](unidad03/evidencia/Brockwell1987_PDF075.png) · [Brockwell–Davis, 2016](unidad03/evidencia/Brockwell2016_PDF054.png)

**Caso gaussiano, incluida la covarianza singular.** El resultado publicado de coincidencia bajo normalidad conjunta se extiende aquí explícitamente a regresores redundantes. Si \((Y,X)\) es conjuntamente gaussiano, admitiendo combinaciones lineales gaussianas degeneradas, se toma cualquier solución de las ecuaciones normales de la ficha 06. El residuo \(R=Y-\ell\) y \(X\) son conjuntamente gaussianos por transformación afín, con \(\mathbb E R=0\) y covarianza cruzada cero. La función característica conjunta es la exponencial gaussiana con forma cuadrática por bloques. La anulación del bloque cruzado separa el producto de las dos funciones características, también si algún bloque es singular. De ahí \(R\perp\!\!\!\perp X\) y \(\mathbb E[R\mid X]=0\), de modo que \(m=\ell\). La normalidad marginal de los componentes no justifica esa factorización. Por ejemplo, para \(G\sim N(0,1)\) y signo simétrico \(S\) independiente, \(G\) y \(SG\) tienen marginales normales y covarianza cero, pero \(|SG|=|G|\) los hace dependientes. Incluso la media condicional puede ser no afín con ambas marginales normales. Si \(X\) es normal estándar y \(Y=b(|X|)X\), con \(b(r)=1\) para \(r\le1\) y \(b(r)=-1\) para \(r>1\), entonces \(Y\) tiene el mismo módulo que \(X\) y, dado el módulo, su signo sigue siendo equiprobable. Así \(Y\) también es normal estándar, pero \(\mathbb E[Y\mid X]=b(|X|)X\) no es afín casi seguramente. La normalidad conjunta es suficiente para \(m=\ell\), pero no necesaria. Con signos independientes \(V,E\) y \(Y=2V+E,\ X=V\), \(\mathbb E[Y\mid X]=2X\) y la ley es discreta.

**Ejemplo publicado y extensión.** Sean \(X,Z\) normales estándar independientes y \(Y=X^2+Z\). Entonces \(m=X^2\), \(\operatorname{Cov}(X,Y)=\mathbb E[X^3]=0\), y el mejor predictor afín es \(\ell=\mathbb E Y=1\). Los momentos \(\mathbb E[X^2]=1\) y \(\mathbb E[X^4]=3\) dan
\[
 \mathbb E[(Y-m)^2]=1,\qquad
 \mathbb E[(Y-\ell)^2]=1+\operatorname{Var}(X^2)=3 .
\]
La diferencia es \(2\). Brockwell–Davis dan ambos ECM en la p. **65 / PDF 76**. Si \(Z\) es un ruido independiente, centrado, con varianza \(\tau^2<\infty\), los ECM pasan a \(\tau^2\) y \(\tau^2+2\) y la diferencia se conserva. Para esta extensión basta \(\mathbb E[Z\mid X]=0\) con \(Z\in L^2\), pues ello garantiza la ortogonalidad a \(X\) y \(X^2-1\). [Ejemplo 2.7.1, continuación](unidad03/evidencia/Brockwell1987_PDF076.png) · [Control exacto de momentos](unidad03/resultado_comprobaciones.txt)

**Aplicación y validación.** Una covariable con covarianza nula con \(Y\) puede modificar la media condicional de manera no lineal. El ejemplo mantiene fija la información \(\sigma(X)\). Su brecha de pérdida compara clases poblacionales y no anticipa el rendimiento de modelos entrenados con datos finitos. Validar el uso de la ley conjunta, la prueba singular y los dos ECM del ejemplo. [Figura de investigación](unidad03/prediccion_afin_condicional.pdf)

## C1-U03-08 · Historia, información adicional y límites de la media condicional

**Pregunta.** ¿La información sobre una distribución condicional siempre altera la predicción de su media?

**Propiedad bibliográfica y deducción geométrica.** Si \(\mathscr G_0\subseteq\mathscr G_1\), sus espacios de variables cuadrado-integrables también están anidados. Las proyecciones cumplen \(P_0P_1=P_1P_0=P_0\). La primera igualdad con \(P_0\) es la torre y la segunda resulta de que \(P_0Y\) ya pertenece a \(L^2(\mathscr G_1)\). Durrett, §4.1.2, p. **212 / PDF 220**, teorema 4.1.13, y Brockwell–Davis (1987), §2.7, p. **63 / PDF 74**, (2.7.7). Esta propiedad se utilizará después para estudiar la información adicional. [Durrett, torre](unidad03/evidencia/Durrett2019_PDF220.png) · [Brockwell–Davis, espacios anidados](unidad03/evidencia/Brockwell1987_PDF074.png)

**Contraejemplo reconstruido.** Se retoma \(U_s=A\varepsilon_s\) de la [Unidad 02](INVESTIGACION_C1_UNIDAD_02.md), con \(A\) equiprobable en \(\{1,2\}\) y signos iid simétricos independientes de \(A\). Sea \(\mathscr H_t=\sigma(U_s:s\le t)\), sobre los índices de historia elegidos, y \(\mathscr L_t=\sigma(A,\varepsilon_s:s\le t)\) para los mismos índices. La historia observacional está contenida en \(\mathscr L_t\). El signo siguiente es independiente de \(\mathscr L_t\), por lo que \(\mathbb E[U_{t+1}\mid\mathscr L_t]=0\) y la torre da \(\mathbb E[U_{t+1}\mid\mathscr H_t]=0=\mathbb E U_{t+1}\). Su ley condicional dada \(\mathscr L_t\) es \((\delta_{-A}+\delta_{+A})/2\).

Si la historia contiene al menos un \(U_s\) completo y sin error, \(A=|U_s|\) y cada signo histórico se recupera de \(U_s/A\). En esta construcción \(\mathscr H_t=\mathscr L_t\) para esos índices. En consecuencia, respecto de la historia observada, el siguiente valor sigue teniendo probabilidades \(1/2\) en \(-A\) y \(+A\), con varianza condicional \(A^2\). Su ley incondicional es uniforme en \(\{-2,-1,1,2\}\), con varianza \(5/2\). Con historia vacía la información observacional es trivial, mientras que una información que contenga \(A\) ya distingue las dos amplitudes. Si se cambiara el operador observacional y dejara de revelar \(A\), se requerirían las probabilidades condicionales de sus valores para describir la mezcla resultante. [Comprobación finita](unidad03/resultado_comprobaciones.txt)

**Ortogonalidad sin independencia.** El residuo del predictor de la media con historia es \(U_{t+1}\). Es ortogonal a cada elemento de \(L^2(\mathscr H_t)\) por la ficha 05. Sin embargo, con una observación previa, el evento \(\{|U_{t+1}|=2\}\) coincide con \(\{|U_s|=2\}\), de probabilidad \(1/2\); la probabilidad conjunta es \(1/2\), frente a \(1/4\) por multiplicación. Este es un caso en el que la historia aporta información sobre la distribución sin alterar su media.

**Aplicación y validación.** Una dependencia estadística puede manifestarse en la dispersión u otras propiedades de la ley condicional sin modificar la media. Incluso si la media cambia, una familia restringida puede carecer de la forma necesaria para aproximarla, como en la ficha 07. El rendimiento de un modelo estimado con datos finitos requiere su propio diseño de evaluación. La elección de información operacional y el resultado completo de aporte incremental quedan para C2 y C7, respectivamente. Validar la independencia del signo futuro respecto de la historia latente, la identificación de \(A\) a partir de una observación y la condición de media nula con distribución cambiante.

## Evidencia reproducible y decisiones de alcance

- [Script de cotejo](unidad03/reproducir_cotejo.py), [manifiesto](unidad03/manifest_cotejo.tsv) y [registro de herramientas](unidad03/registro_herramientas.txt). Las ampliaciones bibliográficas a Shumway–Stoffer y Boyd–Vandenberghe se circunscriben al teorema de proyección y al caso de pseudoinversa.
- [Controles exactos](unidad03/comprobar_resultados.py) y [resultados](unidad03/resultado_comprobaciones.txt). La enumeración de espacios finitos controla los ejemplos y la identidad de la pseudoinversa. Los momentos normales se comprueban mediante su recurrencia exacta \(\mathbb E[X^n]=(n-1)\mathbb E[X^{n-2}]\) para \(n\ge2\), obtenida por integración por partes para \(X\) normal estándar. Estas comprobaciones acompañan las demostraciones analíticas.
- [Figura de investigación](unidad03/prediccion_afin_condicional.pdf) y [generador](unidad03/generar_figura.py). El primer panel muestra las funciones \(x^2\) y \(1\) en el ejemplo de Brockwell–Davis. El segundo descompone el ECM afín \(3=1+2\) en error de la media condicional y distancia cuadrática entre las dos funciones. Los valores pertenecen a un ejemplo matemático sin unidades instrumentales. Es una ayuda para la validación de esta unidad y su eventual inclusión editorial queda abierta. Se comprobó la composición visual y que el PDF no contiene imágenes ráster. En el entorno local de Matplotlib 3.5.1 y NumPy 1.21.5, el PDF fue reproducible byte a byte.
- Se propone que la futura exposición de C1 conserve la definición en \(L^1\), la separación entre media y ley condicional, la geometría en \(L^2\), las dos clases de predictores y un contraejemplo útil para cada distinción que siga siendo necesaria. Las construcciones completas del núcleo y de la pseudoinversa pueden quedar como respaldo científico. Esta propuesta de selección permanece pendiente de validación.

## Prioridades de validación independiente

| Prioridad | Ficha y cuestión | Pasaje exacto y comprobación |
|---|---|---|
| Alta | **01 · Existencia en \(L^1\) y unicidad casi segura** | Durrett §4.1, **205–207 / PDF 213–215**, especialmente la existencia. Williams §9.2, **84 / PDF 98**. Rehacer Radon–Nikodym en \(\mathscr G\) y el ejemplo \(L^1\setminus L^2\). |
| Alta | **03 · Extracción de factores, torre y Jensen** | Durrett §4.1.2, **211–213 / PDF 219–221**, teoremas 4.1.10–4.1.14. Williams §9.7, **88 / PDF 102**. Verificar que \(\mathbb E|HY|<\infty\) junto a \(Y\in L^1\) controla los dos miembros. |
| Alta | **04 · Núcleo regular y conjunto común de versiones** | Durrett §4.1.3, **214–215 / PDF 222–223**, teoremas 4.1.16–4.1.18. Contrastar con Grimmett–Stirzaker §4.6, **104–105 / PDF 115–116**. Validar existencia para el espacio de valores de \(Y\), selección de versiones y caso mixto. |
| Alta | **05 · Cerradura, proyección y varianza total** | Durrett teorema 4.1.15, **213 / PDF 221**. Shumway–Stoffer teorema B.1, **527–528 / PDF 538–539**. Williams §9.4, **85 / PDF 99**. Verificar el representante medible del límite y la descomposición del ECM. |
| Alta | **06–07 · Ecuaciones singulares, igualdad y caso gaussiano degenerado** | Brockwell–Davis (1987) §2.7, **63–65 / PDF 74–76**, (2.7.10)–(2.7.15) y ejemplo 2.7.1. Boyd–Vandenberghe §A.5.4, **649 / PDF 663**. Verificar compatibilidad, pseudoinversa, unicidad de la variable y factorización de la característica singular. Recalcular los ECM 1 y 3. |
| Alta | **08 · Información sobre la distribución y media inalterada** | Durrett 4.1.13, **212 / PDF 220**, y Brockwell–Davis (1987) (2.7.7), **63 / PDF 74**. Reconstrucción a partir de C1-U02-05 y C1-U02-07 sobre amplitud compartida. Verificar la historia mínima, la varianza condicional \(A^2\) y el evento que refuta independencia residual. |
| Complementaria | **02 · Factorización respecto del vector real y completación** | Williams §§10.1–10.2, **93 / PDF 107**. Brockwell–Davis (1987), **63–64 / PDF 74–75**. Durrett 4.1.18, **215 / PDF 223**. Revisar preimágenes borelianas, valores en conjuntos nulos bajo la ley observada, aun dentro de su soporte y distinción con acceso efectivo. |
