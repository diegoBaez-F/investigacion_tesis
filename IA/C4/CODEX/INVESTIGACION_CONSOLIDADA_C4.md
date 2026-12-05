# Investigación científica consolidada de C4

**Aprendizaje supervisado sobre ventanas temporales y ensambles de árboles de decisión.** Referencia del manuscrito: aaa8cada0717d3e90c887af1429b3ed13ce03703. Referencia de investigación: 62a5868dac046b3cf36208e7405b2c06c258d9b2. Los identificadores se vinculan con REGISTRO_AFIRMACIONES_C4.tsv. Los controles de scripts/verificar_c4.py confirman casos finitos. Las demostraciones establecen las afirmaciones generales bajo sus respectivas hipótesis.

## U1. Representación supervisada de series temporales

### C4-U1-01. Origen, representación y admisibilidad

En C1, (2.120) define el registro procesado mediante operadores de adquisición y procesamiento. En C2, (2.144) distingue el corte de disponibilidad \(u_n\), la emisión \(e_n\) y la validez del objetivo \(Y_{n,h}\). Por (2.145)–(2.146), el mensaje disponible al corte y la información \(\mathcal G_n\) determinan qué entradas puede utilizar la regla. Si \(\Phi_{n,h}\) es una aplicación medible a \(\mathbb R^{d_h}\) construida a partir de mensajes disponibles y parámetros de transformación accesibles, entonces \(\sigma(\Phi_{n,h})\subseteq\mathcal G_n\). La dependencia respecto de \(h\) permite incluir, por ejemplo, un producto meteorológico válido durante la ventana objetivo cuando su versión efectivamente está disponible en \(u_n\). La fecha de validez por sí sola no acredita su disponibilidad. Esta formulación desarrolla el marco de C2. Lim et al., §3, pp. 5–6 / PDF 5–6 distingue clases de entradas en un diseño particular.

### C4-U1-02. Retardos, agregaciones y pérdidas de información

Sea \(Z^{\rm disp}_{n,\ell}\) un registro de una posición histórica especificada y una versión seleccionada según la procedencia de C2. La diferencia \(\Delta Z=Z^{\rm disp}_{n,0}-Z^{\rm disp}_{n,\ell}\) tiene las unidades del registro. Dividir por un tiempo físico positivo y comparable da una diferencia por unidad de tiempo. En una ventana finita se puede usar
\[
 \bar Z_{n,W}=\frac{\sum_{i\in W} M_{ni}a_{ni}Z_{ni}}{\sum_{i\in W}M_{ni}a_{ni}},
 \qquad M_{ni}\in\{0,1\},\quad a_{ni}\ge 0 ,
\]
donde el producto del numerador se define por casos y vale cero si la observación está ausente. Se requiere denominador positivo en la rama del cociente, y una regla medible preespecificada cuando es cero, por ejemplo valor convencional acompañado de un indicador. Índices, pesos y selección de celdas deben derivarse de información disponible. Un promedio ponderado por área en una malla o por duración de registros puede ser un predictor, con sus unidades y soporte declarados. Reconstruir una magnitud física promediada exige además la identidad de agregación de C2. La superposición de ventanas puede inducir dependencia aun sobre entradas blancas, (2.128).

La dimensión \(d_h\) cuenta coordenadas. Incluir dos veces una de ellas aumenta esa dimensión y deja inalterada la σ-álgebra. El promedio de \((0,2)\) y \((2,0)\) vale 1 en ambos casos y elimina la distinción entre las últimas lecturas. Si el objetivo es cuadrado-integrable, la torre y (2.133) dan, con \(m=\mathbb E[Y_{n,h}\mid\mathcal G_n]\) y \(m_\Phi=\mathbb E[Y_{n,h}\mid\sigma(\Phi_{n,h})]\),
\[
 \mathbb E[(Y_{n,h}-m_\Phi)^2]=\mathbb E[(Y_{n,h}-m)^2]+\mathbb E[(m-m_\Phi)^2].
\]
La igualdad de medias condicionales casi segura es necesaria y suficiente para conservar el óptimo cuadrático. Preservar la ley condicional completa exige igualdad de probabilidades condicionales en una clase determinante, por ejemplo semirrectas de extremos racionales para un objetivo real. Ninguna conclusión establece por sí sola que una ventana finita reconstruya el estado atmosférico latente de C3. La comparación empírica de información se reserva para C7.

### C4-U1-03. Etiquetas y ajuste

Para una regla ajustada al corte \(u_n\), una fila con origen \(i\), horizonte \(h\) y versión requerida \(\nu_\star\) entra si la etiqueta especificada ya se pudo consultar y la fila satisface las reglas del período de ajuste. El vector base de ese origen reproduce la información atribuida a \(u_i\) en el régimen declarado. El normalizador, imputador, selección de variables e hiperparámetros son parte del procedimiento estimado. Pueden ajustarse usando datos admisibles **al corte de ajuste**, no con la evaluación futura. Autorización de ese ajuste no significa reescribir los mensajes históricos ni entrenar con datos revisados si la tarea exige versiones operativas originales. Una etiqueta verificable después del origen es habitual. Usarla antes de su acceso es fuga. Conjunto \(u_i\le u_n\) y finales de validez pasados es insuficiente. Control sintético: validez 6, acceso de etiqueta 9, corte de ajuste 8, fila inadmisible. La separación efectiva de conjuntos, cobertura y validez inferencial quedan en C7.

### C4-U1-04. Estrategias multihorizonte

- **Directa:** ajusta \(f_h(\Phi_{n,h})\) por horizonte. La métrica, tarea y elegibilidad pueden variar con \(h\).
- **Recursiva:** ajusta una transición de un paso y alimenta estimaciones propias a los pasos siguientes. Las futuras entradas desconocidas requieren un supuesto o un modelo, o su propagación conjunta. El ajuste con estados observados y el uso sobre estados estimados inducen entradas diferentes. Por (2.153)–(2.154), la composición de medias sólo coincide con la media propagada bajo hipótesis adicionales, por ejemplo linealidad afín en el estado para la integración pertinente.
- **Multisalida:** emite \((f_1,\ldots,f_H)\) en una sola regla. Para pérdidas marginales separables sin restricciones la decisión poblacional se descompone por (2.161). La imposición de parámetros comunes o de restricciones de acción puede acoplar los problemas. Un vector puntual carece por sí mismo de una ley conjunta.
- **Híbrida:** combina ajustes directos e información generada por pasos anteriores, por ejemplo una regla por horizonte que utiliza pronósticos de horizontes menores. Las entradas generadas que se usen al ajustar deben representar el régimen de emisión declarado. Las etiquetas futuras realizadas, utilizadas en lugar de predicciones, cambiarían ese régimen.

Contraste directo/iterado: Lim et al., prepublicación v3, §2 p. 4 / PDF 4. Híbridos, manejo de etiquetas y análisis de funcionales son síntesis de C2 y reconstrucciones propias.

## U2. Árboles de decisión

### C4-U2-01. Partición y acciones de hoja

Con predictores reales y cortes binarios paralelos a los ejes, cada camino impone un conjunto de desigualdades. Sus hojas \(R_j\) particionan el dominio según una convención para las igualdades, y \(T(x)=\sum_j c_j\mathbf1_{\{x\in R_j\}}\). Los parámetros \(c_j\) minimizan el riesgo empírico local cuando se fijan las hojas. Con pesos \(w_i\ge 0\) y suma positiva en la hoja, el óptimo cuadrático es la media ponderada. Cada media pertenece al intervalo mínimo–máximo de las respuestas con peso positivo porque es una combinación convexa. Absoluta y pinball con \(0<\tau<1\) admiten medianas y cuantiles empíricos ponderados. Los óptimos quedan en ese intervalo si se utiliza la pérdida usual y una hoja de peso total positivo. Para etiquetas binarias, Brier produce la proporción ponderada como probabilidad. Una acción de clase bajo costos usa una regla separada, según C2. Hojas sin peso, extrapoladores lineales en hojas y modificaciones del objetivo requieren otras hipótesis. Fuente rectora: Hastie et al., 2.ª ed., §9.2.2–9.2.3, pp. 307–310 / PDF 326–329, con extensión propia a pesos y pérdidas de C2.

### C4-U2-02. Ganancia cuadrática y búsqueda local

En un nodo \(A=L\dot\cup R\), use sumas de cuadrados ponderadas \(\mathrm{SSE}\), \(W_A=W_L+W_R\) y medias ponderadas \(\bar y_A,\bar y_L,\bar y_R\). Para cada hijo, expanda \(y_i-\bar y_A=(y_i-\bar y_H)+(\bar y_H-\bar y_A)\). Los términos cruzados desaparecen por la definición de media. Se obtiene exactamente
\[
 \mathrm{SSE}(A)-\mathrm{SSE}(L)-\mathrm{SSE}(R)=\frac{W_LW_R}{W_A}(\bar y_L-\bar y_R)^2 .
\]
La ganancia es no negativa y vale cero si y sólo si las medias son iguales, para \(W_L,W_R>0\). La fórmula se escala por 1/2 si se usa la mitad de la pérdida cuadrática. Impurezas y restricciones pueden cambiar el corte óptimo. Con todas las combinaciones de \(\{0,1\}^3\) en orden lexicográfico y respuestas \(0,0,0,1,2,0,0,1\), las tres SSE tras el primer corte por \(x_1,x_2,x_3\) son \(7/2,4,4\). Los mínimos con profundidad a lo sumo dos, fijada la raíz, son \(3,2,2\). El óptimo local en la raíz es único y conduce a un óptimo global peor bajo la misma profundidad. Control exacto por enumeración en el script. La división local procede de Hastie et al., §9.2.2, pp. 307–308 / PDF 326–327. La reducción explícita y el ejemplo son propios.

### C4-U2-03. Transformaciones monótonas

Una transformación estrictamente creciente preserva el orden y los empates de valores válidos. Si la búsqueda compara todas las particiones ordenadas admisibles, su criterio sólo depende de la pertenencia al nodo y los empates se resuelven de modo compatible, las particiones de entrenamiento candidatas y sus ganancias coinciden. Si es estrictamente decreciente, se intercambian las orientaciones y se necesita una convención compatible para las igualdades. Una transformación no estricta puede colapsar grupos. Rejillas prefijadas, aproximaciones, faltantes y aritmética finita requieren análisis específico.

Un umbral transportado por \(g\) con la orientación y la igualdad adecuadas reproduce exactamente el corte para los puntos nuevos del dominio, pero recomputar el punto medio de valores transformados produce otra frontera. Para \(x=0,2\), \(y=0,1\), escala original \(s=1\), y escala \(g(x)=e^x\), \(g^{-1}([1+e^2]/2)=1.4337808\ldots\). Ambas particiones separan los dos casos de entrenamiento. Predicen respectivamente 1 y 0 en \(x=1.2\). Es una deducción propia a partir del criterio de CART. Figura, panel (a).

## U3. Bagging y Random Forest

### C4-U3-01. Agregación y aleatorización

Bagging ajusta aprendices sobre remuestras y, en su forma regresiva convencional, promedia las salidas. La descripción habitual de Random Forest añade selección aleatoria de candidatos a variables durante el crecimiento de cada árbol. La definición amplia de Breiman utiliza vectores aleatorios y la formulación inicial aborda votos de clasificación. El bootstrap ordinario, la selección por nodo y el promedio de regresión describen variantes concretas. La media de predictores escalares con valores dentro del intervalo de entrenamiento pertenece a ese intervalo si los pesos son convexos y las respuestas remuestreadas proceden de la muestra original. Bajo pérdida cuadrática, punto a punto, la pérdida del promedio no supera el promedio de las pérdidas de sus componentes por convexidad. Esta comparación no establece una ventaja frente al mejor árbol, otra regla ajustada o un modelo de distinta familia. Hastie et al., §8.7 pp. 282–283 / PDF 301–302 y §15.2 pp. 587–588 / PDF 606–607. Breiman, §§1.1, 4 y 11.

### C4-U3-02. Identidad general y equicorrelación

Para un \(x\) fijo y \(B\ge 1\), con \(T_b(x)\in L^2\), se tiene
\[
 \operatorname{Var}(\bar T_B)=B^{-2}\bigg[\sum_b\operatorname{Var}(T_b)+2\sum_{b<c}\operatorname{Cov}(T_b,T_c)\bigg].
\]
Si \(B\ge2\), las varianzas son una misma \(\sigma_T^2>0\) y todas las correlaciones cruzadas son \(\rho\), la expresión es \(\sigma_T^2[\rho+(1-\rho)/B]\). Los autovalores de la matriz de correlación son \(1-\rho\) sobre el complemento del vector constante y \(1+(B-1)\rho\) sobre ese vector. Por ello \(-1/(B-1)\le\rho\le1\), límite necesario y suficiente para semidefinición positiva de la matriz equicorrelacionada. Una correlación negativa fija no admite \(B\) arbitrario. Si las varianzas son nulas, la identidad general subsiste sin definir correlaciones. La reducción se refiere a la componente de varianza bajo la ley considerada. Hastie et al., §15.4.1, pp. 597–598 / PDF 616–617, presenta el caso equiparado. La identidad general y los límites son reconstrucciones propias.

### C4-U3-03. Variación de Monte Carlo y entre muestras

Bajo el evento de diseño especificado por la muestra \(D\) y las decisiones de ajuste compartidas, supónganse realizaciones condicionalmente iid. Escriba \(\mu_D(x)=\mathbb E[T_b(x)\mid D]\) y \(v_D(x)=\operatorname{Var}(T_b(x)\mid D)\). Si otras decisiones comunes son aleatorias, deben incluirse en el condicionamiento o verificarse la hipótesis correspondiente al condicionar sólo en \(D\). Entonces
\[
 \operatorname{Var}(\bar T_B(x))
 =B^{-1}\mathbb E[v_D(x)]+\operatorname{Var}(\mu_D(x)),\qquad
 \operatorname{Cov}(T_b(x),T_c(x))=\operatorname{Var}(\mu_D(x))\quad(b\ne c).
\]
Por torre y covarianza total, el segundo término persiste aun si \(B\to\infty\) o se integra exactamente la aleatorización. Si cada árbol es \(D+U_b\), con signos independientes de varianza 1, la covarianza marginal es 1 y, para \(B=4\), la varianza agregada es \(5/4\). La correlación de residuos respecto de nuevos \((X,Y)\) de Breiman (§11) tiene otra ley de referencia. Ninguna de estas fórmulas cuantifica de por sí el riesgo de pronóstico de una serie concreta. Relaciones con (2.172) y (2.174).

### C4-U3-04. Bootstrap y exclusión de un caso

Para \(m\) extracciones independientes uniformes entre \(n\) filas dadas, un índice permanece fuera de la remuestra con probabilidad \((1-1/n)^m\). Para \(m=n\to\infty\) ésta tiende a \(e^{-1}\). Esto expresa la mecánica de resampling incluso cuando las filas son temporalmente dependientes. El promedio fuera de bolsa para la fila \(i\) utiliza árboles que la omitieron. Pueden seguir usando sus vecinos, ventanas que se solapan con ella, registros con validez posterior y parámetros ajustados con información compartida. Omitir una fila no establece separación cronológica ni reproduce automáticamente un origen operacional. Comparar con remuestreo por bloques es una posibilidad que depende del estimando, las hipótesis de dependencia y el propósito, y queda para C7 y Metodología. Bergmeir et al., §3 pp. 4–5/PDF 4–5, da un contraste para validación cruzada bajo supuestos específicos, no una justificación general del OOB ordinario. La cantidad en (2.175) de C3 describe un promedio concreto, no un tamaño universal de entrenamiento ni de remuestra.

## U4. Potenciación por gradiente

### C4-U4-01. Descenso funcional y actualización aditiva

En el vector de valores ajustados, para \(\mathcal L(F)=\sum_i L(y_i,F(x_i))\) y \(L\) diferenciable en la segunda entrada, el gradiente euclídeo tiene coordenadas \(\partial_a L(y_i,F(x_i))\). El pseudorresiduo es su negativo. En boosting de Friedman, un aprendiz se ajusta por mínimos cuadrados a este vector para aproximar la dirección de descenso. El ajuste del aprendiz, la minimización de \(\mathcal L(F+\eta h)\) para elegir el paso \(\eta\), y la actualización contraída \(F+\nu\eta h\), con \(0<\nu\le1\), cumplen funciones distintas. Para árboles puede buscarse una corrección por hoja en la pérdida original. Conjunto de árboles posible no es, en general, un subespacio lineal. Ajustar un aprendiz débil no certifica el óptimo global en una clase aditiva. Si una búsqueda de paso incluye cero y se obtiene el mínimo, reduce o mantiene el riesgo de ajuste en ese paso sin contracción. Para pérdida convexa en la predicción, la actualización contraída entre los extremos conserva esa desigualdad. Friedman, §§2–3 pp. 1191–1193 / PDF 3–5, Alg. 1 y §5 p. 1203 / PDF 15, ec. (36).

### C4-U4-02. Pérdidas y correcciones de hoja

Con \(L(y,a)=(y-a)^2/2\), los pseudorresiduos son \(r_i=y_i-F(x_i)\). En una partición fija, la corrección cuadrática por hoja es la media residual. Para el aprendiz con esas medias, \(\sum_i r_i h(x_i)=\sum_i h(x_i)^2\), y por tanto la búsqueda global de paso devuelve \(\eta=1\) si \(\sum_i h(x_i)^2>0\). Si el vector ajustado es cero, todos los pasos tienen el mismo efecto en los datos. Para pérdida absoluta, \(\operatorname{sgn}(y_i-a)\) en puntos diferenciables es el negativo del gradiente, y una mediana de los residuos minimiza la corrección de hoja en la pérdida original. Para pinball, el pseudorresiduo fuera de empates es \(\tau-\mathbf1_{\{y_i<a\}}\) y, en empates, cabe elegir un valor en \([\tau-1,\tau]\). Fijada la partición, un cuantil \(\tau\) del residuo minimiza la corrección común en la pérdida pinball. La clase de acciones conserva las condiciones integrables y las convenciones de C2. Friedman, §4.1 y §4.2 pp. 1194–1196 / PDF 6–8, documenta cuadrática y absoluta. El caso pinball resulta de aplicar C2 a la traslación por el ajuste previo, no de atribuir el algoritmo al artículo.

### C4-U4-03. Aproximación de segundo orden

Con pérdida dos veces diferenciable en la predicción cerca de los ajustes actuales, escriba \(g_i=\partial_aL\), \(k_i=\partial_a^2L\), \(G_j=\sum_{i\in R_j}g_i\), \(H_j=\sum_{i\in R_j}k_i\). El Taylor de segundo orden del riesgo en la corrección \(w_j\) por hoja, más penalidad \(\gamma J+\lambda\sum_j w_j^2/2\), es, salvo constantes,
\[
 Q=\sum_j[G_jw_j+\tfrac12(H_j+\lambda)w_j^2]+\gamma J .
\]
Con \(H_j+\lambda>0\), el óptimo local del objetivo aproximado es \(w_j=-G_j/(H_j+\lambda)\), y cada contribución optimizada es \(-G_j^2/[2(H_j+\lambda)]\). Sustituir el nodo por dos hijos da diferencia de estos términos más el costo marginal de una hoja \(\gamma\). La fórmula es exacta para pérdida cuadrática en la comparación regularizada. Para pérdidas suaves no cuadráticas optimiza el modelo de Taylor. No puede obtenerse del mismo modo mediante un Hessiano ordinario para pinball. Los detalles de una implementación como histogramas, subsampling y objetivos no suaves quedan fuera. Chen y Guestrin, arXiv v3, §§2.1–2.3 PDF 2–3, ecs. (1)–(7). Control exacto: \(G_L=-3,H_L=2,G_R=1,H_R=1,\lambda=1,\gamma=1/5\) implica \(w_L=1,w_R=-1/2\) y ganancia \(21/20\).

### C4-U4-04. Contraejemplo de rango y extrapolación

Sobre \((0,0),(0,1),(1,0),(1,1)\), objetivos \((0,1,1,1)\), inicialice en la media \(3/4\). La SSE residual de cada primer corte es \(1/2\), por lo que puede elegirse \(x_1\); la SSE sin corte es \(3/4\). Con ganancia positiva, profundidad uno, paso y contracción unitarios, la corrección es \((-1/4,-1/4,1/4,1/4)\) y \(F_1=(1/2,1/2,1,1)\). Con residuos \((-1/2,1/2,0,0)\), el mejor nuevo corte es \(x_2\) con SSE \(1/4\) frente a \(1/2\) para \(x_1\). La corrección \((-1/4,1/4,-1/4,1/4)\) da \(F_2=(1/4,3/4,3/4,5/4)\). Con otro desempate inicial se intercambian coordenadas y permanece \(F_2(1,1)=5/4\). Reconstrucción de A6 con control exacto. Figura, panel (b).

El exceso ocurre donde se observó un predictor, y se refiere al rango de la respuesta. Una suma finita de árboles con hojas constantes es constante sobre la refinación común de sus particiones. Fijadas las demás coordenadas, permanece constante por encima del mayor umbral aprendido en una coordenada y por debajo del menor. Permitir valores fuera del rango de respuestas no confiere una pendiente fuera de esos umbrales. Un modelo con hojas funcionales requiere otro análisis. La capacidad de representar interacciones y trayectorias no lineales no equivale a una mejora del PM₂,₅ observado. C5 tratará otros espacios de representación temporal. C7 tratará el valor predictivo incremental y los protocolos de comparación.

## Límites de interpretación

Las familias de modelos son candidatas teóricas. El inventario y el alcance efectivo de los experimentos de tesis están pendientes de recuperar y verificar según ESTADO_TESIS.md. Estos cálculos sintéticos no seleccionan un método, una representación, un ancho de ventana, un esquema de remuestreo o unos predictores para Metodología. La eventual corrección de CHIMERE mediante IA queda como línea en discusión. La confrontación científica independiente se prepara con el registro de afirmaciones y la auditoría de este expediente.
