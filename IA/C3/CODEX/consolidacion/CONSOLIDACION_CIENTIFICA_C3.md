# Consolidación científica definitiva de C3

**Generalización y modelos estadísticos de referencia · 5 de diciembre de 2026**

La composición consolida la secuencia U1–U4. Parte de la distinción entre regla óptima y artefacto estimado, estudia cómo la dependencia cambia la incertidumbre de un promedio, define referencias bajo una tarea común y termina con la separación entre la dinámica de una caja y el registro que permite observarla. Esta versión está preparada para la decisión de incorporación. Los expedientes que siguen constituyen el registro de procedencia y conservan sus formulaciones históricas.

## 1. Estado y procedencia

| Aporte | Alcance efectivo |
|---|---|
| **Codex, 1fc548e954c5b55ea2bbb264f254df4de1341d90** | Investigación consolidada, 20 afirmaciones, auditoría bibliográfica, composición de las cuatro unidades, controles y dos figuras. Este es el punto de partida del texto. [Investigación original](../INVESTIGACION_CONSOLIDADA_C3.md) · [Matriz original](../REGISTRO_AFIRMACIONES_C3.tsv) · [Auditoría original](../AUDITORIA_MATEMATICA_BIBLIOGRAFICA_C3.md) |
| **ChatGPT, contribuciones de U1 y U2 archivadas en 93fae3169aaf9c8a0366e272fa40a8e4f6df1c29** | Reconstrucciones sobre los niveles de riesgo, ridge, la prueba de la regla congelada por momentos finitos y los promedios dependientes. La confrontación posterior se recoge en las precisiones del investigador y está identificada por DeepSeek en F-01, F-03 y F-05. No se localizó un informe separado de esa confrontación en el directorio de ChatGPT. [Adenda U1](../../CHATGPT/ADENDA_CIENTIFICA_C3_UNIDAD_01.md) · [Consolidación U2](../../CHATGPT/CONSOLIDACION_CIENTIFICA_C3_UNIDAD_02.md) |
| **Antigravity, 525ce2dcf849cecacd56bc22237f1f5610d68286** | Dictamen parcial favorable condicionado. V0–V5 cubren localizadores, evaluación, ridge, varianza, optimismo y comparabilidad. Señala F-01–F-09 y deja partes de caja, medición y otros contrastes pendientes. Se conserva también su investigación preliminar U1. [Informe parcial](../../ANTIGRAVITY/validacion_integral/VALIDACION_INDEPENDIENTE_C3.md) · [Alcance y pendientes](../../ANTIGRAVITY/validacion_integral/ESTADO_VALIDACION_C3.md) · [Matriz](../../ANTIGRAVITY/validacion_integral/MATRIZ_VALIDACION_C3.tsv) · [Investigación U1](../../ANTIGRAVITY/unidad01/INVESTIGACION_C3_UNIDAD_01.md) |
| **DeepSeek/OpenCode, ba07935300dba0bbc44c2406e29b94d1e0039c3a** | Dictamen complementario favorable condicionado. V6 cubre la transición de caja, observación, varios complementos estadísticos, cotejo de pasajes pendientes y confrontación de los hallazgos. Su matriz distingue controles propios y resultados recibidos de Antigravity. No recompiló el manuscrito. [Dictamen](../../OPENCODE/DEEPSEEK/validacion_complementaria/VALIDACION_COMPLEMENTARIA_C3.md) · [Matriz](../../OPENCODE/DEEPSEEK/validacion_complementaria/MATRIZ_VALIDACION_COMPLEMENTARIA_C3.tsv) · [Cotejo bibliográfico](../../OPENCODE/DEEPSEEK/validacion_complementaria/resultados/bibliografia/COTEJO_BIBLIOGRAFICO_C3.md) |

Ambos dictámenes sostienen las ecuaciones centrales dentro de sus hipótesis. La corrección de mayor alcance afecta al estimando de comparación. La consolidación corrige las dos afirmaciones auxiliares sobre ergodicidad y residuo de agregación en los términos que siguen. Los resultados bibliográficos del expediente original se mantienen con los localizadores impresos y PDF allí registrados. Esta etapa volvió puntualmente a Wilks p. 259 / PDF 278 y Hastie et al. p. 229 / PDF 248 para delimitar las atribuciones disputadas.

## 2. U1 · Del riesgo de la regla al artefacto ajustado

### F-06 · Datos, ajuste y ley de evaluación

\(\mathcal T\) es la historia ordenada de datos y \(U\) representa la aleatoriedad usada por el algoritmo. Con artefacto \(\widehat f=\widehat f_{\mathcal T,U}\) conjuntamente medible, la información de ajuste es \(\mathcal H_{\mathrm{aj}}=\sigma(\mathcal T,U)\). Si el ajuste es determinista, \(U\) puede ser constante. Para una copia \((X',Y')\) con ley \(P\) independiente de \(\mathcal H_{\mathrm{aj}}\),

\[
 R_P(\widehat f)=\mathbb E[L(\widehat f(X'),Y')\mid\mathcal H_{\mathrm{aj}}],\qquad
 \mathbb E[L(\widehat f(X'),Y')\mid\sigma(\mathcal T)]
    =\mathbb E[R_P(\widehat f)\mid\sigma(\mathcal T)] .
\]

La primera expresión evalúa el artefacto condicionado a datos y aleatoriedad de ajuste. La segunda integra la ley de \(U\) dada \(\mathcal T\), que puede depender de los datos. Se supone pérdida no negativa o integrable. Para una continuación temporal se necesita la ley conjunta real, como en C2. La sigma-álgebra \(\mathcal H_{\mathrm{aj}}\) describe qué se mantiene fijo al evaluar el ajuste. La admisibilidad operativa del artefacto se establece por separado mediante \(\mathcal G_n\).

Se conservan el orden poblacional por inclusión de clases y el optimismo en esperanza para un mínimo empírico exacto con marginal de referencia adecuada. En el ejemplo de la media ajustada, \(N=2,\phi=3/4\) y varianza unitaria producen \(1/8,\ 15/8,\ 9/16,\ 7/16\) para ajuste, copia independiente, siguiente origen y óptimo histórico. El último valor requiere innovación de media condicional nula respecto de la historia. Este ejemplo distingue diseños de evaluación con la misma marginal. [Antigravity, V1](../../ANTIGRAVITY/validacion_integral/scripts/V1_riesgos_ar1.py) · [DeepSeek, V6-D](../../OPENCODE/DEEPSEEK/validacion_complementaria/scripts/V6_confrontacion_hallazgos.py)

### F-03 · Subespacio de funciones afines

Sea \(\mathcal A_X=\operatorname{span}\{1,X_1,\ldots,X_p\}\subset L^2(P_X)\), entendido como espacio de funciones módulo igualdad \(P_X\)-casi segura. Tiene dimensión finita y es cerrado. Supóngase que \(\widehat f\) pertenece a \(\mathcal A_X\) casi seguramente respecto del ajuste y que \(\mathbb E_{\mathrm{aj}}\|\widehat f\|_{P_X}^2<\infty\). En una base ortonormal \((q_\ell)\) de \(\mathcal A_X\), los coeficientes funcionales aleatorios \(c_\ell=\langle \widehat f,q_\ell\rangle_{P_X}\) son integrables por Cauchy–Schwarz. Entonces \(\bar f=\sum_\ell \mathbb E_{\mathrm{aj}}[c_\ell]q_\ell\in\mathcal A_X\). Esto permite proyectar \(m\) sobre \(\mathcal A_X\) y recuperar por ortogonalidad la separación entre aproximación y sesgo de estimación.

La prueba se conserva con \(\Sigma_X\) singular. La integrabilidad exigida es de la función ajustada en la ley producto y, como consecuencia, de sus coordenadas en una base del espacio de funciones. Una representación redundante puede tener coeficientes con un término aleatorio en el núcleo carente de esperanza sin alterar la función. Esta precisión resuelve la condición adicional sugerida en el dictamen parcial. [C1 y auditoría original de la descomposición](../AUDITORIA_MATEMATICA_BIBLIOGRAFICA_C3.md#u1) · [DeepSeek, §5.2](../../OPENCODE/DEEPSEEK/validacion_complementaria/VALIDACION_COMPLEMENTARIA_C3.md#52-f-03-subespacio-afín-con-sigma_x-singular)

### F-05 · Optimismo para pérdidas afines en la respuesta binaria

Para diseño fijo, respuesta \(Y_i\in\{0,1\}\), ajuste \(\widehat a_i\) y pérdida \(L(a,y)=u(a)y+v(a)\), sea \(Y_i'\) una nueva respuesta con la misma marginal y con media independiente del ajuste, en el sentido de \(\mathbb E[Y_i'\mid\widehat a_i]=\mathbb E[Y_i]\). La independencia respecto de datos y aleatoriedad de ajuste es suficiente. Si los términos son integrables, las partes en \(v(\widehat a_i)\) se cancelan y el optimismo medio es

\[
 \frac{1}{N}\sum_i
 \mathbb E[L(\widehat a_i,Y_i')-L(\widehat a_i,Y_i)]
 =-\frac{1}{N}\sum_i\operatorname{Cov}\big(Y_i,u(\widehat a_i)\big).
\]

La cuadrática tiene \(u(a)=1-2a\), igual que 0–1 para decisiones binarias. La pérdida logarítmica negativa para \(p\in(0,1)\) tiene \(u(p)=-\operatorname{logit}(p)\). La devianza binaria, en la convención de \(-2\log\), duplica la pérdida y la covarianza con el logit. El cambio de escala multiplica una identidad válida. Sustituir el logit por la probabilidad cambia su argumento y carece de justificación general.

Con \(Y\) Bernoulli equiprobable y \(\widehat p=1/4\) para \(Y=0\) o \(3/4\) para \(Y=1\), se comprueba \(\operatorname{Cov}(Y,\widehat p)=1/8\) y \(\operatorname{Cov}(Y,\operatorname{logit}\widehat p)=(\log 3)/2\). Los optimismos de las dos pérdidas son \((\log 3)/2\) y \(\log 3\), respectivamente. Ninguno se obtiene con la probabilidad ajustada en la escala correspondiente. La lectura directa de Hastie et al., §7.4, p. 229 / PDF 248, confirma que el pasaje de (7.21) menciona la probabilidad como \(\widehat y_i\) para entropía. Se conserva la salvedad en este expediente. [Antigravity, V4](../../ANTIGRAVITY/validacion_integral/scripts/V4_optimismo_hastie.py) · [DeepSeek, V6-D](../../OPENCODE/DEEPSEEK/validacion_complementaria/scripts/V6_confrontacion_hallazgos.py)

### F-08 y F-09 · Regularización y alcance del control OLS

Ridge mantiene su función de referencia afín. El texto añade que retardos y covariables atmosféricas pueden portar información redundante. El resultado sobre contracción por dirección singular se mantiene condicionado al diseño y a la penalización fijados. La varianza total de una predicción con ruido general y su riesgo requieren un análisis distinto. Esto es motivación matemática, sin diagnóstico de colinealidad ni beneficio comprobado en las series de la tesis.

Se retira como afirmación establecida la tasa \(O(N^{-1})\) de sesgo de OLS inferida por simulación en el informe preliminar de Antigravity. El caso \(X\sim U(0,1)\), \(Y=X^2\) y una observación sin intercepto conserva su alcance exacto: \(\widehat\beta=X\) casi seguramente, \(\mathbb E\widehat\beta=1/2\) y \(\beta^*=3/4\). El cálculo refuta insesgamiento universal bajo mala especificación y diseño aleatorio. Es un control de muestra finita. Se conserva el informe inicial y su rectificación explícita. [Rectificación de Antigravity, F-09](../../ANTIGRAVITY/validacion_integral/ESTADO_VALIDACION_C3.md#4-hallazgos-y-correcciones-con-clasificación-provisional) · [Adenda de ChatGPT, §5.2](../../CHATGPT/ADENDA_CIENTIFICA_C3_UNIDAD_01.md#52-mínimos-cuadrados-bajo-especificación-incorrecta-u1-10)

### P-01 · Regla afín aleatoria congelada

Para pares estrictamente estacionarios y ergódicos con segundos momentos, sea \(W=(1,X^{\mathsf T})^{\mathsf T}\) y \(\widehat b\) un vector aleatorio finito, congelado con tamaño de ajuste fijo mientras crece la evaluación. El promedio de pérdidas se expande en \(\overline{Y^2}-2\widehat b^{\mathsf T}\overline{WY}+\widehat b^{\mathsf T}\overline{WW^{\mathsf T}}\widehat b\). El teorema ergódico se aplica separadamente a cada entrada de esos tres momentos integrables. Se intersecta un número finito de eventos de probabilidad uno y después se sustituye el coeficiente aleatorio. Se obtiene convergencia casi segura a \(R_P(\widehat f)\), posiblemente aleatorio, sin independencia de la trayectoria de evaluación ni inferencia uniforme sobre toda la clase.

La formulación de DeepSeek en §4.2 que llama factor ergódico a una regla aleatoria congelada es demasiado amplia. Por ejemplo, con \(Y_n\) normales estándar independientes, congelar \(\widehat c=Y_1\) da límite temporal \(1+Y_1^2\) para las pérdidas futuras, lo que excluye una conclusión general de ergodicidad de esa secuencia. Un ajuste móvil de longitud fija e invariante al desplazamiento tiene un argumento distinto y exige que la construcción completa, incluidas marcas e insumos, sea un factor de un proceso ergódico. La simulación V6-C ilustra la convergencia del caso estudiado. La prueba por momentos, ya en la adenda de ChatGPT, justifica la afirmación general delimitada. [Adenda §4.2](../../CHATGPT/ADENDA_CIENTIFICA_C3_UNIDAD_01.md#42-regla-congelada-y-convergencia-ergódica-rectificación-de-u1-17) · [DeepSeek, V6-C](../../OPENCODE/DEEPSEEK/validacion_complementaria/scripts/V6_complementos_estadisticos.py)

## 3. U2 · Dependencia e incertidumbre de promedios

Se conservan la varianza finita retomada de (2.139), el ejemplo AR(1), los casos de autocorrelación negativa y de varianza nula, y la distinción entre registros, errores, pérdidas y diferencias pareadas. El tamaño efectivo solo equipara varianzas de medias del observable elegido. El promedio de pérdidas cuadráticas requiere estudiar segundos momentos de las pérdidas, lo que para cuadrados de errores exige cuarto momento de estos. Se preservan las condiciones de gaussianidad conjunta para la covarianza de los cuadrados. Bartlett, varianza de largo plazo y contraejemplos de normalidad permanecen documentados. Su uso inferencial se reserva para C7. La simulación de mezcla no gaussiana de DeepSeek emplea amplitudes \(1/2\) y \(3/2\) con pesos \(5/8\) y \(3/8\), distintos de los del ejemplo de ChatGPT. La curtosis \(5{,}8125\) corresponde a esa parametrización.

**F-07.** El pie de la figura de riesgos distingue el mínimo marginal entre constantes deterministas de la evaluación del siguiente origen con una media ajustada a la misma trayectoria. Las curvas pueden cruzarse porque cambia el diseño y la acción conserva información de la trayectoria. El PDF de la figura y su generador se reutilizan byte a byte. [Figura de riesgos](../figuras/fig_c3_riesgo_dependencia.pdf) · [Generador original](../scripts/generar_figuras_c3.py)

## 4. U3 · Referencias comparables

### F-01 · Orígenes previstos, emisión y verificación

Sea \(A_m\) el indicador de que el método \(m\) emitió dentro de las condiciones fijadas para un origen y horizonte. Sea \(V\) el indicador de que la versión objetivo \(v_*\) pudo utilizarse después para verificar. La admisibilidad de las entradas se acredita en \(u_n\) con \(\mathcal G_n\), y la emisión se comprueba en \(e_n\) según el protocolo de C2. La disponibilidad efectiva del blanco se comprueba después. Una incidencia futura puede ser anticipable en ciertos diseños, pero no se presupone que \(V\) esté contenido en la información al emitir. Los indicadores describen objetos distintos y pueden ser dependientes.

Para una distribución declarada de orígenes previstos y \(\mathbb P(S)>0\), con \(S=\{A_P=A_M=1,\ V=1\}\), el estimando de casos comunes es \(R_m^{\mathrm{com}}=\mathbb E[L_m\mid S]\). La media observada sobre \(S\) es su análogo empírico. La identificación de un límite muestral requiere hipótesis de promediado, separadas de la definición del estimando. Para evaluar una política \(\pi\) sobre todos los orígenes se debe definir una acción de respaldo o un criterio de pérdida para la abstención cuando proceda. Si \(L_\pi\) está definido sobre la población objetivo, su riesgo es \(\mathbb E[L_\pi]\). Cuando faltan blancos, ese riesgo no queda identificado por el promedio de los casos verificables sin condiciones adicionales.

El control V5c de Antigravity, confirmado por V6-D de DeepSeek, da \(R_P^{\mathrm{com}}=11/17<58/85=R_M^{\mathrm{com}}\). Si \(P\) emite en \(17/20\) de los orígenes y su respaldo tiene pérdida media 3 en el resto, el riesgo total de \(P\) es 1, mayor que \(22/25\) de \(M\). Este cambio de orden corresponde a un cambio de estimando y política. V6-D exhibe además dos esquemas de verificación en los que una pérdida plena de 1 pasa a \(11/17\) o \(7/4\) al condicionar a verificación. Ninguno fija un signo universal. Los detalles de cobertura, abstención, respaldo y datos faltantes permanecen en C7. [Antigravity, V5](../../ANTIGRAVITY/validacion_integral/scripts/V5_referencias_abstencion.py) · [DeepSeek, salidas de V6-D](../../OPENCODE/DEEPSEEK/validacion_complementaria/resultados/V6_confrontacion_hallazgos_salida.txt)

### F-04 · Alcance de la cita de Wilks

Wilks, segunda edición, §7.1.4, p. 259 / PDF 278, respalda el uso de climatología y persistencia como referencias. La construcción por fase se formula en C3 y se ancla en el tratamiento de periodicidad (2.129) y disponibilidad (2.144)–(2.146). La elección del funcional procede de C2, en particular (2.156) para pérdida cuadrática y (2.157)–(2.158) para pérdida cuantílica. La referencia estacional conserva el dominio de la fórmula en malla regular con acceso inmediato. Alisamiento y ARX permanecen como alternativas con hipótesis explícitas sobre entradas e innovaciones. No se adopta un conjunto definitivo de comparadores experimentales. [Cotejo complementario de Wilks](../../OPENCODE/DEEPSEEK/validacion_complementaria/resultados/bibliografia/COTEJO_BIBLIOGRAFICO_C3.md#4-wilks-2006-y-el-alcance-de-f-04)

## 5. U4 · Caja física y observación parcial

### F-02 · Deposición lineal, una sola contribución

Cuando \(D_f\) es un término prescrito en (2.95), \(b\) conserva el término \(-D_f/h\) y \(\lambda=e^+/h\). Si \(D_f=v_d C_m\) con \(v_d\) prescrito, la ecuación se reorganiza con

\[
 \lambda=(e^++v_d)/h,\qquad b=(E_f+\mathcal S_f+e^+C_e)/h .
\]

El traslado algebraico se hace una sola vez. Con \(h>0\) absolutamente continua y \(\lambda,b\) prescritos e integrables, se mantiene la transición exacta de (2.179). DeepSeek comprobó la EDO con coeficientes variables y mostró el efecto de retener la pérdida en \(b\). El texto conserva la distinción entre trayectorias de insumos prescritas para resolver un escenario e insumos efectivamente disponibles al emitir. [DeepSeek, V6-A](../../OPENCODE/DEEPSEEK/validacion_complementaria/scripts/V6_caja_transicion.py) · [Salida](../../OPENCODE/DEEPSEEK/validacion_complementaria/resultados/V6_caja_transicion_salida.txt)

### P-03 · Ortogonalidades de la observación puntual

Sea \(Y_k=C_k+\nu_k\), y \(C_{k+1}=aC_k+bX_k+\eta_{k+1}\) con coeficientes fijos. Para variables de segundo momento finito, el residual al conservar el coeficiente prescrito \(a\) es \(R_{k+1}^{(a)}=\eta_{k+1}+\nu_{k+1}-a\nu_k\). Se requieren para el cálculo las condiciones suficientes

\[
 \operatorname{Cov}(\eta_{k+1},Y_k)=0,\qquad
 \operatorname{Cov}(\nu_{k+1},Y_k)=0,\qquad
 \operatorname{Cov}(\nu_k,C_k)=0 .
\]

Al expandir, la única contribución que queda es \(-a\operatorname{Var}(\nu_k)\). Estas hipótesis son de covarianza centrada y no se necesita independencia plena. En el caso separado sin entrada \(X_k\), la fórmula de atenuación del registro original requiere además una dinámica estacionaria \(C_k\), ortogonalidad de la innovación al estado y las condiciones anteriores. Entonces \(\operatorname{Cov}(Y_{k+1},Y_k)=a\operatorname{Var}(C_k)\) y \(\operatorname{Var}(Y_k)=\operatorname{Var}(C_k)+\operatorname{Var}(\nu_k)>0\). Así se distingue el residual con \(a\) prescrito de la proyección cuyo coeficiente se elige para anular esa covarianza. [DeepSeek, V6-B](../../OPENCODE/DEEPSEEK/validacion_complementaria/scripts/V6_observacion_medicion.py)

### P-02 · Antecedente de agregación temporal, reservado al expediente

Antigravity dejó una conjetura sobre la agregación y DeepSeek la contrastó para un AR(1) fino estacionario de varianza positiva con \(|\phi|<1\), medias de bloques disjuntos de longitud \(m\) y sin ruido de medición añadido. No se extrapola a ventanas solapadas, a observaciones atmosféricas genéricas ni a cualquier caja estocástica continua. Para el promedio \(Y_k=m^{-1}\sum_{i=1}^{m}X_{km+i}\),

\[
 \gamma_Y(\ell)=\frac{\sigma_X^2}{m^2}\sum_{i,j=1}^m\phi^{|\ell m+i-j|},\qquad
 \gamma_Y(\ell)=A\gamma_Y(\ell-1)\quad(\ell\ge2),\qquad A=\phi^m .
\]

Con \(\phi=0{,}8\), \(m=12\) y \(\sigma_X^2=1\), se comprobó \(\gamma_Y(1)/\gamma_Y(0)=0{,}245172687\), frente a \(A=0{,}068719477\). El residual \(U_k=Y_k-A Y_{k-1}\) tiene covarianza nula para \(|\ell|\ge2\), pues para \(\ell\ge2\) vale \((1+A^2)\gamma_Y(\ell)-A[\gamma_Y(\ell+1)+\gamma_Y(\ell-1)]=0\). En este ejemplo \(c_0=\operatorname{Var}(U)=0{,}477075766>2|c_1|\), con \(c_1=\gamma_U(1)=0{,}086693397\). Al resolver \(c_0=\sigma_\varepsilon^2(1+\theta^2)\), \(c_1=\sigma_\varepsilon^2\theta\), se obtiene una parametrización MA(1) invertible con \(\theta\simeq0{,}188151293\). Para la representación débil, el filtro inverso en \(L^2\) proporciona ruido blanco. En el ejemplo gaussiano del control se obtiene independencia de las innovaciones, dada la gaussianidad conjunta. En otros casos la representación solo afirma segundo orden y puede degenerar en un orden menor.

El residual estructural \(U_k\) tiene \(\operatorname{Cov}(U_k,Y_{k-1})=\gamma_Y(1)-A\gamma_Y(0)\simeq0{,}086693397\). En cambio, al ajustar por proyección lineal poblacional con intercepto, \(\beta_{\mathrm{OLS}}=\gamma_Y(1)/\gamma_Y(0)\) y el residual es ortogonal al retardo incluido. En muestra, las ecuaciones normales dan la ortogonalidad respecto de los regresores al incluir intercepto o usar el centrado correspondiente. Esto no implica blancura ni ortogonalidad a otros retardos. Por ejemplo, la covarianza poblacional con \(Y_{k-2}\) es \(\gamma_Y(2)-\beta_{\mathrm{OLS}}\gamma_Y(1)\simeq-0{,}021254853\). Se distingue así lo que resuelve la simulación de DeepSeek del caso de observación puntual que se conserva en el cuerpo. [Antecedente de Antigravity](../../ANTIGRAVITY/validacion_integral/ESTADO_VALIDACION_C3.md#7-pendientes-no-verificados) · [DeepSeek, V6-B y resultados](../../OPENCODE/DEEPSEEK/validacion_complementaria/resultados/V6_observacion_medicion_salida.txt)

## 6. Trazabilidad editorial y alcance

Se conservan las nueve ecuaciones, dos figuras y una referencia bibliográfica nueva de la propuesta anterior. Se mantienen la prosa continua y la secuencia hacia C4–C6. Las referencias comparables y los riesgos del ajuste forman la base de la comparación posterior. C7 desarrollará el problema inferencial, la cobertura, el tratamiento de faltantes y la estimación de la capacidad predictiva incremental. La composición no anticipa el desempeño de una regla sobre los registros de la tesis. Las dos figuras, el generador y los controles originales tienen sus huellas en el manifiesto original. La nueva matriz identifica los cambios y el informe final localiza la prueba compilada.

[Resolución de hallazgos](RESOLUCION_HALLAZGOS_C3.tsv) · [Composición definitiva para revisión](COMPOSICION_C3_FINAL.tex) · [Prueba de composición](PRUEBA_COMPOSICION_C3_FINAL.pdf) · [Informe final](INFORME_FINAL_CONSOLIDACION_C3.md) · [Huellas originales](../SHA256SUMS_C3.txt) · [Controles originales](../scripts/verificar_c3.py)
