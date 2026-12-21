# Consolidación metodológica de §4.3.6 — Caracterización estadística y espaciotemporal de las series horarias

21 de diciembre de 2026. Consolida el protocolo científico y metodológico de **§4.3.6** incorporando íntegramente las correcciones, precisiones y recortes aprobados de [DICTAMEN_4_3_6.md](DICTAMEN_4_3_6.md) sobre [PROPUESTA_4_3_6.md](PROPUESTA_4_3_6.md), en coherencia con `EA6/CARACTERIZACION_DATOS`, los fundamentos `C1`–`C7`, el producto horario [CONSOLIDACION_PRODUCTO_HORARIO_FIUNA.md](CONSOLIDACION_PRODUCTO_HORARIO_FIUNA.md) y el manifiesto [PARTICIONES_TEMPORALES_FIUNA_2A](PARTICIONES_TEMPORALES_FIUNA_2A/README.md). No modifica el manuscrito LaTeX ni entrena modelos predictivos.

---

## 1. Decisiones incorporadas del dictamen independiente

| Código | Resolución adoptada en el protocolo consolidado |
|---|---|
| **O1 (ACF/PACF con faltantes)** | La ACF se define como correlación de Pearson muestral sobre el conjunto de pares observados en tiempo físico $\mathcal{T}_\ell = \{t: R_t=1,\,R_{t+\ell}=1\}$ para $\ell=1,\dots,168\text{ h}$, garantizando $\|\widehat{r}(\ell)\| \le 1$ por Cauchy–Schwarz, reportando $N_\ell = \|\mathcal{T}_\ell\|$ y sin invertir matrices de Toeplitz. Se descarta Yule–Walker sobre ACF por pares; la **PACF** se calcula exclusivamente por **regresión lineal ordinaria (OLS)** sobre vectores contiguos completos ($\prod_{j=0}^k R_{t-j}=1$) hasta orden parsimonioso $k_{\max}=48\text{ h}$, reportando $N_{\mathrm{cont}}(k)$. Se omite la suma abierta de $N_{\mathrm{ef}}$. |
| **O2 (Estacionalidad, `Estacion1` y centrado)** | Se sustituye `hora × mes` (288 celdas) por el centrado parsimonioso mediante **mediana por `hora UTC × semestre`** (semestre frío `abr–sep` vs. semestre cálido `oct–mar`; 48 celdas con soporte amplio, resistentes a absorber episodios aislados). Se verifica el efecto del doble abril (`2019-04` y `2020-04`) mediante ponderación equitativa por mes calendario y se compara `Estacion1` en la ventana común `2020-01..2020-04`. Eje primario en UTC, indicando equivalencia con UTC−4 fijo y la diferencia respecto de la hora civil con cambio estacional (`America/Asuncion`). |
| **O3 (Duración de rachas y censura por huecos)** | Se adopta el término **«rachas locales de excedencia horaria»** (deslindado de los episodios sinópticos `E01`–`E15` de §4.4.1). Toda racha adyacente a un hueco (`pm25_cubre_6 = False`) o a un borde del bloque se clasifica por separado como **censurada**, sin mezclarla en las estadísticas de duración de **rachas completas verificadas** (flanqueadas en ambos extremos por horas observadas con $c_t \le u$). Se evalúa sensibilidad a separación mínima $\tau_{\mathrm{sep}} \in \{0, 6\}\text{ h}$ sobre horas observadas $\le u$ (sin rellenar huecos). |
| **O4 (Umbrales relativos y absolutos)** | Se **priorizan los cuantiles específicos por estación $Q_{0{,}90,s}$ y $Q_{0{,}95,s}$** (inversa empírica). Los cortes fijos de **15, 25 y 35 $\mu\text{g}\,\text{m}^{-3}$** se conservan únicamente como **referencias numéricas secundarias en escala del sensor**, sin atribución sanitaria ni regulatoria. |
| **O5 (Higiene temporal 2A)** | La ejecución actual se restringe **estrictamente al bloque `desarrollo_completo` (`2019-04-01T00:00:00Z` a `2020-05-01T00:00:00Z`)**, filtrando en lectura para **no cargar jamás concentraciones de `prueba_principal` (`>= 2020-05-01`) ni de `2021`**. Se documenta además la estabilidad de medianas de fase y cuantiles umbral calculados sobre los cortes expansivos `fold_1_train`, `fold_2_train` y `fold_3_train`, estableciendo que cualquier parámetro numérico usado dentro de un pliegue predictivo futuro deberá reestimarse exclusivamente con `fold_k_entrenamiento` ($t \le a_k$). |
| **P1 (Incrementos multihorizonte)** | Los incrementos $\Delta_h c_t = c_{t+h} - c_t$ para $h \in \{1,3,6,12,24\}\text{ h}$ se evalúan sobre el soporte común **`comun_5h`** ($96\,080$ orígenes en `desarrollo_completo`), contrastándolos en los mismos orígenes elegibles con el incremento respecto de la fase homóloga de 24 h (*Seasonal Naive*, `eq:c3_homologo`) y documentando la cota $\Delta_h c_t \ge -c_t$. |
| **P2 y R1–R4 (Alcance espacial y proporcionalidad)** | El protocolo se organiza en **cuatro diagnósticos esenciales** con **cuatro figuras principales** y tablas compactas. En la dependencia espacial se explicita la cancelación direccional norte/sur en CCF incondicionales y el posible efecto compartido de HR; la dispersión intra-celda WRF–CHIMERE (9 km) queda reservada a §4.7.1; el deslinde con §4.3.4 queda fijado y se emplean únicamente referencias bibliográficas y ecuaciones ya existentes en la memoria. |

---

## 2. Especificación matemática y operativa de los cuatro diagnósticos

Sea $c_{s,t}$ la concentración media horaria `pm25_media_c6` de la estación $s \in \{1,\dots,11\}$ en el intervalo $[t-\Delta t, t)$ con cierre $t$ (`fin_utc`) y $\Delta t = 1\text{ h}$, definida cuando el indicador de cobertura $R_{s,t} = \mathbf{1}\{\text{pm25\_cubre\_6}(s,t)\} = 1$, restringido estrictamente a intervalos contenidos en $[\text{2019-04-01 00:00Z}, \text{2020-05-01 00:00Z})$.

### Diagnóstico 1 — Estructura temporal, ciclos y dependencia

1. **Perfil diurno–semestral y anomalías:** para cada estación $s$, hora del día $u(t) \in \{0,\dots,23\}\text{ UTC}$ y semestre $g(t) \in \{\text{frío (abr–sep)},\,\text{cálido (oct–mar)}\}$, se calcula la mediana de fase $\widetilde{m}_{s}(u,g)$ (y cuantiles P25, P75, P95, además de la media $\bar{m}_s(u,g)$ para cuantificar fracción de varianza explicada $R^2_{\mathrm{fase}}$) sobre $\{t: R_{s,t}=1\}$. La anomalía horaria centrada es $a_{s,t} = c_{s,t} - \widetilde{m}_s(u(t), g(t))$. Se verifica adicionalmente el perfil con peso equitativo por mes calendario (1/12 por mes en el núcleo de 10 estaciones) y en la ventana común `2020-01..2020-04`.
2. **Autocorrelación por pares en tiempo físico ($\ell = 1,\dots,168\text{ h}$):** para $z \in \{c, a\}$ y $\mathcal{T}_{s,\ell} = \{t: R_{s,t}=1 \land R_{s,t+\ell\Delta t}=1\}$ con $N_{s,\ell} = |\mathcal{T}_{s,\ell}| > 1$,
   $$\widehat{r}_{s,z}(\ell) = \frac{\sum_{t\in\mathcal{T}_{s,\ell}} (z_{s,t} - \bar{z}^{(0)}_{s,\ell})(z_{s,t+\ell\Delta t} - \bar{z}^{(\ell)}_{s,\ell})}{\sqrt{\sum_{t\in\mathcal{T}_{s,\ell}} (z_{s,t} - \bar{z}^{(0)}_{s,\ell})^2 \sum_{t\in\mathcal{T}_{s,\ell}} (z_{s,t+\ell\Delta t} - \bar{z}^{(\ell)}_{s,\ell})^2}},$$
   donde $\bar{z}^{(0)}_{s,\ell}$ y $\bar{z}^{(\ell)}_{s,\ell}$ son las medias sobre $\mathcal{T}_{s,\ell}$. Se complementa con correlación de rangos de Spearman en $\ell \in \{1,3,6,12,24,48,72,168\}\text{ h}$ y verificación de estabilidad en `fold_1_train`, `fold_2_train` y `fold_3_train`.
3. **Autocorrelación parcial por OLS contiguo ($k = 1,\dots,48\text{ h}$):** sobre el conjunto de ventanas contiguas completas $\mathcal{C}_{s,k} = \{t: \prod_{j=0}^k R_{s,t-j\Delta t} = 1\}$ ($N_{\mathrm{cont}}(s,k) = |\mathcal{C}_{s,k}|$), $\widehat{\phi}_{s,kk}$ es el coeficiente de $z_{s,t-k\Delta t}$ en la regresión lineal por mínimos cuadrados ordinarios (con intercepto) de $z_{s,t}$ sobre $(z_{s,t-\Delta t}, \dots, z_{s,t-k\Delta t})$, calculada tanto para niveles $c$ como para anomalías $a$.

### Diagnóstico 2 — Distribución de incrementos multihorizonte

Sobre el conjunto de orígenes comunes a los cinco horizontes en `desarrollo_completo`,
$$\mathcal{J}_s = \bigl\{t: R_{s,t}=1 \land \forall h \in \{1,3,6,12,24\},\ t+h\Delta t \le \text{2020-05-01 00:00Z} \land R_{s,t+h\Delta t}=1\bigr\}$$
($\sum_{s=1}^{11} |\mathcal{J}_s| = 96\,080$), se evalúan $\Delta_h c_{s,t} = c_{s,t+h\Delta t} - c_{s,t}$ (cuyo opuesto es el error de persistencia) y, en el subconjunto con homólogo válido $R_{s,t+(h-24)\Delta t}=1$, la diferencia estacional $\Delta^{\mathrm{hom}}_h c_{s,t} = c_{s,t+h\Delta t} - c_{s,t+(h-24)\Delta t}$ (`eq:c3_homologo`, idéntica a $\Delta_{24} c_{s,t}$ para $h=24$). Se reportan sesgo, MAE, RMSE y cuantiles empíricos (inversa generalizada $\widehat{F}^{-1}(p)$) de $\Delta_h c$ y $|\Delta_h c|$.

### Diagnóstico 3 — Persistencia y duración de excedencias

Para cada estación $s$ y umbral $u \in \{Q_{0{,}90,s},\, Q_{0{,}95,s},\, 15,\, 25,\, 35\}$, se define el indicador de superación estricta $E_{s,t}(u) = \mathbf{1}\{c_{s,t} > u\}$ donde $R_{s,t}=1$.
- Con $\tau_{\mathrm{sep}} = 0\text{ h}$, una racha maximal es un bloque horario contiguo $[t_a, t_b]$ con $R_{s,t}=1$ y $E_{s,t}(u)=1$ para todo $t \in [t_a, t_b]$.
- La racha se clasifica como **verificada** si y solo si tanto $t_a - \Delta t$ como $t_b + \Delta t$ pertenecen al bloque de desarrollo, tienen $R_{s,\cdot}=1$ y cumplen $E_{s,\cdot}(u)=0$; en caso contrario (borde de partición o adyacencia a `cubre_6 = False`) se clasifica como **censurada** y se contabiliza aparte.
- Con $\tau_{\mathrm{sep}} = 6\text{ h}$, dos rachas contiguas separadas exclusivamente por $1 \le m < 6$ horas **observadas** ($R=1$) con $c \le u$ se agrupan en un episodio local compuesto (registrando tanto su extensión total $t_{\mathrm{fin}} - t_{\mathrm{ini}} + 1$ como sus horas netas sobre umbral), sin cruzar jamás huecos $R=0$.

### Diagnóstico 4 — Dependencia espacial entre estaciones

1. **Matriz simultánea ($\ell = 0$):** para los 55 pares $(s,r)$ ($1 \le s < r \le 11$), sobre $\mathcal{T}_{s,r,0} = \{t: R_{s,t}=1 \land R_{r,t}=1\}$, se calculan correlaciones de Pearson y Spearman en niveles $(c_s, c_r)$ y en anomalías $(a_s, a_r)$, tanto en `desarrollo_completo` como en la ventana común `2020-01..2020-04` (donde coexisten las 11 estaciones) y con comprobación de sensibilidad respecto de `Estacion4` tras `2020-04-19`.
2. **Correlación cruzada con desfase (CCF sobre anomalías):** siguiendo la convención de C1 (`eq:covarianza_correlacion_desfase`), $\widehat{\rho}_{s,r}(\ell) = \operatorname{Corr}(a_{s,t+\ell\Delta t},\, a_{r,t})$ sobre $\mathcal{T}_{s,r,\ell} = \{t: R_{r,t}=1 \land R_{s,t+\ell\Delta t}=1\}$, evaluada en $\ell \in \{-6,\dots,+6\}\text{ h}$ para pares metropolitanos ($s,r \le 10$) y en $\ell \in \{-12,\dots,+12\}\text{ h}$ para pares con Cerrito ($r = 11$; $\ell > 0$ indica que Cerrito antecede a la estación urbana $s$ por $\ell$ horas).

---

## 3. Ubicación del expediente reproducible

La implementación, verificación, tablas, cuatro figuras e informe de resultados sobre `desarrollo_completo` se consolidan en:

`CARACTERIZACION_DATOS/FIUNA/CARACTERIZACION_HORARIA_DESARROLLO_2A/`
