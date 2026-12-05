# C2-U03 — Funciones de pérdida y decisiones óptimas

La decisión predictiva depende de la ley condicional del objetivo, de las acciones admisibles y de la pérdida asociada a cada acción y resultado. Un mismo pronóstico probabilístico puede dar lugar a una media, a un cuantil o a una alerta según el problema que se haya definido. Los cinco desarrollos de esta unidad se someten a revisión científica. U01 y U02 cuentan con aprobación definitiva, incluidos sus informes y adendas.

Para un origen \(n\), se escribe \(\mathcal G_n=\mathcal G_{u_n}^{\mathrm{disp}}\), con \(u_n\le e_n\). El objetivo escalar \(Y=Y_{k(n,h),v_*}\) es el registro de PM₂,₅ correspondiente al horizonte declarado y a la política de verificación de U02. Para varios horizontes se usa \(\mathbf Y_n\). Se denota por \(K_n\) la versión regular de la ley condicional del objetivo dada \(\mathcal G_n\). Las condiciones operativas de U01 siguen vigentes para la regla, las versiones que utiliza y los costos o pesos que deban conocerse al corte. [U01](../U01/INVESTIGACION_C2_U01.md) · [Adenda U01](../U01/ADENDA_C2_U01.md) · [U02](../U02/INVESTIGACION_C2_U02.md) · [Adenda U02](../U02/ADENDA_C2_U02.md)

De C1 se recuperan la identidad que define la esperanza condicional, la propiedad de torre, la integración respecto del núcleo y el resultado cuadrático de proyección, (2.130)–(2.135). El ejemplo de (2.136) muestra que dos leyes condicionales con la misma media pueden distinguirse por sus otras propiedades. La auditoría A3 anticipó las condiciones de momentos, los conjuntos de cuantiles y el umbral de alerta. Aquí se comprueban esos resultados y se hacen explícitas las condiciones de selección medible, restricción de acciones y agregación de pérdidas. [C1, pp. 95–98 / PDF 96–99](/home/dbaez/tesis_maestria/capitulos/02_procesos_estocasticos.tex) · [Auditoría Codex, §2 A3](/home/dbaez/investigacion_tesis/IA/C1/CODEX/confrontacion/arquitectura/AUDITORIA_CODEX_FUNDAMENTOS_IA.md)

## C2-U03-01 — Riesgo y regla de Bayes

**Pregunta.** ¿Cuándo minimizar para cada ley condicional da una regla que minimiza el riesgo poblacional?

Sean \((E,\mathcal E)\) el espacio de resultados, con núcleo \(K_n\) ya disponible, y \((A,\mathcal A)\) el espacio medible de acciones. Una regla admisible \(\delta:\Omega\to A\) es \(\mathcal G_n/\mathcal A\)-medible y, para una interpretación operativa, se construye con el procedimiento admisible de U01. Se considera una pérdida no negativa \(L(\omega,a,y)\), medible respecto de \(\mathcal G_n\otimes\mathcal A\otimes\mathcal E\), con valores en \([0,\infty]\). Para una pérdida fijada por el protocolo basta la medibilidad producto en \((a,y)\). La formulación con \(\omega\) cubre costos conocidos al corte. Si la pérdida depende de costos aún aleatorios al corte, se amplía el resultado \(y\) para incluirlos o se calcula la esperanza condicional del costo realizado, como en U03-04.

La **pérdida individual** es \(L(\omega,\delta(\omega),Y(\omega))\). El **riesgo condicionado** para una acción fija \(a\) y el **riesgo poblacional** de una regla se expresan por
\[
r_n(\omega,a)=\int_E L(\omega,a,y)\,K_n(\omega,\mathrm dy),
\qquad
R(\delta)=\mathbb E\!\left[L(\omega,\delta(\omega),Y)\right]
=\mathbb E[r_n(\omega,\delta(\omega))].
\]
El primer miembro de la igualdad final admite \(+\infty\). La evaluación \(r_n(\omega,\delta(\omega))\) da una versión de \(\mathbb E[L(\omega,\delta(\omega),Y)\mid\mathcal G_n]\). Para comprobar la medibilidad de \(r_n\), se empieza por indicadores de rectángulos en \((\omega,a,y)\) y se extiende por clase monótona y aproximación de funciones no negativas. Tras componer con \(\delta\), la identidad condicional se comprueba para \(1_D(\omega)1_B(y)\), con \(D\in\mathcal G_n\) y \(B\in\mathcal E\), y se extiende por convergencia monótona. La igualdad poblacional sigue por torre. Para una pérdida con signo, la versión integrable requiere controlar \(\mathbb E|L(\omega,\delta(\omega),Y)|\) para la regla considerada y mantener definidas las integrales que se comparan. La formulación no negativa evita expresiones indeterminadas del tipo \(\infty-\infty\).

Fijado \(\omega\), el acto de Bayes minimiza \(r_n(\omega,\cdot)\) sobre \(A\). Una **regla de Bayes condicionada** es una selección admisible \(\delta^\star\) que realiza ese mínimo casi seguramente. Definir el ínfimo punto a punto, demostrar que se alcanza y obtener una selección medible son pasos distintos. Para un conjunto finito de acciones ordenadas, elegir la primera que minimiza da una regla medible, porque las comparaciones de un número finito de riesgos medibles son medibles. Para problemas continuos, aquí se construyen las selecciones explícitas de U03-02 y U03-03. La medibilidad conjunta de \(r_n\) por sí sola no justifica una elección arbitraria de minimizadores. En **CE24**, \(Y=0\), \(A=(0,1]\) y \(L(a,y)=(a-y)^2\). El ínfimo es cero, pero \(a=0\) queda fuera del espacio de acciones. Ni siquiera existe un minimizador puntual.

Si existe una selección medible \(\delta^\star\), entonces \(r_n(\omega,\delta^\star(\omega))\le r_n(\omega,\delta(\omega))\) casi seguramente para cualquier regla admisible, y la integración prueba \(R(\delta^\star)\le R(\delta)\). Cuando \(R(\delta^\star)<\infty\), el exceso condicionado
\[
\Delta_n(\delta;\omega)=r_n(\omega,\delta(\omega))-r_n(\omega,\delta^\star(\omega))\ge0
\]
está definido casi seguramente y \(R(\delta)-R(\delta^\star)=\mathbb E\Delta_n(\delta;\omega)\). El exceso es cero si y solo si la regla minimiza casi seguramente el riesgo condicionado. Esta comparación poblacional sigue siendo válida si la regla alternativa tiene riesgo infinito. Si el riesgo de la selección condicionada es infinito, todas las reglas tienen riesgo poblacional infinito y esa comparación es vacua. Puede haber un mínimo condicionado finito sin que su integral poblacional lo sea.

**Trazabilidad.** Gneiting, p. 10 / PDF 10, (5)–(6), introduce el acto de Bayes para una ley y advierte que puede faltar existencia o unicidad. Su §2.1 adopta un dominio común de acciones y observaciones para estudiar pronósticos puntuales. La separación de ambos espacios, la dependencia de la pérdida respecto de \(\mathcal G_n\), la extensión no negativa y la prueba de paso a riesgo poblacional son formulaciones de esta unidad a partir de C1 (2.130)–(2.132). [C2-DOC-036](../INVENTARIO_DOCUMENTAL_C2.tsv)

## C2-U03-02 — Pérdida cuadrática

**Pregunta.** ¿Qué garantizan los momentos y el espacio de acciones en la predicción de la media?

Para \(L_2(a,y)=(y-a)^2\) y \(Y\in L^2\), sean \(m_n=\mathbb E[Y\mid\mathcal G_n]\) y \(v_n=\mathbb E[(Y-m_n)^2\mid\mathcal G_n]\). Ambos son finitos casi seguramente y \(m_n\in L^2\). Sobre una misma realización del núcleo con segundo momento finito, el desarrollo del cuadrado alrededor de su media da, para todo \(a\in\mathbb R\),
\[
r_{n,2}(\omega,a)=v_n(\omega)+(a-m_n(\omega))^2.
\]
El término cruzado se anula por el centrado de la medida. Aplicada a una acción real admisible, esta es la **identidad condicionada** de exceso cuadrático. Con \(A=\mathbb R\), \(m_n\) minimiza el riesgo condicionado y es la única regla óptima casi seguramente. La **identidad poblacional**, ya establecida en C1 (2.133) para \(\delta\in L^2(\mathcal G_n)\), es
\[
R_2(\delta)=R_2(m_n)+\mathbb E[(\delta-m_n)^2].
\]
Para \(Y\in L^2\), una regla real tiene riesgo finito si y solo si también es cuadrado-integrable. Se usan \(\delta^2\le2Y^2+2(Y-\delta)^2\) y \((Y-\delta)^2\le2Y^2+2\delta^2\). La identidad integrada admite un exceso infinito cuando \(R_2(m_n)\) es finito. El caso afín de (2.134)–(2.135) restringe la familia de reglas, aun si cada salida puede tomar cualquier valor real.

Para una ley individual de \(Y\), tener segundo momento finito equivale a que alguna acción real finita tenga pérdida cuadrática esperada finita. La necesidad resulta de \(Y^2\le2(Y-a)^2+2a^2\). Por tanto, esta condición se aplica también a cada ley condicional. \(Y\in L^2\) garantiza finitud del segundo momento condicional casi seguramente y del riesgo poblacional óptimo. Fuera de \(L^2\) global aún puede existir un riesgo poblacional óptimo finito si la información permite centrar el objetivo de modo que el residuo resulte cuadrado-integrable. En **CE25**, \(N\) tiene masas \(3/4^k\), \(k=1,2,\ldots\), \(B\) es Bernoulli de parámetro \(1/2\) independiente y \(Y=2^N+B\). Se tiene \(\mathbb E Y=7/2\) y \(\mathbb E Y^2=\infty\). Con información trivial, toda acción constante tiene riesgo infinito. Con \(\mathcal G_n=\sigma(N)\), el predictor \(2^N+1/2\) tiene riesgo poblacional \(1/4\), aunque él mismo queda fuera de \(L^2\). La distinción se verifica integrando el núcleo condicionado y es compatible con las hipótesis explícitas del resultado de C1 en \(L^2\).

Si \(A\subset\mathbb R\), la acción óptima disponible, cuando existe, es un punto de \(A\) a distancia mínima de \(m_n\). En un intervalo cerrado \([l,u]\) se obtiene por recorte \(\min(u,\max(l,m_n))\), que es medible y único. Con acciones finitas dispuestas a ambos lados de la media puede haber empates, y un conjunto abierto puede excluir el punto de distancia mínima, como en CE24. Cuando \(m_n\in A\) casi seguramente, la solución sin restricción es admisible.

Para un predictor fijo, el MSE poblacional es \(R_2(\delta)\) y la raíz del MSE es \(\sqrt{R_2(\delta)}\). Ambos tienen el mismo orden para el mismo riesgo poblacional, por monotonía de la raíz. El primero está en unidades de concentración al cuadrado y el segundo en unidades de concentración. En una colección observada de \(M>0\) errores \(e_i\), las cantidades respectivas son \(M^{-1}\sum_i e_i^2\) y su raíz. Son resúmenes del conjunto observado. Tomar la raíz de cada pérdida cuadrática *antes* de promediar da pérdida absoluta y define otro problema de decisión.

**Trazabilidad.** C1 (2.133)–(2.135) es el respaldo del resultado poblacional cuadrático y de la distinción entre familias de reglas. Gneiting, §§2.2 y 3.1, pp. 12 y 18 / PDF 12 y 18, explicita que la pérdida cuadrática distingue estrictamente la media en la clase de leyes con segundo momento finito. El argumento por núcleo, la restricción del espacio de acciones y CE25 precisan su aplicación condicional. [C2-DOC-032 y 037](../INVENTARIO_DOCUMENTAL_C2.tsv)

## C2-U03-03 — Pérdida absoluta, pinball y conjuntos de cuantiles

**Pregunta.** ¿Cómo se identifican todos los actos óptimos cuando el objetivo puede tener átomos o tramos planos en su CDF?

Para un nivel \(0<\tau<1\), se toma \(A=\mathbb R\), error \(u=y-a\) y pérdida *pinball*
\[
L_\tau(a,y)=\rho_\tau(y-a),\qquad
\rho_\tau(u)=\tau u_+ +(1-\tau)(-u)_+,\qquad t_+=\max(t,0).
\]
La pendiente más alta penaliza el signo del error correspondiente a su coeficiente. Para una ley de \(Y\) con primer momento absoluto finito, \(r_\tau(a)=\mathbb E L_\tau(a,Y)\) es convexo y finito para todo \(a\). Esta hipótesis de momentos equivale a la finitud para al menos una acción real finita, pues
\(\min(\tau,1-\tau)|y-a|\le L_\tau(a,y)\le\max(\tau,1-\tau)|y-a|\).
El argumento se aplica a cada ley condicional. \(Y\in L^1\) garantiza primer momento condicional finito casi seguramente y una regla de riesgo poblacional finito disponible, por ejemplo la acción constante cero.

Para \(a<y\), la pendiente respecto de \(a\) es \(-\tau\). Para \(a>y\), es \(1-\tau\). En \(a=y\), el cociente lateral izquierdo toma la primera pendiente y el derecho la segunda. Los cocientes de diferencias están uniformemente acotados por \(\max(\tau,1-\tau)\), de modo que se puede derivar lateralmente bajo la integral por convergencia dominada. Resulta
\[
r_{\tau,-}'(a)=F(a^-)-\tau,\qquad
r_{\tau,+}'(a)=F(a)-\tau.
\]
Un mínimo de una función convexa finita en \(\mathbb R\) se caracteriza por \(r_{\tau,-}'(a)\le0\le r_{\tau,+}'(a)\). Así, sus minimizadores son exactamente
\[
\mathcal Q_F(\tau)=\{a:F(a^-)\le\tau\le F(a)\}.
\]
Al nivel \(1/2\), \(2L_{1/2}(a,y)=|y-a|\). La pérdida absoluta tiene los mismos minimizadores que \(L_{1/2}\) y duplica su riesgo. El resultado supone que la acción puede recorrer toda la recta. Un conjunto de acciones restringido exige minimizar el riesgo en ese conjunto.

La CDF tiene límites 0 y 1 en los extremos, por lo que \(\mathcal Q_F(\tau)\) es el intervalo cerrado no vacío entre
\[
q^-=\inf\{x:F(x)\ge\tau\},\qquad
q^+=\inf\{x:F(x)>\tau\}.
\]
Para \(a\in[q^-,q^+]\), \(F(a)\ge\tau\) y los \(x<a\) tienen \(F(x)\le\tau\) cuando \(a\le q^+\). Fuera del intervalo falla una de las desigualdades. La unicidad equivale a \(q^-=q^+\). Si \(F(a^-)<\tau<F(a)\), el salto cruza estrictamente el nivel y el átomo \(a\) es el único óptimo. Cuando \(F\) se mantiene en \(\tau\) en un intervalo no trivial, los extremos admitidos quedan determinados por las desigualdades laterales. Una distribución continua puede tener un tramo plano. En el modelo condicional hay unicidad de la regla casi seguramente si y solo si los extremos coinciden casi seguramente. Ambos extremos tienen versiones medibles. Por ejemplo, para el inferior,
\[
\{q^-_n<t\}=\bigcup_{q\in\mathbb Q,\ q<t}\{\omega:K_n(\omega,(-\infty,q])\ge\tau\},
\]
y para el superior se usa la comparación estricta \(>\tau\). El cuantil inferior proporciona así una regla admisible. Bajo \(Y\in L^1\), su riesgo poblacional es finito por comparación con la acción cero. También se obtiene integrabilidad de la acción por la cota inferior de la pérdida y la desigualdad triangular.

| Caso | Ley, nivel y conjunto óptimo | Control de riesgo |
| --- | --- | --- |
| **CE26 — Átomo que cruza el nivel** | \(Y=0,2\) con masas \(1/4,3/4\), \(\tau=3/5\). En \(a=2\), \(F(a^-)=1/4<3/5<F(a)=1\). Óptimo \(\{2\}\). | \(r_\tau(2)=(1/4)(2/5)2=1/5\) y \(r_\tau(0)=(3/4)(3/5)2=9/10\). |
| **CE27 — Intervalo de óptimos** | \(Y=0,2\) con masas iguales, \(\tau=1/2\). Óptimos \([0,2]\). | \(r_{1/2}(a)=1/2\) para \(0\le a\le2\); el riesgo absoluto es \(1\). |
| **CE28 — Ley continua con intervalo óptimo** | Mezcla equiprobable de uniformes en \([0,1]\) y en \([2,3]\). \(F=1/2\) en \([1,2]\). Las medianas forman ese intervalo. | En \([1,2]\) los dos grupos tienen medias \(1/2\) y \(5/2\), de donde el riesgo absoluto es \((5/2-1/2)/2=1\). |

Para una transformación no decreciente \(g\), U02 ya demuestra que \(g(a)\) pertenece al conjunto de cuantiles de \(g(Y)\) cuando \(a\in\mathcal Q_F(\tau)\). Por la caracterización anterior, si \(g(Y)\) tiene primer momento absoluto finito, la imagen es por tanto una decisión pinball óptima para el objetivo transformado. Esto garantiza pertenencia al conjunto, aunque la selección inferior transformada pueda diferir. CE20 y CE21 de U02 exhiben esa diferencia. La continuidad izquierda en \(q^-\) es una condición suficiente para transformar exactamente la selección inferior.

**Trazabilidad.** Gneiting, §3.3, p. 21 / PDF 21, (24), usa esta forma de pérdida y la convención de cuantiles por desigualdades de la CDF. Según su definición 2.1, p. 12 / PDF 12, la consistencia estricta relativa a un funcional de valores conjuntistas exige que solo los elementos del conjunto óptimo empaten con su mínimo. Esto es compatible con un intervalo de minimizadores. Las derivadas laterales, la selección condicional y los tres controles anteriores son reconstrucciones de esta unidad. [C2-DOC-037 y 038](../INVENTARIO_DOCUMENTAL_C2.tsv) · [Adenda U02, §2](../U02/ADENDA_C2_U02.md)

## C2-U03-04 — Excedencias y decisiones con costos

**Pregunta.** ¿Cuándo conviene emitir una alerta y de qué información depende esa decisión?

Sea \(J=1_{\{g(\mathbf Y_n)>b\}}\) para un funcional boreliano \(g\) y un umbral físico \(b\), o \(J=1_{\{Y>b\}}\) para un solo registro. Sea \(p_n=\mathbb P(J=1\mid\mathcal G_n)\), calculable a partir de la ley condicional pertinente. El valor \(b\) se expresa en unidades del objetivo o del funcional. \(p_n\) y el umbral de decisión son probabilidades sin unidades. Con costos de acierto nulos se plantea

| Acción | \(J=0\) | \(J=1\) |
| --- | ---: | ---: |
| No alertar | \(0\) | \(c_{\mathrm{FN}}\) |
| Alertar | \(c_{\mathrm{FP}}\) | \(0\) |

Supónganse \(c_{\mathrm{FP}},c_{\mathrm{FN}}\) finitos, no negativos y conocidos al corte, es decir, constantes o \(\mathcal G_n\)-medibles. Los riesgos condicionados son \(r_n(1)=c_{\mathrm{FP}}(1-p_n)\) y \(r_n(0)=c_{\mathrm{FN}}p_n\), por extracción de costos conocidos. Son finitos casi seguramente. Su riesgo poblacional puede ser infinito si los costos son variables y carecen de una cota integrable adecuada. Si la suma de los costos es positiva, la diferencia \(r_n(1)-r_n(0)\) da la regla
\[
\text{alertar si }p_n>p^\star,\qquad
\text{no alertar si }p_n<p^\star,\qquad
p^\star=\frac{c_{\mathrm{FP}}}{c_{\mathrm{FP}}+c_{\mathrm{FN}}}.
\]
En igualdad, ambas acciones minimizan y una política medible puede desempatar. Una mezcla admisible según U01 también conserva el riesgo mínimo en el empate. La regla es medible porque los riesgos lo son. Si los costos son positivos e iguales, \(p^\star=1/2\). Aumentar el costo de omisión manteniendo fijo un costo de falsa alarma positivo disminuye \(p^\star\). Con \(c_{\mathrm{FP}}=0<c_{\mathrm{FN}}\) se alerta para \(p_n>0\) y hay empate en \(0\). Con \(c_{\mathrm{FN}}=0<c_{\mathrm{FP}}\) se omite para \(p_n<1\) y hay empate en \(1\). Si ambos son cero, cualquier acción es óptima y el cociente queda indefinido.

Para costos \(C_{\mathrm{FP}},C_{\mathrm{FN}}\) todavía aleatorios al corte, se comparan
\[
\mathbb E[C_{\mathrm{FP}}1_{\{J=0\}}\mid\mathcal G_n],
\qquad
\mathbb E[C_{\mathrm{FN}}1_{\{J=1\}}\mid\mathcal G_n].
\]
La comparación directa se mantiene para costos no negativos con esperanzas extendidas. Para interpretarla como un problema con riesgos finitos se exige finitud de las integrales relevantes. Reducirla a los dos riesgos con costos reemplazados por sus medias condicionales requiere que cada producto se factorice. La independencia condicional de cada costo respecto de \(J\), bajo integrabilidad, es una condición suficiente. Si \(1-p_n>0\), el cociente del primer riesgo por \(1-p_n\) representa el costo medio de falsa alarma condicionado al corte y a \(J=0\); el análogo vale para la omisión cuando \(p_n>0\). Esos costos específicos del resultado pueden diferir de las medias condicionadas solo al corte.

En **CE29**, sea \(b=3/2\), \(c_{\mathrm{FP}}=1\), \(c_{\mathrm{FN}}=2\) y \(p^\star=1/3\). Una ley puntual en \(Y=1\) y una ley equiprobable en \(\{0,2\}\) tienen la misma media \(1\). Con la primera ley, \(p_n=0\) y se debe omitir la alerta. Con la segunda, \(p_n=1/2\) y se debe alertar. Los riesgos respectivos (alertar, omitir) son \((1,0)\) y \((1/2,1)\). En **CE30**, \(J\) es equiprobable, la información inicial es trivial, \(C_{\mathrm{FP}}=1\) si \(J=0\) y \(5\) si \(J=1\), y \(C_{\mathrm{FN}}=2\). Integrar da riesgos \((1/2,1)\), mientras que usar las medias de los costos como si los productos se factorizaran da \((3/2,1)\) e invierte la decisión óptima. Los ejemplos emplean escalas idealizadas.

**Trazabilidad.** El umbral se deriva de la matriz pedida y confirma A3. Wilks, §7.8.1, p. 322 / PDF 341, ecs. (7.61a–b) y Fig. 7.24(a), ofrece un problema afín. En su matriz, proteger cuesta \(C\) con o sin evento y no proteger cuesta \(L\) si el evento ocurre. Para \(0<C<L\), restar \(C\) a ambas pérdidas en la columna con evento cambia el riesgo de cada acción en la misma cantidad \(p_nC\). La matriz equivalente tiene \(c_{\mathrm{FP}}=C\) y \(c_{\mathrm{FN}}=L-C\) y recupera exactamente el umbral \(C/L\). La lectura usa la probabilidad condicional del evento; una probabilidad pronosticada por un modelo sustituye esa cantidad y la regla solo es óptima bajo la ley que se está utilizando. [C2-DOC-039 y 040](../INVENTARIO_DOCUMENTAL_C2.tsv)

## C2-U03-05 — Acciones multihorizonte, restricciones y funcionales

**Pregunta.** ¿Cuándo es suficiente resolver problemas marginales y cuándo debe formularse una decisión sobre la trayectoria?

Sean \(H<\infty\) horizontes y \(\mathbf a=(a_1,\ldots,a_H)\). Para una suma de pérdidas marginales \(L_j(a_j,Y_j)\) no negativas y pesos \(w_j\ge0\) finitos conocidos al corte, se define
\[
L(\omega,\mathbf a,\mathbf y)=\sum_{j:w_j(\omega)>0} w_j(\omega)L_j(a_j,y_j),\qquad
r_n(\omega,\mathbf a)=\sum_{j:w_j(\omega)>0}w_j(\omega)r_{n,j}(\omega,a_j).
\]
Un horizonte de peso cero queda fuera de la suma, incluso si su pérdida marginal sería infinita. La identidad se obtiene por linealidad y extracción, o por integración de funciones no negativas con el núcleo. Cada \(r_{n,j}\) solo requiere la marginal del horizonte correspondiente.

Si \(A=\prod_j A_j\), existen selecciones medibles óptimas para los horizontes activos y sus mínimos son finitos casi seguramente donde \(w_j>0\), la regla compuesta por esas selecciones minimiza la suma. Para los componentes de peso cero basta cualquier selección admisible, por ejemplo un valor fijo de \(A_j\). La caracterización se comprueba por la suma de diferencias no negativas, ponderadas por pesos positivos. Siempre que el mínimo condicionado total sea finito, una minimizadora conjunta sobre el producto debe minimizar cada componente activo. Si todos los pesos son cero, cualquier vector admisible minimiza. Estas afirmaciones se refieren al riesgo condicionado. Para comparar riesgos poblacionales mediante excesos se requieren las condiciones de U03-01, que pueden incluir integrabilidad de productos como \(w_jr_{n,j}(\delta_j^\star)\).

Si hay restricciones conjuntas, el vector de óptimos marginales puede ser inadmisible. Basta encontrar un vector de óptimos marginales que satisfaga las restricciones para alcanzar la misma cota inferior. Cuando no se puede, se minimiza la suma sobre el conjunto admisible. La restricción afecta la optimización, mientras que la forma separable del riesgo sigue dependiendo solo de las marginales. En **CE31**, con objetivos deterministas \(Y_1=0,\ Y_2=2\), pérdida cuadrática y pesos unitarios, el vector óptimo sobre el producto es \((0,2)\). Si se exige \(a_1=a_2=t\), el riesgo es \(t^2+(t-2)^2=2(t-1)^2+2\), con solución \((1,1)\) y riesgo \(2\). Si los pesos fueran aleatorios y desconocidos al corte, se integraría su producto con cada pérdida bajo la ley condicional correspondiente. Una factorización adicional sería necesaria para tratarlos como pesos fijos obtenidos de sus medias.

Conviene distinguir tres operaciones que pueden formar parte de una misma tarea.

1. **Decidir por horizonte y luego combinar.** Se calculan \(\delta_j^\star\) con pérdidas declaradas para cada horizonte y se aplica \(g(\boldsymbol\delta^\star)\). Su optimalidad para \(g(\mathbf Y_n)\) requiere una propiedad de conmutación. Por ejemplo, para medias condicionales, \(g\) afín y los momentos requeridos, vale \(g(\mathbb E[\mathbf Y_n\mid\mathcal G_n])=\mathbb E[g(\mathbf Y_n)\mid\mathcal G_n]\).
2. **Decidir directamente para el funcional.** Se minimiza la pérdida escalar elegida usando la ley imagen \(K_n\circ g^{-1}\), recuperada de U02. Puede estimarse directamente el resumen del funcional o integrarlo desde una ley conjunta. Las marginales solo bastan cuando el riesgo del funcional se puede determinar a partir de ellas.
3. **Optimizar una pérdida de trayectoria.** Se minimiza \(\int L(\omega,\mathbf a,\mathbf y)K_n(\omega,\mathrm d\mathbf y)\) sobre las acciones vectoriales admisibles. Una pérdida que relaciona varios resultados puede requerir aspectos conjuntos de la ley. Una pérdida centrada en un solo funcional puede dejar sin determinar otras propiedades de la acción vectorial. Por ejemplo, minimizar \((g(\mathbf a)-g(\mathbf Y_n))^2\) solo identifica un valor de \(g(\mathbf a)\) si la media de \(g(\mathbf Y_n)\) es alcanzable.

En **CE32**, con información inicial trivial, \(\mathbf Y=(0,2)\) o \((2,0)\) con probabilidad \(1/2\). Las decisiones marginales cuadráticas son \((1,1)\); su máximo vale \(1\). El máximo observado es siempre \(2\), de modo que la decisión cuadrática óptima para ese funcional es \(2\), con riesgo \(0\). Usar \(1\) da riesgo \(1\). Si se cambia solo el acoplamiento a \((0,0)\) o \((2,2)\) equiprobables, las mismas marginales producen \(\mathbb E[\max(Y_1,Y_2)]=1\). El ejemplo muestra por qué combinar salidas por horizonte puede resultar insuficiente tanto para determinar la ley del funcional como para decidir bajo una pérdida particular.

**Trazabilidad.** La descomposición separable es una aplicación de C1 (2.131)–(2.132). La ley imagen y el papel de la dependencia retoman U02-02–03. Las condiciones sobre el conjunto de acciones y CE31–CE32 son reconstrucciones propias. [U02, §02–03](../U02/INVESTIGACION_C2_U02.md)

## Cotejo documental y controles reproducibles

Se priorizaron Gneiting para actos óptimos y pérdidas puntuales y Wilks para contrastar la matriz binaria. Se revisaron los encabezados y la organización del preprint de Gneiting y los sumarios de Wilks y Bishop. La §1.5 de Bishop era una alternativa introductoria, cubierta por Gneiting y C1. La lectura de fuentes se concentró en los pasajes siguientes. Los números PDF cuentan desde el primer folio físico, empezando en 1.

| Ejemplar | Versión consultada | Páginas impresas / PDF | Aporte utilizado |
| --- | --- | --- | --- |
| Tilmann Gneiting, *Making and Evaluating Point Forecasts* | arXiv:0912.0902v2, 7 de marzo de 2010. Portada con fecha adicional de 26 de noviembre de 2024. El nombre local usa el año de publicación editorial, 2011 | 10–12 / 10–12, §2, (5)–(7) y def. 2.1; 18 / 18, §3.1; 21 / 21, §3.3, (24) | Acto de Bayes, alcance de la consistencia para funcionales conjuntistas, condiciones para la pérdida cuadrática, pinball y cuantiles. |
| Daniel S. Wilks, *Statistical Methods in the Atmospheric Sciences* | 2.ª ed., Academic Press/Elsevier, 2006 | 322–323 / 341–342, §7.8.1, en particular (7.61a–b) y Fig. 7.24(a) | Formulación coste/pérdida meteorológica. La equivalencia con la matriz de esta investigación se deriva en U03-04. |

Los pasajes utilizados se cotejaron visualmente. Los SHA-256 de ambos ejemplares coinciden con el registro de normalización de la biblioteca. Las entradas nuevas del inventario trazan la lectura bibliográfica y las dependencias internas. [Inventario acumulativo](../INVENTARIO_DOCUMENTAL_C2.tsv) · [Registro de normalización](/home/dbaez/biblioteca_tesis/inteligencia_artificial/REGISTRO_NORMALIZACION_BIBLIOTECA_IA.tsv)

Los siguientes controles usan aritmética racional exacta. Comprueban valores y casos de decisión. Las pruebas de los resultados generales son las derivaciones de las cinco secciones anteriores.

```python
from fractions import Fraction as Q

# CE25. Los parciales de E[(2**N)**2] son 3k. El residuo dado N es B-1/2.
for k in (1, 2, 8):
    probs = [(2**j, Q(3, 4**j)) for j in range(1, k+1)]
    assert sum(p for _, p in probs) == 1 - Q(1, 4**k)
    assert sum(y*p for y, p in probs) == 3 * (1 - Q(1, 2**k))
    assert sum(y*y*p for y, p in probs) == 3*k
assert sum((b - Q(1, 2))**2 for b in (0, 1)) / 2 == Q(1, 4)

def pinball(a, y, tau):
    u = y - a
    return tau * max(u, 0) + (1 - tau) * max(-u, 0)

def risk_pinball(a, masses, tau):
    return sum(p * pinball(a, y, tau) for y, p in masses)

atomic = [(0, Q(1, 4)), (2, Q(3, 4))]
flat = [(0, Q(1, 2)), (2, Q(1, 2))]
assert risk_pinball(2, atomic, Q(3, 5)) == Q(1, 5)
assert risk_pinball(0, atomic, Q(3, 5)) == Q(9, 10)
assert all(risk_pinball(a, flat, Q(1, 2)) == Q(1, 2)
           for a in (0, Q(1, 2), 1, Q(3, 2), 2))
assert risk_pinball(3, flat, Q(1, 2)) == 1
assert (Q(5, 2) - Q(1, 2)) / 2 == 1

def alert_risks(p, fp, fn):
    return fp * (1 - p), fn * p

assert alert_risks(Q(1, 3), 1, 2) == (Q(2, 3), Q(2, 3))
assert alert_risks(Q(0), 0, 2) == (0, 0)
assert alert_risks(Q(1), 1, 0) == (0, 0)
assert alert_risks(Q(1, 2), 0, 0) == (0, 0)
laws = ([(1, Q(1))], flat)
assert [sum(y*p for y, p in law) for law in laws] == [1, 1]
p_event = [sum(p for y, p in law if y > Q(3, 2)) for law in laws]
assert [alert_risks(p, 1, 2) for p in p_event] == [(1, 0), (Q(1, 2), 1)]
cost_scenarios = [(0, 1, 2), (1, 5, 2)]
actual = (sum(fp for j, fp, fn in cost_scenarios if j == 0) * Q(1, 2),
          sum(fn for j, fp, fn in cost_scenarios if j == 1) * Q(1, 2))
wrong = alert_risks(Q(1, 2), Q(1 + 5, 2), 2)
assert actual == (Q(1, 2), 1) and wrong == (Q(3, 2), 1)
for p in (Q(0), Q(1, 3), Q(1)):
    wilks = (Q(1), 3*p)
    assert tuple(r - p for r in wilks) == alert_risks(p, 1, 2)

assert min((t*t + (t-2)**2, t) for t in (0, Q(1, 2), 1, Q(3, 2), 2)) == (2, 1)
paths = [(0, 2), (2, 0)]
mean_vector = tuple(Q(sum(z), 2) for z in zip(*paths))
maxima = [max(path) for path in paths]
assert mean_vector == (1, 1) and maxima == [2, 2]
assert Q(sum((max(mean_vector)-y)**2 for y in maxima), 2) == 1
assert Q(sum((2-y)**2 for y in maxima), 2) == 0
assert Q(max(0, 0) + max(2, 2), 2) == 1
```

## Cuestiones para revisión independiente

| Prioridad | Pregunta comprobable | Localizador y control |
| --- | --- | --- |
| Alta | ¿Basta la medibilidad conjunta de la pérdida y la admisibilidad de la regla para representar su riesgo condicionado por el núcleo? ¿Qué ocurre con el exceso si el riesgo óptimo es infinito? | U03-01, prueba por rectángulos y CE24. C1 (2.130)–(2.132); Gneiting p. 10 / PDF 10. |
| Alta | ¿En qué momento se exige segundo momento global y qué justifica la identidad puntual en una ley condicional con segundo momento finito? | U03-02, C1 (2.133)–(2.135), CE25 y contraste de los dos conjuntos de información. |
| Alta | ¿Las derivadas en un átomo usan correctamente \(F(a^-)\) y \(F(a)\)? ¿La regla medible puede ser única si los extremos difieren con probabilidad positiva? | U03-03, CE26–CE28; Gneiting pp. 12 y 21 / PDF 12 y 21; adenda U02 §2. |
| Alta | ¿La comparación binaria cubre costos nulos y aleatorios y recupera el cociente de Wilks con su propia matriz? | U03-04, CE29–CE30 y control de las dos matrices; Wilks p. 322 / PDF 341. |
| Alta | ¿La separación de pérdidas marginales sobrevive a pesos nulos y qué cambia si las acciones se acoplan o se optimiza un funcional? | U03-05, CE31–CE32; U02-02–03. |
