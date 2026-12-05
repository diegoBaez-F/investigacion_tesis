# C2-U04 — Predicción probabilística y reglas de puntuación

La unidad estudia qué información identifica una puntuación y bajo qué hipótesis su riesgo esperado distingue la ley pronosticada de la ley verdadera. U01, U02 y U03 cuentan con aprobación científica, incluidos sus informes y adendas. La validación independiente queda diferida como control complementario y no bloqueante.

Para un origen \(n\), se mantiene \(\mathcal G_n=\mathcal G_{u_n}^{\mathrm{disp}}\) con \(u_n\le e_n\). El objetivo \(Y\) sigue siendo el registro de PM₂,₅ bajo el horizonte, el soporte y la versión de verificación declarados en U02. También se considera \(\mathbf Y_n\) cuando el objeto es una trayectoria de varios registros. La ley verdadera condicionada es \(Q_n(\omega,\cdot)=\mathcal L(Y\mid\mathcal G_n)(\omega)\) y la ley emitida se denota \(\widehat P_n\). La versión de verificación satisface el protocolo de U01 y U02. [U01 e información disponible](../U01/INVESTIGACION_C2_U01.md) · [Adenda U01](../U01/ADENDA_C2_U01.md) · [U02 y leyes imagen](../U02/INVESTIGACION_C2_U02.md) · [Adenda U02](../U02/ADENDA_C2_U02.md)

Se recuperan de C1 (2.130)–(2.136) el condicionamiento, la integración respecto de un núcleo y la distinción entre información sobre la media e información sobre la ley completa. U03 proporciona el lenguaje de riesgo, la pérdida pinball y el tratamiento de riesgos infinitos. La auditoría A3 anticipó las tres representaciones de CRPS y la distinción entre marginales y ley conjunta. Las demostraciones de CRPS por cuantiles, el examen de colas e integrabilidad y los controles se desarrollan aquí a partir de esas dependencias. [C1, pp. 95–98 / PDF 96–99](/home/dbaez/tesis_maestria/capitulos/02_procesos_estocasticos.tex) · [U03](../U03/INVESTIGACION_C2_U03.md) · [Adenda U03](../U03/ADENDA_C2_U03.md) · [Auditoría Codex, §2 A3](/home/dbaez/investigacion_tesis/IA/C1/CODEX/confrontacion/arquitectura/AUDITORIA_CODEX_FUNDAMENTOS_IA.md)

## C2-U04-01 — Regla propia, riesgo y admisibilidad

**Pregunta.** ¿Cuándo la distribución verdadera es la única que minimiza una pérdida esperada?

Sean \((E,\mathcal E)\) el espacio de resultados y \(\mathcal P\) una clase declarada de leyes sobre ese espacio. La puntuación individual de un pronóstico \(P\in\mathcal P\) al observar \(y\in E\) es \(S(P,y)\). En toda la unidad se usa la orientación de **pérdida**, con valores menores preferibles. Para una ley verdadera \(Q\), se define
\[
R(P;Q)=\int_E S(P,y)\,Q(\mathrm dy).
\]
La regla es **propia** sobre \(\mathcal P\) si \(R(Q;Q)\le R(P;Q)\) para todo \(P,Q\in\mathcal P\) bajo el dominio de riesgos declarado. Es **estrictamente propia** si esa igualdad solo puede darse con \(P=Q\) como medidas. La definición exige especificar la clase donde se puede verificar el resultado. Si la verdad queda fuera de la clase admitida, la optimización describe un problema restringido y en general no promete recuperar \(Q\).

Cuando los riesgos están definidos, una regla propia tiene entropía generalizada \(H(Q)=R(Q;Q)=\inf_{P\in\mathcal P}R(P;Q)\), el riesgo mínimo alcanzable para \(Q\). Con \(H(Q)\) finita, el exceso asociado es
\[
D_S(Q,P)=R(P;Q)-H(Q)\in[0,+\infty].
\]
Aquí se escribe primero la ley verdadera. Gneiting y Raftery usan una recompensa \(S_{\rm GR}\) que se maximiza, con el pronóstico primero y la verdad después. En su notación \(d_{\rm GR}(P,Q)=S_{\rm GR}(Q,Q)-S_{\rm GR}(P,Q)\), ec. (7). Al tomar \(S=-S_{\rm GR}\), \(H\) cambia de signo y \(D_S(Q,P)=d_{\rm GR}(P,Q)\) donde las diferencias están definidas. La orientación permite comparar todos los ejemplos con la pérdida de U03. En el caso de riesgos finitos y una clase convexa de verdades, \(H\) es cóncava, por ser el ínfimo de funciones afines de \(Q\).

Una pérdida no negativa siempre tiene integral en sentido extendido. Con signo, se necesita que al menos una de las dos partes tenga integral finita para que la esperanza exista en sentido extendido. Si ambas son infinitas, la integral se deja indefinida. Para comparar excesos ordinarios se exige que la resta esté definida, condición que se satisface cuando \(H(Q)\) es finita. Una formulación regular permite \(R(P;Q)=+\infty\) para pronósticos incorrectos con \(H(Q)\) finita. Si todos los riesgos son \(+\infty\), la desigualdad extendida no distingue pronósticos y la resta es indeterminada, como en CE33 para la pérdida cuadrática. Las mismas precauciones rigen si se admiten pérdidas con riesgo mínimo \(-\infty\). Se identificará explícitamente el dominio regular en cada regla.

### Ley emitida como acción dependiente de la información

Se dota \(\mathcal P\) de una \(\sigma\)-álgebra, por ejemplo la generada por las evaluaciones \(P\mapsto P(B)\), \(B\in\mathcal E\). Un núcleo \(\widehat P_n\) con valores en \(\mathcal P\) define una acción \(\mathcal G_n\)-medible en esa estructura. También se requiere una versión de \((\omega,y)\mapsto S(\widehat P_n(\omega),y)\) medible respecto de \(\mathcal G_n\otimes\mathcal E\). Para obtenerla basta la medibilidad conjunta en el pronóstico y el resultado. Para una ley codificada por parámetros, esa condición puede probarse sobre el espacio de parámetros. En particular, para la pérdida logarítmica se requiere una versión de la densidad emitida conjuntamente medible en la información disponible y \(y\). El procedimiento efectivo de emisión sigue las condiciones de procedencia y no anticipación de U01.

Aplicando la integración condicionada de U03-01 al núcleo \(Q_n\), se obtiene
\[
\mathbb E[S(\widehat P_n,Y)\mid\mathcal G_n]
=\int_E S(\widehat P_n(\omega),y)\,Q_n(\omega,\mathrm dy).
\]
Para pérdidas no negativas la identidad admite infinitos. La versión con signo requiere controlar las partes que se integran. Si \(Q_n(\omega,\cdot)\in\mathcal P\) casi seguramente, una regla propia favorece \(Q_n\) punto a punto. Con propiedad estricta y entropía condicionada finita, el empate condicionado implica \(\widehat P_n=Q_n\) casi seguramente como medidas. El paso al exceso poblacional por integración requiere que las esperanzas globales y sus diferencias estén bien definidas, como en U03-01. La ley verdadera actúa como referente matemático aun cuando estimarla sea el problema científico.

La propiedad estricta describe un criterio de minimización poblacional, mientras que la calibración describe una relación entre pronósticos y observaciones. En el caso binario una condición de calibración es \(\mathbb E[J\mid\sigma(p)]=p\), que puede cumplirse con una probabilidad constante que no aprovecha toda \(\mathcal G_n\). CE34 más adelante exhibe este caso. Una puntuación observada en un episodio o su promedio en un conjunto finito de episodios son realizaciones de pérdidas, con variabilidad muestral.

**Trazabilidad.** Gneiting y Raftery, §§1, 2.1–2.2, pp. impresas 359–361 / PDF 1–3, ecs. (1), (6)–(7) y def. 1, fundamenta la definición, la regularidad y el cambio de convención. La formulación condicionada y sus precauciones de integrabilidad se obtienen de C1 (2.130)–(2.132) y U03-01. [C2-DOC-044](../INVENTARIO_DOCUMENTAL_C2.tsv)

## C2-U04-02 — Puntuación de Brier

**Pregunta.** ¿Qué probabilidad minimiza el riesgo cuadrático para un evento y qué cambia al pasar a una decisión de alerta?

Para \(J\in\{0,1\}\), \(P=\mathrm{Bernoulli}(p)\), \(Q=\mathrm{Bernoulli}(q)\) y \(p,q\in[0,1]\), se toma
\[
S_{\mathrm B}(p,j)=(p-j)^2,\qquad
R_{\mathrm B}(p;q)=q(1-p)^2+(1-q)p^2
=q(1-q)+(p-q)^2.
\]
El primer término es el riesgo mínimo y el segundo el exceso. La única probabilidad óptima es \(p=q\) en todo \([0,1]\). Para \(q=0\) el riesgo es \(p^2\), y para \(q=1\) es \((1-p)^2\). Para \(p=0\) y \(p=1\) los riesgos respectivos son \(q\) y \(1-q\). En las cuatro esquinas son cero para acierto cierto y uno para predicción cierta equivocada. La puntuación escalar está entre cero y uno. La suma de cuadrados sobre las dos categorías es
\[
(p-j)^2+\bigl((1-p)-(1-j)\bigr)^2=2(p-j)^2.
\]
Su exceso y su riesgo mínimo se duplican, con la misma decisión óptima. Gneiting y Raftery presentan la versión categórica como recompensa en §3.1, ejemplo 1, p. 363 / PDF 5, y la binaria escalar en la tabla 1, p. 365 / PDF 7. Wilks usa la versión escalar de pérdida en (7.34), p. 284 / PDF 303.

La predicción de \(q_n=\mathbb P(J=1\mid\mathcal G_n)\) y la alerta de U03-04 son acciones en espacios distintos. Brier asigna una pérdida a la probabilidad emitida. Para una acción binaria, el uso de \(q_n\) junto con los costos conduce al umbral de decisión \(c_{\rm FP}/(c_{\rm FP}+c_{\rm FN})\) cuando los costos de acierto son nulos y la suma de los costos de error es positiva. Los costos y el tratamiento de los empates conservan las hipótesis de U03 y su adenda.

**CE34 — Calibración con información no aprovechada.** Sea \(V\) equiprobable en \(\{0,1\}\), disponible al corte, con probabilidades condicionales de evento \(1/4\) y \(3/4\). El pronóstico fijo \(p=1/2\) está calibrado respecto de sí mismo porque \(\mathbb E[J]=1/2\). Su riesgo es \(1/4\), mientras que el pronóstico condicionado a \(V\) tiene riesgo \(3/16\). Otro control con \(p=1/4,\ q=3/4\) da riesgo \(7/16\) y exceso \(1/4\). Se comprueban los valores con aritmética racional al final. [C2-DOC-045 y 050](../INVENTARIO_DOCUMENTAL_C2.tsv)

## C2-U04-03 — Pérdida logarítmica y dominio de la divergencia

**Pregunta.** ¿Cuándo el exceso de riesgo logarítmico coincide con KL y cuándo falla la resta de riesgos?

Para un espacio discreto numerable se usa la medida de conteo y la pérdida \(-\log P(\{y\})\), con logaritmo natural. En la formulación general se elige una medida dominante común \(\mu\), \(\sigma\)-finita, con \(P,Q\ll\mu\), y densidades \(f=\mathrm dP/\mathrm d\mu,\ g=\mathrm dQ/\mathrm d\mu\). Se toma
\[
S_{\log}(P,y)=-\log f(y),\qquad -\log 0=+\infty .
\]
Con versiones medibles y finitas de \(f,g\) fuera de conjuntos \(\mu\)-nulos, su evaluación bajo \(Q\) es independiente de esos conjuntos si los pronósticos son fijos. Para pronósticos emitidos aleatorios se usa la versión conjuntamente medible de U04-01 y se necesita la dominación de cada ley condicional verdadera que se evalúa. En la versión continua, \(f(y)\) es una densidad respecto de \(\mu\). Puede exceder uno y producir una pérdida individual negativa. Por ejemplo, si \(\mu\) es Lebesgue y \(P\) es uniforme en \((0,1/2)\), la densidad vale 2 allí y la pérdida es \(-\log 2\). Una predicción continua de Lebesgue tiene probabilidad puntual cero, aun cuando la densidad en el valor observado sea positiva.

### Derivación e igualdad

Se adoptan las convenciones \(g\log(g/f)=0\) donde \(g=0\), incluso si \(f=0\), y \(g\log(g/f)=+\infty\) donde \(g>0,\ f=0\). En forma discreta, las mismas convenciones se aplican a las masas. Así,
\[
D_{\mathrm{KL}}(Q\Vert P)=\int_{\{g>0\}}g\log(g/f)\,\mathrm d\mu .
\]
La parte negativa de la integral es finita. Sobre \(0<g<f\), escribiendo \(t=g/f\), se tiene \(g\log(f/g)=f\,t\log(1/t)\le f/e\). Si \(Q\not\ll P\), hay masa verdadera positiva en \(\{f=0\}\) y \(D_{\mathrm{KL}}=+\infty\). Si \(Q\ll P\), la densidad relativa \(f/g\) es positiva \(Q\)-casi seguramente; la divergencia todavía puede ser infinita, según la cola del cociente. Con \(-\log t\ge1-t\), igualdad solo para \(t=1\), se obtiene
\[
D_{\mathrm{KL}}(Q\Vert P)\ge 1-\int_{\{g>0\}} f\,\mathrm d\mu\ge0.
\]
La desigualdad también vale cuando el lado izquierdo es infinito. Para alcanzar cero se exige \(f=g\) \(Q\)-casi seguramente y masa pronosticada total uno sobre \(\{g>0\}\), lo cual equivale a \(P=Q\). En sentido inverso, leyes iguales dan divergencia cero.

Para interpretar la divergencia como **exceso por resta** basta que
\[
\int g\,|\log g|\,\mathrm d\mu<\infty,\qquad
H_\log(Q)=-\int g\log g\,\mathrm d\mu .
\]
Sobre \(\{g>0\}\), \(-\log f=-\log g+\log(g/f)\), incluida la convención \(f=0\). El primer sumando es integrable bajo \(Q\) y el segundo tiene parte negativa finita. Esto justifica
\[
R_{\log}(P;Q)=H_\log(Q)+D_{\mathrm{KL}}(Q\Vert P)
\]
como igualdad bien definida, que puede dar \(+\infty\) para el pronóstico alternativo. En discreto, la hipótesis es entropía de Shannon finita. En un alfabeto finito siempre se cumple para la verdad. Así, la pérdida es estrictamente propia sobre la clase de leyes dominadas por la misma \(\mu\) con autoesperanza logarítmica finita en este sentido. Con \(H_\log(Q)\) infinita o indefinida, el cociente sigue definiendo KL. La resta de riesgos puede ser indeterminada aun si KL es finita, y con signo la esperanza de la propia ley también puede carecer de definición.

### Casos discretos y continuos

- **CE35 — Masa nula y orden de KL.** En dos categorías, si \(Q=(1,0)\), el riesgo verdadero es cero y \(P=(1/2,1/2)\) da exceso \(\log 2\). Se cumple \(Q\ll P\), mientras que \(P\not\ll Q\). Invertir roles en KL da \(+\infty\). Si se pronostica \(P=(0,1)\) bajo la verdad \(Q=(1,0)\), la pérdida realizada es \(+\infty\). Para \(Q=(3/4,1/4), P=(1/2,1/2)\) el exceso es \(\tfrac14\log(27/16)>0\). La KL infinita también es posible con soporte común numerable. Si \(q_k=2^{-k}\) y \(p_k=c\,2^{-2^k}\), \(k\ge1\), con \(c\) de normalización, ambas masas son positivas. Al sumar \(q_k\log(q_k/p_k)\), la contribución \(2^{-k}2^k\log 2\) diverge y los restantes términos son sumables.
- **CE36 — Entropía infinita y KL finita.** En un alfabeto numerable, el bloque \(k\ge1\) tiene \(2^{2^k}\) símbolos y masa total \(2^{-k}\) bajo \(Q\), repartida uniformemente. Su contribución a \(H_\log(Q)\) es \((k2^{-k}+1)\log 2\). El término constante provoca divergencia. Sea \(\star\) un símbolo adicional de masa verdadera cero y \(P=\tfrac12 Q+\tfrac12\delta_\star\). Sobre los símbolos con masa verdadera positiva, \(g/f=2\). Por ello \(D_{\mathrm{KL}}(Q\Vert P)=\log 2\), aunque \(R_\log(Q;Q)=R_\log(P;Q)=+\infty\).
- **CE37 — Densidad y escala.** Con verdad y pronóstico \(Q\) uniformes en \((0,1/2)\) y alternativa \(P\) uniforme en \((0,1)\), los riesgos bajo \(Q\) son \(-\log 2\) y \(0\), respectivamente. Tras cambiar la escala por \(T(y)=4y\), usando Lebesgue en la nueva escala, son \(\log 2\) y \(\log 4\). El exceso del pronóstico alternativo sigue siendo \(\log 2\).
- **CE38 — Autoesperanza indefinida.** En intervalos reales disjuntos \(I_k\) de longitud \(2^{-k}/h_k\), \(k\ge1\), se define una densidad \(g=h_k\) en \(I_k\), cero en el resto, con \(h_k=2^{(-1)^k2^k}\). Los intervalos pueden disponerse consecutivamente sin solapamiento de medida positiva. Cada uno tiene masa \(2^{-k}\) y contribuye con \((-1)^{k+1}\log 2\) a la integral de \(-g\log g\). Las dos partes divergen, por lo que \(R_\log(Q;Q)\) es indefinido aunque \(D_{\mathrm{KL}}(Q\Vert Q)=0\).

### Cambio invertible de escala

Para una biyección bimedible \(T\), si también se transporta la medida dominante a \(T_\#\mu\), la densidad transportada satisface \(f_T(Ty)=f(y)\) casi por doquier y el valor individual se conserva. Si se usa Lebesgue en ambas escalas reales y \(T\) es diferenciable con inversa diferenciable y jacobiano no nulo, el cambio de variable da
\[
-\log f_T(Ty)=-\log f(y)+\log|T'(y)|.
\]
El término adicional depende de la observación y del cambio de escala. En una comparación a igual observación entre pronósticos, cancela en las diferencias definidas. En la comparación esperada es suficiente que el ajuste sea integrable bajo \(Q\) y que las comparaciones originales estén definidas, para que cambie cada riesgo por la misma esperanza del ajuste. El cociente de densidades y la KL son invariantes bajo el transporte invertible. Esa invariancia no convierte automáticamente diferencias indefinidas de riesgos en restas válidas. Una transformación que agrupa categorías o redondea modifica el objeto pronosticado según U02.

**Trazabilidad.** Gneiting y Raftery, §3.1, ejemplo 3, p. 363 / PDF 5, y §4.1, ec. (19), p. 365 / PDF 7, usan \(\log f\) en orientación de recompensa y relacionan la entropía y el exceso con Shannon y KL. La lectura de la afirmación de propiedad estricta en §4.1 requiere la regularidad de §2.1 o un dominio equivalente de comparabilidad. La dominación por \(\mu\) por sí sola no garantiza esa regularidad, como comprueban CE36 y CE38. Esto delimita la afirmación en términos de diferencias de riesgos, sin disputar la identidad de la divergencia por cocientes. La prueba de finitud de la parte negativa, la justificación bajo autoentropía finita y los casos límite son reconstrucciones de esta unidad. [C2-DOC-044 a 046](../INVENTARIO_DOCUMENTAL_C2.tsv)

## C2-U04-04 — CRPS y sus tres representaciones

**Pregunta.** ¿Cómo se evalúa una distribución sobre la recta y qué hipótesis permiten probar que el riesgo identifica la ley?

Sea \(F\) la CDF de \(P\) en \(\mathbb R\) y \(y\in\mathbb R\) el valor observado. En orientación de pérdida,
\[
\operatorname{CRPS}(F,y)=\int_{\mathbb R}\bigl(F(z)-\mathbf1_{\{y\le z\}}\bigr)^2\,\mathrm dz .
\]
La función escalonada es la CDF de \(\delta_y\). La integral no negativa está definida, eventualmente con valor infinito, para toda CDF. En forma de colas, vale \(\int_{-\infty}^y F(z)^2\,\mathrm dz+\int_y^\infty(1-F(z))^2\,\mathrm dz\). Se trabaja en la clase \(\mathcal P_1=\{P:\int|x|\,P(\mathrm dx)<\infty\}\) para garantizar finitud de las tres representaciones y de las comparaciones esperadas entre dos leyes de esa clase. La cota \(\operatorname{CRPS}(F,y)\le\mathbb E_P|X-y|\) resulta de las representaciones siguientes. Con un pronóstico aleatorio admisible, \((\omega,z)\mapsto F_\omega(z)\) es conjuntamente medible. Se puede escribir \(F_\omega(z)\) como el ínfimo sobre racionales \(r>z\) de \(F_\omega(r)\), usando la continuidad derecha. Así también es medible la integral que define la pérdida.

### 1. Integral de Brier

Para cada umbral \(z\) se pronostica el evento \(\{Y\le z\}\) con probabilidad \(F(z)\). La etiqueta binaria realizada es \(j_z=\mathbf1_{\{y\le z\}}\). El integrando es exactamente la pérdida de Brier **escalar** para ese umbral. La formulación con el evento complementario \(\{Y>z\}\) produce la misma pérdida al complementar simultáneamente probabilidad y etiqueta. Con la suma de las dos categorías se duplicaría la puntuación integrada. CRPS tiene las unidades del objetivo, por la integración respecto de \(z\).

### 2. Representación por diferencias absolutas

Para \(a,b\) reales,
\[
|a-b|=\int_{\mathbb R}\bigl(\mathbf1_{\{a\le z\}}-\mathbf1_{\{b\le z\}}\bigr)^2\,\mathrm dz .
\]
La diferencia de indicadores tiene cuadrado uno exactamente entre los dos valores, salvo la convención en extremos de longitud nula. Sean \(X,X'\) copias independientes con CDF \(F\). Por Tonelli,
\[
\begin{aligned}
\mathbb E|X-y|
&=\int_{\mathbb R}\!\big[F(z)(1-j_z)+(1-F(z))j_z\big]\,\mathrm dz,\\
\tfrac12\mathbb E|X-X'|
&=\int_{\mathbb R} F(z)(1-F(z))\,\mathrm dz .
\end{aligned}
\]
En la segunda línea se usa la independencia: los dos órdenes de discrepancia de los indicadores tienen probabilidad \(F(z)(1-F(z))\) cada uno. En \(\mathcal P_1\), ambas integrales son finitas por desigualdad triangular. La resta de sus integrandos es \(F(z)^2-2F(z)j_z+j_z=(F(z)-j_z)^2\), porque \(j_z^2=j_z\). En consecuencia,
\[
\operatorname{CRPS}(F,y)=\mathbb E|X-y|-\tfrac12\mathbb E|X-X'|.
\]
Para \(P=\delta_a\), la segunda esperanza es cero y la primera vale \(|a-y|\). La cota de finitud indicada arriba resulta de que la segunda esperanza se resta.

### 3. Representación por cuantiles y factor 2

Se usa el cuantil inferior \(Q_F(\tau)=\inf\{x:F(x)\ge\tau\}\), \(0<\tau<1\), y \(\rho_\tau(u)=\tau u_++(1-\tau)(-u)_+\) de U03. Para \(a=Q_F(\tau)\), la longitud del segmento entre \(a\) e \(y\) permite escribir
\[
\rho_\tau(y-a)=
\tau\int_{-\infty}^y \mathbf1_{\{a\le z\}}\mathrm dz
+(1-\tau)\int_y^\infty \mathbf1_{\{a>z\}}\mathrm dz .
\]
El primer sumando aparece cuando el cuantil está por debajo de la observación y conserva la convención de subpronóstico de U03. La equivalencia de U02 \(Q_F(\tau)\le z\ \Leftrightarrow\ \tau\le F(z)\) usa la continuidad derecha de la CDF y vale también en los saltos. Tonelli se aplica a los integrandos no negativos. Para \(z<y\), la integral en \(\tau\) del primer peso es \(\int_0^{F(z)}\tau\,\mathrm d\tau=F(z)^2/2\). Para \(z\ge y\), la del segundo es \(\int_{F(z)}^1(1-\tau)\,\mathrm d\tau=(1-F(z))^2/2\). Se obtiene
\[
\operatorname{CRPS}(F,y)=2\int_0^1 \rho_\tau(y-Q_F(\tau))\,\mathrm d\tau .
\]
La elección de \(z=y\) como inicio del intervalo superior no altera el resultado. La equivalencia en términos de \(F(z)\) trata directamente la masa de un átomo y los tramos planos. No se usa una inversa ordinaria ni se exige continuidad estricta de la CDF. Esta prueba da la igualdad de las dos integrales no negativas también como valores extendidos, aunque la representación por **resta** de esperanzas absolutas requiere controlar su finitud.

### Riesgo esperado, entropía y propiedad estricta

Sea \(G\) la CDF verdadera. Para cada umbral, \(\mathbf1_{\{Y\le z\}}\) es Bernoulli de parámetro \(G(z)\). Por la identidad de Brier y Tonelli,
\[
R_{\rm CRPS}(F;G)=\int_{\mathbb R}G(z)(1-G(z))\,\mathrm dz
             +\int_{\mathbb R}(F(z)-G(z))^2\,\mathrm dz .
\]
La primera integral es \(R_{\rm CRPS}(G;G)=H_{\rm CRPS}(G)\), igual a la mitad de la distancia esperada entre dos copias independientes de la verdad. Para \(F,G\) de \(\mathcal P_1\), ambos riesgos son finitos, por ejemplo \(R_{\rm CRPS}(F;G)\le\mathbb E_P|X|+\mathbb E_Q|Y|\). Por tanto,
\[
R_{\rm CRPS}(F;G)-R_{\rm CRPS}(G;G)=\int_{\mathbb R}(F(z)-G(z))^2\,\mathrm dz .
\]
El lado derecho es no negativo y se anula solo si \(F=G\) Lebesgue-casi por doquier. Para cada \(x\) se puede elegir una sucesión \(z_m\downarrow x\) con \(z_m>x\) fuera del conjunto nulo, porque cada intervalo a la derecha de \(x\) tiene medida positiva. Por continuidad derecha de las CDF se tiene \(F(x)=G(x)\). Como la CDF identifica la ley, la propiedad es estricta en \(\mathcal P_1\).

**CE39 — Finitud puntual sin primer momento.** Sea \(F\) una ley no negativa con \(\mathbb P(X>z)=(1+z)^{-3/4}\) para \(z\ge0\). Entonces \(\mathbb E X=+\infty\) por integración de la cola, pero \(\operatorname{CRPS}(F,0)=\int_0^\infty(1+z)^{-3/2}\,\mathrm dz=2\). La integral puntual puede ser finita fuera de \(\mathcal P_1\). Si se toma esa misma ley como verdad \(G\), \(H_{\rm CRPS}(G)\) es infinita, pues \(G(z)\ge1/2\) para \(z\) suficientemente grande y la otra cola \(1-G(z)\) no es integrable. Más generalmente, fuera de un intervalo acotado las colas \(G\) y \(1-G\) dominan y están dominadas, salvo factores entre \(1\) y \(2\), por \(G(1-G)\) en su extremo respectivo. De ahí que \(H_{\rm CRPS}(G)<\infty\) equivalga al primer momento absoluto finito de la verdad. La descomposición como **suma** sigue siendo válida en sentido extendido sin permitir siempre restar riesgos o afirmar unicidad. Esta es la precaución pertinente para leer la afirmación de propiedad en una clase más amplia que aparece en §4.2 de Gneiting y Raftery.

### Distribución empírica y pérdida de una ley subyacente

Si el pronóstico emitido es literalmente \(F_m=m^{-1}\sum_{i=1}^m\delta_{x_i}\), \(m\ge1\), su CRPS exacto es
\[
\operatorname{CRPS}(F_m,y)
=\frac1m\sum_i |x_i-y|-\frac1{2m^2}\sum_{i,j}|x_i-x_j|.
\]
La doble suma es sobre pares ordenados con reemplazo bajo la ley empírica, con términos diagonales cero. En cambio, si \(x_1,\ldots,x_m\) son realizaciones iid de una ley \(F\in\mathcal P_1\) y se quiere estimar \(\operatorname{CRPS}(F,y)\) para un \(y\) fijo, para \(m\ge2\) se puede sustituir el segundo denominador por \(2m(m-1)\) y sumar sobre \(i\ne j\). Cada par fuera de la diagonal tiene la ley apropiada y el resultado es insesgado. Esto también vale condicionalmente si, en el problema con observación aleatoria, las simulaciones son iid de \(F\) dadas la ley y la observación. Emplear la fórmula de \(F_m\) para ese segundo fin da un sesgo de \(+\mathbb E|X-X'|/(2m)\). La identidad de la ley empírica sigue siendo exacta con un conjunto dependiente o determinista; la justificación del estimador insesgado requiere las hipótesis declaradas sobre sus pares.

**Control discreto.** \(F\) asigna masas \((1/4,1/2,1/4)\) a \((0,2,4)\). El valor en \(y=2\), que es un átomo, da \(1/4\) en las tres representaciones. Para \(y=3\), que cae en un tramo plano de la CDF, las tres dan \(3/4\). Si \(G\) es equiprobable en \(0\) y \(4\), se obtiene \(R_{\rm CRPS}(F;G)=5/4\), \(H_{\rm CRPS}(G)=1\) y \(\int(F-G)^2=1/4\). El código final integra por tramos de \(z\) y de \(\tau\) con aritmética exacta.

**Trazabilidad.** Gneiting y Raftery, §4.2, pp. 366–367 / PDF 8–9, ecs. (20)–(21), da la definición con signo de recompensa, la relación con Brier, la representación por distancias y la entropía y divergencia. Wilks, §7.5.1, pp. 302–303 / PDF 321–322, ecs. (7.50a–b), usa orientación de pérdida e interpreta la integral por umbrales. Gneiting y Raftery, §6.1, p. 370 / PDF 12, ec. (41), respalda la pérdida cuantílica una vez invertido el signo. La identidad que integra pinball, su prueba para CDF con átomos, las condiciones de finitud y el tratamiento del conjunto de realizaciones se reconstruyen aquí, aprovechando A3 y U02–U03. [C2-DOC-047 a 049 y 051](../INVENTARIO_DOCUMENTAL_C2.tsv)

## C2-U04-05 — Evaluación marginal, conjunta y de funcionales

**Pregunta.** ¿Qué información identifica una suma de pérdidas marginales y qué se necesita para evaluar otra propiedad de una trayectoria?

Sea \(\mathbf Y=(Y_1,\ldots,Y_H)\) con un número finito de horizontes. Para pronósticos y verdades conjuntos \(P,Q\) se escriben \(P_j,Q_j\) para sus leyes marginales. Sean \(S_j\) reglas propias en clases marginales declaradas y \(w_j\ge0\) pesos finitos fijos o, en la aplicación condicionada, \(\mathcal G_n\)-medibles. Para cada origen se toma
\[
S_{\rm m}(P,\mathbf y)=\sum_{j:w_j>0}w_j\,S_j(P_j,y_j).
\]
Los componentes de peso cero quedan fuera del cálculo. Bajo integrabilidad suficiente para sumar riesgos, por ejemplo con puntuaciones no negativas o con términos integrables, el riesgo se calcula desde las marginales. Si los riesgos de referencia son finitos y el exceso está definido,
\[
D_{\rm m}(Q,P)=\sum_{j:w_j>0}w_j\,D_{S_j}(Q_j,P_j).
\]
Cada término es no negativo. Si todas las \(S_j\) activas son estrictamente propias y todos los pesos son positivos, el exceso es cero si y solo si \(P_j=Q_j\) para todo \(j\). Esto identifica la colección marginal. Una regla marginal meramente propia asegura optimalidad de la marginal verdadera, con posibles empates adicionales. Un peso cero deja ese horizonte sin identificación. Con pesos aleatorios conocidos al corte se aplica la identidad punto a punto. Para un exceso poblacional, se requiere integrabilidad de la referencia según U03-01. Si los pesos dependen de resultados que todavía no se conocen al corte, el argumento de extracción no aplica automáticamente.

En CE18 de U02, las Bernoulli \((1/2,1/2)\) acopladas por igualdad, independencia o complementariedad tienen las mismas marginales. Obtendrían la misma puntuación marginal para cualquier trayectoria observada si se emiten esas mismas marginales. Las probabilidades pronosticadas de al menos una excedencia son \(1/2,3/4,1\) respectivamente y se pueden evaluar por Brier respecto de ese evento. En CE32 de U03, dos acoplamientos con marginales iguales producen leyes distintas del máximo. CRPS separa esas leyes del máximo en riesgo esperado. Una forma de evaluar ese funcional es emitir directamente su distribución y cotejarla con el máximo observado. Si en su lugar se emiten trayectorias, se puede obtener la ley del máximo por imagen, según U02. La evaluación de un único funcional identifica a lo sumo su ley.

| Objeto emitido | Qué puede evaluar cada puntuación |
| --- | --- |
| Ley predictiva escalar completa de un registro | CRPS evalúa la CDF completa de un objetivo real sobre \(\mathcal P_1\). Brier evalúa la probabilidad de un evento declarado. Pinball evalúa un cuantil extraído de la ley a un nivel declarado. |
| Colección finita de cuantiles | La pérdida pinball en cada nivel evalúa su conjunto de decisiones cuantílicas. Calcular CRPS para una reconstrucción exigiría declarar la ley completada y evaluarla como tal. |
| Colección de leyes marginales | Sumas de CRPS identifican las marginales con pesos positivos bajo las hipótesis indicadas. Brier por eventos marginales o pinball por niveles declarados identifican los componentes relativos a esos eventos o niveles. |
| Ley conjunta de una trayectoria | Las sumas marginales solo evalúan sus proyecciones. Brier sobre un evento de la trayectoria y CRPS sobre un funcional escalar evalúan las imágenes correspondientes. Una puntuación que actúe sobre la ley vectorial, como la de energía, requiere otra definición y condiciones propias. |
| Pronóstico directo de la distribución de un funcional | Brier, pinball o CRPS pueden aplicarse al evento, cuantil o ley escalar del funcional. La verificación usa el mismo funcional de los registros observados bajo la convención declarada en U02. |

**CE40 — Un conjunto finito de cuantiles no determina la CDF.** Fijados niveles \(0<\tau_1<\cdots<\tau_k<1\), sean \(P=\tau_k\delta_0+(1-\tau_k)\delta_1\) y \(Q=\tau_k\delta_0+(1-\tau_k)\delta_2\). Ambos tienen cuantil inferior cero en todos los niveles declarados. Difieren en su CDF en \([1,2)\), en la probabilidad de exceder \(3/2\) y en la ley completa evaluada por CRPS. Un promedio finito de pérdidas pinball puede evaluar la colección de cuantiles y dejar indeterminada esa diferencia.

**Trazabilidad.** La prueba de identificación marginal aplica linealidad y extracción de C1, la ley imagen de U02 y la separación de objetivos de U03-05. Gneiting y Raftery, §6.1, p. 370 / PDF 12, corolario 1, ec. (42), localiza la evaluación de cuantiles en varios niveles. Su §4.3, p. 367 / PDF 9, ec. (22), identifica la puntuación de energía para la ley vectorial. Se registra únicamente esa localización para delimitar qué información evalúa una suma marginal. [C2-DOC-047 y 049](../INVENTARIO_DOCUMENTAL_C2.tsv)

## Cotejo documental y controles exactos

Se usaron los encabezados y la guía de secciones de Gneiting y Raftery y el sumario de Wilks para localizar los pasajes pertinentes. El contraste sobre signos y factores queda cubierto por ambos ejemplares. El tratamiento de cuantiles de Gneiting (2011) se recupera del cotejo aprobado de U02–U03. Jolliffe–Stephenson y Murphy se reservaron al no requerirse otra fuente para las demostraciones. Las páginas PDF se cuentan desde el primer folio físico, empezando en 1.

| Ejemplar local | Edición o versión y pasajes cotejados visualmente | Aporte |
| --- | --- | --- |
| **Gneiting2007.pdf** | Tilmann Gneiting y Adrian E. Raftery, *Strictly Proper Scoring Rules, Prediction, and Estimation*, PDF editorial de JASA, 102(477), marzo de 2007, pp. 359–378, DOI 10.1198/016214506000001437. §§1, 2.1–2.2, pp. 359–361 / PDF 1–3, (1), (6)–(7); §3.1, p. 363 / PDF 5, ejemplos 1 y 3; §4.1 y tabla 1, p. 365 / PDF 7, (19); §§4.2–4.3, pp. 366–367 / PDF 8–9, (20)–(22); §6.1, p. 370 / PDF 12, (41)–(42). | Propiedad y orientación, Brier, regla logarítmica, CRPS, soporte marginal de cuantiles y localización de la regla de energía. |
| **Wilks2006.pdf** | Daniel S. Wilks, *Statistical Methods in the Atmospheric Sciences*, 2.ª ed., Academic Press/Elsevier, 2006. §7.4.2, p. 284 / PDF 303, (7.34); §7.5.1, pp. 302–303 / PDF 321–322, (7.50a–b). | Brier escalar y diferencia de escala frente a la suma categórica. CRPS en orientación de pérdida y lectura por umbrales. |

Los SHA-256 de los ejemplares empleados coinciden con el registro de normalización. Los resultados bibliográficos y las reconstrucciones aparecen diferenciados en cada sección. [Inventario acumulativo](../INVENTARIO_DOCUMENTAL_C2.tsv) · [Registro de normalización](/home/dbaez/biblioteca_tesis/inteligencia_artificial/REGISTRO_NORMALIZACION_BIBLIOTECA_IA.tsv)

El código siguiente verifica valores binarios, el exceso logarítmico como logaritmo de un cociente racional y las tres representaciones de CRPS. Las sumas geométricas y los argumentos de divergencia se justifican analíticamente en sus secciones.

```python
from fractions import Fraction as Q
from itertools import product

def brier(p, q):
    return q * (1-p)**2 + (1-q) * p**2

for p, q in product((Q(0), Q(1, 4), Q(1, 2), Q(3, 4), Q(1)), repeat=2):
    assert brier(p, q) == q * (1-q) + (p-q)**2
    assert sum(m * ((p-j)**2 + ((1-p)-(1-j))**2)
               for j, m in ((0, 1-q), (1, q))) == 2*brier(p, q)
assert brier(Q(1, 4), Q(3, 4)) == Q(7, 16)
assert brier(Q(1, 2), Q(1, 4)) == Q(1, 4)
assert brier(Q(1, 4), Q(1, 4)) == Q(3, 16)

# Si el exceso logarítmico es D para Q=(3/4,1/4), P=(1/2,1/2),
# exp(4D) es el siguiente cociente exacto.
assert Q(3, 2)**3 * Q(1, 2) == Q(27, 16) > 1
# CE37: el cambio de escala divide ambas densidades por cuatro.
assert Q(2, 1) / 1 == Q(1, 2) / Q(1, 4) == 2

def cdf(atoms, z):
    return sum(m for x, m in atoms if x <= z)

def integral_cdf_square(f, g):
    endpoints = sorted({x for x, _ in f} | {x for x, _ in g})
    return sum((b-a) * (cdf(f, a)-cdf(g, a))**2
               for a, b in zip(endpoints, endpoints[1:]))

def crps_distances(f, y):
    first = sum(p * abs(x-y) for x, p in f)
    second = sum(p*q*abs(x-x1) for (x, p), (x1, q) in product(f, repeat=2))
    return first - second / 2

def crps_quantiles(f, y):
    # En cada (a,b] de niveles, el cuantil toma el valor x.
    a, total = Q(0), Q(0)
    for x, p in sorted(f):
        b = a + p
        int_tau = (b*b-a*a)/2
        slope = int_tau if y >= x else b-a-int_tau
        total += 2 * abs(y-x) * slope
        a = b
    assert a == 1
    return total

f = [(0, Q(1, 4)), (2, Q(1, 2)), (4, Q(1, 4))]
g = [(0, Q(1, 2)), (4, Q(1, 2))]
for y, expected in ((0, Q(5, 4)), (2, Q(1, 4)), (3, Q(3, 4)), (4, Q(5, 4))):
    assert integral_cdf_square(f, [(y, Q(1))]) == expected
    assert crps_distances(f, y) == crps_quantiles(f, y) == expected
risk = sum(p*crps_distances(f, y) for y, p in g)
self_risk = sum(p*crps_distances(g, y) for y, p in g)
assert (risk, self_risk) == (Q(5, 4), Q(1))
assert risk - self_risk == integral_cdf_square(f, g) == Q(1, 4)
assert crps_distances([(2, Q(1))], 5) == 3

# Con m=2, enumerar muestras iid de f y verificar los dos objetivos.
y, risk_empirical, unbiased = 3, Q(0), Q(0)
for (x, p), (xx, pp) in product(f, repeat=2):
    empirical = [(x, Q(1, 2)), (xx, Q(1, 2))]
    risk_empirical += p * pp * crps_distances(empirical, y)
    estimate = Q(abs(x-y) + abs(xx-y), 2) - Q(abs(x-xx), 2)
    unbiased += p * pp * estimate
mean_pair_dist = sum(p*pp*abs(x-xx) for (x,p), (xx,pp) in product(f, repeat=2))
assert unbiased == Q(3, 4)
assert risk_empirical == unbiased + mean_pair_dist / 4 == Q(9, 8)
```

## Cuestiones para una eventual revisión independiente

| Prioridad | Pregunta comprobable | Puntos de control |
| --- | --- | --- |
| Alta | ¿En qué condiciones la regla adoptada minimiza el riesgo condicionado y permite restar el riesgo óptimo? | U04-01, C1 (2.130)–(2.132), U03-01 y CE33. Gneiting–Raftery, pp. 360–361 / PDF 2–3. |
| Alta | ¿La diferencia de escala del Brier binario conserva los minimizadores incluso en los extremos \(0\) y \(1\)? ¿Qué muestra CE34 sobre calibración? | U04-02. Gneiting–Raftery pp. 363 y 365 / PDF 5 y 7; Wilks p. 284 / PDF 303. |
| Alta | ¿Qué finitud se necesita para convertir la integral del cociente en una resta de riesgos y cuándo es válida la invariancia de escala? | U04-03, CE35–CE38. Gneiting–Raftery ec. (19), p. 365 / PDF 7. |
| Alta | ¿El factor 2 de la integral de pérdidas cuantílicas se conserva con saltos y tramos planos? ¿Cuándo es legítima la resta de las esperanzas absolutas? | U04-04, pruebas por Tonelli, equivalencia de U02 y controles discretos. Gneiting–Raftery pp. 367 y 370 / PDF 9 y 12. |
| Alta | ¿Por qué la igualdad casi por doquier identifica la CDF y cómo modifica CE39 el alcance de la condición de primer momento? | U04-04, descomposición como suma, argumento de continuidad derecha y colas de CE39. |
| Complementaria | ¿Qué cuantifica exactamente la fórmula de pares si se emite una ley empírica o si se simula de otra ley? | U04-04, denominadores y control por enumeración para \(m=2\). |
| Alta | ¿Una suma marginal estricta puede distinguir acoplamientos con las mismas marginales? ¿Qué objeto evalúa un pronóstico directo del máximo? | U04-05, CE18, CE32 y CE40. U02-03 y U03-05. |
