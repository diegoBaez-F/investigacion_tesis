# Adenda a C2-U02 — Rectificaciones posteriores a la revisión científica

El investigador aceptó los desarrollos U02-01 a U02-03 y los ocho contraejemplos originales CE15–CE22. Esta adenda precisa U02-04 y U02-05 antes de la revisión de cierre. [Informe original](INVESTIGACION_C2_U02.md)

## 1. Retransformación logarítmica

Bajo las hipótesis de U02-04, \(Y>0\) casi seguramente, \(Y,Z\in L^1\) con \(Z=\log Y\), y \(m_Z=\mathbb E[Z\mid\mathcal G_n]\). La variable \(e^{Z-m_Z}\) es no negativa. Se interpreta su esperanza condicional en sentido extendido, o como la integral de \(e^{z-m_Z(\omega)}\) bajo la ley condicional de \(Z\). Para comprobar la primera interpretación, sea \(H=e^{-m_Z}\), finito y \(\mathcal G_n\)-medible casi seguramente. La extracción de \(H\wedge r\) en \(\mathbb E[(H\wedge r)Y\mid\mathcal G_n]\) y la convergencia monótona condicional cuando \(r\to\infty\) dan
\[
\mathbb E[e^{Z-m_Z}\mid\mathcal G_n]
=e^{-m_Z}\mathbb E[Y\mid\mathcal G_n]<\infty
\qquad\text{casi seguramente}.
\]
El producto es finito casi seguramente porque \(m_Z\) es finito y \(Y\) es integrable. Este argumento no presupone que \(e^{Z-m_Z}\) sea integrable en el espacio de probabilidad completo.

\(e^{m_Z}\) es la media geométrica condicional. Al multiplicarla por el factor se recupera la media aritmética condicional. Por Jensen, el factor es al menos uno. Si se postula una ley condicional normal para \(Z\), con varianza \(s_Z^2\), el factor es \(e^{s_Z^2/2}\). Esta corrección particular depende de la hipótesis de normalidad. CE19 conserva los valores \(3\), \(5\) y \(5/3\), respectivamente, para la media geométrica, la media aritmética y el factor. [C1, (2.131)–(2.132)](/home/dbaez/tesis_maestria/capitulos/02_procesos_estocasticos.tex)

## 2. Cuantiles como conjunto y como selección inferior

Para \(0<p<1\), el conjunto de cuantiles de una ley con CDF \(F\) es
\[
\mathcal Q_F(p)=\{x:F(x^-)\le p\le F(x)\}.
\]
El cuantil inferior \(Q_F(p)=\inf\{x:F(x)\ge p\}\) es el menor elemento de ese conjunto. La continuidad por la derecha da \(F(Q_F(p))\ge p\). A la izquierda de \(Q_F(p)\) se tiene \(F(y)<p\), por lo que \(F(Q_F(p)^-)\le p\).

Sea \(g:\mathbb R\to\mathbb R\) no decreciente. Para cualquier \(x\in\mathcal Q_{F_Y}(p)\),
\[
\{g(Y)<g(x)\}\subseteq\{Y<x\},
\qquad
\{Y\le x\}\subseteq\{g(Y)\le g(x)\}.
\]
La primera inclusión sigue porque \(Y\ge x\) implica \(g(Y)\ge g(x)\). La segunda es una aplicación directa de la monotonía. Tomando probabilidades,
\[
F_{g(Y)}(g(x)^-)\le F_Y(x^-)\le p\le F_Y(x)\le F_{g(Y)}(g(x)).
\]
Así, \(g(\mathcal Q_{F_Y}(p))\subseteq\mathcal Q_{F_{g(Y)}}(p)\). Esto garantiza la pertenencia de \(g(x)\) al conjunto transformado. La selección del menor elemento puede cambiar. Dado \(q=Q_{F_Y}(p)\), siguen vigentes las cotas de U02-04
\[
g(q^-)\le Q_{F_{g(Y)}}(p)\le g(q).
\]
En particular, hay igualdad con \(g(q)\) si \(g\) es continua por la izquierda en \(q\). El argumento también se aplica a cada ley de un núcleo condicional.

- **CE20.** Con \(Y\) uniforme en \((0,2)\), su única mediana es \(1\). Para \(g(x)=x+1_{\{x\ge1\}}\), \(g(Y)\) tiene la mitad de la masa en \((0,1)\) y la otra mitad en \((2,3)\). Su CDF es \(1/2\) en \([1,2]\), inferior a \(1/2\) por debajo de \(1\), y \(F_{g(Y)}(z^-)>1/2\) para \(z>2\). El conjunto de medianas es \([1,2]\), su mediana inferior es \(1\) y \(g(1)=2\).
- **CE21.** Con la misma \(Y\) y \(g(x)=\lfloor x\rfloor\), \(g(Y)\) tiene masas iguales en \(0\) y \(1\). En \(0\), la CDF salta de \(0\) a \(1/2\), y en \(1\), de \(1/2\) a \(1\). El conjunto de medianas es \([0,1]\), su mediana inferior es \(0\) y \(g(1)=1\).

En ambos ejemplos, la imagen de la mediana original pertenece al conjunto de medianas transformadas. La definición de Gneiting incluye cualquier valor que cumpla las dos desigualdades de la CDF. La pertenencia demostrada es compatible con esa convención y los ejemplos solo refutan una afirmación general de equivarianza para la selección inferior. La optimalidad bajo pérdida *pinball* queda reservada para U03. [Gneiting, §3.3, p. 21 / PDF 21, C2-DOC-026](../INVENTARIO_DOCUMENTAL_C2.tsv)

## 3. Estado inicial y filtración auxiliar

Sea \((\Omega,\mathscr F,\mathbb P)\) el espacio de probabilidad. Para un origen fijo se sustituye el supuesto general \(\mathcal F_0=\mathcal G_n\) por
\[
\mathcal G_n\subseteq\mathcal F_0\subseteq\mathcal F_1\subseteq\cdots\subseteq\mathscr F,
\]
con \(S_j\) adaptado a \((\mathcal F_j)\). Sirve \(\mathcal F_j=\mathcal G_n\vee\sigma(S_0,\ldots,S_j)\). Esta filtración auxiliar representa la historia del estado para formular las transiciones. La información que puede usar la regla emitida sigue siendo \(\mathcal G_n\). Si \(\mathcal F_0=\mathcal G_n\) y \(S_0\) es \(\mathcal F_0\)-medible, el estado inicial se conoce al corte y se puede elegir \(\mu_0(\omega,\cdot)=\delta_{S_0(\omega)}\). Con estado inicial parcialmente observado se parte de su ley condicional \(\mu_0\), que puede ser no puntual.

Para estados euclídeos integrables, supóngase que
\(\mathbb E[S_{j+1}\mid\mathcal F_j]=m_j(\omega,S_j)\) casi seguramente, con \(m_j\) conjuntamente medible en la información del corte y el estado. Por torre,
\[
\mathbb E[S_{j+1}\mid\mathcal G_n]
=\mathbb E[m_j(\omega,S_j)\mid\mathcal G_n].
\]
Si \(m_j(\omega,s)=A_j(\omega)s+b_j(\omega)\), con coeficientes \(\mathcal G_n\)-medibles y términos integrables, se recupera la recursión puntual
\[
\bar S_{j+1}=A_j\bar S_j+b_j,\qquad
\bar S_j=\mathbb E[S_j\mid\mathcal G_n],
\]
incluso con \(\mu_0\) no puntual. Se obtiene también igualdad al evaluar \(m_j\) en \(\bar S_j\) cuando \(S_j\) se conoce al corte. Estos son criterios suficientes, como en el informe original. [C1, (2.131)](/home/dbaez/tesis_maestria/capitulos/02_procesos_estocasticos.tex)

**CE23 — Incertidumbre inicial.** Sea \(\mathcal G_n\) trivial y \(S_0\) equiprobable en \(\{-1,1\}\). Con \(S_1=S_0^2\), la transición es determinista y \(\mathbb E[S_1\mid\mathcal G_n]=(1+1)/2=1\). Evaluar la transición en la media inicial da \(((-1+1)/2)^2=0\). La propagación de \(\mu_0=(\delta_{-1}+\delta_1)/2\) por \(s\mapsto s^2\) da \(\delta_1\). En CE23 la incertidumbre está en el estado inicial. En CE22 surge con la primera innovación a partir de un estado inicial conocido. [Registro de contraejemplos](../REGISTRO_CONTRAEJEMPLOS_C2.md)

## 4. Núcleos de transición con parámetros conocidos al corte

Sean \(S_j\) y \(S_{j+1}\) estados en espacios borelianos estándar \((E_j,\mathcal E_j)\) y \((E_{j+1},\mathcal E_{j+1})\), respectivamente. Sea \(\mu_j\) una ley condicional regular de \(S_j\) dada \(\mathcal G_n\). Se supone que \(L_j(\omega,s,\cdot)\) es una medida de probabilidad en \((E_{j+1},\mathcal E_{j+1})\) para cada \((\omega,s)\). Para cada \(B\in\mathcal E_{j+1}\), la aplicación \((\omega,s)\mapsto L_j(\omega,s,B)\) es \(\mathcal G_n\otimes\mathcal E_j\)-medible. Por ejemplo, \(L_j(\omega,s,B)=\ell_j(\theta(\omega),s,B)\) para un parámetro o covariable \(\theta\) conocido al corte y un núcleo \(\ell_j\) medible conjuntamente en su espacio de parámetros medible y \(E_j\).

La hipótesis de transición respecto de la historia auxiliar es, para cada \(B\in\mathcal E_{j+1}\),
\[
\mathbb E[1_{\{S_{j+1}\in B\}}\mid\mathcal F_j]
= L_j(\omega,S_j,B) \qquad\text{casi seguramente}.
\]
Aplicando torre y luego integración condicional se obtiene la versión
\[
\mu_{j+1}(\omega,B)
=\int_{E_j} L_j(\omega,s,B)\,\mu_j(\omega,\mathrm ds).
\]
Para justificar la integración con un integrando que depende de \(\omega\), se empieza con \(1_A(\omega)1_C(s)\), donde \(A\in\mathcal G_n\) y \(C\in\mathcal E_j\). La identidad se obtiene extrayendo \(1_A\) y aplicando la definición de \(\mu_j\) a \(C\). Por clase monótona se extiende a integrandos acotados conjuntamente medibles, incluido \(L_j(\omega,s,B)\). El lado derecho es medible respecto de \(\mathcal G_n\) para cada \(B\) y define una medida de probabilidad en \(B\), por convergencia monótona. Por ello puede elegirse como núcleo regular de \(S_{j+1}\) dado el corte.

La condición respecto de \(\mathcal F_j\) permite también propagar la ley conjunta de un camino finito. En un rectángulo de estados sucesivos, el indicador de la parte del camino hasta \(j\) es \(\mathcal F_j\)-medible. Se lo conserva al sustituir el último indicador por \(L_j\) y se repite el argumento hacia atrás. La identidad en rectángulos determina la ley en la \(\sigma\)-álgebra producto. De esta forma se conserva la dependencia a través de los estados y se admiten tanto una \(\mu_0\) puntual como una \(\mu_0\) no puntual. [Informe U02, §05](INVESTIGACION_C2_U02.md) · [C1, (2.131)–(2.132)](/home/dbaez/tesis_maestria/capitulos/02_procesos_estocasticos.tex)
