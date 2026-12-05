# C3 — Unidad 2: dependencia e incertidumbre de los promedios

Consolidación de la discusión científica del investigador con ChatGPT. Fecha: 5 de diciembre de 2026. Estado: desarrollo conceptual provisional, pendiente de cotejo bibliográfico y validación independiente. No es texto definitivo del manuscrito.

## 0. Procedencia, alcance y trazabilidad

El punto de partida es IA/C3/CODEX/PLANIFICACION_PRELIMINAR_C3.md, §6, punto 2, del repositorio investigacion_tesis, y el manuscrito consolidado en tesis_maestria, commit 4dcdb49e62e07000a778075a681510b00cc96296. Se recuperó directamente capitulos/02_procesos_estocasticos.tex, líneas 225–313, incluyendo el teorema ergódico, la identidad de varianza de la media y la consistencia de autocovarianzas a desfase fijo. Se reutilizan las convenciones de emisión y objetivo de C2 y las reconstrucciones de la Unidad 1 (informe Antigravity, commit 16564f6, y adenda de ChatGPT, cuyo archivado en Git no está confirmado).

Distinción de estatus: [M] resultado recuperado del manuscrito aprobado; [R] reconstrucción matemática de las discusiones, no atribuida automáticamente a una fuente externa; [V] cálculo numérico comprobado en esta consolidación; [P] cotejo, hipótesis adicional o decisión editorial pendiente. Las fuentes candidatas citadas al final no han sido nuevamente consultadas en sus ejemplares originales. No se presentan datos experimentales de PM₂,₅ ni se modifican los repositorios.

Objetivo: caracterizar la incertidumbre de medias de registros, errores, pérdidas y diferencias pareadas de pérdidas. No convertir la unidad en un tratado de inferencia espectral ni anticipar el protocolo experimental de C7.

## 1. Identidad finita y condiciones de partida [M]

Para un proceso escalar Z_t estacionario de segundo orden, con media μ y autocovarianza γ(ℓ),

$$\bar Z_N=N^{-1}\sum_{t=1}^N Z_t,$$

$$\operatorname{Var}(\bar Z_N)=\frac1N\left[\gamma(0)+2\sum_{\ell=1}^{N-1}(1-\ell/N)\gamma(\ell)\right].$$

Es la ec. (2.139) de C1. Se cuentan N pares contemporáneos y N−ℓ pares para cada signo del desfase. No exige independencia ni ergodicidad. La fuente ya utilizada en C1 es Shumway y Stoffer (2011), §1.6, ec. (1.33), p. 28 / PDF 41. No repetir su derivación extensa en el manuscrito.

La media es insesgada bajo media común. La consistencia en media cuadrática equivale a que su varianza tienda a cero. La sumabilidad absoluta de autocovarianzas es suficiente y da orden O(N⁻¹), pero no es necesaria. C1 distingue estacionariedad estricta, ergodicidad y propiedades de segundo orden. Birkhoff identifica el límite de un promedio integrable con la esperanza condicionada a la σ-álgebra invariante; bajo ergodicidad, con la esperanza poblacional. La consistencia de un observable particular no exige necesariamente ergodicidad de todo el proceso.

## 2. Factor de varianza y tamaño muestral efectivo [R]

Si σ²=γ(0)>0 y r(ℓ)=γ(ℓ)/σ², definir

$$\kappa_N=1+2\sum_{\ell=1}^{N-1}(1-\ell/N)r(\ell),\qquad \operatorname{Var}(\bar Z_N)=\sigma^2\kappa_N/N.$$

Cuando κ_N>0, el tamaño efectivo por equivalencia de varianza de la media es

$$N_{\rm ef}=\frac{\sigma^2}{\operatorname{Var}(\bar Z_N)}=\frac{N}{\kappa_N}.$$

Es un número real positivo, no un conteo de observaciones efectivamente independientes. κ_N=1 no implica independencia: las contribuciones pueden cancelarse. κ_N>1 implica inflación respecto de observaciones incorreladas; 0<κ_N<1 implica reducción. Como la varianza de una media no supera σ² por Cauchy–Schwarz, κ_N≤N y N_ef≥1. No se impone N_ef≤N. Cuando κ_N=0, puede usarse infinito como convención extendida, sin interpretarlo como infinitas observaciones. Si σ²=0, la equivalencia es indeterminada y no se define por el cociente.

No se justifica sustituir N por N_ef en cualquier fórmula de regresión, información de Fisher, incertidumbre de cuantiles, complejidad de modelos o garantías de generalización. El objeto es la varianza de una media concreta.

## 3. AR(1): expresión finita, aproximación y comprobaciones [R,V]

Sea Z_t=ρ Z_{t−1}+ε_t, |ρ|<1, centrado y estacionario, con innovaciones centradas, de varianza común y ortogonales al pasado. Entonces r(ℓ)=ρ^|ℓ|.

Las sumas geométricas dan

$$\sum_{\ell=1}^{N-1}\rho^\ell=\frac{\rho-\rho^N}{1-\rho},$$
$$\sum_{\ell=1}^{N-1}\ell\rho^\ell=\frac{\rho-N\rho^N+(N-1)\rho^{N+1}}{(1-\rho)^2}.$$

Al sustituir en κ_N:

$$\kappa_N(\rho)=\frac{1+\rho}{1-\rho}-\frac{2\rho(1-\rho^N)}{N(1-\rho)^2}.$$

Para ρ fijo, N→∞, κ_N→(1+ρ)/(1−ρ), y N_ef/N→(1−ρ)/(1+ρ). La aproximación no es uniforme cuando ρ se acerca a 1 o −1. Con N fijo y ρ→1, κ_N→N y N_ef→1. Para ρ negativo, las cancelaciones pueden producir N_ef>N. No equivale a aumentar la información para todos los parámetros.

Valores recalculados con la suma finita (redondeados):

| N | ρ | κ_N | N_ef |
|---:|---:|---:|---:|
| 100 | −0,9 | 0,0576175961 | 1735,5809 |
| 100 | −0,5 | 0,3377777778 | 296,0526 |
| 100 | 0 | 1 | 100 |
| 100 | 0,5 | 2,96 | 33,7838 |
| 100 | 0,9 | 17,20004781 | 5,8139 |
| 144 | 0,9 | 17,75000032 | 8,1127 |
| 720 | 0,95 | 37,94444444 | 18,9751 |

Rectificación explícita: el valor 975,7 propuesto en una respuesta intermedia para N=100, ρ=−0,9 era incorrecto. El valor inicial 1735,6 era correcto. Estos tamaños y correlaciones son ilustrativos, no estimaciones de episodios atmosféricos.

## 4. Casos degenerados y enlace con U1 [R]

Proceso alternante Z_t=A(−1)^t con A equiprobable ±1. Es estrictamente estacionario y ergódico bajo el desplazamiento unitario (órbita de dos puntos). r(ℓ)=(−1)^ℓ. Si N es par, la media es cero casi seguramente y su varianza es cero. Si N es impar, Var(media)=1/N² y N_ef=N². El ejemplo no es AR(1) estacionario causal con |ρ|<1; ilustra una frontera distinta.

Para el predictor constante ajustado ĉ=media de N registros de media común μ y varianza común σ², la pérdida cuadrática de entrenamiento satisface, por expansión exacta,

$$\mathbb E[\mathrm{err}]=\sigma^2-\operatorname{Var}(\bar Z_N).$$

Bajo evaluación de una copia marginal independiente de la muestra, el riesgo promediado sobre entrenamientos es

$$\mathrm{Err}_{\rm ind}=\sigma^2+\operatorname{Var}(\bar Z_N).$$

Así, la brecha es 2Var(media)=2σ²/N_ef cuando este cociente se define. En este caso particular sustituir N por N_ef es exacto. Para el siguiente origen real aparece además −2Cov(Z_{N+1},media); no se puede equiparar evaluación marginal independiente a evaluación temporal. En AR(1), la covarianza es σ²N⁻¹∑_{k=1}^N ρ^k. No requiere gaussianidad. La independencia de la copia es suficiente, aunque para la identidad cuadrática basta la covarianza nula pertinente.

## 5. Procesos de evaluación: errores, pérdidas y diferencias [R]

Recuperar C2: horizonte h, origen n, objetivo Y_{n,h}, regla admisible al corte f_h(θ̂_n,Φ_n). Para un horizonte fijo,

$$e_{n,h}=Y_{n,h}-\widehat Y_{n,h},\quad L_{n,h}=e_{n,h}^2,\quad \widehat{\mathrm{MSE}}_h=M^{-1}\sum_{n=1}^M L_{n,h}.$$

No confundir concentración, error, pérdida ni diferencia de pérdidas. Para aplicar (2.139) a L es necesaria estacionariedad de segundo orden de L, y su varianza finita exige cuarto momento finito del error. La existencia del MSE solo necesita segundo momento del error. El MAE es media de |e|, cuya varianza finita requiere segundo momento de e. La estacionariedad de las concentraciones no garantiza la de los errores o pérdidas, particularmente con reajustes, ventanas variables, cambios de régimen, disponibilidad o versiones heterogéneas.

Un artefacto fijo aplicado por una misma transformación medible que conmuta con el desplazamiento a un proceso estrictamente estacionario y ergódico hereda estas propiedades; si el artefacto se aprende de la misma trayectoria, no se puede aplicar directamente ese argumento a la ley conjunta. Para reglas congeladas afines, U1 obtuvo convergencia mediante un número finito de momentos ergódicos. No se extiende sin prueba al reajuste continuo. En una ventana de entrenamiento móvil de longitud fija, con regla invariante por desplazamiento y datos conjuntamente estacionarios, sí puede recuperarse estacionariedad y ergodicidad por el argumento de transformación; no es un impedimento universal.

## 6. Pérdidas cuadráticas de errores gaussianos [R]

Supongamos un proceso conjuntamente gaussiano, centrado, estacionario, de varianza σ_e²>0 y correlación r_e(ℓ). Para un par de tiempos, representar e_t=σ_e U y e_{t+ℓ}=σ_e[r_e(ℓ)U+√(1−r_e(ℓ)²)V], con U,V normales estándar independientes. La representación vale también en los casos de correlación ±1, donde el segundo coeficiente se anula.

Con E[U⁴]=3, E[U³V]=0 y E[U²V²]=1, la expansión da

$$\mathbb E[e_t^2e_{t+\ell}^2]=\sigma_e^4[1+2r_e(\ell)^2].$$

Por tanto,

$$\mathbb E L_t=\sigma_e^2,\quad \gamma_L(0)=2\sigma_e^4,\quad \gamma_L(\ell)=2\sigma_e^4r_e(\ell)^2,\quad r_L(\ell)=r_e(\ell)^2.$$

Es el caso bivariado de la identidad de momentos gaussianos de cuarto orden. No basta gaussianidad marginal. Tampoco es una identidad general para errores no gaussianos. Por ejemplo, un nivel aleatorio común de amplitud puede inducir dependencia en cuadrados pese a covarianzas nulas de los errores (véase C1).

Para errores gaussianos AR(1), r_L(ℓ)=ρ^{2|ℓ|}. Así N_ef,e=N/κ_N(ρ) y N_ef,L=N/κ_N(ρ²). Para ρ fijo, sus razones asintóticas a N son respectivamente (1−ρ)/(1+ρ) y (1−ρ²)/(1+ρ²).

Comprobación N=720, ρ=−0,8: N_ef,e=6440,2454; N_ef,L=158,5261. Las pérdidas pueden tener dependencia positiva aunque los errores alternen en signo. No interpretar estos números como evidencia empírica.

$$\operatorname{Var}(\widehat{\mathrm{MSE}})=2\sigma_e^4\kappa_N(\rho^2)/N=2\sigma_e^4/N_{\rm ef,L}.$$

$$\operatorname{SE}(\widehat{\mathrm{MSE}})=\sigma_e^2\sqrt{2/N_{\rm ef,L}}.$$

Las unidades del MSE y su error estándar son concentración al cuadrado. La varianza tiene unidades de concentración a la cuarta. Con N=720, ρ=0,9, σ_e²=100: N_ef,L≈76,0779; SE independiente≈5,2705; SE dependiente≈16,2138. La existencia de esta varianza no justifica automáticamente un intervalo normal.

### 6.1. Errores con media no nula

Si e_t=μ_e+Z_t con Z_t centrado conjuntamente gaussiano y autocovarianza γ_e, los momentos impares centrados se anulan. Al expandir L_t=μ_e²+2μ_e Z_t+Z_t²,

$$\mathbb E L_t=\mu_e^2+\sigma_e^2,$$
$$\gamma_L(\ell)=4\mu_e^2\gamma_e(\ell)+2\gamma_e(\ell)^2.$$

Para AR(1),

$$r_L(\ell)=\frac{2\mu_e^2\rho^{|\ell|}+\sigma_e^2\rho^{2|\ell|}}{2\mu_e^2+\sigma_e^2}.$$

Si μ_e=0 se recupera el cuadrado de la correlación; si |μ_e|/σ_e→∞, se aproxima a la correlación del error. La autocorrelación de pérdidas puede entonces ser negativa a ciertos desfases. El sesgo modifica tanto la media del MSE como su estructura temporal. No confundir esta media del error con el sesgo de estimación de parámetros de U1.

## 7. Solapamiento multihorizonte incluso con predictor óptimo [R]

AR(1) centrado causal, |ρ|<1, innovaciones i.i.d. centradas de varianza σ_ε²>0 e independientes del pasado. Con estado Y_t observado y parámetros conocidos, la media condicional a horizonte entero h≥1 es ρ^hY_t. Al iterar:

$$Y_{t+h}=\rho^h Y_t+\sum_{j=1}^h\rho^{h-j}\varepsilon_{t+j}.$$

$$e_{t,h}=\sum_{j=1}^h\rho^{h-j}\varepsilon_{t+j}.$$

Para 0≤ℓ<h, las innovaciones comunes de e_{t,h} y e_{t+ℓ,h} satisfacen j=ℓ+k. Por independencia, sobreviven solo los productos de innovaciones iguales:

$$\gamma_{e,h}(\ell)=\sigma_\varepsilon^2\rho^\ell\sum_{k=0}^{h-\ell-1}\rho^{2k}.$$

Para ℓ≥h no hay solapamiento y la covarianza es cero. Con innovaciones independientes, también hay independencia entre errores separados al menos h pasos. La varianza es σ_ε²∑_{k=0}^{h−1}ρ^{2k}. La correlación resulta

$$r_{e,h}(\ell)=\rho^\ell\frac{1-\rho^{2(h-\ell)}}{1-\rho^{2h}},\quad 0\le\ell<h,$$

y cero en el resto; extender por simetría. Para h=1 se recuperan innovaciones blancas. Si las innovaciones son gaussianas, la correlación de pérdidas cuadráticas es r_{e,h}². Para innovaciones no gaussianas se requiere estudiar sus momentos de cuarto orden, no aplicar automáticamente el cuadrado.

Este ejemplo muestra que autocorrelación de errores multihorizonte no prueba por sí misma mala especificación. Las innovaciones compartidas pertenecen al futuro de ambos orígenes. No contradice ortogonalidad del error óptimo a la información de emisión de su propio origen (C1/C2). Con orígenes separados por d pasos, evaluar la fórmula a desfases múltiplos de d; con d≥h no hay solapamiento de innovaciones en este ejemplo. Objetivos de promedios móviles y otras ventanas requieren analizar su soporte por separado. Los datos observados pueden inducir dependencia adicional por dinámica, preparación y actualización.

## 8. Comparación pareada de reglas [R]

Para el mismo objetivo, horizonte, versión de verificación y conjunto de orígenes, definir D_t=L_t^A−L_t^B. La diferencia empírica de riesgos es media de D. Si es positiva, B obtiene menor pérdida media en esa muestra. No establece por sí sola superioridad poblacional ni significancia estadística.

Con estacionariedad conjunta de segundo orden de las pérdidas, usar γ_AB(ℓ)=Cov(L_t^A,L_{t+ℓ}^B), y γ_BA análogamente:

$$\gamma_D(\ell)=\gamma_A(\ell)+\gamma_B(\ell)-\gamma_{AB}(\ell)-\gamma_{BA}(\ell).$$

En particular Var(D)=Var(L^A)+Var(L^B)−2Cov(L^A,L^B). Con varianzas unitarias y correlación contemporánea 0,9, Var(D)=0,2 en vez de 2 si se ignora la covarianza. La comparación pareada conserva las covarianzas cruzadas; no garantiza siempre reducir la varianza, pues estas pueden ser negativas. La incertidumbre de la media requiere también las covarianzas a otros desfases. No usar el tamaño efectivo de Y, ni combinar tamaños efectivos de modelos sin derivación.

C7: contraste de capacidad predictiva, diseño de evaluación, estimación de incertidumbre, condiciones de normalidad y cuestiones de modelos anidados. Reservar el procedimiento concreto de Diebold–Mariano para entonces.

## 9. Varianza de largo plazo [R]

Con γ absolutamente sumable, extender el peso (1−ℓ/N) por cero fuera del rango. Para cada ℓ fijo el peso tiende a uno y está acotado por uno. Convergencia dominada da

$$\Omega_Z=\gamma(0)+2\sum_{\ell=1}^\infty\gamma(\ell)=\lim_{N\to\infty}N\operatorname{Var}(\bar Z_N)\ge0.$$

Por consiguiente Var(media)=Ω_Z/N+o(N⁻¹). La equivalencia relativa ~Ω_Z/N exige Ω_Z>0. Si γ(0)>0 y Ω_Z>0, N_ef/N→γ(0)/Ω_Z. Si Ω_Z=0, puede existir una tasa más rápida y la fórmula asintótica usual de tamaño efectivo no es válida. Sumabilidad absoluta es suficiente, no necesaria, para que exista el límite de varianza normalizada.

### 9.1. Interpretación espectral

Convención de frecuencia angular ω∈[−π,π]:

$$f_Z(\omega)=\frac1{2\pi}\sum_{\ell\in\mathbb Z}\gamma(\ell)e^{-i\omega\ell},\quad \Omega_Z=2\pi f_Z(0).$$

Bajo sumabilidad absoluta, la serie converge uniformemente y da una densidad espectral continua. En esta convención la integral de f sobre [−π,π] es γ(0). No confundir con convenciones en ciclos por unidad de tiempo o con factores 2π distintos. Para AR(1), sumando la serie geométrica bilateral (o mediante el filtro lineal causal),

$$f_Z(\omega)=\frac{\sigma_\varepsilon^2}{2\pi(1+\rho^2-2\rho\cos\omega)},\qquad \Omega_Z=\sigma_Z^2\frac{1+\rho}{1-\rho}.$$

La persistencia positiva concentra potencia cerca de frecuencia cero; la negativa cerca de π. La interpretación física es motivación para diagnosticar fluctuaciones de baja frecuencia, no una afirmación verificada sobre PM₂,₅.

### 9.2. Varianza de largo plazo nula

Z_t=ε_t−ε_{t−1}, innovaciones i.i.d. centradas de varianza σ²>0. γ(0)=2σ², γ(1)=−σ², resto cero salvo simetría. Ω_Z=0. Por telescopaje,

$$\bar Z_N=(\varepsilon_N-\varepsilon_0)/N,\quad \operatorname{Var}(\bar Z_N)=2\sigma^2/N^2,\quad N_{\rm ef}=N^2.$$

No es un proceso determinista; difiere del ejemplo alternante, cuya media puede tener varianza exactamente nula para N par y cuyas autocovarianzas no son absolutamente sumables. En el MA(1) diferenciado, la escala √N conduce a un límite degenerado en L²; la escala N da la diferencia de dos innovaciones, no necesariamente gaussiana.

## 10. Varianza, consistencia y distribución límite son cuestiones diferentes [R]

Que N Var(media)→Ω no implica un TCL con distribución normal. Contraejemplo: Z_t=A ε_t, con ε_t normales estándar i.i.d., A independiente de la secuencia, equiprobable en {1,2}. Z es estrictamente estacionario y blanco en segundo orden: γ(0)=5/2, γ(ℓ)=0 a desfase no nulo, Ω=5/2. Para cada N,

$$\sqrt N\bar Z_N\sim\tfrac12\mathcal N(0,1)+\tfrac12\mathcal N(0,4).$$

No es N(0,5/2): su cuarto momento es 3 E[A⁴]=25,5, frente a 3(5/2)²=18,75. La amplitud común es identificable por el límite de la media de cuadrados A² y hace que el proceso no sea ergódico. La media sí es consistente en L². La autocovarianza a cero estimada desde una trayectoria converge a A², no a 5/2. La sumabilidad absoluta de autocovarianzas por sí sola no garantiza TCL ni estimación consistente de la varianza marginal. Este ejemplo no afirma que la ergodicidad más sumabilidad sea suficiente para un TCL general; tampoco demuestra lo contrario bajo esa combinación.

Si se busca un intervalo normal para la media, se requieren separadamente un TCL apropiado, un estimador consistente de Ω>0 y un argumento de Slutsky. Reservar las garantías generales bajo dependencia y el procedimiento concreto para C7.

## 11. Estimación de Ω a partir de una trayectoria [M,R]

C1, ecs. (2.140)–(2.142), establece consistencia a desfase fijo bajo las hipótesis pertinentes. Usar la convención de divisor común N y centrado muestral:

$$a_t=z_t-\bar z_N,\qquad \widehat\gamma_N(\ell)=N^{-1}\sum_{t=1}^{N-\ell}a_ta_{t+\ell}.$$

### 11.1. La suma ingenua de todos los desfases es exactamente cero

$$\widehat\gamma_N(0)+2\sum_{\ell=1}^{N-1}\widehat\gamma_N(\ell)=N^{-1}(\sum_ta_t)^2=0.$$

Es una identidad para este centrado y este divisor; no se generaliza sin prueba a otros estimadores. Aun con Ω>0, ese estimador vale cero en toda muestra. Demuestra por qué la consistencia puntual en ℓ no permite intercambiar límite y suma creciente.

### 11.2. Truncamiento y ventana de Bartlett

El truncamiento rectangular a b desfases puede dar valores negativos. Bartlett utiliza m=b+1, 0≤b<N:

$$\widehat\Omega_{N,b}=\widehat\gamma_N(0)+2\sum_{\ell=1}^b(1-\ell/(b+1))\widehat\gamma_N(\ell).$$

Extender a_t por cero fuera de 1,…,N y definir S_j=∑_{k=0}^{m−1}a_{j−k}. Expandir ∑_{j∈Z} S_j²: cada cuadrado aparece m veces, cada producto a_t a_{t+ℓ} aparece 2(m−ℓ) veces, para 1≤ℓ<m. Por tanto,

$$\widehat\Omega_{N,b}=\frac1{Nm}\sum_{j\in\mathbb Z}S_j^2\ge0.$$

La suma incluye las ventanas parciales de ambos extremos mediante extensión por cero. Esta representación finita demuestra no negatividad para la convención elegida. No es prueba de consistencia. Se relaciona con el estimador HAC de Newey–West, pero no desarrollar todavía HAC para regresiones o procesos vectoriales en general.

### 11.3. Error de ponderación y error estadístico

Para b_N→∞, b_N<N, w_{ℓ,b}=1−ℓ/(b+1), escribir Ω̂−Ω=A_N+B_N, donde

$$A_N=\widehat\gamma_N(0)-\gamma(0)+2\sum_{\ell=1}^{b_N}w_{\ell,b_N}(\widehat\gamma_N(\ell)-\gamma(\ell)),$$
$$B_N=2\sum_{\ell=1}^{b_N}(w_{\ell,b_N}-1)\gamma(\ell)-2\sum_{\ell>b_N}\gamma(\ell).$$

Con γ absolutamente sumable, B_N→0 por convergencia dominada. Para A_N se tiene la cota suficiente, no necesaria,

$$|A_N|\le(1+2b_N)\max_{0\le\ell\le b_N}|\widehat\gamma_N(\ell)-\gamma(\ell)|.$$

Hace falta controlar el error agregado. b_N→∞ y b_N/N→0 no bastan por sí solos para una afirmación general de consistencia. Se requieren condiciones específicas de momentos, dependencia, centrado y tasa del ancho de banda. Para b fijo, la consistencia a desfase fijo sí da convergencia al correspondiente objetivo poblacional ponderado, que en general difiere de Ω.

En el AR(1), con γ(0)=1 y autocovarianzas poblacionales conocidas, Ω_b=κ_{b+1}(ρ), por identidad de los pesos. Esto aísla el error de truncamiento y ponderación del error de muestreo. Para ρ positivo, Ω_b subestima Ω; para ρ negativo, la corrección de la fórmula cerrada tiene signo opuesto. No afirmar que el error de un estimador muestral es monótono con b. Selección práctica del ancho de banda queda pendiente de C7.

## 12. Aplicación y delimitación de la unidad

| Objeto | Observable Z_t | Requisito marginal para varianza finita |
|---|---|---|
| Sesgo medio del pronóstico | e_t | Segundo momento de e |
| MAE | \(\lvert e_t\rvert\) | Segundo momento de e |
| MSE | e_t² | Cuarto momento de e |
| Diferencia pareada de MSE | e_A²−e_B² | Segundo momento de la diferencia; cuartos momentos de ambos errores son suficientes |

Bajo las hipótesis correspondientes, SE(media)≈√(Ω̂/N). Para RMSE, que es raíz de una media y no media de raíces, esta fórmula no se aplica directamente: requeriría transformación apropiada, por ejemplo método delta con MSE poblacional positivo y TCL válido. Para comparar modelos, estudiar Ω_D, incluyendo covarianzas cruzadas. No se diseñó aún un protocolo operativo para la tesis.

## 13. Registro de afirmaciones y decisiones propuestas

| ID | Contenido | Estatus |
|---|---|---|
| U2-01 | Identidad finita de la media | M |
| U2-02 | κ_N y N_ef como equivalencia específica | R |
| U2-03 | AR(1) finito y límite con parámetro fijo | R,V |
| U2-04 | Alternancia, autocorrelación negativa y degeneración | M,R |
| U2-05 | Enlace exacto con optimismo del predictor constante | R |
| U2-06 | Separación registro/error/pérdida/diferencia | R |
| U2-07 | Momentos de pérdidas gaussianas centradas | R |
| U2-08 | Pérdidas gaussianas con sesgo | R |
| U2-09 | Errores multihorizonte y solapamiento | R |
| U2-10 | Covarianzas cruzadas de diferencias | R |
| U2-11 | Límite de varianza normalizada | R |
| U2-12 | Convención espectral y frecuencia cero | R |
| U2-13 | MA(1) diferenciado y Ω nula | R |
| U2-14 | Contraejemplo a normalidad a partir de segundo orden | R |
| U2-15 | Suma ingenua de autocovarianzas igual a cero | R |
| U2-16 | Bartlett como suma de cuadrados | R |
| U2-17 | Separación de errores y límites de consistencia | R,P |
| U2-18 | Inferencia normal y ancho de banda | P; C7 |

Prioridad propuesta para el cuerpo: definición específica de N_ef, AR(1) finito y límite, dependencia de las pérdidas, solapamiento multihorizonte, diferencias pareadas y advertencia sobre varianza de largo plazo. La interpretación espectral y Bartlett pueden quedar como puente breve a C7 o respaldo, según extensión y pertinencia. Los contraejemplos no necesitan aparecer todos en el cuerpo. No se ha aprobado esta selección editorial.

Figuras candidatas reproducibles: (1) tamaño efectivo finito frente al asintótico en AR(1), con autocorrelación positiva y negativa; (2) ACF de errores y pérdidas gaussianas con signo negativo; (3) esquema de innovaciones compartidas en horizontes solapados; (4) comparación de Ω_b poblacional con Ω en AR(1). Son diseños conceptuales derivados de fórmulas, no figuras experimentales. Si se autorizan, producir con Python, verificar valores y ejes, conservar código y revisión visual. No utilizar generación de imágenes para representaciones científicas.

## 14. Cotejo bibliográfico pendiente [P]

- Shumway y Stoffer, 3.ª ed., 2011: §1.6, p. 28 / PDF 41 (ya empleado en C1); localizar específicamente representación espectral y frecuencia cero en el ejemplar local.
- Wilks, 2.ª ed., 2006: §8.3.5, pp. 363–364 / PDF 382–383 (localizadores candidatos del plan); verificar definición, aproximación y condiciones de tamaño efectivo. No confundir con la edición 2019.
- Brockwell y Davis: seleccionar en ejemplares locales las secciones pertinentes a procesos lineales, predicción multihorizonte y varianza de medias. Edición y localizadores concretos por verificar.
- Momentos gaussianos de cuarto orden: localizar una fuente rectora apropiada si se atribuye la identidad de Isserlis; la demostración bivariada de este documento es autocontenida.
- Newey y West (1987): cotejo del estimador ponderado, no negatividad y condiciones de consistencia; verificar disponibilidad en biblioteca antes de proponer incorporación.
- Diebold y Mariano (1995): diferencias de pérdida y varianza de largo plazo, principalmente C7; no atribuir resultados de contraste no verificados.

No es necesario buscar muchas fuentes si una fuente rectora basta. Las derivaciones propias pueden quedar explícitamente identificadas y las afirmaciones atribuidas requieren localizador verificable. La revisión independiente se puede diferir y registrar sin bloquear el estudio de U3. No constituye aprobación científica final ni autorización de redacción.

## 15. Continuación

Preservar este documento fuera del manuscrito. Sugerencia de destino: IA/C3/CHATGPT/unidad02/CONSOLIDACION_CIENTIFICA_C3_UNIDAD_02.md, para distinguir autoría de la investigación Antigravity. La ubicación es propuesta, no modificación realizada. Antes de consolidar verificar el estado Git y revisar los archivos. Mantener las fuentes originales y las adendas sin sobrescribir.

U3: referencias estadísticas bajo una tarea común. Recuperar los apartados correspondientes del plan C3, y la estructura de información de C2. Estudiar primero persistencia con último registro admisible, referencia estacional homóloga y referencia afín; considerar climatología por fase y alisamiento solo si aportan una comparación científicamente distinta. Precisar los relojes, el objetivo, horizonte, versión, disponibilidad y pérdida comunes. No afirmar que una referencia es fuerte o débil sin evidencia experimental. U4 conservará el puente de caja atmosférica, transición discreta y observación parcial.
