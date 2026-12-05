# Validación complementaria e independiente de C3

**Entrega:** DeepSeek/OpenCode. **Fecha:** 5-dic-2026.
**Objeto:** validar de forma complementaria e independiente el capítulo C3, «Generalización y modelos estadísticos de referencia», de la tesis de maestría, con énfasis en los desarrollos que quedaron pendientes en la validación de Antigravity: transición de caja, observación promediada, error de medición, Bartlett, ergodicidad, errores multihorizonte, cotejo bibliográfico y confrontación de hallazgos.
**Dictamen:** favorable condicionado a correcciones: una de alcance (F-01) y dos de precisión (F-02, F-04); F-07 es opcional. No se encontró error matemático material en las fórmulas y ecuaciones de C3; los valores que sustentan las figuras son correctos.

## 1. Alcance y método

La validación de Antigravity dejó pendientes numéricos los puntos C3-U4-01, C3-U4-03, C3-U4-04, C3-U1-06, C3-U2-04, C3-U2-05 y C3-U3-05; dejó sin cotejar el contenido de varios localizadores de Brockwell, Shumway y Seinfeld; y no examinó `SHA256SUMS_C3.txt`, `REFERENCIAS_PROPUESTAS_C3.bib` ni la transición editorial hacia C4--C7. Esta entrega cubre esos huecos. No repite las comprobaciones V0--V5 ya concluidas: las acepta como antecedente y las contrasta con derivaciones y scripts propios cuando C3 lo requiere. La distinción entre «verificado en esta entrega» y «aceptado de la validación previa» se mantiene en la matriz.

No se modificó el manuscrito, no se hicieron commits ni cambios de configuración, y no se alteraron los dossieres de Codex, Antigravity o ChatGPT. El repositorio de investigación está en `525ce2dcf849cecacd56bc22237f1f5610d68286`; el único cambio es este directorio no rastreado. El manuscrito está en `4dcdb49e62e07000a778075a681510b00cc96296`, con árbol limpio.

Los scripts se ejecutaron con `python3 -s`, porque el `python3` sin `-s` carga scipy 1.15.3 de usuario y falla con numpy 1.21.5. Matplotlib no es compatible con esa combinación y no se necesitó. Las salidas literales están en `resultados/`.

## 2. Verificación de la transición de caja (C3-U4-01, EQ-2.179)

### 2.1 Formulación y factor integrante

La composición parte de la ecuación de caja del manuscrito,
\[
h\frac{\mathrm dC_m}{\mathrm dt}=E_f-D_f+\mathcal S_f+\max(e_h,0)(C_e-C_m),
\qquad e_h=\frac{\mathrm dh}{\mathrm dt}-w_i,
\]
y la escribe como
\[
\dot C_m+\lambda(t)C_m=b(t),\qquad
\lambda=\frac{e^+}{h},\qquad
b=\frac{E_f-D_f+\mathcal S_f+e^+C_e}{h},
\qquad e^+=[\dot h-w_i]_+.
\]
Con \(\lambda,b\) prescritos e integrables en el tramo, el factor integrante da
\[
C_{k+1}=A_kC_k+B_k,\qquad
A_k=\exp\!\left(-\int_{t_k}^{t_{k+1}}\lambda(r)\,\mathrm dr\right),\qquad
B_k=\int_{t_k}^{t_{k+1}}
\exp\!\left(-\int_s^{t_{k+1}}\lambda(r)\,\mathrm dr\right)b(s)\,\mathrm ds.
\]
La derivación es correcta: al multiplicar por \(\exp(\int\lambda)\) y agrupar, el lado izquierdo es la derivada de \(C_m\exp(\int\lambda)\), y la evaluación en los extremos produce la transición afín. El script `V6_caja_transicion.py` contrasta la fórmula del factor integrante con una integración `solve_ivp` para \(\lambda(t),b(t)\) variables y obtiene una diferencia máxima de \(2.1\times10^{-13}\). También verifica la propiedad de semigrupo y la recuperación del caso (2.96).

### 2.2 Casos comprobados

- **\(h(t)\) no lineal.** Con \(\lambda=\dot h/h\), \(b=e^+C_e/h\) y \(C_e\) constante, la fórmula da \(A_k=h(t_k)/h(t_{k+1})\) y \(B_k=(1-A_k)C_e\), que es la solución de (2.96). La diferencia numérica con la EDO completa es del orden de \(10^{-12}\).
- **Subsidencia.** En un tramo de 2 h con \(h(t)=500-50t\) (de 500 a 400 m), \(\dot h=-50\ \mathrm{m\,h^{-1}}\), \(w_i=-150\ \mathrm{m\,h^{-1}}\), \(C_0=80\) y \(C_e=30\ \mu\mathrm g\,\mathrm m^{-3}\), se tiene \(e_h=100>0\) aunque la capa se contraiga; \(A_{\mathrm{num}}=0.64\) frente a \(A_{\mathrm{geo}}=1.25\), con \(\mathrm dC/\mathrm dt(0)=-10\). El ejemplo del manuscrito es correcto y muestra que el signo de \(\dot h\) no determina el de la tendencia.
- **\(e_h\) con cambio de signo.** Se construye un tramo en el que \(e_h\) cambia de signo (cero en \(t=2.375\)). La EDO completa con \(\max(e_h,0)\) y la transición reducida coinciden con diferencia \(2.6\times10^{-10}\). El cambio de signo de \(e_h\) produce un punto de no diferenciabilidad en \(\lambda\), no una discontinuidad; el factor integrante es continuo y la integral está bien definida, de modo que la solución no se rompe.
- **Pérdida lineal.** En el tramo de prueba de `V6_caja_transicion.py`, con \(D_f=v_dC_m\) y \(v_d=0.2\), la lectura correcta es \(\lambda=e^+/h+v_d/h\) y \(b=(E_f+\mathcal S_f+e^+C_e)/h\). Si se sigue literalmente el display de la composición, que conserva \(D_f\) en \(b\), se duplica la pérdida: \(C=45.997720\) frente a \(45.959473\), y \(C^*=30.059761\) frente a \(29.940476\). La diferencia es \(3.8\times10^{-2}\). **F-02.**
- **Límite \(\lambda\to0\).** La transición tiende a \(A\to1\), \(B\to b\Delta t\), y la media del tramo a \(C_k+b\Delta t/2\). Coincide con la solución lineal.

**Conclusión.** La transición afín es exacta bajo las hipótesis declaradas y recupera (2.96). No hay error material. F-02 es una omisión de redacción: al trasladar \(D_f=v_dC_m\) a \(\lambda\), hay que retirarlo de \(b\).

## 3. Observación, promedio y error de medición (C3-U4-03, C3-U4-04, EQ-2.180)

### 3.1 Estado al cierre frente a media del tramo

Para una caja lineal con \(\lambda,b\) constantes en el paso,
\[
C_m(t)=c_*+(C_k-c_*)e^{-\lambda(t-t_k)},\qquad c_*=\frac b\lambda,
\]
y la media uniforme sobre \([t_k,t_{k+1}]\) es
\[
\frac1{\Delta t_k}\int_{t_k}^{t_{k+1}}C_m(t)\,\mathrm dt
=c_*+(C_k-c_*)\frac{1-e^{-\lambda\Delta t_k}}{\lambda\Delta t_k}.
\]
Con \(C_0=60\), \(c_*=20\ \mu\mathrm g\,\mathrm m^{-3}\), \(\lambda=1\ \mathrm h^{-1}\) y \(\Delta t=1\ \mathrm h\), el estado al cierre es \(34.715177647\) y la media \(45.284822353\); la diferencia es \(10.5696\). Los tres pasos coinciden con los valores de Codex:
\[
[34.715177647,\ 25.413411329,\ 21.991482735],\qquad
[45.284822353,\ 29.301766317,\ 23.421928595].
\]
Para \(\lambda=0\), el cierre es 16 y la media 13. La fórmula (2.180) es correcta y los valores que sustentan la figura 2.23 coinciden con el cálculo.

### 3.2 Error de medición y atenuación

Con observación puntual \(Y_k=C_k+\nu_k\), dinámica \(C_{k+1}=aC_k+bX_k+\eta_{k+1}\) y las ortogonalidades declaradas, el residual al escribir la ecuación en \(Y_k\) es \(\eta_{k+1}+\nu_{k+1}-a\nu_k\), y
\[
\operatorname{Cov}(\text{resid},Y_k)=-a\operatorname{Var}(\nu_k).
\]
La simulación da \(-0.225023\) frente a \(-a\operatorname{Var}\nu=-0.225\). La pendiente OLS de \(Y_{k+1}\) sobre \(Y_k\) es \(0.720316\), frente a la atenuada \(a\sigma_C^2/(\sigma_C^2+\sigma_\nu^2)=0.72\); sin ruido, \(0.900218\). Con realimentación \(c=-0.5\), la covarianza es \(-0.350897\) frente a \(-0.35\). Las fórmulas del cuerpo son correctas.

### 3.3 Comprobación ARMA(1,1) opcional

Antigravity dejó como hipótesis que la observación promediada con forzamiento estocástico puede producir un registro ARMA(1,1), de modo que el residual de ajustar un AR(1) no sería ortogonal a \(Y_{k-1}\). La comprobación propia confirma la firma teórica: si el proceso fino es AR(1) estacionario y se promedian bloques disjuntos, la autocovarianza del promedio satisface \(\gamma(\ell)=\phi^m\gamma(\ell-1)\) para \(\ell\ge2\), mientras \(\gamma(1)/\gamma(0)\ne\phi^m\). Con \(\phi=0.8\), \(m=12\), \(\gamma(2)/\gamma(1)=\gamma(3)/\gamma(2)=\phi^m=0.068719476736\), y \(\gamma(1)/\gamma(0)=0.245172686912\). El ajuste AR(1) da \(b=0.245761\).

La precisión importante es que el residual ajustado de un AR(1) es ortogonal a \(Y_{k-1}\) por construcción: \(\operatorname{Corr}(\text{resid}_{\mathrm{OLS}},Y_{k-1})=3.37\times10^{-13}\). Lo que está correlacionado con \(Y_{k-1}\) es la innovación estructural con coeficiente \(A=\phi^m\), no el residual ajustado. La afirmación de Antigravity, tal como está redactada, es imprecisa; la conclusión cualitativa —que la observación promediada cambia la estructura de dependencia— se mantiene. Esta comprobación es complementaria y no afecta a C3, que solo cubre observación puntual con ruido.

## 4. Complementos estadísticos (U1-06, U2-04, U2-05, U3-05)

### 4.1 Bartlett y suma bilateral

Con centrado muestral y divisor \(N\),
\[
\sum_{\ell=-(N-1)}^{N-1}\hat\gamma(\ell)
=\frac1N\left(\sum_{t=1}^Na_t\right)^2=0.
\]
La identidad de Bartlett,
\[
\hat\gamma(0)+2\sum_{\ell=1}^{m-1}\left(1-\frac{\ell}{m}\right)\hat\gamma(\ell)
=\frac1{Nm}\sum_j\left(\sum_{k=0}^{m-1}a_{j-k}\right)^2,
\]
con extensión por cero, se verificó para \(m=1,\dots,10\). La suma es no negativa. Esto confirma la distinción entre la suma bilateral ingenua y la suma ponderada de Bartlett.

### 4.2 Ergodicidad de una regla afín congelada

Con \(\phi=0.6\), \(N_{\text{train}}=200\) y \(2\times10^6\) pérdidas futuras, el promedio es \(0.644210529\) y el riesgo poblacional \(R_P(f_T)=0.644430880\); la diferencia es \(2.2\times10^{-4}\). Las dos mitades dan \(0.644631500\) y \(0.643789557\); el ajuste móvil de longitud 50 da \(1.016237\) y \(1.015980\). El argumento de Birkhoff sobre momentos finitos es correcto: una regla afín congelada es un factor ergódico de los pares, y el promedio converge a \(R_P(f_T)\). El ajuste móvil de longitud fija es un factor ergódico bajo equivariancia.

### 4.3 Errores multihorizonte

Para un AR(1) conocido, el error óptimo a horizonte \(h\) es \(e_{t,h}=\sum_{i=1}^h\phi^{h-i}\varepsilon_{t+i}\), y
\[
\gamma_{e,h}(\ell)=\sigma^2\phi^\ell\sum_{i=0}^{h-\ell-1}\phi^{2i}
\quad(0\le\ell<h),\qquad \gamma_{e,h}(\ell)=0\quad(\ell\ge h).
\]
Con \(\phi=0.7\), \(h=3\), \(\sigma^2=1\), la simulación da \(1.732546,1.045291,0.491522,0.001146\) para \(\ell=0,1,2,3\), frente a \(1.7301,1.0430,0.4900,0\). La coincidencia confirma que el solapamiento de horizontes comparte innovaciones y que fuera del soporte la covarianza se anula.

### 4.4 Varianza de largo plazo y mezcla no gaussiana

Para \(Z_t=\varepsilon_t-\varepsilon_{t-1}\), \(\Omega=0\) y \(\operatorname{Var}(\bar Z_N)=2\sigma^2/N^2\). La simulación da \(1.993\times10^{-2},1.992\times10^{-4},2.088\times10^{-6}\) para \(N=10,100,1000\), frente a \(2\times10^{-2},2\times10^{-4},2\times10^{-6}\). La media es consistente y la varianza es finita, pero el límite no es gaussiano si la amplitud es compartida: la curtosis muestral es \(5.7328\) (N=50) y \(5.7270\) (N=200), frente a la teórica \(5.8125\). Esto respalda la distinción entre varianza asintótica y teorema central del límite.

### 4.5 Riesgos AR(1) y umbral

Para persistencia, media y óptimo informado,
\[
R_{\text{pers}}=2\sigma^2(1-\phi^h),\qquad
R_{\text{media}}=\sigma^2,\qquad
R_{\text{opt}}=\sigma^2(1-\phi^{2h}).
\]
Con \(\phi=0.7\), \(h=1\), los valores son \(0.6,1,0.51\); la persistencia gana porque \(\phi^h=0.7>1/2\). Con \(h=2\), \(1.02>1\) y la media gana. El umbral \(\phi^h>1/2\) se verificó para varios \(\phi\) y \(h\). No hay error material.

## 5. Confrontación de hallazgos

### 5.1 F-01: orígenes comunes y disponibilidad del blanco

El contraejemplo de `V6_confrontacion_hallazgos.py` usa dos reglas \(P\) y \(M\); la regla \(P\) emite en \(17/20=0.85\) de los orígenes. Sobre los orígenes comunes, \(P\) gana: \(\mathrm{MSE}_P=11/17=0.647059\), \(\mathrm{MSE}_M=58/85=0.682353\). Sobre todos los orígenes, \(M\) gana: \(\mathrm{MSE}_M=22/25=0.88\), \(\mathrm{MSE}_P\) con respaldo \(=1.00\). El riesgo total de \(P\) se descompone como
\[
R_P=R_{\text{comun}}P(A=1)+R_{\text{ausente}}P(A=0)=1.00,
\]
que no contradice el orden condicionado. Dos ejemplos de selección por blancos dan pérdida plena \(1.00\) con pérdida sobre verificados \(0.6471\) (descendente) y \(1.75\) (ascendente). Por tanto, el orden puede invertirse y el sesgo por disponibilidad del blanco **no tiene signo universal**.

La composición no afirma lo contrario, pero tampoco advierte que el promedio sobre orígenes comunes estima un riesgo condicionado a disponibilidad y que la disponibilidad del blanco no se conoce al corte. La observación de Antigravity es sustancial en alcance; la precisión de ChatGPT es correcta: la ausencia de blancos no sesga necesariamente a la baja. La corrección recomendada es añadir 1--2 frases que distingan la disponibilidad al corte (evento de \(\mathcal G_n\), legítima para seleccionar entradas) de la disponibilidad del blanco (no conocida al corte, que cambia el estimando) y que declaren el riesgo condicionado que se reporta.

### 5.2 F-03: subespacio afín con \(\Sigma_X\) singular

La pertenencia de \(\bar f\) al subespacio afín es funcional: si los coeficientes aleatorios son integrables y el subespacio es finito-dimensional y cerrado, \(\bar f\) es la función afín con coeficientes promediados. No se requiere \(\Sigma_X\succ0\). La comprobación numérica usa un diseño con \(\Sigma_X\) singular (autovalor \(\approx-9.8\times10^{-33}\)), obtiene \(\bar b=(1.00002884,1.99991451,-0.49988004)\), residuo máximo en el subespacio \(1.8\times10^{-15}\), y comprueba que un cambio de representación del núcleo deja \(\bar f\) invariante con diferencia \(1.1\times10^{-14}\). La precisión de ChatGPT es correcta; F-03 es una corrección a la auditoría de Antigravity, no a la composición.

### 5.3 F-05: escalas del optimismo en entropía

Para pérdidas afines en \(y\) binaria, \(L(y,a)=y\,u(a)+v(a)\), el optimismo es
\[
\omega=-\frac1N\sum_i\operatorname{Cov}(y_i,u(\hat y_i)).
\]
Para cuadrática, \(u=1-2a\); para entropía, \(u=-\operatorname{logit}a\). La enumeración exacta da \(\omega_{\text{quad}}=0.1363298672\) y \(\omega_{\text{entropía}}=0.3020494190\), iguales a \(-(1/N)\sum\operatorname{Cov}(y,u)\). Codex compara \(-\log\) (\(0.549306\)) con \(2\operatorname{Cov}(Y,p)=0.25\); a igual escala, \(-\log\) debe compararse con \(\operatorname{Cov}(Y,p)=0.125\), o la devianza \(1.098612\) con \(2\operatorname{Cov}=0.25\). La diferencia de escalas es menor y no cambia la conclusión: (7.21) vale para cuadrática y 0--1; en entropía la covarianza es con el logit. F-05 es una precisión de auditoría.

### 5.4 F-06: riesgo del procedimiento frente al artefacto

Si la aleatoriedad del algoritmo no se integra en \(\mathcal T\) y la semilla es aleatoria, \(\mathbb E[\cdot\mid\mathcal T]\) promedia las semillas (riesgo del procedimiento); si la semilla se fija, se evalúa el artefacto. Con media muestral \(m=1\), el riesgo del procedimiento es \(2.25\) y el artefacto con semilla \(u_0=0.5\) es \(3.25\); la media Monte Carlo sobre semillas es \(2.248774\), y la semilla 0 da \(1.358300\). La composición dice que \(\mathcal T\) «puede complementarse con la aleatoriedad del algoritmo»; una frase aclaratoria evitaría la ambigüedad. F-06 es menor.

### 5.5 F-07: cruce de la curva «siguiente origen»

Para \(N=2\), la curva es \(R(\phi)=3/2-\phi/2-\phi^2\), con raíces \(-1\) y \(0.5\). En \(\phi=0.5\), \(R=1\), igual al óptimo constante marginal; para \(\phi>0.5\), la curva queda por debajo. No hay paradoja: la curva «siguiente origen» usa \(Z_N\), mientras que el óptimo constante es de otra clase. El pie de la figura 2.22 podría decirlo. F-07 es complementaria.

### 5.6 F-09: contraejemplo OLS y rectificación de Antigravity

Con \(X\sim U(0,1)\), \(Y=X^2\), \(N=1\), el OLS sin intercepto es \(\hat\beta=Y/X=X\), \(\mathbb E\hat\beta=1/2\). El óptimo poblacional es \(\beta^*=\mathbb E[X^3]/\mathbb E[X^2]=(1/4)/(1/3)=3/4\). El sesgo en \(N=1\) es \(-1/4\); el ejemplo no respalda una tasa \(O(1/N)\) y la atribución de esa tasa se retira. La simulación da \(0.500107\). La corrección del lapsus de Antigravity es correcta; Codex tiene razón. El ridge con \(\beta=0\) tiene sesgo \(-\lambda A^{-1}\beta=0\), como se esperaba. F-09 queda cerrado.

## 6. Cotejo bibliográfico

Se cotejaron los localizadores que Antigravity dejó pendientes. El detalle literal está en `resultados/bibliografia/COTEJO_BIBLIOGRAFICO_C3.md` y las extracciones en los archivos de ese directorio.

- **Brockwell y Davis (2016).** p. 23 / PDF 38, §1.5.1: (1.5.6)--(1.5.8), alisamiento exponencial. pp. 93--94 / PDF 106--107, §3.3: (3.3.15)--(3.3.19), pronóstico ARMA y error. pp. 184--185 / PDF 195--196, §6.6: (6.6.1)--(6.6.8), regresión con errores ARMA. pp. 260--261 / PDF 269--270, §9.1: (9.1.1)--(9.1.4), espacio de estados. p. 314 / PDF 322, §10.2.1: (10.2.1)--(10.2.2), Holt--Winters.
- **Shumway y Stoffer (2011).** p. 28 / PDF 41, §1.6: (1.33), varianza de la media con ponderación de Bartlett. pp. 319--320 / PDF 330--331, §6.1: (6.1)--(6.4), estado y observación. p. 355 / PDF 366, §6.6.1: (6.105)--(6.108), ARMAX en espacio de estados.
- **Seinfeld y Pandis (2016).** pp. 1016--1017 / PDF 1044--1045, §25.2.1: (25.10)--(25.14), incorporación y caja euleriana. El texto no introduce una velocidad de subsidencia \(w_i\); la extensión \(e_h=\mathrm dh/\mathrm dt-w_i\) es reconstrucción propia del manuscrito.
- **Wilks (2006).** p. 259 / PDF 278, §7.1.4: la habilidad se define respecto de climatología, persistencia o pronósticos aleatorios; la puntuación genérica es (7.4). No respalda la climatología por fase ni la correspondencia cuantil--pinball. **F-04 confirmado.**
- **Hastie et al. (2009).** El PDF local es la segunda edición, Springer Series in Statistics, 764 páginas. La entrada `hastie2009c3` es correcta, no colisiona con las claves existentes y cubre las citas de la composición. Añadir `location` e `isbn` es opcional.
- **Integridad.** `sha256sum -c SHA256SUMS_C3.txt` desde `IA/C3/CODEX/` confirma los 12 archivos.

## 7. Hallazgos, clasificación y correcciones

| ID | Clase | Hallazgo | Corrección | Destino |
|---|---|---|---|---|
| F-01 | Sustancial de alcance/interpretación | Falta advertir que comparar sobre orígenes comunes estima \(E[L\mid A=1]\), no el riesgo incondicional; la disponibilidad del blanco no se conoce al corte y el signo del sesgo no es universal. | Añadir 1--2 frases; distinguir disponibilidad al corte de disponibilidad del blanco; no afirmar sesgo a la baja. | Composición |
| F-02 | Menor | Al trasladar \(D_f=v_dC_m\) a \(\lambda=v_d/h\), el display de \(b\) conserva \(D_f\); seguirlo literalmente duplica la pérdida. | Añadir «y se retira de \(b\)» o reescribir \(b\) sin \(D_f\). | Composición |
| F-03 | Precisión de auditoría | \(\bar f\) pertenece al subespacio afín por el argumento funcional; no se requiere \(\Sigma_X\succ0\). | Corregir la auditoría de Antigravity; la composición no cambia. | Auditoría |
| F-04 | Menor | La cita a Wilks p. 259 respalda climatología/persistencia, no climatología por fase ni cuantiles. | Ajustar el alcance de la cita o marcar la extensión como reconstrucción. | Composición |
| F-05 | Menor de auditoría | La comparación de escalas del ejemplo de entropía mezcla \(-\log\) con \(2\operatorname{Cov}\). | A igual escala, la diferencia es menor; la conclusión no cambia. | Auditoría |
| F-06 | Menor | «\(\mathcal T\) puede complementarse con la aleatoriedad del algoritmo» no distingue procedimiento de artefacto. | Una frase aclaratoria. | Composición (opcional) |
| F-07 | Complementaria | La curva «siguiente origen» cruza el óptimo constante en \(\phi=0.5\); no hay paradoja, pero el pie no lo explicita. | Una frase en el pie de la figura 2.22. | Composición (opcional) |
| F-08 | Editorial | La pieza de ridge es breve y su vínculo con \(\mathrm{PM}_{2{,}5}\) es débil. | Decisión del autor. | Composición (opcional) |
| F-09 | Rectificación propia | La tasa \(O(1/N)\) del informe de Antigravity es incorrecta; el contraejemplo da \(1/2\) frente a \(3/4\). | Dar por retirada la tasa. | Auditoría |

No se encontró error material en las ecuaciones (2.172)--(2.180) ni en los valores que sustentan las figuras 2.22--2.23. Las correcciones son de alcance, redacción o precisión de auditoría.

## 8. Coherencia científica y editorial; transición a C4--C7

La composición tiene un arco argumental claro: ley de evaluación y estimandos (U1); dependencia temporal, factor finito y promedios (U2); familias de referencia —persistencia, estacional, climatología, alisamiento y ARX— (U3); motivación física de caja y operador de observación (U4); y cierre con las tres decisiones que deben permanecer visibles: información al corte, familia de predictores y ley de verificación. Cada bloque prepara el siguiente, y el cierre conecta con C4--C7 sin anticipar sus resultados.

La densidad es alta: 7 páginas, 9 ecuaciones y 2 figuras para una subsección. No obstante, cada párrafo cumple una función y no hay secciones meramente instrumentales, salvo la pieza de ridge, que es breve y sirve como referencia de regularización. Si el autor quiere reforzar su vínculo con \(\mathrm{PM}_{2{,}5}\), basta una frase sobre predictores rezagados colineales o registros limitados; es una preferencia expositiva (F-08), no una condición científica.

La transición a C4--C7 es coherente con la planificación de Codex: C4--C6 desarrollan mecanismos de aprendizaje y transferencia de información; C7 conserva los protocolos de comparación (pruebas pareadas, HAC, multihorizonte, extremos, información anidada y ablaciones). La composición no promete esos desarrollos: deja abierta la comparación bajo la tarea común y distingue el aporte de información del cambio de familia, que es exactamente lo que C7 necesita. No se observa contradicción con el «Destino científico» ni con los «Pendientes delimitados» del informe de Codex.

La numeración provisional (2.172)--(2.180) y las figuras 2.22--2.23 son plausibles; los `\eqref` que remiten a C1/C2 existen en el manuscrito y los dos nuevos están definidos en la propia composición. No se compiló la tesis ni se insertó la composición; la numeración final debe verificarse tras la inserción. El pie de la figura 2.22 se beneficia de la aclaración F-07; el de la figura 2.23 describe correctamente la comparación.

## 9. Dictamen

**Favorable condicionado a correcciones.** La transición de caja, la observación promediada, la covarianza del error de medición, Bartlett, la ergodicidad, los errores multihorizonte y los riesgos AR(1) son correctos dentro de sus hipótesis. El cotejo bibliográfico respalda las citas, con la salvedad F-04. No hay error matemático material. La corrección F-01 es de alcance; F-02 y F-04 son menores.

Condiciones:

1. **F-01 (alcance).** Añadir 1--2 frases que declaren que el promedio sobre orígenes comunes estima un riesgo condicionado a disponibilidad, que la disponibilidad del blanco no se conoce al corte y que el signo del sesgo no es universal. Distinguir la selección de entradas admisibles al corte de la selección por blancos verificados.
2. **F-02 (redacción).** Al trasladar \(D_f=v_dC_m\) a \(\lambda\), añadir «y se retira de \(b\)», o reescribir \(b\) sin \(D_f\). Sin esto, la lectura literal duplica la pérdida.
3. **F-04 (cita).** Ajustar el alcance de Wilks p. 259: climatología y persistencia como referencias, no climatología por fase ni cuantiles.

Mejoras opcionales: F-07 (pie de figura), F-06 (una frase sobre semilla/procedimiento) y F-08 (vínculo con \(\mathrm{PM}_{2{,}5}\), a decisión del autor). F-03, F-05 y F-09 son correcciones a la auditoría o rectificaciones, no cambios al cuerpo de C3.

El dictamen pasaría a desfavorable solo si se mantuviera F-02 en una forma que duplique la pérdida o si F-01 se resolviera afirmando un sesgo de signo fijo contrario a V6-D. No es el caso en la composición actual, que guarda silencio sobre ambos puntos y, por tanto, es corregible sin rehacer la ciencia.

## 10. Limitaciones

- No se reejecutaron los scripts V0--V5 de Codex ni los de Antigravity; se aceptaron sus resultados ya concluidos y se contrastaron con derivaciones y scripts propios. Los puntos no reexaminados se marcan en la matriz.
- No se compiló la tesis ni se insertó la composición en el manuscrito. Se comprobó que los `\eqref` existen, pero no la numeración final.
- No se reexaminaron visualmente las figuras; se verificaron los valores analíticos que las sustentan y se aceptó la revisión visual previa de Antigravity.
- El cotejo bibliográfico se limita a los localizadores de C3; no se auditó la bibliografía completa de la tesis.
- La comprobación ARMA(1,1) es una derivación complementaria para interpretar la observación promediada; no es una afirmación de C3.
- Las comprobaciones numéricas son de tolerancia finita y no sustituyen una prueba formal.

## 11. Reproducibilidad

Desde `IA/C3/OPENCODE/DEEPSEEK/validacion_complementaria/`:

```bash
python3 -s scripts/V6_caja_transicion.py
python3 -s scripts/V6_observacion_medicion.py
python3 -s scripts/V6_complementos_estadisticos.py
python3 -s scripts/V6_confrontacion_hallazgos.py
python3 -s scripts/V6_checks_analiticos.py
cd ../../../CODEX && sha256sum -c SHA256SUMS_C3.txt
```

Las salidas literales están en `resultados/`. El estado resumido y el punto de continuación están en `ESTADO_VALIDACION_C3_DEEPSEEK.md`; la matriz en `MATRIZ_VALIDACION_COMPLEMENTARIA_C3.tsv`; el cotejo bibliográfico en `resultados/bibliografia/COTEJO_BIBLIOGRAFICO_C3.md`.
