# C2-U02 — Formulación matemática del objetivo predictivo

La unidad define qué se pronostica, con qué información se condiciona la predicción y qué propiedades del resultado se pueden obtener a partir de sus componentes. El hilo conductor es un registro procesado de concentración de PM₂,₅ en un receptor. La Unidad 01 y su adenda cuentan con aprobación definitiva del investigador. Los resultados de esta unidad quedan sometidos a revisión científica.

Se recuperan la representación del registro como variable aleatoria en C1 (2.122), el condicionamiento y las propiedades de (2.130)–(2.136), y las condiciones de agregación de §2.1, (2.6)–(2.8). De U01 se conservan el corte \(u_n\), la emisión \(e_n\), el índice objetivo \(k(n,h)\), la información acumulada \(\mathcal G_{u_n}^{\mathrm{disp}}\) y el tratamiento de versiones. Se abrevia esta información por \(\mathcal G_n\). Para los enunciados matemáticos, los orígenes, los horizontes y sus intervalos son fijados por el protocolo. La U01 establece las condiciones de admisibilidad de una selección dependiente de los datos. [Informe U01](../U01/INVESTIGACION_C2_U01.md) · [Adenda U01](../U01/ADENDA_C2_U01.md) · [Sección 2.1](/home/dbaez/tesis_maestria/capitulos/02_marco_teorico.tex) · [C1](/home/dbaez/tesis_maestria/capitulos/02_procesos_estocasticos.tex)

La arquitectura original de Carbon (§3, C2 y §5.1) distingue predicción marginal y conjunta, excedencias y transformaciones. La auditoría de Codex (§4, observaciones sobre C2, y §6, C2) separa el funcional original del transformado y sitúa las estrategias multihorizonte en la formulación de la tarea. Esta unidad aplica el condicionamiento de C1 y reconstruye las identidades de agregación, transformación y propagación. La ley lognormal del tamaño de partículas en §2.2 describe otro objeto físico y no justifica una ley lognormal para los registros de concentración. [Propuesta Carbon](/home/dbaez/investigacion_tesis/IA/C1/CODEX/confrontacion/arquitectura/PROPUESTA_CARBON_FUNDAMENTOS_IA.md) · [Auditoría Codex](/home/dbaez/investigacion_tesis/IA/C1/CODEX/confrontacion/arquitectura/AUDITORIA_CODEX_FUNDAMENTOS_IA.md)

## C2-U02-01 — Objetivo escalar y relojes

**Pregunta.** ¿Qué registro se espera pronosticar y qué parte del intervalo corresponde al futuro físico?

**Definición.** Fijados \(n,h\), sea \(k=k(n,h)\), y sea \(Y_{n,h}=Y_{k,v_*}\in\mathbb R\) el registro procesado bajo una política de verificación fijada de antemano. El símbolo \(v_*\) representa la versión definida por esa política, que puede usar un registro validado posteriormente. El predictor emitido por el sistema usa la información \(\mathcal G_n\) y la regla admisible de U01. La elección de la referencia de verificación determina la variable objetivo. El registro verificado puede llegar después de la emisión y utilizarse una vez sellada esta. Si falta la referencia, se requiere una política explícita de verificación. Asignarle un valor numérico cambiaría el objetivo.

El objetivo tiene marca de validez \(t_k\), soporte de adquisición o agregación \(I_k=[a_k,b_k)\) y duración \(\ell_k=b_k-a_k>0\). El horizonte nominal \(h\) identifica el objetivo respecto del origen; en una cuadrícula regular alineada puede contar pasos y permitir \(k(n,h)=n+h\). En general, la antelación física queda descrita, respecto de la emisión, por \(t_k-e_n,\ a_k-e_n,\ b_k-e_n\), y, respecto del corte, por las cantidades análogas con \(u_n\). La separación entre registros \(t_{k+1}-t_k\), la cadencia de orígenes \(u_{n+1}-u_n\) y \(\ell_k\) son magnitudes distintas. Un registro puede utilizar coberturas intermitentes o datos auxiliares de procesamiento. En ese caso se declara tanto el intervalo nominal como su soporte efectivo.

| Relación con una referencia temporal \(r\) | Lectura del soporte \(I_k\) |
| --- | --- |
| \(r\le a_k\) | Ventana enteramente por comenzar en \(r\). |
| \(a_k<r<b_k\) | Ventana en curso en \(r\). Puede haber lecturas parciales recibidas, faltantes o aún en procesamiento. |
| \(b_k\le r\) | Ventana físicamente concluida. La verificación o su comunicación todavía pueden estar pendientes. |

Se aplica el cuadro tanto a \(r=u_n\) como a \(r=e_n\). En CE15, con \(u_n=10,\ e_n=11,\ I_k=[10{,}5,12)\), la ventana aún no empezó al corte y está en curso al emitir. Una segunda ventana \([8,9)\) con verificación recibida en 13 ya transcurrió al corte. Anticipar la versión pendiente de esta segunda ventana puede tener valor para un procedimiento de verificación, pero la antelación respecto del fenómeno físico es otra. Si la versión objetivo puede recuperarse de \(\mathcal G_n\), su ley condicional es la medida puntual en ese valor. La recuperación oracular de U01 no acredita anticipación física.

Para un objetivo continuo ideal \(Y=\ell^{-1}\int_I\rho(t)\,\mathrm dt\), la descomposición \(Y=P+R\), con \(P=\ell^{-1}\int_{I\cap(-\infty,u_n]}\rho(t)\,\mathrm dt\) y \(R\) la contribución del resto, pertenece al nivel del operador físico. Si \(P\) es \(\mathcal G_n\)-medible, la ley condicional de \(Y\) es la de \(R\) trasladada por \(P\). Esto se obtiene integrando \(1_{\{p+r\in B\}}\) con el núcleo de \(R\) y fijando \(p=P(\omega)\), primero para funciones indicadoras de rectángulos en \((p,r)\) y luego por extensión monótona. Si una parte físicamente transcurrida sigue sin observarse exactamente, corresponde condicionar la suma usando la información efectivamente recibida. Lecturas puntuales en el tramo pasado no garantizan la medibilidad de su integral exacta.

**Trazabilidad.** Brockwell y Davis, §2.1, p. impresa 40 / PDF 54, (2.1.1)–(2.1.4), parten de un \(X_n\) observado y un \(X_{n+h}\) en una escala de pasos. El protocolo de dos relojes y la relación con el operador de observación son extensiones propias a partir de U01 y C1. En Metodología tocará especificar versión objetivo, cadencia, soporte efectivo y política de verificación.

## C2-U02-02 — Funcionales de una trayectoria de registros

**Pregunta.** ¿Qué puede reconstruirse exactamente desde un vector finito de registros?

Sea \(h_1,\ldots,h_H\) una colección finita ordenada, \(H\ge1\), y \(\mathbf Y_n=(Y_{n,h_1},\ldots,Y_{n,h_H})\). Se escriben \(y_j\) para sus coordenadas genéricas, \(I_j\) para las ventanas correspondientes y \(\ell_j=|I_j|\). El vector es medible por medibilidad de las coordenadas respecto de la \(\sigma\)-álgebra boreliana producto. Para pesos fijos \(w_j\ge0\) de suma uno y un umbral simbólico \(b\), se consideran los siguientes funcionales.

| Objeto | Funcional |
| --- | --- |
| Registro a un horizonte | \(\pi_j(\mathbf y)=y_j\). |
| Media ponderada | \(g_w(\mathbf y)=\sum_j w_j y_j\). |
| Máximo de registros | \(M(\mathbf y)=\max_j y_j\). |
| Número de registros excedentes | \(N_b(\mathbf y)=\sum_j 1_{\{y_j>b\}}\). |
| Duración de la cobertura etiquetada como excedente | \(D_b(\mathbf y)=\lambda(\bigcup_{j:y_j>b} I_j)\), con \(\lambda\) medida de duración. |
| Al menos una excedencia | \(1_{\{N_b\ge1\}}=1_{\{M>b\}}\). |

Proyección, suma ponderada y máximo son continuos. Los indicadores de excedencia son borelianos y su patrón toma un número finito de valores, cada uno con una duración de unión determinada. Así se verifica la medibilidad de \(D_b\). Para ventanas disjuntas salvo extremos, \(D_b=\sum_j \ell_j\,1_{\{y_j>b\}}\). Para ventanas solapadas, esa suma cuenta repetidamente la cobertura compartida. La igualdad con el umbral pertenece al complemento de la excedencia estricta. Su tratamiento importa cuando existe probabilidad concentrada en \(b\).

### Agregación física

Sea \(A_j=\ell_j^{-1}\int_{I_j}\rho(t)\,\mathrm dt\) para una misma trayectoria integrable sobre la unión de los soportes y el intervalo de interés \(I\), con \(0<|I|<\infty\). Si las ventanas cubren \(I\) casi por doquier, no se extienden fuera de \(I\) salvo conjuntos de medida nula y son disjuntas salvo conjuntos de medida nula, entonces
\[
\langle\rho\rangle_I=\sum_j \frac{\ell_j}{|I|} A_j .
\]
Se recupera la media aritmética con ventanas de igual duración. Para cualquier familia finita de ventanas, la condición necesaria y suficiente para que los pesos fijos produzcan esa igualdad para *toda* trayectoria acotada medible es
\[
\sum_j \frac{w_j}{\ell_j}\,1_{I_j}(t)
= \frac{1_I(t)}{|I|}
\qquad\text{para }\lambda\text{-casi todo }t.
\]
La igualdad de densidades basta por integración. Para la necesidad, se prueba sobre indicadores de los conjuntos donde la diferencia tiene uno u otro signo. La misma prueba funciona restringiendo las trayectorias a concentraciones no negativas. Esta extensión de (2.6)–(2.8) admite, por ejemplo, ventanas duplicadas con pesos redistribuidos. Un hueco de longitud positiva en \(I\) impide la identidad universal. La presencia de solapamiento exige verificar los pesos o disponer de información adicional. Un promedio ponderado por caudal requiere el denominador y la medida de cada subintervalo apropiados al operador de C1, (2.121). Aplicar directamente pesos de duración a registros calibrados, promediados por otro operador o con faltantes requiere comprobar la correspondencia con esos promedios físicos.

En CE16, dos trayectorias constantes por tramos de longitud unitaria, con valores \((0,2,0)\) y \((2,0,2)\), dan ambas \(A_1=A_2=1\) sobre \([0,2)\) y \([1,3)\). Sobre \([0,3)\) sus medias son \(2/3\) y \(4/3\). Incluso un funcional no lineal de esos dos registros tendría la misma salida para ambas trayectorias. CE17 mantiene una media de uno en una ventana unitaria. El perfil constante uno y el perfil cero durante la primera mitad y dos durante la segunda tienen máximos esenciales uno y dos y duraciones físicas por encima de \(3/2\) de cero y \(1/2\). En este ejemplo el máximo de registros vale uno y la duración de ventanas etiquetadas es cero para ambas trayectorias. En general, las cotas de (2.8) se refieren a ínfimos y supremos esenciales temporales. Para identificar el supremo puntual del campo se necesitarían además condiciones como la continuidad en el intervalo. La integrabilidad temporal permite definir los promedios y la aproximación a partir de lecturas puntuales requiere hipótesis adicionales sobre la trayectoria y el muestreo, como figura en §2.1.

**Trazabilidad.** Los promedios y sus cotas se recuperan de (2.6)–(2.8). La condición para pesos arbitrarios, la duración por unión de ventanas y los contraejemplos son reconstrucciones propias.

## C2-U02-03 — Leyes marginales, conjuntas y de los funcionales

**Pregunta.** ¿Qué información probabilística basta para calcular un extremo, una media o una excedencia?

La ley condicional de \(\mathbf Y_n\) dada \(\mathcal G_n\) admite un núcleo regular \(K_n\) porque \(\mathbb R^H\) es un espacio boreliano estándar. Para todo boreliano \(B\) del espacio de una coordenada y todo boreliano \(C\) del espacio de valores de un funcional boreliano \(g\) (por ejemplo, \(\mathbb R\)),
\[
K_{n,j}(\omega,B)=K_n(\omega,\pi_j^{-1}B),\qquad
K_{n,g}(\omega,C)=K_n(\omega,g^{-1}C).
\]
Las imágenes son medidas de probabilidad para cada \(\omega\) y son medibles en \(\omega\) para cada conjunto. Su identidad condicional resulta de aplicar la del núcleo de \(\mathbf Y_n\) a \(\{\mathbf Y_n\in g^{-1}C\}\). En particular,
\[
\mathbb P(M>b\mid\mathcal G_n)=1-K_n\bigl(\,\cdot\,,(-\infty,b]^H\bigr).
\]
Para calcular esa probabilidad basta la probabilidad conjunta de que todos los registros sean \(\le b\), o un modelo que estime directamente el evento a ese umbral. La ley conjunta basta para determinar la distribución de todos los funcionales. También puede bastar información más reducida según el funcional. Con esperanzas condicionales finitas por integrabilidad de cada \(Y_{n,h_j}\),
\[
\mathbb E[g_w(\mathbf Y_n)\mid\mathcal G_n]
=\sum_j w_j\,\mathbb E[Y_{n,h_j}\mid\mathcal G_n].
\]
La igualdad admite pesos acotados \(\mathcal G_n\)-medibles y, más generalmente, extracción de factores bajo las condiciones de integrabilidad de C1. Si los pesos son aleatorios y desconocidos al corte, la ley conjunta de registros y pesos permite calcular el funcional. La esperanza de \(N_b\), por linealidad, también se obtiene de las marginales. La esperanza de \(D_b\) admite esa simplificación para ventanas disjuntas, mientras que en los solapamientos intervienen probabilidades conjuntas de etiquetado.

**CE18.** Dos objetivos binarios, con concentración codificada como 0 o 1 y \(b=1/2\), tienen probabilidades marginales de excedencia \(1/2\). Las siguientes son tres posibles distribuciones condicionales, por ejemplo en un modelo con información inicial trivial. Todas conservan la misma media esperada de la trayectoria, \(1/2\).

| Acoplamiento | Probabilidades de \((00,01,10,11)\) | \(\mathbb P(M>b)\) | Ley de \((Y_1+Y_2)/2\), en \((0,1/2,1)\) |
| --- | --- | --- | --- |
| Dependencia positiva perfecta, \(Y_2=Y_1\) | \((1/2,0,0,1/2)\) | \(1/2\) | \((1/2,0,1/2)\) |
| Independencia | \((1/4,1/4,1/4,1/4)\) | \(3/4\) | \((1/4,1/2,1/4)\) |
| Dependencia negativa perfecta, \(Y_2=1-Y_1\) | \((0,1/2,1/2,0)\) | \(1\) | \((0,1,0)\) |

Para dos indicadores con probabilidades de excedencia \(p_1,p_2\) y probabilidad de intersección \(q\), la probabilidad de unión es \(p_1+p_2-q\). Las cuatro masas son \(q,\ p_1-q,\ p_2-q,\ 1-p_1-p_2+q\), de modo que \(\max(0,p_1+p_2-1)\le q\le\min(p_1,p_2)\). La independencia condicional da \(q=p_1p_2\). La complementariedad exacta de indicadores no degenerados requiere \(p_1+p_2=1\). Para más horizontes, el evento de al menos una excedencia depende de la coincidencia de los sucesos en toda la trayectoria de registros.

Todos los cuantiles inferiores \(Q_F(p)\) de una marginal, para \(0<p<1\), determinan su CDF por \(Q_F(p)\le x\) si y solo si \(p\le F(x)\). La equivalencia se debe a la continuidad derecha de \(F\), que garantiza \(F(Q_F(p))\ge p\). Un número finito de niveles puede dejar múltiples marginales posibles. Aun con todas las marginales, CE18 muestra que dependen del acoplamiento las leyes del máximo, de la media y del evento de excedencia. La consistencia entre cuantiles de un mismo horizonte corresponde a una propiedad marginal. Para una salida que representa trayectorias se necesita además especificar una ley conjunta o relaciones suficientes para el funcional de interés.

**Trazabilidad.** C1 (2.122), (2.130)–(2.132) sustentan el vector, el núcleo y su integración. C1 (2.133)–(2.135) distingue la media condicional del predictor afín cuando el objetivo tiene segundo momento finito. C1 (2.136) ejemplifica que la información puede modificar la ley condicional dejando fija su media. CE18 aplica una distinción análoga a las marginales y al acoplamiento entre horizontes. La prueba por imagen y el ejemplo son reconstrucciones propias. Lim et al., §3, p. 5 / PDF 5, (1), ofrece una formulación de salidas cuantílicas por horizonte. La ecuación determina el índice de cada salida, sin especificar en ella un acoplamiento probabilístico de trayectorias.

## C2-U02-04 — Transformación de objetivos y de resúmenes

**Pregunta.** ¿Cuándo transformar una salida puntual equivale a calcular el mismo funcional de la variable transformada?

Para una transformación boreliana \(g\) de una variable escalar \(Y\), la ley de \(g(Y)\) dada \(\mathcal G_n\) es \(K_{n,Y}\circ g^{-1}\). Si \(\mathbb E|g(Y)|<\infty\), la media condicional transformada es la integral de \(g\) respecto de \(K_{n,Y}\), según (2.132). Sea \(\varphi\) convexa y finita en un intervalo que contiene a \(Y\) y a su media condicional casi seguramente, con \(Y,\varphi(Y)\in L^1\). Jensen condicional da
\[
\varphi\bigl(\mathbb E[Y\mid\mathcal G_n]\bigr)
\le \mathbb E[\varphi(Y)\mid\mathcal G_n].
\]
Con convexidad estricta, la igualdad se obtiene precisamente donde la ley condicional está concentrada en un punto, bajo esas hipótesis. Se aplica Jensen ordinaria a cada medida condicional donde las integrales existen. Para ver la estrictitud en una ley no puntual, se la separa mediante un corte con masa positiva en ambos lados. Las medias de ambos grupos son distintas y la convexidad estricta se aplica a su combinación. Con transformación afín, la esperanza se transforma por linealidad.

### Retransformación logarítmica

Si \(Y>0\) casi seguramente y \(Y,\log Y\in L^1\), se escribe \(Z=\log Y\) y \(m_Z=\mathbb E[Z\mid\mathcal G_n]\). Se mide \(Y\) en una unidad declarada, o se toma el logaritmo del cociente con una concentración de referencia positiva y se restituye esa escala al aplicar la exponencial. Para los valores numéricos en la unidad elegida,
\[
\mathbb E[Y\mid\mathcal G_n]
=e^{m_Z}\,\mathbb E[e^{Z-m_Z}\mid\mathcal G_n]
\ \ge\ e^{m_Z}.
\]
El factor se obtiene integrando \(e^{z-m_Z(\omega)}\) bajo la ley condicional de \(Z\). Es finito casi seguramente bajo las hipótesis dadas. Su integrabilidad global no se necesita para la identidad puntual del núcleo. \(e^{m_Z}\) es la media geométrica condicional. En CE19, \(Y=1\) o \(9\) con probabilidad \(1/2\) y con información inicial trivial. La retransformación da 3, la media aritmética es 5 y el factor vale \(5/3\). Si se impusiera condicionalmente \(Z\) normal con media \(m_Z\) y varianza \(s_Z^2\), la integral daría \(e^{m_Z+s_Z^2/2}\), al completar el cuadrado en la integral normal, también válida para \(s_Z^2=0\). Ese es un caso particular. Usar una corrección de ese tipo requiere una hipótesis distributiva; la positividad no la proporciona.

### Cuantiles inferiores y discontinuidades

Se adopta \(Q_F(p)=\inf\{x:F(x)\ge p\}\), para \(0<p<1\). Con un núcleo regular real se puede elegir una versión \(\mathcal G_n\)-medible, pues \(\{Q_F(p)<a\}=\bigcup_{r\in\mathbb Q,\ r<a}\{F(r)\ge p\}\), donde \(F\) representa la CDF condicional. Los resultados siguientes se aplican a cada ley del núcleo y a cada nivel elegido.

Sea \(x_p=Q_{F_Y}(p)\) y \(g:\mathbb R\to\mathbb R\) no decreciente. Si \(g(x_p-)=\lim_{x\uparrow x_p}g(x)\), entonces
\[
 g(x_p-)\ \le\ Q_{F_{g(Y)}}(p)\ \le\ g(x_p).
\]
En la cota superior, \(\{Y\le x_p\}\subseteq\{g(Y)\le g(x_p)\}\) y \(F_Y(x_p)\ge p\). En la inferior, para \(z<g(x_p-)\) se elige \(x<x_p\) con \(g(x)>z\), por lo que \(\mathbb P(g(Y)\le z)\le\mathbb P(Y<x)\le F_Y(x)<p\). Si \(g\) es continua por la izquierda en \(x_p\), las cotas coinciden y se obtiene la transformación exacta. Se incluyen las funciones estrictamente crecientes continuas en el dominio de interés, como logaritmo sobre concentraciones positivas, y las no estrictas continuas, como el recorte superior \(g(x)=\min(x,c)\). También hay igualdad en un salto si \(p>F_Y(x_p^-)\), porque para cualquier \(z<g(x_p)\) solo pueden contribuir valores \(Y<x_p\). Cuando la transformación se define en un intervalo se emplea la misma prueba en su soporte. Si \(x_p\) es el extremo inferior y \(g\) es monótona allí, el valor \(g(x_p)\) ya es una cota inferior de \(g(Y)\).

En CE20, \(Y\sim\mathrm{Unif}(0,2)\) y \(p=1/2\). La función estrictamente creciente \(g(x)=x+1_{\{x\ge1\}}\) tiene \(g(x_p)=2\), mientras que la CDF de \(g(Y)\) alcanza \(1/2\) por primera vez en 1. En CE21, el redondeo hacia abajo \(g(x)=\lfloor x\rfloor\) produce valores 0 y 1 con masas iguales. El cuantil inferior vale 0 y \(g(x_p)=1\). Ambos contraejemplos conciernen a un representante del cuantil bien especificado. En el pasaje de Gneiting, §3.3, p. 21 / PDF 21, el cuantil se introduce mediante \(F(x^-)\le p\le F(x)\), condición que admite varios valores. Su mención de equivariancia bajo transformaciones monótonas requiere precisar la convención y la continuidad antes de usarla para el cuantil inferior. Las cotas y los contraejemplos anteriores se deducen directamente para esta convención.

Un índice de calidad del aire sirve como motivación de un objetivo derivado. Puede intervenir un cambio de escala o una regla por categorías. En ese caso se especificaría primero si el índice corresponde a un registro o a un funcional de varias ventanas, y después se obtendría su ley por imagen. Transformar una media de concentración, transformar un cuantil bajo las hipótesis anteriores y pronosticar directamente un índice representan operaciones con condiciones distintas. En esta unidad no se fijan categorías ni reglas de decisión.

**Trazabilidad.** La identidad de integración y Jensen se recuperan de C1 (2.131)–(2.132). La demostración para el cuantil inferior, el factor logarítmico y los ejemplos son reconstrucciones propias. La lectura de Gneiting se limita a la definición de cuantil y la observación sobre transformaciones.

## C2-U02-05 — Estrategias multihorizonte y propagación

**Pregunta.** ¿En qué condiciones se puede sustituir la integración sobre estados futuros por la iteración de una regla puntual?

Sea \(\Phi_n\) un vector de información admisible al corte. Las reglas siguientes se consideran conjuntamente medibles en sus entradas y estados de ajuste, conforme a U01. Las covariables futuras que figuren como entradas deterministas para el cálculo deben ser accesibles en su versión admisible al corte.

| Estrategia | Formulación |
| --- | --- |
| Directa | Una regla \(f_j(\Phi_n)\) para cada horizonte \(h_j\). Las reglas pueden compartir insumos y parámetros. |
| Recursiva puntual | Una regla de un paso sobre un estado o historial. Se incorporan sus salidas al estado que se usa en el siguiente paso, a partir del estado inicial disponible. |
| De salida múltiple | Una aplicación \(F(\Phi_n)\) con valores en \(\mathbb R^H\), o en un producto de espacios de salida. Una salida vectorial de puntos o de resúmenes marginales no especifica por sí sola un núcleo conjunto. |
| Híbrida | Por ejemplo, mapas específicos por horizonte \(f_j(\Phi_n,\widehat y_1,\ldots,\widehat y_{j-1})\) que reutilizan predicciones anteriores, o salidas por bloques que alimentan un cálculo posterior. |

La distinción directa–recursiva se refiere a la forma de producir horizontes y puede combinarse con salidas múltiples. Si el interés es incertidumbre conjunta, se requiere una ley sobre el vector, por ejemplo mediante un núcleo o un mecanismo que genere trayectorias con una dependencia especificada. Un modelo de estado puede realizar pasos intermedios aunque solo se soliciten algunos horizontes no consecutivos.

### Qué se puede iterar para una media condicional

Considérese, para un origen fijo, una sucesión de estados \(S_j\) integrables en los pasos pertinentes y \(\sigma\)-álgebras \(\mathcal F_j\) crecientes con \(\mathcal F_0=\mathcal G_n\), tales que \(S_j\) sea \(\mathcal F_j\)-medible. Si la media condicional de un paso satisface
\[
\mathbb E[S_{j+1}\mid\mathcal F_j]=m_j(S_j),
\]
la propiedad de torre da
\[
\mathbb E[S_{j+1}\mid\mathcal G_n]
=\mathbb E[m_j(S_j)\mid\mathcal G_n].
\]
Una regla puntual que realimenta la media usa en cambio \(m_j(\mathbb E[S_j\mid\mathcal G_n])\). La igualdad se obtiene si \(S_j\) es conocido al corte o si \(m_j(s)=A_j s+b_j\) es afín, con coeficientes fijos o \(\mathcal G_n\)-medibles y productos integrables, por linealidad y extracción de factores. Si la condición vale en cada paso y se inicia con \(\mathbb E[S_0\mid\mathcal G_n]\), la iteración recupera por inducción las medias de los estados. Estos son criterios suficientes. Una transformación no lineal también puede dar igualdad para leyes particulares. Si el objetivo observado es \(Y_j=g_j(S_j)\), recuperar la media del estado permite obtener la media del objetivo por aplicación directa de \(g_j\) cuando esa transformación es afín o cuando se demuestra que conmuta con la esperanza pertinente. Si los coeficientes futuros son inciertos, se requiere su distribución conjunta con el estado u otras condiciones que permitan efectuar la integración.

**CE22.** Sea \(S_0=0\) y \(S_{j+1}=S_j^2+\varepsilon_{j+1}\), con innovaciones independientes, cada una equiprobable en \(\{0,2\}\). La media de un paso es \(m(s)=s^2+1\). Así, \(\mathbb E S_1=1\) y la realimentación da \(m(1)=2\). Condicionando sobre los dos estados posibles, \(\mathbb E S_2=(m(0)+m(2))/2=3\). La ley de \(S_2\) asigna \(1/4\) a cada valor de \(\{0,2,4,6\}\). En este caso el error de sustitución en la media a dos pasos es exactamente \(\operatorname{Var}(S_1)=1\). El ejemplo aísla un fallo de integración con una media de un paso exacta.

### Propagación de leyes

Supóngase que para cada paso existe un núcleo de transición \(L_j\) para el estado siguiente condicionado al estado presente y que la ley condicional dado \(\mathcal F_j\) tiene la forma \(L_j(S_j,\cdot)\). Los núcleos pueden depender de parámetros o entradas conocidas al corte, en cuyo caso se requiere medibilidad conjunta y se consideran fijos para cada historia del corte. Escribiendo \(\mu_j\) para la ley condicional de \(S_j\) dada \(\mathcal G_n\),
\[
\mu_{j+1}(B)=\int L_j(s,B)\,\mu_j(\mathrm ds).
\]
Para un conjunto \(B\) fijo, la identidad resulta de aplicar torre a \(1_{\{S_{j+1}\in B\}}\) e integrar \(L_j(s,B)\) con \(\mu_j\). Se obtiene un núcleo en el espacio de estados, y la extensión a una familia de conjuntos se hace usando las propiedades de núcleo. Bajo la misma condición de transición respecto de la historia, el producto iterado de núcleos con \(\mu_0\) produce la ley conjunta del camino. Si el estado inicial se conoce al corte, \(\mu_0\) es puntual. Si covariables futuras no observadas afectan las transiciones, se las puede incorporar al estado o integrarlas bajo su ley condicional conjunta. Sustituirlas por una trayectoria determinada define un cálculo condicionado adicional, salvo que se justifique la equivalencia para el funcional buscado.

**Trazabilidad.** Lim et al., §2, p. 4 / PDF 4, compara la realimentación y la salida para horizontes predefinidos. La discusión de covariables allí se refiere a implementaciones particulares. Brockwell y Davis, §3.3.1, p. 91 / PDF 104, (3.3.11)–(3.3.12), obtiene una recursión a origen fijo para el predictor lineal de un modelo ARMA. La identidad de medias de esta investigación es una aplicación de torre de C1 distinta de aquella proyección afín. La extensión híbrida, la prueba por núcleos y CE22 son formulaciones propias. Las estrategias ofrecen representaciones distintas de la tarea. El ejemplo no establece una jerarquía general de su rendimiento.

## Cotejo documental y comprobaciones

Se revisaron primero los sumarios de Brockwell–Davis, Shumway–Stoffer, Wilks y Jolliffe–Stephenson, y los encabezados y secciones de los preprints de Lim et al. y Gneiting. Shumway–Stoffer, §3.5, repetiría el respaldo del caso lineal. Los pasajes candidatos de Wilks y Jolliffe–Stephenson se orientan principalmente a pronóstico meteorológico y verificación. Su lectura interior se reserva para una pregunta concreta de evaluación. La teoría de condicionamiento necesaria ya está documentada en C1 y no requirió reabrir Durrett. Se cotejaron visualmente los pasajes sustantivos indicados a continuación. Las páginas PDF cuentan desde el primer folio físico, empezando en 1.

| Ejemplar local | Edición o versión del archivo | Localizador leído | Papel |
| --- | --- | --- | --- |
| Brockwell2016.pdf | Peter J. Brockwell y Richard A. Davis, *Introduction to Time Series and Forecasting*, 3.ª ed., Springer, 2016 | §2.1, p. 40 / PDF 54; §3.3.1, p. 91 / PDF 104 | Caso de \(h\) pasos en índice regular y ejemplo de recursión lineal. |
| Lim2021.pdf | Bryan Lim, Sercan Ö. Arık, Nicolas Loeff y Tomas Pfister, *Temporal Fusion Transformers for Interpretable Multi-horizon Time Series Forecasting*, arXiv:1912.09363v3, 27-09-2020. El nombre usa el año de publicación, 2021 | §2, p. 4 / PDF 4; §3, p. 5 / PDF 5, (1) | Formulación de horizontes múltiples e indexación de las salidas. |
| Gneiting2011.pdf | Tilmann Gneiting, *Making and Evaluating Point Forecasts*, arXiv:0912.0902v2, 07-03-2010. Fecha adicional de portada 26-11-2024. El nombre usa el año de publicación, 2011 | §3.3, p. 21 / PDF 21, definición inicial y párrafo posterior al teorema 3.3 | Contraste entre definición de cuantil y alcance de la transformación monótona. |

Las huellas de los ejemplares coinciden con el TSV de normalización, incluidas las tres obras vistas únicamente en el sumario. El inventario acumulativo registra ambas clases de consulta y distingue las páginas de respaldo científico. Los dos antecedentes de arquitectura coinciden con su manifiesto de archivo. [Inventario acumulativo](../INVENTARIO_DOCUMENTAL_C2.tsv) · [Normalización](/home/dbaez/biblioteca_tesis/inteligencia_artificial/REGISTRO_NORMALIZACION_BIBLIOTECA_IA.tsv)

Los controles de CE16–CE19 y CE22 son exactos. Los promedios y las leyes discretas pueden verificarse con este cálculo en Python, sin aleatoriedad ni dependencias de terceros. CE20 y CE21 se comprueban por sus CDF, incluido el valor en el borde del salto.

```python
from fractions import Fraction as Q
from itertools import product

for r in ((0, 2, 0), (2, 0, 2)):
    assert (Q(sum(r[:2]), 2), Q(sum(r[1:]), 2)) == (1, 1)
assert [Q(sum(r), 3) for r in ((0, 2, 0), (2, 0, 2))] == [Q(2, 3), Q(4, 3)]
rutas = ((1, 1), (0, 2))
assert [(Q(sum(r), 2), max(r), Q(sum(x > Q(3, 2) for x in r), 2))
        for r in rutas] == [(1, 1, 0), (1, 2, Q(1, 2))]
pares = tuple(product((0, 1), repeat=2))
for q, union in ((Q(1, 2), Q(1, 2)), (Q(1, 4), Q(3, 4)), (Q(0), Q(1))):
    masas = (q, Q(1, 2) - q, Q(1, 2) - q, q)
    assert sum(masas) == 1
    assert all(sum(p * y[j] for y, p in zip(pares, masas)) == Q(1, 2)
               for j in (0, 1))
    assert 1 - masas[0] == union
    assert tuple(sum(p for y, p in zip(pares, masas) if sum(y) == k)
                 for k in range(3)) == (q, 1 - 2*q, q)
assert Q(1 + 9, 2) == 5 and 3**2 == 1 * 9 and Q(5, 3) == Q(1, 2) * (Q(1, 3) + 3)
s2 = sorted(a*a + b for a, b in product((0, 2), repeat=2))
assert s2 == [0, 2, 4, 6] and Q(sum(s2), 4) == 3
assert Q(0 + 2, 2)**2 + 1 == 2
```

## Cuestiones para revisión científica

| Prioridad | Cuestión comprobable | Localizador y control |
| --- | --- | --- |
| Alta | Para una ventana en curso, ¿basta conocer la hora de corte para trasladar la ley del tramo futuro? | U02-01, descomposición \(P+R\); (2.6), C1 (2.132), U01, CE15. Comprobar la medibilidad de \(P\) y la separación entre validez y verificación. |
| Alta | ¿La condición de igualdad de densidades temporales caracteriza los pesos que reconstruyen el promedio universalmente? | U02-02, prueba por indicadores y CE16; §2.1 (2.6)–(2.8). CE17 controla el máximo y la duración. |
| Alta | ¿Cambian las leyes del máximo y de la media aunque las marginales coincidan? | U02-03, CE18 y cotas en \(q\); C1 (2.132). Verificar qué información basta para un evento o una esperanza. |
| Alta | ¿Qué regularidad sobre \(g\) justifica la transformación del cuantil inferior y qué hipótesis exige el factor de retransformación? | U02-04, CE19–CE21, C1 (2.131)–(2.132); Gneiting p. 21 / PDF 21. Comprobar bordes de saltos y átomos. |
| Alta | ¿Bajo qué hipótesis coincide la composición de medias de un paso con la media condicional de varios pasos? | U02-05, torre y CE22; Brockwell–Davis p. 91 / PDF 104 como contraste lineal. Verificar también la hipótesis de transición para el producto de núcleos. |
| Complementaria | ¿Qué funcionales interesan para la pregunta empírica y cuál será el soporte efectivo de cada etiqueta? | Definiciones U02-01–02 y U01. Las ventanas, umbrales y versiones de verificación quedan para la definición del diseño. |

Los resultados se aplican al diseño de un pronóstico de PM₂,₅ una vez declarado si se busca un registro, una agregación, un extremo o un evento. La elección de un resumen, la salida de un modelo y la verificación son decisiones posteriores.
