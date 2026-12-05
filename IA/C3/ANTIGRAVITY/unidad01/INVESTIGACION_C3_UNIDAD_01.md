# C3 · Unidad 1 — Riesgo de entrenamiento, riesgo de predicción y descomposición sesgo–varianza

**Investigación independiente (Antigravity) · 4 de diciembre de 2026**  
**Plan de referencia:** [PLANIFICACION_PRELIMINAR_C3.md](file:///home/dbaez/investigacion_tesis/IA/C3/CODEX/PLANIFICACION_PRELIMINAR_C3.md), §6 punto 1.  
**Estado:** borrador de investigación para revisión del autor. No es texto de manuscrito. `tesis_maestria` no se modificó.

## 0. Alcance y convenciones

- **Fuente consultada íntegramente en este rango:** Hastie, Tibshirani y Friedman (2009), *The Elements of Statistical Learning*, 2.ª ed., Springer, §§7.1–7.4, pp. impresas 219–228 / PDF 238–247 (ejemplar `Hastie2009.pdf`, copia con marcas de imprenta). Se leyó la capa de texto de las diez páginas y se contrastaron visualmente las pp. 223–224 (PDF 242–243), donde están (7.9)–(7.14).
- **No consultado:** la continuación de §7.4 (pp. 229 ss., definición formal de optimismo y sus fórmulas), §7.12 y el Capítulo 2 de Hastie. La p. 228 termina en la definición de optimismo, cortada en el límite del rango. Toda afirmación sobre optimismo más allá de lo visible en p. 228 se marca como reconstrucción propia.
- **Ecuaciones reutilizadas (no se rederivan).** Numeración deducida del orden de `\label` en los capítulos consolidados y concordante con el [informe de C2](file:///home/dbaez/tesis_maestria/notas/informe_incorporacion_c2.md):
  - **(2.133)** descomposición pitagórica del error cuadrático para $V\in L^2(\mathcal G)$: [02_procesos_estocasticos.tex, l. 170–178](file:///home/dbaez/tesis_maestria/capitulos/02_procesos_estocasticos.tex#L170-L178).
  - **(2.135)** brecha de la clase afín, $R(p^\star_{\rm af})-R(m_{\mathbf X})=\mathbb E[(m_{\mathbf X}-p^\star_{\rm af})^2]$: [l. 197–203](file:///home/dbaez/tesis_maestria/capitulos/02_procesos_estocasticos.tex#L197-L203). (2.134) son las ecuaciones normales.
  - **(2.155)** $r_n(\omega,a)=\int L\,\mathrm dQ_n$ y $R(\delta)=\mathbb E[r_n(\omega,\delta(\omega))]$: [02_fundamentos_probabilisticos_pronostico.tex, l. 164–173](file:///home/dbaez/tesis_maestria/capitulos/02_fundamentos_probabilisticos_pronostico.tex#L164-L173).
  - **(2.156)** $r_{n,2}=v_n+(a-m_n)^2$ y $R_2(\delta)=R_2(m_n)+\mathbb E[(\delta-m_n)^2]$: [l. 178–186](file:///home/dbaez/tesis_maestria/capitulos/02_fundamentos_probabilisticos_pronostico.tex#L178-L186).
- **Notación.** $\mathcal T$ es la muestra de entrenamiento (variable aleatoria), $\hat f_{\mathcal T}(x)=F(\mathcal T,x)$ con $F$ conjuntamente medible, $(X',Y')$ el par de evaluación, $P$ su ley, $m(x)=\mathbb E[Y'\mid X'=x]$, $v(x)=\operatorname{Var}(Y'\mid X'=x)$. Los símbolos $\mathrm{err},\mathrm{Err}_{\mathcal T},\mathrm{Err},\mathrm{Err}(x_0),\mathrm{Err}_{\rm in}$ son los de Hastie.
- **Etiquetas de estatus:** **[H]** contenido explícito de Hastie con localizador; **[R]** reconstrucción propia a partir de [H], (2.133)–(2.156) y análisis estándar; **[I]** inferencia propia sin respaldo textual en el rango; **[V]** comprobada numéricamente en [verificacion_unidad01.py](file:///home/dbaez/investigacion_tesis/IA/C3/ANTIGRAVITY/unidad01/verificacion_unidad01.py) (salida en [salida_verificacion_unidad01.txt](file:///home/dbaez/investigacion_tesis/IA/C3/ANTIGRAVITY/unidad01/salida_verificacion_unidad01.txt)).

## 1. Localizadores exactos

| Contenido | Impresa / PDF | Referencia |
|---|---|---|
| Rendimiento de generalización = capacidad predictiva en datos de prueba independientes; pérdidas (7.1) | 219 / 238 | §7.1–7.2 |
| $\mathrm{Err}_{\mathcal T}$ (7.2), $\mathrm{Err}$ (7.3); Fig. 7.1 | 220 / 239 | §7.2 |
| Error de entrenamiento (7.4); pérdidas 0–1 y devianza (7.5)–(7.8) | 221–222 / 240–241 | §7.2 |
| Selección frente a evaluación de modelos; partición entrenamiento/validación/prueba | 222 / 241 | §7.2 |
| Descomposición sesgo–varianza puntual (7.9) | 223 / 242 | §7.3 |
| $k$ vecinos (7.10), diseño fijo | 223 / 242 | §7.3 |
| Mínimos cuadrados (7.11), $\mathbf h(x_0)$, error dentro de muestra (7.12); ridge | 223–224 / 242–243 | §7.3 |
| Mejor aproximación lineal $\beta_*$ (7.13); sesgo de modelo y de estimación (7.14) | 224 / 243 | §7.3 |
| Fig. 7.2 (esquema); contracción como sesgo de estimación frente a varianza | 225–226 / 244–245 | §7.3 |
| Ejemplo 7.3.1; Fig. 7.3; pérdida 0–1 rompe la aditividad | 226–228 / 245–247 | §7.3.1 |
| $\mathrm{Err}_{\mathcal T}$ (7.15), $\mathrm{Err}$ (7.16), $\mathrm{err}$ (7.17), error extramuestral y $\mathrm{Err}_{\rm in}$ (7.18); nota 1 | 228 / 247 | §7.4 |

## 2. Niveles de riesgo: qué se promedia y bajo qué ley

### 2.1 Definiciones de Hastie [H]

1. **Error de entrenamiento** (7.4)/(7.17), p. 221 y 228: $\mathrm{err}=N^{-1}\sum_i L(y_i,\hat f(x_i))$. Es función de $\mathcal T$ y se evalúa en los mismos puntos con que se ajustó.
2. **Error de generalización condicionado a la muestra** (7.2)/(7.15), pp. 220 y 228: $\mathrm{Err}_{\mathcal T}=\mathbb E_{X',Y'}[L(Y',\hat f(X'))\mid\mathcal T]$. «Both $X$ and $Y$ are drawn randomly from their joint distribution (population)»; «the training set $\mathcal T$ is fixed». El texto previo habla de «independent test data» (p. 219) y «independent test sample» (p. 220).
3. **Error de predicción esperado** (7.3)/(7.16): $\mathrm{Err}=\mathbb E[\mathrm{Err}_{\mathcal T}]$. «This expectation averages over everything that is random, including the randomness in the training set» (p. 220).
4. **Error puntual** (7.9), p. 223: $\mathrm{Err}(x_0)=\mathbb E[(Y-\hat f(x_0))^2\mid X=x_0]$. Sus términos $\mathbb E\hat f(x_0)$ y $\operatorname{Var}\hat f(x_0)$ se calculan sobre $\mathcal T$.
5. **Error dentro de muestra** (7.18), p. 228: $\mathrm{Err}_{\rm in}=N^{-1}\sum_i\mathbb E_{Y'}[L(Y_i',\hat f(x_i))\mid\mathcal T]$, con $N$ respuestas nuevas en los $x_i$ de entrenamiento. Hastie distingue **error extramuestral** ($\mathrm{Err}_{\mathcal T}$) y **dentro de muestra**.
6. **Objetivo declarado:** «Estimation of $\mathrm{Err}_{\mathcal T}$ will be our goal, although we will see that $\mathrm{Err}$ is more amenable to statistical analysis» (p. 220); «it does not seem possible to estimate conditional error effectively, given only the information in the same training set» (pp. 220–221, remite a §7.12, no consultado).

### 2.2 Hipótesis que Hastie no enuncia en este rango [I]

En §§7.2–7.4 **no figura** que los pares de $\mathcal T$ sean i.i.d., ni que $(X',Y')$ sea independiente de $\mathcal T$ salvo por el adjetivo «independent» y por la lectura del texto (el condicionamiento $\mid\mathcal T$ con $(X',Y')$ extraído de $F$ solo tiene el significado de (7.2) si la ley de $(X',Y')$ dado $\mathcal T$ es $F$). El diseño fijo se declara solo para (7.10) y (7.12) («we assume for simplicity that training inputs $x_i$ are fixed», p. 223). La nota 1 de la p. 228 reconoce que esta sección «en la primera edición no era suficientemente clara» sobre qué es fijo y qué aleatorio.

### 2.3 Reconstrucción en el lenguaje de C2 [R]

**Hipótesis (H0).** $\mathcal T\perp(X',Y')$ y $(X',Y')\sim P$. Con información de emisión $\mathcal G=\sigma(\mathcal T,X')$, el núcleo de $Y'$ dado $\mathcal G$ es $P(\cdot\mid X')$ por independencia. Entonces:

- $r(\omega,a)=\int L(a,y)\,P(\mathrm dy\mid X'(\omega))$ es el riesgo condicionado de (2.155), y la regla $\delta=\hat f_{\mathcal T}(X')$ es $\mathcal G$-medible.
- **$\mathrm{Err}=R(\delta)$ de (2.155)**, por la torre.
- **$\mathrm{Err}_{\mathcal T}=\mathbb E[r(\omega,\delta)\mid\sigma(\mathcal T)]=\int L(y,F(\mathcal T,x))\,P(\mathrm dx,\mathrm dy)$**, por el lema de congelación bajo $\mathcal T\perp(X',Y')$.
- $\mathrm{Err}(x_0)=\mathbb E_{\mathcal T}\,\mathbb E[L(Y',F(\mathcal T,x_0))\mid X'=x_0]$.

Así, el nivel de Hastie $\mathrm{Err}_{\mathcal T}$ **no coincide** con los dos niveles de C2: es una esperanza condicional intermedia, entre el riesgo condicionado $r_n$ (condicionado a muestra **y** a la covariable de origen) y el riesgo poblacional $R$ (nada condicionado). Jerarquía:

$$r_n(\omega,\delta)\;\xrightarrow{\ \mathbb E[\cdot\mid\sigma(\mathcal T)]\ }\;\mathrm{Err}_{\mathcal T}\;\xrightarrow{\ \mathbb E\ }\;\mathrm{Err}=R(\delta).$$

Fuera de (H0), $\mathrm{Err}_{\mathcal T}$ definida como $\int L\,\mathrm dP$ y $\mathbb E[\,r\mid\mathcal T]$ dejan de ser iguales (§6).

**Niveles poblacionales de referencia (de C1/C2), con pérdida cuadrática:**

| Nivel | Objeto | Definición | Ecuación |
|---|---|---|---|
| 0 | Riesgo de Bayes | $R^\star=\mathbb E[v(X')]$ | (2.133), (2.156) con $a=m_n$ |
| 1 | Ínfimo en la clase $\mathcal F$ | $R_{\mathcal F}^\star=\inf_{g\in\mathcal F}R(g)$ | (2.135) si $\mathcal F=\mathcal A_X$ |
| 2 | Regla ajustada, muestra fija | $\mathrm{Err}_{\mathcal T}=R(\hat f_{\mathcal T})$ | (2.155) con $\delta$ congelada |
| 3 | Regla ajustada, promedio | $\mathrm{Err}=\mathbb E\,R(\hat f_{\mathcal T})$ | (2.155) |
| — | Estimador de 2 o 3 | $\mathrm{err}$, validación cruzada, etc. | fuera de esta unidad |

Para toda regla $\hat f_{\mathcal T}\in\mathcal F$ se tiene $R^\star\le R^\star_{\mathcal F}\le\mathrm{Err}_{\mathcal T}$ casi seguramente. Esta cadena de desigualdades **no está** en Hastie; es la forma en que (2.133) y (2.135) se encadenan con los niveles de la regla ajustada.

## 3. Descomposición sesgo–varianza

### 3.1 Descomposición puntual (7.9) [H], demostración [R]

**Enunciado.** Con $Y'=f(x_0)+\varepsilon'$ en $X'=x_0$, $\mathbb E[\varepsilon'\mid x_0]=0$, $\operatorname{Var}(\varepsilon'\mid x_0)=\sigma_\varepsilon^2$, y pérdida cuadrática:
$$\mathrm{Err}(x_0)=\sigma_\varepsilon^2+[\mathbb E\hat f(x_0)-f(x_0)]^2+\operatorname{Var}\hat f(x_0).$$

**Demostración.** Por (H0), $\mathcal T\perp Y'\mid X'=x_0$. Para $\mathcal T=t$ fijo, (2.156) da $\mathbb E[(Y'-F(t,x_0))^2\mid x_0]=v(x_0)+(F(t,x_0)-m(x_0))^2$. Integrando en $t$ (Tonelli) y usando $\mathbb E[(U-c)^2]=\operatorname{Var}U+(\mathbb EU-c)^2$ para $U=F(\mathcal T,x_0)\in L^2$ (caso $\mathcal G$ trivial de (2.133)), se obtiene la fórmula con $v(x_0)=\sigma_\varepsilon^2$ y $m(x_0)=f(x_0)$. ∎

**Hipótesis efectivamente usadas** (las de Hastie son implícitas):

1. Pérdida cuadrática.
2. $f(x_0)=\mathbb E[Y'\mid x_0]$, es decir, $\mathbb E[\varepsilon'\mid X'=x_0]=0$. Si solo se supone $\mathbb E\varepsilon=0$ sin condicionar a $X$, $f$ **no** es la media condicional y el término «sesgo» mide otra cosa.
3. $Y'\perp\mathcal T\mid X'=x_0$ (la observación de evaluación es nueva).
4. $\hat f(x_0)\in L^2$.
5. **No se requiere** que los pares de $\mathcal T$ sean i.i.d., ni homocedasticidad: $\sigma_\varepsilon^2$ puede ser $v(x_0)$. La homocedasticidad se usa después, para promediar $\sigma_\varepsilon^2$ y para (7.11).
6. **No se requiere diseño fijo**: $\mathbb E$ y $\operatorname{Var}$ pueden tomarse sobre $\mathcal T$ completa (diseño aleatorio) o sobre las respuestas con diseño fijo (§3.3). Los tres términos cambian de valor entre ambos regímenes; su suma, no (§3.3).

### 3.2 Forma integrada y relación con $\mathrm{Err}_{\mathcal T}$ [R]

Con $\mathcal T$ congelada, (2.133) para $\mathcal G=\sigma(X')$ y $V=F(\mathcal T,X')\in L^2$ da
$$\mathrm{Err}_{\mathcal T}=R^\star+\|m-\hat f_{\mathcal T}\|_{L^2(P_X)}^2 .$$
Promediando, y con $\bar f(x)=\mathbb E\hat f_{\mathcal T}(x)$,
$$\mathrm{Err}=R^\star+\underbrace{\|m-\bar f\|^2_{L^2(P_X)}}_{\text{sesgo}^2\text{ promedio}}+\underbrace{\mathbb E\|\hat f_{\mathcal T}-\bar f\|^2_{L^2(P_X)}}_{\text{varianza promedio}} .$$
Es la integral en $P_X$ de (7.9). **La descomposición es de $\mathrm{Err}$, no de $\mathrm{Err}_{\mathcal T}$.** Para una muestra concreta, $\mathrm{Err}_{\mathcal T}-R^\star=\|m-\hat f_{\mathcal T}\|^2$ no tiene sesgo ni varianza: es una distancia aleatoria. Lo que fluctúa de una muestra a otra es esa distancia.

### 3.3 Diseño fijo y aleatorio [R]

Sea $\mu_{\mathbf X}(x_0)=\mathbb E[\hat f(x_0)\mid\text{diseño}]$. La ley de la varianza total da, con $m(x_0)=f(x_0)$:

- $\mathrm{Err}_{\rm rand}(x_0)=\mathbb E_{\rm dis}[\mathrm{Err}_{\rm fijo}(x_0;\text{dis})]$ (torre).
- $\operatorname{Var}_{\rm rand}=\mathbb E[\operatorname{Var}(\hat f\mid\text{dis})]+\operatorname{Var}(\mu_{\mathbf X})$.
- $\mathrm{Sesgo}^2_{\rm rand}=(f-\mathbb E\mu_{\mathbf X})^2\le\mathbb E[(f-\mu_{\mathbf X})^2]=\mathbb E[\mathrm{Sesgo}^2_{\rm fijo}]$.

El sesgo de diseño fijo promediado es mayor o igual que el de diseño aleatorio, y la diferencia $\operatorname{Var}(\mu_{\mathbf X})$ pasa a la varianza. **Solo la suma es invariante.** Por tanto, una descomposición no debe compararse entre estudios sin declarar el régimen de diseño.

### 3.4 Mínimos cuadrados, $k$ vecinos y ridge

**$k$ vecinos (7.10) [H], diseño fijo.** $\hat f_k(x_0)=k^{-1}\sum_\ell y_{(\ell)}$; con errores no correlacionados de varianza $\sigma_\varepsilon^2$, $\operatorname{Var}=\sigma_\varepsilon^2/k$ y $\mathrm{Err}(x_0)=\sigma^2_\varepsilon+[f(x_0)-k^{-1}\sum_\ell f(x_{(\ell)})]^2+\sigma_\varepsilon^2/k$. Comprobado visualmente en p. 223.

**Mínimos cuadrados (7.11) [H].** $\hat f_p(x_0)=\mathbf h(x_0)^{\mathsf T}\mathbf y$, $\mathbf h(x_0)=\mathbf X(\mathbf X^{\mathsf T}\mathbf X)^{-1}x_0$. La fórmula $\operatorname{Var}\hat f_p(x_0)=\|\mathbf h(x_0)\|^2\sigma_\varepsilon^2$ exige:

- diseño fijo (o condicional a él);
- $\operatorname{Cov}(\mathbf y)=\sigma_\varepsilon^2I_N$, es decir, errores **no correlacionados y homocedásticos**.

Con $\operatorname{Cov}(\mathbf y\mid\mathbf X)=\Sigma_\varepsilon$ la varianza es $\mathbf h^{\mathsf T}\Sigma_\varepsilon\mathbf h$. Hastie no lo menciona porque su marco es i.i.d.; para registros temporales es la primera hipótesis que falla [R].

**Promedio (7.12) [H], identidad [R][V].** $\sum_i\|\mathbf h(x_i)\|^2=\operatorname{tr}[(\mathbf X^{\mathsf T}\mathbf X)^{-1}\mathbf X^{\mathsf T}\mathbf X]=p$, de donde el promedio $p/N$ (V1: suma $=3.0$ con $p=3$). El resultado es de diseño fijo y evalúa **en los puntos de entrenamiento**.

**Diseño aleatorio.** Con $X$ gaussiano $N(0,I_p)$, modelo bien especificado y $N>p+1$, la varianza de predicción en un punto nuevo es $\sigma^2x_0^{\mathsf T}\mathbb E[(\mathbf X^{\mathsf T}\mathbf X)^{-1}]x_0$. Como $\mathbb E[W^{-1}]=\Sigma^{-1}/(N-p-1)$ para $W\sim\mathrm{Wishart}_p(N,\Sigma)$ (resultado estándar, no tomado de Hastie, **[I]**), resulta
$$\mathrm{Err}=\sigma^2\Bigl(1+\frac{p}{N-p-1}\Bigr)\quad\text{frente a}\quad\sigma^2\Bigl(1+\frac pN\Bigr)\ \text{en los puntos de entrenamiento}.$$
**[V]** V3: $\mathrm{Err}$ simulado 1,3704 frente a 1,375 teórico ($N=12$, $p=3$); $\mathbb E[(\mathbf X^{\mathsf T}\mathbf X)^{-1}]$ diagonal 0,125 $=1/8$. La complejidad se paga más en un punto nuevo que en los de entrenamiento: la brecha extramuestra–dentro de muestra existe aun sin sesgo de modelo.

**Ridge [H].** La forma (7.11) se conserva con pesos $\mathbf h(x_0)=\mathbf X(\mathbf X^{\mathsf T}\mathbf X+\alpha I)^{-1}x_0$ y sesgo distinto (p. 224). Es lineal en $\mathbf y$, por lo que valen las mismas hipótesis sobre $\operatorname{Cov}(\mathbf y)$.

### 3.5 Sesgo de modelo y de estimación, (7.13)–(7.14)

**Enunciado de Hastie [H], p. 224.** $\beta_*=\arg\min_\beta\mathbb E(f(X)-X^{\mathsf T}\beta)^2$ («expectation taken with respect to the distribution of the input variables $X$»), y
$$\mathbb E_{x_0}[f(x_0)-\mathbb E\hat f_\alpha(x_0)]^2=\mathbb E_{x_0}[f(x_0)-x_0^{\mathsf T}\beta_*]^2+\mathbb E_{x_0}[x_0^{\mathsf T}\beta_*-\mathbb Ex_0^{\mathsf T}\hat\beta_\alpha]^2 .$$

**Por qué el término cruzado se anula [R].** Hastie no lo justifica. Las ecuaciones normales poblacionales dicen que $f(X)-X^{\mathsf T}\beta_*\perp\{X^{\mathsf T}b\}$ en $L^2(P_X)$, y $x_0^{\mathsf T}(\beta_*-\mathbb E\hat\beta_\alpha)$ es lineal en $x_0$. Es el teorema de Pitágoras de (2.133)–(2.135) aplicado al subespacio de funciones lineales, que es cerrado por dimensión finita. Con $\mathcal F=\mathcal A_X$ y $f=m_{\mathbf X}$:
$$\mathbb E_{x_0}[f(x_0)-x_0^{\mathsf T}\beta_*]^2=R(p^\star_{\rm af})-R(m_{\mathbf X})\quad\text{[(2.135)]}.$$
**El «sesgo de modelo al cuadrado» de Hastie es exactamente la brecha afín (2.135).** Esto fija el nivel 1 de la jerarquía y alimenta la descomposición de cuatro términos:
$$\boxed{\mathrm{Err}=\underbrace{R^\star}_{(2.133)}+\underbrace{R^\star_{\mathcal A}-R^\star}_{(2.135)\ \text{sesgo de modelo}^2}+\underbrace{\|\Pi_{\mathcal A}m-\bar f\|^2}_{\text{sesgo de estimación}^2}+\underbrace{\mathbb E\|\hat f_{\mathcal T}-\bar f\|^2}_{\text{varianza}}}$$

**Condiciones de validez [R].** La partición en modelo y estimación necesita que $\mathcal F$ sea un subespacio lineal cerrado de $L^2(P_X)$ **y** que el promedio $\bar f=\mathbb E\hat f_{\mathcal T}$ pertenezca a $\mathcal F$ (finito-dimensional, el promedio de coeficientes existe). Si $\mathcal F$ no es lineal o convexo-cerrado, el término cruzado no se anula en general y las contribuciones «modelo» y «estimación» no se suman. Con $\Sigma_X$ singular (C1, D1), $\beta_*$ no es único pero $\Pi_{\mathcal A}m$ sí; la descomposición no depende de la elección.

**Precisión importante: «el sesgo de estimación de OLS es nulo» (p. 224) [R][V].**

- *Diseño fijo*, con $\beta_*$ entendido como la proyección **empírica** (la expectativa de (7.13) tomada sobre los $x_i$ de entrenamiento): $\mathbb E\hat\beta=(\mathbf X^{\mathsf T}\mathbf X)^{-1}\mathbf X^{\mathsf T}\mathbf f$, que es exactamente esa proyección, y el sesgo de estimación es cero. [V] V2: diferencia máxima 0,0008.
- *Diseño aleatorio con $f$ no lineal*, con $\beta_*$ de la ley poblacional: $\mathbb E\hat\beta\ne\beta_*$ en general. Contraejemplo: $X\sim U(0,1)$, $f(x)=x^2$, ajuste sin intercepto. Entonces $\beta_*=\mathbb E[X^3]/\mathbb E[X^2]=3/4$, pero para $N=1$, $\hat\beta=y/x=x$ y $\mathbb E\hat\beta=1/2$. [V] V4: $\mathbb E\hat\beta=0{,}4996,\ 0{,}6259,\ 0{,}7109,\ 0{,}742$ para $N=1,2,5,20$. El sesgo desaparece como $O(1/N)$.
- *Modelo lineal bien especificado*: $\mathbb E[\hat\beta\mid\mathbf X]=\beta$ en ambos regímenes, y el sesgo es cero.

El enunciado de Hastie vale tal cual en el segundo caso y en el tercero, pero no en el segundo cuando $\beta_*$ es el de (7.13). El texto no distingue.

## 4. Error de entrenamiento y optimismo

**Lo explícito [H], pp. 221 y 228.** El error de entrenamiento decrece con la complejidad, «typically dropping to zero», y es «overly optimistic» frente a $\mathrm{Err}_{\mathcal T}$ porque «the same data is being used to fit the method and assess its error» (p. 228).

**Precisión [R][V].** «Será menor que $\mathrm{Err}_{\mathcal T}$» solo es cierto en esperanza. Para la clase de constantes y $Y\sim N(0,1)$, con la muestra $(-3,3)$: $\mathrm{err}=9$ y $\mathrm{Err}_{\mathcal T}=1+\bar y^2=1$. [V] V5: $P(\mathrm{err}>\mathrm{Err}_{\mathcal T})\approx0{,}104$ para $N=2$.

**Teorema [R]** ($\mathbb E[\mathrm{err}]\le R^\star_{\mathcal F}\le\mathrm{Err}$ para mínimos empíricos).

*Hipótesis.* $\hat f_{\mathcal T}$ minimiza el riesgo empírico sobre $\mathcal F$; existe $f^\star\in\mathcal F$ con $R(f^\star)=R^\star_{\mathcal F}<\infty$ (o se razona con $\varepsilon$-minimizadores); $L\ge0$; **cada par de $\mathcal T$ tiene marginal $P$**.

*Demostración.* $\mathrm{err}(\hat f_{\mathcal T})\le N^{-1}\sum_iL(y_i,f^\star(x_i))$; tomando esperanzas y usando marginales idénticas, $\mathbb E\,\mathrm{err}\le R(f^\star)$. Además $\mathrm{Err}_{\mathcal T}=R(\hat f_{\mathcal T})\ge R^\star_{\mathcal F}$ porque $\hat f_{\mathcal T}\in\mathcal F$. ∎

**Alcance.** No se usa independencia entre los pares de $\mathcal T$, ni independencia entre $\mathcal T$ y el par de evaluación para la primera desigualdad. Se necesitan marginales idénticas y mínimos empíricos exactos. En ajuste penalizado (ridge) el minimizador es del objetivo penalizado, no del riesgo empírico, y el teorema **no** se aplica tal cual.

**Diseño fijo, mínimos cuadrados [R][V] (anticipa p. 229 sin haberla leído).** Con $\mathbb E\mathbf y=\mathbf f$, $\mathbf H$ proyector de rango $p$:
$$\mathbb E[\mathrm{err}]=\sigma^2\Bigl(1-\frac pN\Bigr)+\frac{\|(I-\mathbf H)\mathbf f\|^2}{N},\qquad \mathrm{Err}_{\rm in}=\sigma^2\Bigl(1+\frac pN\Bigr)+\frac{\|(I-\mathbf H)\mathbf f\|^2}{N},$$
luego $\mathrm{Err}_{\rm in}-\mathbb E[\mathrm{err}]=2\sigma^2p/N$ ([V] V2: $0{,}4996$ frente a $0{,}5$). Esta identidad es de diseño fijo e **intramuestra**; en la p. 228 la definición de optimismo queda cortada, por lo que no se contrasta aquí con (7.19)–(7.24) de Hastie.

## 5. Complejidad y generalización

### 5.1 Lo que se establece rigurosamente [R]

1. **Error de entrenamiento no creciente en clases anidadas.** Si $\mathcal F_1\subset\mathcal F_2$ y los ajustes son mínimos empíricos exactos, $\mathrm{err}(\hat f^{(2)})\le\mathrm{err}(\hat f^{(1)})$ para toda muestra. «Cae a cero» solo si $\mathcal F_k$ interpola los datos, lo que depende de la clase y de los datos.
2. **El ínfimo de la clase no crece:** $R^\star_{\mathcal F_2}\le R^\star_{\mathcal F_1}$, de modo que el sesgo de modelo $R^\star_{\mathcal F}-R^\star$ no crece con la complejidad (anidada).
3. **Mínimos cuadrados, diseño fijo:** la varianza media dentro de muestra vale $\sigma^2p/N$ (7.12), estrictamente creciente en $p$. En diseño aleatorio gaussiano, $\sigma^2p/(N-p-1)$ (§3.4), también creciente.
4. **Criterio marginal.** Con columnas ortogonales ($\mathbf X^{\mathsf T}\mathbf X=NI$) en diseño fijo, añadir la columna $j$ cambia $\mathrm{Err}_{\rm in}$ en $\sigma^2/N-\beta_j^2$. Se incluye si y solo si $\beta_j^2>\sigma^2/N$. [V] V6: los seis incrementos coinciden con la fórmula; el mínimo está en $q=5$ con umbral $0{,}025$. Es la forma precisa de la frase de Hastie «if the decrease in variance exceeds the increase in (squared) bias, then this is worthwhile» (p. 226, que en realidad se refiere a la contracción).
5. **Forma en U no garantizada.** Si $f$ pertenece a la clase más pequeña, el sesgo de modelo es cero y $\mathrm{Err}_{\rm in}(p)$ **solo crece**: el mínimo está en el modelo mínimo. El «intermediate model complexity that gives minimum expected test error» (p. 221) es condicional a que el sesgo de modelo baje más rápido que lo que sube la varianza en algún tramo.

### 5.2 Lo que Hastie afirma sin demostración en este rango [H]

La Fig. 7.1 (simulación con lasso, 100 muestras de tamaño 50) y la Fig. 7.3 (80 observaciones, 20 predictores) ilustran el comportamiento típico. **Son ilustraciones simuladas, no resultados generales**; sus detalles de generación remiten a §3.4.2, no consultada. No sustentan por sí solas una afirmación sobre PM₂,₅.

### 5.3 La descomposición es específica de la pérdida cuadrática [H][R]

Pp. 226–228 y Fig. 7.3: con pérdida 0–1, «prediction error is no longer the sum of squared bias and variance» y las mejores elecciones de parámetros de ajuste pueden diferir. Ejemplo de Hastie: probabilidad verdadera de clase 1 igual a 0,9 y media estimada 0,6; el sesgo cuadrático es $0{,}09$ pero el error de decisión es cero. Para las puntuaciones de C2 (pinball, Brier por la vía (2.164), CRPS) **no se afirma aquí una descomposición aditiva del mismo tipo**. Para Brier y CRPS, C2 da riesgo y exceso respecto a una ley de referencia; lo que corresponde a este bloque es la descomposición cuadrática de la media puntual, no la de puntuaciones probabilísticas.

## 6. Ley de evaluación y dependencia temporal

Hastie asume (H0). En registros temporales, con origen $n$ y entrenamiento sobre la historia hasta $u_n$:

1. **$\mathcal T\perp(X',Y')$ falla.** Orígenes consecutivos comparten registros y el objetivo $Y_{n,h}$ se correlaciona con la historia. $\mathrm{Err}_{\mathcal T}:=\int L\,\mathrm dP$ (ley marginal estacionaria, copia independiente) deja de coincidir con $\mathbb E[r_n\mid\mathcal T]$ (esperanza condicional bajo la ley conjunta real).
2. **Tres leyes de evaluación distintas:**
   - **(a)** copia independiente del par estacionario (la de Hastie);
   - **(b)** riesgo condicionado a la información al corte $\mathcal G_n$, que incluye la historia (la de C2, (2.155));
   - **(c)** promedio sobre orígenes futuros con la regla congelada. Su identificación con (a) por ergodicidad (C1, (2.137)–(2.139)) **no está establecida**: la regla depende de la misma trayectoria y se necesita un teorema ergódico uniforme sobre la clase. Se deja como condición abierta.
3. **Ejemplo analítico [R].** Estimar una constante con $\hat f=\bar y$ sobre $N$ datos AR(1) estacionarios, varianza $\sigma_y^2$, autocorrelación $\rho$. Sea $\kappa_N=1+2\sum_{k=1}^{N-1}(1-k/N)\rho^k$, de modo que $\operatorname{Var}\bar y=\sigma_y^2\kappa_N/N$ (es la expresión de varianza de la media de C1, reutilizada). Entonces
   $$\mathrm{Err}_{\rm ind}=\sigma_y^2\Bigl(1+\frac{\kappa_N}{N}\Bigr),\qquad \mathrm{Err}_{\rm sig}=\mathbb E[(y_{N+1}-\bar y)^2]=\sigma_y^2\Bigl(1+\frac{\kappa_N}{N}-\frac2N\sum_{k=1}^N\rho^k\Bigr).$$
   Con $N=1$ da $2\sigma_y^2$ y $2\sigma_y^2(1-\rho)$; comprobado a mano para $N=2$. Con $\rho>0$ el error del siguiente origen es **menor** que el de la copia independiente en $2\sigma_y^2\rho(1-\rho^N)/[N(1-\rho)]$. Por tanto, el nivel de Hastie sobreestima el error de pronóstico a un paso si hay persistencia, y la diferencia **no desaparece** al ajustar la complejidad. Es un ejemplo mínimo; no es resultado de Hastie.
4. **Varianza de $\hat f$:** $\mathbf h^{\mathsf T}\Sigma_\varepsilon\mathbf h$ en lugar de $\|\mathbf h\|^2\sigma^2$ (§3.4). La identidad $p/N$ de (7.12) **no** se traslada a errores dependientes.
5. **Reajuste por origen:** $\hat f_{\mathcal T_n}$ cambia con $n$, de modo que la secuencia de pérdidas $L(Y_n,\hat f_{\mathcal T_n}(X_n))$ no es estacionaria ni ergódica por herencia de la serie original (plan, §3, fila C1 (2.137)–(2.143)). Su media requiere verificación propia.

## 7. Discrepancias y precisiones respecto de Hastie

| N.º | Localizador | Observación | Gravedad |
|---|---|---|---|
| H-1 | pp. 219–228 | Independencia entre $\mathcal T$ y $(X',Y')$ y carácter i.i.d. de $\mathcal T$ no se enuncian como hipótesis. Hay que explicitarlas antes de trasladar los niveles de riesgo. | Mayor para uso temporal |
| H-2 | (7.9), p. 223 | $\varepsilon$ con $\mathbb E\varepsilon=0$ sin condicionar a $X$ no basta para que $f$ sea la media condicional; se necesita $\mathbb E[\varepsilon\mid X]=0$. | Menor |
| H-3 | (7.11), p. 224 | $\operatorname{Var}\hat f_p=\|\mathbf h\|^2\sigma_\varepsilon^2$ requiere errores no correlacionados y diseño fijo, no solo «varianza $\sigma_\varepsilon^2$». | Mayor para uso temporal |
| H-4 | (7.12), p. 224 | El promedio $p/N$ es de diseño fijo y en puntos de entrenamiento. En diseño aleatorio gaussiano el error en un punto nuevo es $\sigma^2(1+p/(N-p-1))$. | Media |
| H-5 | p. 224 | «El sesgo de estimación de OLS es cero» vale para diseño fijo con $\beta_*$ empírico o con $f$ lineal; es falso para diseño aleatorio con $f$ no lineal y $\beta_*$ de (7.13) (contraejemplo, V4). | Media |
| H-6 | (7.14), p. 224 | La anulación del término cruzado no se justifica; se debe a la ortogonalidad de $f-X^{\mathsf T}\beta_*$ a las funciones lineales. Requiere clase lineal y $\bar f\in\mathcal F$. | Menor (laguna de prueba) |
| H-7 | p. 228 | $\mathrm{err}<\mathrm{Err}_{\mathcal T}$ es una afirmación en esperanza, no por muestra (V5). | Menor |
| H-8 | pp. 221, 226 | La existencia de un mínimo intermedio del error esperado y la forma en U no son teoremas; dependen de la estructura de sesgo de modelo (§5.1 punto 5). | Menor |
| H-9 | p. 228, nota 1 | Hastie reconoce falta de claridad en la edición anterior sobre qué es fijo y qué es aleatorio; no la resuelve en forma axiomática. | Informativa |

**Sin discrepancia:** (7.2)–(7.4), (7.9), (7.10) y (7.12) como identidades bajo sus hipótesis; la distinción entre selección y evaluación de modelos (p. 222); la falta de aditividad con pérdida 0–1 (pp. 226–228).

## 8. Limitaciones

1. **Rango de páginas.** No se consultó la continuación de §7.4 (pp. 229 ss.) ni §7.12; el contraste entre $\mathrm{Err}_{\rm in}$, optimismo y covarianza queda **pendiente** y fuera del alcance. La identidad $2\sigma^2p/N$ de §4 es reconstrucción propia.
2. **Resultados no de Hastie.** La media de la inversa de Wishart, el teorema $\mathbb E[\mathrm{err}]\le R^\star_{\mathcal F}\le\mathrm{Err}$, la ley de la varianza total entre diseños, el criterio marginal con columnas ortogonales y el ejemplo AR(1) son reconstrucciones o análisis estándar **sin localizador bibliográfico verificado en esta unidad**. Si se usan en el manuscrito necesitan fuente rectora (para Wishart, un texto de estadística multivariada; no se amplió la búsqueda, conforme a la instrucción).
3. **Verificaciones numéricas.** Son Monte Carlo y comprobaciones exactas pequeñas; confirman identidades y contraejemplos, no sustituyen la prueba. V3 tiene error de Monte Carlo del orden de $5\times10^{-3}$.
4. **Pérdida cuadrática.** Todo el desarrollo cuantitativo lo es. No se aborda pinball, 0–1 ni CRPS salvo la nota de §5.3.
5. **Datos dependientes.** Los resultados de §§3–5 asumen (H0). La traslación al caso temporal solo se esboza en §6; no se desarrollaron cotas ni teoremas de generalización para procesos dependientes (otras unidades).
6. **Nada aquí es evidencia sobre PM₂,₅.** Las figuras 7.1 y 7.3 son simulaciones de Hastie.

## 9. Resumen de afirmaciones y estatus

| ID | Afirmación | Estatus | Fuente |
|---|---|---|---|
| U1-01 | Definiciones de $\mathrm{err}$, $\mathrm{Err}_{\mathcal T}$, $\mathrm{Err}$, $\mathrm{Err}(x_0)$, $\mathrm{Err}_{\rm in}$ | [H] | pp. 220–221, 223, 228 |
| U1-02 | $\mathrm{Err}_{\mathcal T}=\mathbb E[r_n\mid\mathcal T]$, $\mathrm{Err}=R(\delta)$ de (2.155) bajo (H0) | [R] | (2.155) |
| U1-03 | $R^\star\le R^\star_{\mathcal F}\le\mathrm{Err}_{\mathcal T}$ | [R] | (2.133), (2.135) |
| U1-04 | (7.9) con hipótesis explícitas | [H]+[R] | (2.156), (2.133) |
| U1-05 | $\mathrm{Err}=R^\star+\text{sesgo}^2+\text{varianza}$ integrada en $P_X$ | [R] | (2.133) |
| U1-06 | Sesgo y varianza no invariantes al régimen de diseño; solo su suma | [R] | tower |
| U1-07 | (7.11)–(7.12) y $\sum\|\mathbf h(x_i)\|^2=p$ | [H]+[R][V] | V1 |
| U1-08 | $\mathrm{Err}=\sigma^2(1+p/(N-p-1))$ en diseño gaussiano | [I][V] | V3 |
| U1-09 | Sesgo de modelo $^2$ = brecha (2.135); descomposición de cuatro términos | [R] | (2.135) |
| U1-10 | Sesgo de estimación de OLS nulo solo en diseño fijo o con $f$ lineal | [R][V] | V2, V4 |
| U1-11 | $\mathbb E[\mathrm{err}]\le R^\star_{\mathcal F}\le\mathrm{Err}$ para mínimos empíricos | [R] | — |
| U1-12 | $\mathrm{err}>\mathrm{Err}_{\mathcal T}$ posible por muestra | [R][V] | V5 |
| U1-13 | Incremento marginal $\sigma^2/N-\beta_j^2$ con columnas ortogonales | [R][V] | V6 |
| U1-14 | La forma en U no está garantizada | [R] | — |
| U1-15 | Con pérdida 0–1 la aditividad falla | [H] | pp. 226–228 |
| U1-16 | Ejemplo AR(1): $\mathrm{Err}_{\rm ind}$ frente a $\mathrm{Err}_{\rm sig}$ | [R] | C1 varianza de la media |
| U1-17 | Identificación de (c) con (a) por ergodicidad no establecida | límite abierto | — |
