# C3 · Unidad 1 — Adenda de revisión científica y desarrollos complementarios

Fecha de referencia: 5 de diciembre de 2026.
Estado: propuesta para revisión del investigador. No constituye aprobación científica, validación bibliográfica independiente ni autorización de redacción del manuscrito.

## 0. Procedencia, alcance y trazabilidad

Documento complementario de `IA/C3/ANTIGRAVITY/unidad01/INVESTIGACION_C3_UNIDAD_01.md`, incorporado al repositorio privado `investigacion_tesis` en el commit `16564f6`. Se preserva el original sin cambios. Se propone archivar esta adenda junto a él, sin modificar `tesis_maestria`.

Fuentes internas recuperadas y examinadas en el chat:

- [Planificación preliminar de C3](https://github.com/diegoBaez-F/investigacion_tesis/blob/5158038d0954107c6b833fea486501798568201f/IA/C3/CODEX/PLANIFICACION_PRELIMINAR_C3.md).
- [Informe de Antigravity U1](https://github.com/diegoBaez-F/investigacion_tesis/blob/16564f6/IA/C3/ANTIGRAVITY/unidad01/INVESTIGACION_C3_UNIDAD_01.md), 248 líneas.
- [Script de comprobación](https://github.com/diegoBaez-F/investigacion_tesis/blob/16564f6/IA/C3/ANTIGRAVITY/unidad01/verificacion_unidad01.py), 94 líneas.
- [Salida registrada](https://github.com/diegoBaez-F/investigacion_tesis/blob/16564f6/IA/C3/ANTIGRAVITY/unidad01/salida_verificacion_unidad01.txt), 34 líneas.
- Manuscrito aprobado, commit `4dcdb49e62e07000a778075a681510b00cc96296`: [C1](https://github.com/diegoBaez-F/tesis_maestria/blob/4dcdb49e62e07000a778075a681510b00cc96296/capitulos/02_procesos_estocasticos.tex) y [C2](https://github.com/diegoBaez-F/tesis_maestria/blob/4dcdb49e62e07000a778075a681510b00cc96296/capitulos/02_fundamentos_probabilisticos_pronostico.tex). Se consultaron los pasajes pertinentes a riesgo, proyecciones y disponibilidad. Se consultó también AGENTS.md y las entradas pertinentes de ESTADO_TESIS.md.

Estatus de la evidencia:

- [M] resultado ya establecido en el manuscrito aprobado, invocado por referencia cruzada.
- [A] contenido recuperado del informe de Antigravity, incluida su descripción del cotejo de Hastie. No se atribuye al orquestador una inspección visual que no realizó.
- [R] reconstrucción matemática propia del estudio actual, revisada algebraicamente; pendiente de revisión del investigador y, cuando corresponda, cotejo bibliográfico e independiente.
- [P] propuesta de alcance, notación o composición, no decisión editorial definitiva.

El informe de Antigravity declara lectura de Hastie, Tibshirani y Friedman (2009), segunda edición, pp. impresas 219–228 / PDF 238–247, y cotejo visual de (7.9)–(7.14), pp. 223–224 / PDF 242–243. No consultó la continuación de §7.4 ni §7.12 ni el capítulo 3. Esta adenda no amplía por sí misma esa cobertura documental. No se ha ejecutado de nuevo el script original completo. Los resultados numéricos de Antigravity se distinguen de los ejemplos analíticos propios. No se ha validado ninguna afirmación empírica sobre PM2,5.

El objetivo de C3 sigue siendo comprender la generalización de reglas ajustadas a registros finitos, sin convertir el marco teórico en un catálogo de técnicas ni repetir los fundamentos de C1–C2. La evaluación independiente se mantiene como control complementario, susceptible de diferirse sin bloquear el estudio; no debe confundirse una revisión interna con un dictamen externo.

## 1. Fundamentos recuperados del manuscrito [M]

- (2.133): descomposición pitagórica del error cuadrático en L² respecto de la esperanza condicional.
- (2.134): ecuaciones normales del predictor afín poblacional, incluyendo la distinción entre coeficientes y variable predicha.
- (2.135): brecha de la familia afín respecto de la media condicional con los mismos regresores.
- (2.137)–(2.139): desplazamiento, ergodicidad y varianza de la media temporal finita. La aplicación a nuevas variables requiere comprobar sus propias hipótesis.
- (2.146): predicción medible al corte, $\widehat Y_{n,h}=f_h(\widehat\theta_n,\Phi_n)$, con características y artefacto admisibles y función conjuntamente medible.
- (2.155): riesgo condicionado $r_n(\omega,a)$ y riesgo poblacional $R(\delta)=\mathbb E[r_n(\omega,\delta(\omega))]$.
- (2.156): $r_{n,2}(\omega,a)=v_n+(a-m_n)^2$ y $R_2(\delta)=R_2(m_n)+\mathbb E[(\delta-m_n)^2]$ para $Y\in L^2$.

No se propone alterar estos resultados. La notación de C3 es provisional y deberá armonizarse con los relojes, versiones, soportes y sigma-álgebra operativa $\mathcal G_n$ de C2. La letra $\mathcal T$ designará una muestra ordenada o historia de ajuste, no una colección sin orden que pierda la cronología.

## 2. Niveles de riesgo y ley de evaluación [A, R]

Fijar una tarea, un espacio de acciones, una pérdida no negativa medible $L(y,a)$, una familia fija $\mathcal F$ de funciones admisibles y una ley de referencia $P$ para el par $(X,Y)$. Para simplificar, la pérdida no incluye aquí circunstancias adicionales aleatorias; C2 permite incorporarlas. Para diferencias de riesgos se supondrá finitud de los términos correspondientes. Se requiere medibilidad conjunta del predictor ajustado $F(\mathcal T,x)$, selección medible cuando se elige un mínimo y las condiciones necesarias para los supremos aleatorios que aparezcan más adelante.

Definir:

$$R_P(f)=\int L(y,f(x))\,P(dx,dy),\qquad R^*=\inf_{f\in\mathcal D} R_P(f),\qquad R^*_{\mathcal F}=\inf_{f\in\mathcal F}R_P(f),$$

con $\mathcal F\subseteq\mathcal D$. La clase $\mathcal D$ representa todas las reglas admisibles respecto de la información fijada. En pérdida cuadrática, para acciones reales y $Y\in L^2$, el óptimo es $m(x)=\mathbb E[Y\mid X=x]$ y $R^*=\mathbb E[\operatorname{Var}(Y\mid X)]$.

Para $\mathcal T=((X_i,Y_i))_{i=1}^N$:

$$\widehat R_N(f)=N^{-1}\sum_{i=1}^N L(Y_i,f(X_i)).$$

Si $\widehat f_{\mathcal T}$ es la regla ajustada, distinguir el valor de ajuste $\widehat R_N(\widehat f_{\mathcal T})$, el riesgo marginal congelado $R_P(\widehat f_{\mathcal T})$ y su promedio $\mathbb E_{\mathcal T}R_P(\widehat f_{\mathcal T})$. El primero evalúa los mismos registros usados para ajustar; el segundo es una variable aleatoria antes de conocer la muestra; el tercero caracteriza el procedimiento de aprendizaje respecto de la distribución de entrenamientos. Si hay semillas u otras fuentes de aleatoriedad, debe indicarse si se incluyen en $\mathcal T$ o se promedian aparte.

### 2.1. Relación con los riesgos de Hastie y C2

Sea $(X',Y')\sim P$ independiente de $\mathcal T$; tomar $\mathcal G=\sigma(\mathcal T,X')$. Entonces la ley de $Y'$ dada $\mathcal G$ coincide con $P(dy\mid X')$, con las habituales condiciones de existencia de núcleos. Para $\delta=\widehat f_{\mathcal T}(X')$:

$$\mathrm{Err}_{\mathcal T}=\mathbb E[L(Y',\delta)\mid\mathcal T]=R_P(\widehat f_{\mathcal T}),$$

$$\mathrm{Err}=\mathbb E[\mathrm{Err}_{\mathcal T}]=R(\delta).$$

Además, $\mathrm{Err}_{\mathcal T}=\mathbb E[r(\omega,\delta)\mid\mathcal T]$ por la torre, bajo esta elección de información y ley. No se debe afirmar que los dos niveles condicionados son necesariamente diferentes como variables: pueden coincidir en casos particulares. Son conceptos de condicionamiento distintos en la construcción propuesta.

No se requiere independencia interna de los pares de entrenamiento para estas identidades. La independencia de la copia de evaluación es una hipótesis suficiente para congelar la ley conjunta en $P$, no una consecuencia de la estacionariedad. En un problema temporal general, la ley de $(X',Y')$ dada la historia puede ser aleatoria y diferir de $P$. El riesgo operativo es entonces la esperanza de la pérdida bajo la ley conjunta real, no necesariamente el riesgo marginal congelado.

El riesgo puntual de Hastie, los riesgos intramuestra sobre nuevas respuestas en los regresores del ajuste y el riesgo extramuestra sobre regresores nuevos deben mantenerse separados. En diseño fijo, distinguir $\mathrm{Err}_{\rm in}(\mathcal T)$, condicionado a la muestra, de $\mathbb E[\mathrm{Err}_{\rm in}(\mathcal T)\mid D]$, que promedia sobre respuestas de entrenamiento con diseño $D$ fijo.

### 2.2. Orden de riesgos y optimismo empírico

Si la regla ajustada pertenece a $\mathcal F$, entonces $R^*\le R^*_{\mathcal F}\le R_P(\widehat f_{\mathcal T})$ casi seguramente. Para un minimizador empírico exacto $\widetilde f_N$, si cada par de entrenamiento tiene marginal $P$:

$$\mathbb E\widehat R_N(\widetilde f_N)\le R^*_{\mathcal F}\le\mathbb E R_P(\widetilde f_N).$$

Prueba: para cualquier $g\in\mathcal F$ fijo, $\widehat R_N(\widetilde f_N)\le\widehat R_N(g)$. La esperanza del segundo término es $R_P(g)$ por igualdad de marginales; tomar ínfimo. La segunda desigualdad es consecuencia de la pertenencia a la clase. No se necesita que exista un minimizador poblacional ni independencia entre los pares; la igualdad marginal es suficiente. Un promedio de leyes marginales igual a $P$ también basta para la primera desigualdad. La comparación no se extiende automáticamente a una evaluación real dependiente ni a un ajuste penalizado o aproximado. El riesgo de ajuste no es, sin más, un estimador insesgado del riesgo futuro.

Contraejemplo U1-12 [A]: para $Y\sim N(0,1)$, clase de constantes, muestra $(-3,3)$, se obtiene $\mathrm{err}=9$ y $R_P(\bar Y)=1$. Aunque ese punto exacto tiene probabilidad cero en una ley continua, la desigualdad estricta se conserva en un entorno de probabilidad positiva. V5 registra una frecuencia simulada 0,1041; no se la toma como probabilidad exacta. El orden anterior vale en esperanza, no necesariamente para cada muestra.

## 3. Ejemplo unificador: estimar una media [R]

Sea una serie con media $\mu$, varianza marginal $\sigma^2$ y estimador $\widehat c=\bar Y_N$. La mejor constante determinista tiene riesgo $\sigma^2$. Si $\mathbb E\bar Y_N=\mu$, entonces el riesgo marginal congelado es $R_P(\widehat c)=\sigma^2+(\mu-\widehat c)^2$ y su promedio es $\sigma^2+V_N$, con $V_N=\operatorname{Var}(\bar Y_N)$.

El error empírico satisface exactamente:

$$N^{-1}\sum_i(Y_i-\bar Y_N)^2=N^{-1}\sum_i(Y_i-\mu)^2-(\bar Y_N-\mu)^2.$$

Tomando esperanza: $\mathbb E\mathrm{err}=\sigma^2-V_N$. La brecha esperada entre riesgo marginal y entrenamiento es $2V_N$; no requiere independencia interna si las marginales tienen la misma media y varianza. Para errores incorrelados, $V_N=\sigma^2/N$ y se recuperan las fórmulas $\sigma^2(1\pm1/N)$. Con $N=1$ el ajuste es perfecto pero el riesgo marginal promedio es $2\sigma^2$.

Este ejemplo es adecuado como puente U1–U2 y evita introducir innecesariamente resultados multivariados avanzados para explicar el optimismo.

## 4. Dependencia temporal: copia independiente frente a continuación [A, R]

### 4.1. Ejemplo AR(1)

Considerar $Y_t=\rho Y_{t-1}+\varepsilon_t$, $|\rho|<1$, estacionario de segundo orden, centrado, con varianza marginal unitaria, innovaciones incorreladas con el pasado y varianza $1-\rho^2$. Para identificar la esperanza condicional óptima se exigirá además $\mathbb E[\varepsilon_{t+1}\mid\mathcal H_t]=0$, con $\mathcal H_t$ la historia pertinente. Esta última condición es más fuerte que mera incorrelación.

Con $\widehat c=\bar Y_N$, por (2.139):

$$V_N=\frac1N\left[1+2\sum_{k=1}^{N-1}(1-k/N)\rho^k\right].$$

Para una copia independiente del objetivo:

$$\mathrm{Err}_{\rm ind}=1+V_N.$$

Para el siguiente registro de la misma trayectoria:

$$\mathrm{Err}_{\rm sig}=1+V_N-\frac2N\sum_{k=1}^{N}\rho^k,$$

porque $\operatorname{Cov}(Y_{N+1},\bar Y_N)=N^{-1}\sum_{k=1}^N\rho^k$. La diferencia tiene signo positivo para $0<\rho<1$, es nula para $\rho=0$ y tiene signo negativo para $-1<\rho<0$ (para esta suma finita). Es un ejemplo específico, no una ley universal según la cual la persistencia siempre mejore una regla aprendida. Para $\rho$ fijo la diferencia tiende a cero al crecer $N$; no interpretar el ejemplo como una separación asintótica necesariamente persistente.

Generalización inmediata a un horizonte entero $h\ge1$:

$$\operatorname{Cov}(Y_{N+h},\bar Y_N)=\frac{\rho^{h-1}}N\sum_{k=1}^N\rho^k.$$

Esta extensión algebraica ilustra que la distancia temporal de evaluación cambia el término cruzado; no es necesaria para cerrar U1.

Caso exacto $N=2$, $\rho=3/4$:

- $V_N=7/8$; error de entrenamiento esperado $1/8$.
- Riesgo óptimo constante marginal: $1$.
- Evaluación independiente: $15/8=1,875$.
- Covarianza con siguiente registro: $21/32=0,65625$.
- Evaluación del siguiente origen: $9/16=0,5625$.
- Con innovación de media condicional nula: predictor óptimo histórico $m_N=\rho Y_N$ y riesgo $7/16=0,4375$.
- Exceso respecto del óptimo histórico: $1/8=0,125$; coincide con $\mathbb E[(\bar Y_2-(3/4)Y_2)^2]$ por (2.156).

La regla constante congelada como función de una entrada nueva no es una constante determinista como acción sobre la trayectoria real: su coeficiente contiene información histórica. El hecho de que $\mathrm{Err}_{\rm sig}<1$ no contradice optimalidad de Bayes ni la desigualdad de §2.2, porque se está comparando otra estructura de evaluación. En C2, fijar el mismo conjunto de información, objetivo y pérdida antes de comparar.

### 4.2. Regla congelada y convergencia ergódica: rectificación de U1-17

El informe de Antigravity deja abierta la identificación del promedio de pérdidas futuras con el riesgo marginal y propone un teorema ergódico uniforme sobre la clase. Tal teorema puede ser una condición suficiente útil para clases generales, pero no es necesario para toda familia.

Sea $(Y_t)$ estrictamente estacionario y ergódico, $\mathbb E Y_t^2<\infty$, $N$ fijo y $\widehat c$ una constante aleatoria finita congelada después del entrenamiento. Para evaluar orígenes futuros:

$$M^{-1}\sum_{j=1}^M(Y_{N+j}-\widehat c)^2=M^{-1}\sum_{j=1}^MY_{N+j}^2-2\widehat c M^{-1}\sum_{j=1}^M Y_{N+j}+\widehat c^2.$$

Por Birkhoff, los promedios de $Y$ y $Y^2$ convergen simultáneamente casi seguramente a $\mu$ y $\mathbb E Y^2$. Intersectar los dos eventos de probabilidad uno y el evento de finitud del coeficiente. Por álgebra:

$$M^{-1}\sum_{j=1}^M(Y_{N+j}-\widehat c)^2\xrightarrow{a.s.}\sigma^2+(\mu-\widehat c)^2=R_P(\widehat c).$$

No se utilizó independencia entre el ajuste y la trayectoria de evaluación. El límite puede ser aleatorio. Tampoco es un resultado sobre riesgo del siguiente origen, ni sobre convergencia de esperanzas sin condiciones adicionales.

Extensión afín de dimensión finita [R]: sea $W_j=(1,X_j^{\mathsf T})^{\mathsf T}$, y el proceso de pares $(W_j,Y_j)$ estrictamente estacionario y ergódico con segundos momentos finitos. Para un vector aleatorio finito $\widehat b$ congelado, expandir el promedio de pérdidas en tres términos:

$$\overline{Y^2}_M-2\widehat b^{\mathsf T}\overline{WY}_M+\widehat b^{\mathsf T}\overline{WW^{\mathsf T}}_M\widehat b.$$

Cada entrada de los tres momentos es integrable por Cauchy–Schwarz. Hay un número finito de entradas, por lo que existe un único evento de probabilidad uno donde todas convergen. El límite es $\mathbb E_P[Y^2]-2\widehat b^{\mathsf T}\mathbb E_P[WY]+\widehat b^{\mathsf T}\mathbb E_P[WW^{\mathsf T}]\widehat b=R_P(\widehat f)$, con $\widehat b$ tratado como fijo en las integrales marginales.

Alcance: $N$ y la regla permanecen fijos mientras $M\to\infty$; si hay retardos y horizontes, verificar la estacionariedad y ergodicidad del proceso de pares efectivamente evaluados. No se ha demostrado consistencia uniforme para clases generales, secuencias crecientes de ajustes, ventanas cambiantes, episodios no estacionarios o transferencias de dominio. El reajuste por origen no hereda automáticamente estacionariedad o ergodicidad, aunque puede conservarlas bajo una regla fija y equivariante temporalmente aplicada a un proceso estacionario ergódico. No confundir falta de garantía con imposibilidad.

## 5. Sesgo–varianza y proyección [A, R]

Para evaluación marginal congelada, $Y\in L^2(P)$ y $\mathbb E_{\mathcal T}\|\widehat f_{\mathcal T}\|_{L^2(P_X)}^2<\infty$, sea $\bar f=\mathbb E_{\mathcal T}\widehat f_{\mathcal T}$ en $L^2(P_X)$. Con pérdida cuadrática, por (2.133) y expansión de cuadrados:

$$\mathbb E R_P(\widehat f_{\mathcal T})=R^*+\|m-\bar f\|^2+\mathbb E\|\widehat f_{\mathcal T}-\bar f\|^2.$$

En el punto $x$, bajo copia independiente y momentos condicionales finitos, se obtiene $v(x)+(m(x)-\mathbb E\widehat f(x))^2+\operatorname{Var}(\widehat f(x))$ para $P_X$-casi todo $x$. Si la copia no es independiente del ajuste, no basta invocar independencia condicional de $Y'$ y $\mathcal T$ dado $X'$ para usar incondicionalmente la ley de $\mathcal T$: los momentos del predictor deben tomarse bajo la distribución de $\mathcal T$ condicionada al regresor evaluado, y la media condicional verdadera debe corresponder a la información utilizada. Las versiones en puntos individuales de medida nula necesitan especificación adicional.

Para la clase afín de C1, subespacio lineal cerrado de $L^2(P_X)$ que incluye la función constante, sea $p^*=\Pi_{\mathcal F}m$. Si $\widehat f\in\mathcal F$ casi seguramente y su media existe en ese espacio, $\bar f\in\mathcal F$. Por ortogonalidad:

$$\mathbb E R_P(\widehat f)=R^*+\|m-p^*\|^2+\|p^*-\bar f\|^2+\mathbb E\|\widehat f-\bar f\|^2.$$

Las cuatro contribuciones son riesgo mínimo dada la información, aproximación, sesgo cuadrático de estimación y varianza. La segunda coincide con (2.135) solamente al usar la misma clase afín, mismos regresores, ley y pérdida. Si Hastie escribe una clase lineal sin intercepto, incluir la constante como regresor o declarar la diferencia de clase antes de identificar las brechas. En caso singular, la función proyectada es única casi seguramente aunque los coeficientes no lo sean.

En familias convexas cerradas no lineales la caracterización de proyección da generalmente una desigualdad, no la identidad ortogonal anterior. En familias generales tampoco se garantiza que $\bar f$ pertenezca a la clase. No extender automáticamente la fórmula de cuatro términos a redes neuronales.

La descomposición cuadrática no es, en general, una descomposición del riesgo condicionado a una muestra concreta; este último tiene una distancia cuadrática al óptimo. Tampoco identifica un término separado de optimización: si $\widehat f$ incorpora el algoritmo real, sus efectos pueden manifestarse en sesgo y varianza.

### 5.1. Diseño fijo y aleatorio: rectificación de U1-06

Con $D$ el diseño aleatorio y $U=\widehat f(x)$, $\mu_D=\mathbb E[U\mid D]$, para un objetivo fijo $m(x)$ y $U\in L^2$:

$$\operatorname{Var}(U)=\mathbb E_D\operatorname{Var}(U\mid D)+\operatorname{Var}_D(\mu_D),$$

$$\mathbb E_D[(m(x)-\mu_D)^2]=(m(x)-\mathbb E U)^2+\operatorname{Var}_D(\mu_D).$$

Sumar ambas identidades en la forma pertinente muestra que el sesgo cuadrático más la varianza bajo diseño aleatorio coincide con el promedio de esa suma bajo los diseños condicionados. No significa igualdad con un diseño fijo particular, ni con otra ley de evaluación, ni con otro experimento de diseño fijo no extraído de la misma distribución. El ruido irreducible también debe corresponder a la misma tarea para identificar los riesgos totales.

### 5.2. Mínimos cuadrados bajo especificación incorrecta: U1-10

Con $X\sim U(0,1)$, $Y=X^2$, clase lineal sin intercepto, el coeficiente poblacional es $\beta^*=\mathbb E X^3/\mathbb E X^2=3/4$. Para una observación, $\widehat\beta=Y/X=X$ casi seguramente, por lo que $\mathbb E\widehat\beta=1/2$. El estimador es sesgado respecto de la proyección poblacional. V4 registra medias 0,4996; 0,6259; 0,7109 y 0,742 para tamaños 1, 2, 5 y 20 respectivamente. No se ha demostrado en el informe la tasa $O(1/N)$; retirarla como afirmación establecida. El ejemplo sí demuestra inconsistencia del enunciado universal de insesgamiento bajo mala especificación y diseño aleatorio.

Para diseño fijo de rango completo con media de respuestas $\mathbf f$, la esperanza del estimador OLS coincide con la proyección empírica $ (X^{\mathsf T}X)^{-1}X^{\mathsf T}\mathbf f$, no necesariamente con la proyección poblacional. En el modelo correctamente especificado, con rango completo y exogeneidad condicional al diseño, se obtiene insesgamiento condicional respecto del coeficiente verdadero; para pasar a esperanza no condicionada exigir integrabilidad. Estas son condiciones suficientes, no necesarias. Corregir también el lapsus textual del informe al final de §3.5, donde se atribuye validez al «segundo caso» y a la vez se lo niega: la proyección empírica de diseño fijo y el modelo bien especificado son los casos suficientes descritos.

### 5.3. Otros resultados del informe

- U1-07: para diseño fijo de rango completo, $H=X(X^{\mathsf T}X)^{-1}X^{\mathsf T}$, $\operatorname{tr}(H^{\mathsf T}H)=\operatorname{tr}(H)=p$. Con covarianza de errores $\sigma^2 I$, la varianza media de los ajustes es $\sigma^2p/N$. La identidad de traza es algebraica; lo que no se traslada a errores dependientes es la fórmula de varianza con $\sigma^2p/N$. En rango deficiente usar proyección y rango $r$.
- U1-08: fórmula $\sigma^2(1+p/(N-p-1))$ para riesgo promedio en punto nuevo: filas iid $N(0,I_p)$, sin intercepto añadido, modelo bien especificado, errores de media cero y covarianza esférica condicional al diseño, evaluación independiente con igual ley y varianza, $N>p+1$. Se apoya en la esperanza de la inversa Wishart, sin localizador verificado por Antigravity. No atribuirla a Hastie ni extenderla al caso con intercepto sin cálculo. V3 es contraste numérico archivado, no prueba. Conservar como respaldo opcional.
- U1-13: con columnas ortogonales normalizadas por $X^{\mathsf T}X=NI$, ruido esférico y media fija, incorporar una dirección cambia el riesgo intramuestra esperado en $\sigma^2/N-\beta_j^2$ si $\beta_j$ es la componente de la proyección sobre dicha dirección. En igualdad hay empate. No confundir con una regla de selección empírica basada en coeficientes estimados.
- U1-14: el ínfimo de riesgo y el mínimo empírico no crecen al ampliar clases anidadas, pero el riesgo de la regla ajustada no tiene una forma en U universal. En el caso correctamente especificado dentro de la familia mínima y diseño fijo ortogonal, añadir parámetros de coeficiente verdadero cero incrementa la varianza de ajustes bajo ruido positivo.
- U1-15: con probabilidad de clase 1 igual a 0,9, predecir clase 1 tiene riesgo 0,1, no cero. Si una probabilidad estimada de 0,6 induce la misma decisión, el exceso de riesgo de esa decisión respecto de Bayes es cero. No extender la descomposición de la pérdida cuadrática a 0–1. Tampoco inferir que Brier o CRPS carecen de descomposiciones cuadráticas: Brier es una pérdida cuadrática sobre indicadores, y CRPS admite una formulación integral de pérdidas cuadráticas sobre indicadores. Un desarrollo de sus descomposiciones específicas queda fuera del alcance de U1.

## 6. Aproximación, estimación y optimización [R]

Fijar la misma ley $P$, clase $\mathcal F$, pérdida y criterio de comparación. Sea $f^*_{\mathcal F}$ un minimizador poblacional, $\widetilde f_N$ un minimizador empírico exacto y $\widehat f_N$ la regla realmente obtenida. Para la identidad siguiente exigir existencia, medibilidad, pertenencia a la clase y riesgos finitos. Definir:

$$\mathcal E_{\rm apr}=R_P(f^*_{\mathcal F})-R^*,\qquad \mathcal E_{\rm est}=R_P(\widetilde f_N)-R_P(f^*_{\mathcal F}),$$

$$\mathcal E_{\rm opt}=\widehat R_N(\widehat f_N)-\inf_{f\in\mathcal F}\widehat R_N(f).$$

Los tres términos definidos son no negativos, pero no satisfacen una identidad aditiva exacta para el exceso poblacional de la regla realmente ajustada. La identidad correcta por telescopaje es:

$$R_P(\widehat f_N)-R^*=\mathcal E_{\rm apr}+\mathcal E_{\rm est}+[R_P(\widehat f_N)-R_P(\widetilde f_N)].$$

El término entre corchetes puede tener cualquier signo y no coincide necesariamente con la brecha de optimización empírica. Si hay varios minimizadores empíricos, la brecha de estimación depende de la selección elegida; especificarla cuando sea pertinente. No llamar «error de estimación» sin aclaración a otros objetos tales como el sesgo de un coeficiente o la desviación uniforme del riesgo.

### 6.1. Ejemplos

Aproximación [M, R]: en el ejemplo de C1, $Y=X^2+Z$, con $X$ y $Z$ normales estándar independientes, la media condicional es $X^2$, $R^*=1$, el mejor predictor afín es 1 y su riesgo es 3. Toda regla afín $a+bx$ tiene riesgo $3+(a-1)^2+b^2$. La brecha de aproximación es 2; en una familia que contiene $X^2$ es cero. La comparación presupone el mismo regresor y la misma distribución.

Estimación [R]: para $Y=\beta X+\varepsilon$, $\mathbb E[\varepsilon\mid X]=0$, $\mathbb E X^2=1$, $\mathbb E\varepsilon^2=\sigma^2$, la clase $f_b(x)=bx$ contiene la media verdadera. Con denominador positivo, OLS satisface $\widetilde\beta-\beta=\sum_i X_i\varepsilon_i/\sum_i X_i^2$ y el exceso marginal es $(\widetilde\beta-\beta)^2$. Una clase bien especificada no elimina el error de ajuste finito.

Optimización [R]: clase de constantes, $Y\sim N(0,1)$, una observación ilustrativa $Y_1=2$. Riesgo empírico $(2-c)^2$, riesgo marginal $1+c^2$. Los coeficientes 0, 1 y 2 dan riesgos empíricos 4, 1 y 0, y riesgos marginales 1, 2 y 5. El mínimo empírico exacto tiene mayor riesgo poblacional que soluciones intermedias. El mismo comportamiento estricto ocurre en un conjunto de muestras de probabilidad positiva. Esto ilustra el posible efecto regularizador de una detención temprana; no demuestra que sea universalmente beneficiosa.

### 6.2. Cota por discrepancia uniforme

Sea $\Delta_N=\sup_{f\in\mathcal F}|R_P(f)-\widehat R_N(f)|$. Exigir que los riesgos y operaciones estén definidos; para una cota informativa, $\Delta_N$ finita, y para resultados probabilísticos, medibilidad del supremo o una formulación por probabilidad exterior apropiada. Sumando y restando riesgos empíricos de $\widehat f_N$ y $f^*_{\mathcal F}$:

$$R_P(\widehat f_N)-R_P(f^*_{\mathcal F})\le2\Delta_N+\mathcal E_{\rm opt},$$

$$R_P(\widehat f_N)-R^*\le\mathcal E_{\rm apr}+2\Delta_N+\mathcal E_{\rm opt}.$$

La demostración es algebraica: el primer y último términos de la expansión están acotados por $\Delta_N$, el término empírico intermedio por $\mathcal E_{\rm opt}$. Si el ínfimo poblacional no se alcanza, usar funciones con riesgo dentro de $\eta$ del ínfimo y hacer $\eta\downarrow0$. El resultado no exige independencia interna. No constituye una cota probabilística cuantitativa por sí mismo: demostrar convergencia o controlar $\Delta_N$ requiere hipótesis de capacidad, pérdida y proceso. Una familia no acotada bajo pérdida cuadrática puede tener $\Delta_N=\infty$. No sustituir $N$ por un tamaño efectivo dentro de una cota iid sin demostrar el resultado correspondiente.

## 7. Regularización ridge [A, R]

El informe original recupera la representación lineal en las respuestas y la contracción de ridge en Hastie, p. 224 / PDF 243. La siguiente derivación matricial y espectral es una ampliación propia. Pendiente de cotejo con §3.4 y, para grados de libertad y optimismo, la continuación de §7.4 y la sección pertinente de la edición local.

### 7.1. Objetivo, normalización y solución

Para $X\in\mathbb R^{N\times p}$, $y\in\mathbb R^N$, penalizando todos los coeficientes:

$$J_\lambda(b)=\|y-Xb\|^2+\lambda\|b\|^2,\quad \lambda\ge0.$$

El gradiente es $2(X^{\mathsf T}X+\lambda I)b-2X^{\mathsf T}y$. Para $\lambda>0$, $v^{\mathsf T}(X^{\mathsf T}X+\lambda I)v=\|Xv\|^2+\lambda\|v\|^2>0$ cuando $v\ne0$. La Hessiana es definida positiva; existe un único mínimo:

$$\widehat\beta_\lambda=(X^{\mathsf T}X+\lambda I)^{-1}X^{\mathsf T}y.$$

Esto sigue siendo cierto para rango deficiente o $p>N$. Con $\lambda=0$ usar inversa solo con rango completo; en caso contrario, pseudoinversa para seleccionar la solución de norma mínima. Un intercepto sin penalización requiere centrar el diseño y las respuestas o utilizar una matriz de penalización apropiada; la prueba de definitud positiva cambia si la penalización tiene núcleo. Las unidades y escalas de los regresores importan. La convención $N^{-1}\|y-Xb\|^2+\alpha\|b\|^2$ corresponde a $\lambda=N\alpha$, no a $\lambda=\alpha$. Centrado, escala e hiperparámetros deberán ajustarse con información admisible al corte (C2).

### 7.2. Contracción espectral y condicionamiento

Con SVD compacta $X=UDV^{\mathsf T}$, rango $r$ y valores singulares $d_j>0$, la expresión es:

$$\widehat\beta_\lambda=\sum_{j=1}^r\frac{d_j}{d_j^2+\lambda}(u_j^{\mathsf T}y)v_j.$$

En comparación con OLS de norma mínima, cada componente identificable se multiplica por $s_j=d_j^2/(d_j^2+\lambda)$. Las direcciones del núcleo son cero en ambas soluciones de norma mínima; no se atribuye a ridge información identificadora sobre esas componentes verdaderas. La solución converge a la pseudoinversa cuando $\lambda\downarrow0$. En la geometría de ajuste, el mínimo penalizado es también un mínimo de la suma residual restringida a la bola $\|b\|\le\|\widehat\beta_\lambda\|$; esto se deduce comparando valores del objetivo. No afirmar una correspondencia única y universal entre radios y penalizaciones en problemas degenerados.

Para la matriz regularizada, $\kappa_2=(d_{\max}^2+\lambda)/(d_{\min,\rm full}^2+\lambda)$, donde el mínimo incluye ceros si el rango es deficiente. Se reduce el condicionamiento de las ecuaciones normales frente a su versión no regularizada cuando procede. Esta propiedad no equivale a eliminar el ruido ni justificar el cálculo explícito de inversas en código; usar métodos numéricos adecuados. En datos atmosféricos, la correlación de retardos, ventanas y covariables puede motivar diagnósticos de condicionamiento, sin afirmar que se haya constatado en los datos propios.

### 7.3. Sesgo y covarianza condicionales

Sea $y=X\beta+\varepsilon$, $A_\lambda=X^{\mathsf T}X+\lambda I$ y $\lambda$ fijo, o fijado condicionalmente al diseño sin depender de las respuestas. Si $\mathbb E[\varepsilon\mid X]=0$:

$$\mathbb E[\widehat\beta_\lambda\mid X]-\beta=-\lambda A_\lambda^{-1}\beta.$$

Si $\mathbb E[\varepsilon\mid X]\ne0$, añadir $A_\lambda^{-1}X^{\mathsf T}\mathbb E[\varepsilon\mid X]$. Para covarianza condicional general $\Sigma_\varepsilon$:

$$\operatorname{Cov}(\widehat\beta_\lambda\mid X)=A_\lambda^{-1}X^{\mathsf T}\Sigma_\varepsilon X A_\lambda^{-1}.$$

Bajo $\Sigma_\varepsilon=\sigma^2 I$, la varianza de la componente en dirección $v_j$ es $\sigma^2d_j^2/(d_j^2+\lambda)^2$, frente a $\sigma^2/d_j^2$ en OLS. Su razón es $s_j^2$. Con covarianza general, para cada dirección identificable y diseño y penalización fijos, el estimador ridge sigue siendo $s_j$ veces la correspondiente componente OLS; por tanto su varianza marginal en esa dirección también se multiplica por $s_j^2$. Sin embargo, una reducción en cada dirección singular no implica necesariamente un orden semidefinido entre las matrices de covarianza completas cuando hay covarianzas cruzadas. Para un regresor nuevo arbitrario, tampoco garantiza reducción de la varianza de predicción bajo covarianza general. No confundir reducción de varianza con reducción de riesgo.

La media condicional de los errores dada TODA la matriz de diseño merece especial atención con regresores rezagados: innovaciones de media cero dada la historia hasta cada origen no implican automáticamente media cero dada la matriz completa que incluye regresores de orígenes posteriores. La regularización no resuelve por sí sola endogeneidad, fuga temporal ni mala especificación. Si $\lambda$ se selecciona usando las respuestas, las fórmulas de esperanza y covarianza del suavizador fijo no se aplican directamente.

### 7.4. Compromiso exacto en una dirección

Con modelo bien especificado, exogeneidad condicional y ruido esférico de varianza positiva, en una dirección identificable escribir $\beta_j=v_j^{\mathsf T}\beta$:

$$\operatorname{MSE}(\widehat\beta_{\lambda,j}\mid X)=\frac{\lambda^2\beta_j^2+\sigma^2d_j^2}{(d_j^2+\lambda)^2}.$$

$$\frac{d\operatorname{MSE}}{d\lambda}=\frac{2d_j^2(\lambda\beta_j^2-\sigma^2)}{(d_j^2+\lambda)^3}.$$

Para $\beta_j\ne0$ y $\sigma^2>0$ el mínimo es $\lambda_j^*=\sigma^2/\beta_j^2$. Si $\beta_j=0$ y hay ruido, el ínfimo se alcanza en el límite $\lambda\to\infty$, no en un valor finito. Si $\sigma^2=0$ y $\beta_j\ne0$, el mínimo es $\lambda=0$; si ambos son cero, cualquier valor produce MSE cero en esa componente. Para $d_j=1$, $\beta_j=1$ y $\sigma^2=1$, el MSE OLS es 1 y el MSE en $\lambda=1$ es 1/2, compuesto de sesgo cuadrático 1/4 y varianza 1/4.

El resultado es un óptimo oracular por dirección para error de estimación del coeficiente. Ridge usa un único parámetro; el óptimo de riesgo predictivo depende además del diseño o distribución de covariables de evaluación, covarianzas cruzadas y, en el caso temporal, ley conjunta de entrenamiento y objetivo. No proponer $\sigma^2/\beta_j^2$ como selección operativa de hiperparámetro. En el caso de evaluación independiente, modelo bien especificado y covariable con segundo momento $M_X$, el exceso predictivo de un coeficiente fijo $b$ es $(b-\beta)^{\mathsf T}M_X(b-\beta)$; el MSE euclídeo de coeficientes coincide con él solo bajo una métrica apropiada.

### 7.5. Suavizador y grados de libertad efectivos

Los ajustes son $\widehat y=H_\lambda y$, $H_\lambda=X A_\lambda^{-1}X^{\mathsf T}=U\operatorname{diag}(s_j)U^{\mathsf T}$. Por tanto:

$$\operatorname{df}(\lambda)=\operatorname{tr}(H_\lambda)=\sum_{j=1}^r s_j.$$

$H_\lambda$ es simétrica, generalmente no idempotente. Su traza pasa de $r$ en el límite sin penalización a cero en el límite de penalización infinita, si se penaliza todo. Para un intercepto sin penalizar, el límite puede incluir el grado de libertad de esa componente. Esta traza es la medida usual de grados de libertad del suavizador lineal fijo, no el número de parámetros ni el tamaño muestral efectivo. Bajo ruido esférico, $\operatorname{Cov}(\widehat y,y\mid X)=\sigma^2H_\lambda$; la suma de varianzas de los ajustes es $\sigma^2\operatorname{tr}(H_\lambda^2)=\sigma^2\sum_j s_j^2$, no $\sigma^2\operatorname{df}(\lambda)$ en general.

### 7.6. Optimismo intramuestra de un suavizador lineal fijo [R; ampliación propuesta]

Con diseño fijo, $y=f+\varepsilon$, nueva respuesta $y'=f+\varepsilon'$ de media y covarianza iguales a las de $y$, independiente de $y$ condicionalmente al diseño (basta covarianza cruzada nula para estas identidades de segundo orden), y $\widehat y=Hy$ con $H$ fijo:

$$\mathbb E\mathrm{err}=N^{-1}[\|(I-H)f\|^2+\operatorname{tr}((I-H)\Sigma(I-H)^{\mathsf T})],$$

$$\mathbb E\mathrm{Err}_{\rm in}=N^{-1}[\|(I-H)f\|^2+\operatorname{tr}(\Sigma)+\operatorname{tr}(H\Sigma H^{\mathsf T})].$$

Restando:

$$\mathbb E\mathrm{Err}_{\rm in}-\mathbb E\mathrm{err}=\frac{2}{N}\operatorname{tr}(H\Sigma).$$

Para $\Sigma=\sigma^2I$, se reduce a $2\sigma^2\operatorname{tr}(H)/N$. Con OLS, $H$ proyector ortogonal de rango $r$, se obtienen $\sigma^2(1\mp r/N)+\|(I-H)f\|^2/N$ para entrenamiento e intramuestra esperado. Esto rectifica la notación del §4 de Antigravity, donde se escribe $\mathrm{Err}_{\rm in}$ sin explicitar el promedio sobre entrenamientos. La comprobación V2 de Antigravity ya calcula ambos promedios. Para ridge con covarianza general no sustituir automáticamente $\operatorname{tr}(H\Sigma)$ por $\sigma^2\operatorname{tr}(H)$. Si la respuesta futura depende de la muestra, surgen términos de covarianza cruzada y la identidad no se traslada sin modificación. No presentar esta reconstrucción como resultado cotejado en las pp. 229 ss. de Hastie.

### 7.7. Regularización y cota de generalización

Ridge minimiza el objetivo penalizado, no el riesgo empírico no penalizado. Con convención $\widehat R_N(b)+\alpha\|b\|^2$ y brecha de optimización penalizada $\eta_{\rm opt}$, para todo comparador fijo $b$:

$$\widehat R_N(\widehat b)\le\widehat R_N(b)+\alpha(\|b\|^2-\|\widehat b\|^2)+\eta_{\rm opt}.$$

Si ambos pertenecen a una clase común en la que se controla $\Delta_N$, resulta $R_P(\widehat b)-R_P(b)\le2\Delta_N+\alpha\|b\|^2+\eta_{\rm opt}$, descartando el término no positivo. No demuestra por sí solo una cota finita: hay que controlar la clase y la discrepancia. Si se compara respecto de un óptimo penalizado poblacional, declarar el nuevo objetivo y distinguirlo del riesgo original. La selección de $\alpha$ debe respetar los cortes de ajuste/validación de C2; el protocolo experimental concreto queda para C7 y Metodología.

## 8. Dictamen provisional por identificador del informe de Antigravity

| ID | Dictamen de revisión matemática | Rectificación o condición |
|---|---|---|
| U1-01 | Conservar | Distinguir riesgos condicionado y promediado, particularmente intramuestra. Cotejo de fuente por Antigravity, no repetido aquí. |
| U1-02 | Conservar con precisión | Jerarquía bajo información anidada y copia independiente; no afirmar desigualdad estricta entre variables condicionadas. |
| U1-03 | Conservar | Familia admisible y misma ley de referencia. |
| U1-04 | Precisar | Pérdida cuadrática, momentos, versión condicional y ley de entrenamiento usada en esperanza y varianza. |
| U1-05 | Conservar | Integrabilidad conjunta y evaluación marginal. |
| U1-06 | Rectificar | Invarianza solo al promediar diseños de una misma distribución, no entre diseños arbitrarios. |
| U1-07 | Conservar con condiciones | Distinguir identidad algebraica de traza y fórmula de varianza esférica. |
| U1-08 | Condicional / respaldo | Wishart, filas iid gaussianas, sin intercepto, N>p+1; localizar fuente antes de uso. |
| U1-09 | Conservar con precisión | Subespacio cerrado, misma clase afín y ley, promedio en clase. |
| U1-10 | Rectificar | Casos suficientes no exclusivos; eliminar tasa no demostrada; corregir lapsus del segundo caso. |
| U1-11 | Conservar con condiciones | Mínimo empírico exacto, marginal de referencia; no confundir con riesgo del siguiente origen ni objetivo penalizado. |
| U1-12 | Conservar | Contraejemplo estricto en entorno de probabilidad positiva. |
| U1-13 | Conservar como respaldo | Diseño ortogonal, ruido esférico, comparación esperada, empate en umbral. |
| U1-14 | Conservar | No universalizar la forma en U. |
| U1-15 | Precisar | Riesgo 0,1 y exceso cero en ejemplo binario; no extrapolar a Brier/CRPS. |
| U1-16 | Conservar y ampliar | AR(1), dependencia de evaluación, comparar óptimo histórico bajo hipótesis reforzada. |
| U1-17 | Rectificar alcance | Convergencia ergódica para regla constante y afín congelada con momentos finitos; no necesita teorema uniforme general. |

Los rótulos H-1–H-9 del informe no deben trasladarse al manuscrito como errores comprobados del libro sin volver a cotejar el pasaje exacto y su contexto (incluido el capítulo 2, al que puede remitirse el autor). Una hipótesis no explícita en diez páginas no demuestra su ausencia en la obra. Tratar H-1, H-2, H-3, H-5 y H-7 como precisiones para nuestro uso hasta el cotejo, y H-4, H-6, H-8, H-9 como delimitaciones, reconstrucciones u observaciones contextuales según corresponda.

## 9. Selección científica y figuras [P]

Prioridad del núcleo: definición de la ley de evaluación y niveles de riesgo; riesgo empírico y optimismo; ejemplo de media y AR(1); aproximación frente a estimación; descomposición cuadrática de cuatro términos para la clase afín; brecha de optimización y cota algebraica; ridge como referencia interpretable con contracción y compromiso sesgo–varianza; límites por dependencia temporal.

La convergencia ergódica de la regla congelada puede quedar al cierre de U1 o servir de transición a U2. Evitar duplicar la identidad de varianza de la media de C1 y reservar el tratamiento sistemático de tamaño muestral efectivo y dependencia de pérdidas a U2. La elección de referencias efectivamente ajustadas corresponde a U3/Metodología; el modelo de caja a U4; los protocolos de validación, contrastes de diferencias de pérdidas y transferencia a C7/Metodología.

Respaldo complementario, no obligación de incorporación: Wishart, vecinos próximos, criterio de regresores ortogonales, optimismo matricial general y detalles de optimización numérica. No se propone ampliar en esta etapa hacia Lasso, Elastic Net, teoría VC, Rademacher, Kalman o arquitecturas profundas. Si alguno resulta indispensable posteriormente, justificar su función.

Figuras candidatas (no generadas como archivos en esta adenda):

1. Riesgos de entrenamiento, óptimo constante, copia independiente y siguiente origen en función de N y rho, a partir de las expresiones exactas de §§3–4. Identificar claramente las leyes de evaluación y, si se incluye el óptimo histórico, declarar la hipótesis de innovación de media condicional nula. Esta figura es especialmente pertinente para C3.
2. Compromiso sesgo–varianza y contracción espectral de ridge, con parámetros analíticos declarados. No confundir MSE de coeficiente con riesgo predictivo. Los paneles deben aportar información distinta.
3. Como respaldo pedagógico, curvas de riesgo empírico y marginal del ejemplo constante, o contraejemplo OLS bajo mala especificación. Evitar repetir la figura afín ya aprobada en C1.

Los gráficos interactivos usados en la conversación son instrumentos didácticos, no figuras finales de tesis. Para incorporación, producir scripts Python reproducibles, datos o expresiones exactas, comprobaciones, archivos vectoriales y revisión visual. No usar imágenes generativas para representar estos resultados.

## 10. Cotejo bibliográfico focalizado y punto de continuación

Antes de aprobar el bloque para composición, consultar las páginas físicas de la edición local de Hastie et al. (2009). Localizadores de partida recuperados del informe/plan, no verificados visualmente por el orquestador:

- §§7.2–7.4, impresas 219–228 / PDF 238–247: comprobar hipótesis, terminología y contexto de (7.9)–(7.18), especialmente el objetivo del error intramuestra y la proyección de (7.13)–(7.14). Consultar las definiciones remitidas del capítulo 2 solo si son necesarias para interpretar los pasajes.
- §3.4, desde impresa 61 / PDF 80: verificar objetivo ridge, tratamiento del intercepto y escalamiento, solución, representación SVD, contracción, grados de libertad y localizadores exactos. Confirmar límites de sección antes de fijar rango final.
- §7.4, desde impresa 229 / PDF 248: verificar definición de optimismo, promedios sobre entrenamientos, covarianza y supuestos. Registrar los números exactos de ecuaciones realmente consultadas; no extrapolar los resultados a una continuación dependiente de la trayectoria.
- Para minimización del riesgo empírico y cota de discrepancia uniforme, consultar selectivamente los ejemplares locales de Shalev-Shwartz y Ben-David (2014) o Mohri et al. (2012), sugeridos en el plan C3. Identificar qué enunciado requiere iid y distinguirlo de la desigualdad determinista de §6.2. No hay todavía localizadores comprobados en esta adenda.
- La derivación ergódica de §4.2 reutiliza C1; cotejar la aplicación a momentos integrables de un proceso de pares en las fuentes rectoras ya consolidadas allí. No hace falta buscar un teorema uniforme si se conserva el argumento finito-dimensional.

No exigir verificación bibliográfica de Wishart antes de avanzar si se decide no incorporar ese resultado al núcleo. No repetir la investigación completa. Registrar una adenda de cotejo con localizadores, evidencia visual cuando sea necesaria, discrepancias reales frente a hipótesis propias, y dictamen sobre cada afirmación que vaya al texto definitivo. El investigador conserva la decisión sobre alcance, validación independiente y autorización de redacción.

## 11. Estado de cierre

- Investigación preliminar Antigravity: recuperada y archivada en GitHub en `16564f6`.
- Revisión matemática y desarrollos U1: documentados en esta propuesta.
- Cotejo bibliográfico complementario: pendiente.
- Revisión del investigador y validación independiente adicional: pendientes, esta última no bloqueante si se registra como diferida.
- Composición y redacción definitiva de C3: no autorizadas por esta adenda.
- U2: siguiente unidad, dependencia temporal, incertidumbre de promedios y tamaño muestral efectivo; se puede iniciar después de fijar las rectificaciones de U1 y registrar explícitamente los pendientes no bloqueantes.

No se efectuó ninguna modificación remota ni local de los repositorios del investigador al producir este archivo. Se propone archivarlo mediante un commit separado en el repositorio de investigación, conservando intacto el informe original. La sincronización del nuevo documento entre clúster, Debian y GitHub queda a cargo del procedimiento autorizado por el investigador.
