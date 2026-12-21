# Dictamen científico y metodológico independiente — Propuesta de §4.3.6 (Caracterización estadística y espaciotemporal de las series horarias)

**21 de diciembre de 2026 · Para discusión con el investigador.**

**Objeto evaluado:** `METODOLOGIA/PROPUESTA_4_3_6.md` (conservada íntegra; no se modificó la propuesta ni el manuscrito).

**Fuentes de contraste (modo lectura, sin ejecutar análisis nuevos):**
- `ESTADO_DEL_ARTE/EA6/CARACTERIZACION_DATOS/CODEX/` (`INVESTIGACION_CARACTERIZACION_DATOS.md`, `MATRIZ_PROCEDIMIENTOS.tsv`, `REGISTRO_FUENTES.tsv`).
- Fundamentos del Capítulo 2 en `tesis_maestria` (`02_procesos_estocasticos.tex` [C1], `02_fundamentos_probabilisticos_pronostico.tex` [C2], `02_generalizacion_modelos_referencia.tex` [C3], `02_integracion_validacion.tex` [C7]) y expedientes `IA/C1`–`C7` (en particular `REGISTRO_CONTRAEJEMPLOS_C1.md` `CE12`, `REGISTRO_DISCREPANCIAS_C1.md` `D10` y `D14`, e `INVESTIGACION_CONSOLIDADA_C7.md`).
- Hipótesis aprobadas `H1`–`H3` (`CONSOLIDACION_4_1_DISENO_INVESTIGACION.md`), `EVALUACION_FISICA_B04.md`, `PROPUESTA_4_3_4.md`, `PROPUESTA_4_5_4.md`, `CONSOLIDACION_PRODUCTO_HORARIO_FIUNA.md` y `CONSOLIDACION_PARTICIONES_2A.md`.

**Restricciones respetadas:** no se ejecutaron análisis sobre los datos, no se entrenaron modelos, no se modificó el manuscrito ni se realizaron commits o pushes.

---

## 1. Valoración global

La incorporación de **§4.3.6** está **estructuralmente bien fundada**: resuelve una omisión real entre la construcción del producto horario (§4.3.5) y el diseño de predictores y modelos (§4.6), evita duplicar los diagnósticos crudos de §§4.3.1–4.3.3 y acierta al descartar procedimientos no pertinentes para las hipótesis de la tesis (FFT/periodograma clásico sobre series con huecos, extrapolación asintótica GEV/GPD, *kriging* con 11 nodos e información mutua continua no paramétrica).

Sin embargo, el contraste riguroso con `C1`–`C7`, `EA6/CARACTERIZACION_DATOS` y las propiedades empíricas ya verificadas del producto horario FIUNA identifica **cinco objeciones metodológicas concretas (O1–O5)** y **cuatro recortes de alcance y deslinde (R1–R4)** que deben corregirse antes de autorizar cualquier implementación o redacción. En todos los casos, las correcciones **simplifican y acotan** el protocolo en lugar de ampliarlo.

---

## 2. Examen específico por eje crítico

### 2.1 Estimación de ACF y PACF en presencia de datos faltantes (Objeción O1)

La propuesta (§3, Bloque B) plantea estimar la ACF mediante `eq:estimador_autocorrelacion_desfase` y la PACF *«mediante ecuaciones de Yule–Walker / regresión parcial sobre pares completos en tiempo físico»* hasta $\ell = 168\text{ h}$, además del tamaño efectivo $N_{\mathrm{ef}}$ (`eq:c3_tamano_efectivo`). Esta formulación presenta tres problemas matemáticos directos:

1. **`eq:estimador_autocorrelacion_desfase` no está definida para series con huecos, y la ACF por pares disponibles pierde semidefinición positiva (`CE12` de C1).** En `02_procesos_estocasticos.tex` (ecs. 2.63–2.93), el estimador con divisor común $N$ presupone una realización contigua $n=0,\dots,N-1$. Con máscara de disponibilidad $R_t = \mathbf{1}\{\text{pm25\_cubre\_6}(t)\} \in \{0,1\}$, existen dos estimadores distintos que la propuesta no distingue:
   - *Estimador por pares observados* sobre $\mathcal{T}_\ell = \{t: R_t=1,\,R_{t+\ell}=1\}$ con divisor $N_\ell = |\mathcal{T}_\ell|$: es consistente bajo disponibilidad estacionaria independiente del proceso, pero **la matriz de Toeplitz resultante $[\widehat{r}(|i-j|)]$ no es necesariamente semidefinida positiva** (como ya demostró C1 en `CE12` al cambiar divisores), e incluso puede producir $|\widehat{r}(\ell)| > 1$ si las medias y varianzas no se calculan de forma compatible con los segmentos.
   - *Estimador sobre la serie centrada modulada* $U_t = R_t(c_t - \bar c_{\mathrm{obs}})$ dividido por $N_{\mathrm{obs}} = \sum_t R_t$: garantiza una matriz de Toeplitz semidefinida positiva y $|\widehat{r}(\ell)| \le 1$, pero **atenúa sistemáticamente** la autocorrelación por el factor de co-observación $N_\ell / N_{\mathrm{obs}}$ (relevante en `Estacion7` y `Estacion10` durante oct–dic 2020).
2. **Incompatibilidad de Yule–Walker con ACF por pares y colapso muestral de la regresión parcial a $\ell = 168\text{ h}$.** Yule–Walker y la regresión parcial directa **no son equivalentes** con datos faltantes:
   - Resolver Yule–Walker (o Durbin–Levinson) insertando $\widehat{r}(\ell)$ estimadas por pares disponibles hasta orden $168$ puede producir matrices singulares o indefinidas, raíces inestables y coeficientes $|\widehat{\phi}_{kk}| > 1$.
   - La regresión lineal parcial directa de $c_t$ sobre $(c_{t-1},\dots,c_{t-k})$ exige **vectores contiguos completos** de longitud $k+1$ ($\prod_{j=0}^k R_{t-j} = 1$). Para $k = 168\text{ h}$, un único hueco horario elimina $169$ orígenes consecutivos, reduciendo severamente la muestra efectiva y sesgándola hacia tramos sin interrupciones. Además, estimar $168$ parámetros autorregresivos para inspeccionar retardos parciales es desproporcionado cuando el interés predictivo es localizar memoria corta ($1\text{--}12\text{ h}$) y múltiplos diurnos ($24, 48\text{ h}$).
3. **Inestabilidad de $N_{\mathrm{ef}}$ (`eq:c3_tamano_efectivo`).** Sumar $\widehat{r}(\ell)$ muestrales hasta desfases largos sin regla de truncamiento positivo o ventana espectral admisible puede arrojar varianzas estimadas nulas o negativas (advertido en C3, `02_generalizacion_modelos_referencia.tex`, l. 85, y `wilks2006` §5.2.4).

**Corrección requerida:**
- Especificar explícitamente el estimador de ACF por pares observados $\mathcal{T}_\ell$ normalizado por las desviaciones estándar de los propios extremos del par (correlación de Pearson muestral sobre $\mathcal{T}_\ell$, que garantiza $|\widehat{r}(\ell)| \le 1$ por Cauchy–Schwarz y reporta el soporte $N_\ell$), reservándolo como diagnóstico descriptivo sin invertir su matriz de Toeplitz.
- Para la **PACF**, descartar Yule–Walker sobre $\widehat{r}(\ell)$ por pares y calcularla exclusivamente por **regresión lineal ordinaria (OLS) sobre ventanas contiguas completas hasta un orden máximo parsimonioso $k_{\max} = 48\text{ h}$ (o $72\text{ h}$)**, suficiente para cubrir dos o tres ciclos diurnos.
- Retirar el cálculo general de $N_{\mathrm{ef}}$ con suma empírica abierta o acotarlo a la aproximación de primer orden `eq:c3_factor_ar1` / truncamiento al primer cruce positivo–negativo (`wilks2006`), declarando su carácter meramente orientativo.

---

### 2.2 Representatividad temporal, estacionalidad y sobreajuste del centrado por fase (Objeción O2)

1. **Desbalance de composición estacional en `desarrollo_completo` (`2019-04-01..2020-05-01`, 13 meses).** El bloque de desarrollo de 2A contiene **dos meses de abril** (abril de 2019 y abril de 2020) y una sola realización de mayo a marzo. Conforme a `CD-01a` ($F = \sum_g \pi_g F_g$), un resumen global no ponderado sobre los 13 meses duplica el peso de abril.
2. **Asimetría severa de `Estacion1` en Modalidad 1.** En `desarrollo_completo`, `Estacion1` solo posee datos de **enero a abril de 2020** (4 meses de verano–otoño, $2\,900\text{ h}$, **sin invierno ni temporada principal de quemas jul–oct**). No puede caracterizarse su estacionalidad anual en Modalidad 1 ni compararse en pie de igualdad con cuantiles o ACF anuales de las otras 10 estaciones sin controlar el período común (`ene–abr 2020`).
3. **Sobreparametrización y contaminación episódica en residuos `hora × mes`.** La propuesta plantea en los Bloques A, B y E restar la media por fase **`hora × mes`** ($24 \times 12 = 288$ celdas por estación). En una serie de 12–13 meses, cada celda `hora × mes` contiene apenas **$n \approx 28\text{--}31$ observaciones** (una por día del mes, fuertemente correlacionadas día a día). En meses dominados por episodios regionales largos (p. ej., septiembre de 2019 con `E03`–`E05` o septiembre de 2020 con `E13` de 33 días), la media muestral de `hora × mes` **absorbe el propio episodio sinóptico** como si fuera un ciclo determinista, distorsionando artificialmente a la baja la memoria residual en la ACF/CCF (exactamente el riesgo advertido en `CD-02` y `CD-03`).
4. **Ambigüedad de «hora local de referencia» en Paraguay.** En §4.3.1 (`REFERENCIA_TEMPORAL`) quedó documentado el cambio oficial de hora civil en Paraguay (**UTC−4 en invierno / UTC−3 en verano**). Hablar genéricamente de «hora local de referencia» sin distinguir **hora fija UTC−4** (coherente con el ciclo solar) de **hora civil oficial `America/Asuncion`** (coherente con los horarios de tráfico urbano, pero con saltos DST en marzo y octubre) introduce ambigüedad física al comparar estaciones de tráfico con Cerrito.

**Corrección requerida:**
- Reemplazar la desestacionalización `hora × mes` (288 celdas) por un esquema parsimonioso con soporte suficiente: **mediana (o media) por `hora UTC × estación del año` (o semestre cálido oct–mar vs. frío abr–sep)** ($24 \times 2 = 48$ o $24 \times 4 = 96$ celdas, con $n \approx 90\text{--}180$ por celda), manteniendo `hora UTC` como eje primario e indicando explícitamente la equivalencia con UTC−4 fijo (y la nota sobre horario civil de verano cuando se interpreten picos de tráfico).
- En toda comparación entre estaciones dentro de Modalidad 1, reportar `Estacion1` únicamente en su ventana disponible (`ene–abr 2020`) o contrastarla con las otras 10 estaciones restringidas a esa misma ventana común.

---

### 2.3 Caracterización multihorizonte de incrementos $\Delta_h c_t$ (Precisión P1)

El Bloque C acierta al vincular $\Delta_h c_t = c_{t+h} - c_t$ con el error exacto de la persistencia ($-\Delta_h c_t$), pero requiere tres precisiones metodológicas para evitar interpretaciones erróneas:

1. **Aliaje entre horizonte $h$ y oposición de fase diurna:** a $h = 12\text{ h}$ el incremento compara día contra noche (máxima diferencia del ciclo diurno), mientras que a $h = 24\text{ h}$ compara la **misma hora del día siguiente**. Si solo se grafica la dispersión de $\Delta_h c_t$, un error a $24\text{ h}$ similar o menor que a $12\text{ h}$ refleja cancelación de fase diurna y no menor incertidumbre dinámica. Conviene contrastar a $h=24\text{ h}$ (o sobre todos los $h$) con la diferencia respecto de la fase homóloga `eq:c3_homologo` ($c_{t+h} - c_{t+h-24}$).
2. **Soporte común entre horizontes (`H-C7-07`):** en `desarrollo_completo`, el número de pares elegibles decrece ligeramente de $96\,396$ ($h=1$) a $96\,143$ ($h=24$), con $96\,080$ orígenes comunes a los cinco horizontes (`comun_5h`). Conforme a `H-C7-07`, la comparación multihorizonte debe calcularse sobre el conjunto **`comun_5h`** para que las diferencias entre horizontes no mezclen cambios de población.
3. **Efecto mecánico de frontera al condicionar en el nivel inicial $c_t$:** como $c_{t+h} \ge 0$, se cumple determinísticamente $\Delta_h c_t \ge -c_t$. Estratificar $\Delta_h c_t$ por el nivel actual $c_t$ produce asimetría positiva forzosa a niveles bajos y negativa (regresión a la media) a niveles altos; la propuesta debe advertir esta restricción algebraica para no interpretarla como asimetría física de formación frente a remoción.

---

### 2.4 Definición y duración de episodios e interrupciones por ausencias (Objeción O3)

El Bloque D propone medir duraciones de rachas continuas *«interrumpidas por huecos `cubre_6 = False` declarados aparte»* y *«episodios independientes separados por un retorno mínimo»*. Hay dos problemas importantes:

1. **Sesgo por censura de duración ante huecos (`CD-07c`):** si un hueco `cubre_6 = False` corta una racha y ambas mitades se incluyen en la distribución empírica de duraciones, una pluma continua con una sola hora de 5 lecturas (`cubre_6 = False`) se divide en dos rachas más cortas, **subestimando sistemáticamente la duración media/cuantílica y duplicando el conteo de eventos** (especialmente grave en `Estacion7` y `Estacion10` en oct–dic 2020 si se aplica Modalidad 2). Conforme a `CD-07c`, una racha que inicia o termina adyacente a `cubre_6 = False` (o al borde de la partición) tiene **duración censurada por la derecha** ($\ge d_{\mathrm{obs}}$) y **no debe mezclarse con rachas completas verificadas** (aquellas flanqueadas en ambos extremos por horas válidas con $c_t \le u$).
2. **Colisión terminológica con los episodios `E01`–`E15` del Capítulo 4:** el manuscrito ya denomina «episodios» a las 15 ventanas regionales `E01`–`E15` (144–792 h, §§4.4–4.5). Llamar también «episodios» a cada superación horaria local de umbral en una estación genera ambigüedad directa con §4.4.1 y §4.8.4. En §4.3.6 deben denominarse **«rachas locales de excedencia horaria»** (con y sin tiempo mínimo de separación $\tau_{\mathrm{sep}}$, p. ej. $\tau_{\mathrm{sep}} \in \{0, 6\}\text{ h}$ para evaluar sensibilidad a baches diurnos breves de mezcla convectiva).

---

### 2.5 Pertinencia de los umbrales absolutos y relativos (Objeción O4)

La propuesta sugiere en el Bloque D emplear *«referencias sanitarias/operativas fijas como 15, 25 y 35 $\mu\text{g}\,\text{m}^{-3}$»* complementadas por percentiles `P90/P95` de desarrollo 2A. **El uso de 15, 25 y 35 $\mu\text{g}\,\text{m}^{-3}$ como referencias sanitarias sobre FIUNA es científicamente improcedente** por tres razones ya demostradas en los expedientes de la tesis:

1. **Incompatibilidad de soporte temporal y metrológico (§2.1, §2.2, `CD-06`):** los valores 15, 25 y 35 $\mu\text{g}\,\text{m}^{-3}$ corresponden a directrices/normas para **promedios de 24 horas** determinados con **instrumentación gravimétrica o equivalente certificada (FRM/FEM)**, no a medias de **1 hora** de contadores ópticos de bajo costo **OPC–N2 con calibración de fábrica** afectados por composición e higroscopicidad (`crilley2018eaopc`, `crilley2020eaopc`).
2. **Subestimación de escala y heterogeneidad severa entre nodos verificada en los datos:** `PROPUESTA_4_3_4.md` (§4.3) documentó que las lecturas crudas de FIUNA son sistemáticamente inferiores a la serie institucional de 2021, y `cobertura_y_niveles_anuales.tsv` muestra que en 2020 el **percentil 95 anual** de `Estacion9` (Ñu Guasu) es **$13{,}42\,\mu\text{g}\,\text{m}^{-3}$** (y en `Estacion5`, `7` y `10` es $\sim 17{,}4\,\mu\text{g}\,\text{m}^{-3}$), frente a $53{,}83\,\mu\text{g}\,\text{m}^{-3}$ en `Estacion1`. Aplicar 25 o 35 $\mu\text{g}\,\text{m}^{-3}$ deja prácticamente vacías de eventos a las estaciones de fondo y a varios nodos urbanos, midiendo diferencias de escala por cabezal en lugar de dinámica de episodios.
3. **Cautela necesaria sobre los cuantiles relativos `P90/P95` en 2A:** los cuantiles específicos por estación ($Q_{0{,}90,s}$ y $Q_{0{,}95,s}$ fijados en `desarrollo_completo`) son la elección principal correcta para caracterizar persistencia y transiciones intra-estación, **pero** debe corregirse la asimetría de `Estacion1` (cuyo `desarrollo_completo` solo abarca ene–abr 2020, sin invierno) y advertirse que, ante la diferencia de nivel general entre 2019 y 2020, la frecuencia efectiva de superación en `prueba_principal` diferirá del 10 % / 5 % nominal. Si se incluye un único corte absoluto adicional (p. ej. $15$ o $25\,\mu\text{g}\,\text{m}^{-3}$), debe presentarse estrictamente como **corte descriptivo en escala numérica del sensor**, sin atribución sanitaria ni regulatoria.

---

### 2.6 Interpretación de correlaciones espaciales y cruzadas (Precisión P2 y Recorte R1)

1. **Cancelación direccional en la CCF incondicional (`EVALUACION_FISICA_B04.md`):** el Bloque E propone evaluar en las CCF ($\ell \in [-12,+12]\text{ h}$) *«si el máximo ocurre en $\ell=0$ o en desfases reproducibles $\ell \neq 0$, especialmente entre Cerrito y el área metropolitana»*. Falta una advertencia física elemental ya señalada en B04 (§2, l. 86): Cerrito queda a barlovento de Asunción bajo flujo norte y a sotavento bajo flujo sur. En una CCF incondicional sobre 13 meses se mezclan direcciones opuestas y calmas; **los desfases positivos y negativos se promedian y cancelan, forzando el máximo hacia $\ell = 0$ aunque existan episodios advectivos reales**. Recíprocamente, un máximo pequeño en $\ell = \pm 1\text{ h}$ puede deberse a diferencias de fase diurna entre emisiones viales urbanas y estabilidad rural nocturna (o respuesta común a HR, `CD-06`) incluso tras un centrado imperfecto. La propuesta debe declarar ambas limitaciones: una CCF incondicional centrada en $\ell = 0$ mide **sincronía regional a escala horaria**, pero no descarta transporte dirigido condicional al régimen de viento (§4.4).
2. **Atenuación por artefactos en 2020 (`Estacion2` y `Estacion4`):** aunque `Estacion2` (desde jun 2020) y `Estacion4` (desde abr 2020) no colapsan en $\text{PM}_{2{,}5}$, conviene verificar que la coherencia espacial del núcleo urbano no cambie al marcarlas en sensibilidad.
3. **Recorte R1 — Retirar de §4.3.6 la dispersión intra-celda WRF–CHIMERE (Bloque E.4):** en el orden del Capítulo 4, la malla Lambert de 9 km de WRF–CHIMERE y la asignación de las 11 estaciones FIUNA a 6 celdas aún no han sido definidas en §4.3 (se introducen en §§4.5.1 y 4.5.4; además, `AGENTS.md` l. 44 exige introducir conceptos antes de utilizarlos). Por añadidura, como `Estacion1` (Tráfico, mediana 2020: $7{,}02$) y `Estacion9` (Fondo urbano, mediana: $2{,}09$) comparten celda (`PROPUESTA_4_5_4.md`, l. 57), su discrepancia mezcla gradiente real de microescala y diferencia entre cabezales OPC–N2, por lo que no puede llamarse sin más «varianza irreducible de sub-celda». Ese diagnóstico pertenece a **§4.7.1** (pares modelo–observación), dejando en §4.3.6 únicamente la coherencia espacial entre estaciones FIUNA en función de distancia geodésica y clase funcional.

---

### 2.7 Separación entre exploración, selección en pliegues temporales y prueba independiente (Objeción O5)

La separación en **Modalidad 1 (`desarrollo_completo`)** y **Modalidad 2 (`2019-04..2020-12`)** protege correctamente `prueba_principal` (`2020-05-01..2021-01-01`), pero deja **dos brechas de higiene temporal** que deben cerrarse conforme a `CD-09` (`Dwork et al., 2015`) y `C7` (`eq:c7_elegibilidad`):

1. **Fuga interna hacia las validaciones de los pliegues 1–3 dentro de `desarrollo_completo`:** `desarrollo_completo` (`2019-04..2020-04`) **contiene** los tres bloques de validación `fold_1_validacion` (`2019-10-29..2020-01-01`), `fold_2_validacion` (`2020-01..2020-03`) y `fold_3_validacion` (`2020-03..2020-05`).
   - Si una cantidad estimada en §4.3.6 (perfiles de fase para centrar anomalías, cuantiles umbral $Q_{0{,}90,s}/Q_{0{,}95,s}$ o listas seleccionadas de vecinos/retardos) se calcula sobre todo `desarrollo_completo` y luego se utiliza numéricamente al entrenar y evaluar `fold_1`, `fold_2` o `fold_3`, **se introduce información futura del propio bloque de validación en cada pliegue**.
   - **Regla exacta:** (a) cualquier diagnóstico exploratorio macro para fijar de antemano grillas candidatas razonables (p. ej. qué valores de ventana $L$ someter a los 3 pliegues) puede inspeccionarse preferentemente en `fold_1_entrenamiento` (`2019-04..2019-10-29`) o contrastando su estabilidad en los tres cortes de entrenamiento expansivos; y (b) **todo parámetro o umbral numérico que intervenga en predictores, objetivos transformados o estratificación dentro de los pliegues (`fold_k`) debe reestimarse exclusivamente con `fold_k_entrenamiento` ($t \le a_k$)**, usando `desarrollo_completo` únicamente en el reajuste final previo a `prueba_principal`.
2. **Compromiso auditable entre Modalidad 1 y Modalidad 2:** como el mismo investigador conduce los Ejes I y II, declarar que la Modalidad 2 «no retroalimentará decisiones del Eje II» es insuficiente si se ejecuta antes de fijar §4.6. Debe establecerse como protocolo que **la Modalidad 2 sobre `2020-05..2020-12` solo se ejecutará (o abrirá) después de dejar congeladas y registradas en Git las grillas de ventanas, predictores, referencias e hiperparámetros de §4.6**.

---

### 2.8 Proporcionalidad del alcance para una tesis de maestría (Recortes R2–R4)

Tal como está redactada, `PROPUESTA_4_3_6.md` acumula cinco bloques con múltiples variantes (niveles + anomalías + $\log(1+c)$ + Spearman por desfase + $N_{\mathrm{ef}}$ + incrementos condicionales a nivel y hora + múltiples umbrales absolutos/relativos + tasas de ascenso/disipación + matrices de 55 pares en dos escalas + CCF $\pm 12\text{ h}$ + sub-celda WRF), multiplicados por dos modalidades. Ejecutar todo ese repertorio generaría una carga desproporcionada respecto de su retorno científico y retrasaría la experimentación predictiva de §4.6. Se recomiendan tres recortes concretos (además de R1):

- **Recorte R2 — Protocolo compacto de cuatro diagnósticos esenciales:**
  1. *Ciclo diurno–estacional (Bloque A):* mediana e IQR por hora UTC y semestre (cálido/frío) por estación.
  2. *Memoria temporal (Bloque B):* ACF por pares ($\ell \le 168\text{ h}$) sobre niveles y sobre anomalías de hora×semestre, más PACF por OLS sobre segmentos contiguos cortos ($k \le 48\text{ h}$); omitir $N_{\mathrm{ef}}$ abierto y duplicaciones en tres escalas salvo una comprobación puntual de sensibilidad en rangos/log.
  3. *Incrementos por horizonte (Bloque C):* cuantiles, MAE y RMSE de $\Delta_h c_t$ sobre el soporte común `comun_5h` para $h \in \{1,3,6,12,24\}\text{ h}$, contrastando $h=24\text{ h}$ con el incremento homólogo; omitir tablas cruzadas tridimensionales (horizonte × nivel × hora).
  4. *Persistencia de rachas y sincronía espacial (Bloques D y E unificados y sobrios):* distribución de duraciones de rachas verificadas (separando censuradas por huecos) sobre $Q_{0{,}90,s}$/$Q_{0{,}95,s}$ en desarrollo, matriz horaria de Spearman/Pearson ($\ell=0$) vs. distancia Haversine sobre niveles y anomalías, y CCF acotada ($\ell \in [-6,+6]\text{ h}$ para pares urbanos representativos y $\ell \in [-12,+12]\text{ h}$ para pares con Cerrito); dejar las tasas detalladas de inicio/disipación y reglas de alerta para §4.6.5 / §4.8.4.
- **Recorte R3 — Articulación limpia con §4.3.4 sin duplicar secciones espaciales:** dado que §4.3.4 (`PROPUESTA_4_3_4.md`) aún no está incorporada al manuscrito y ya anunciaba como pendiente la coherencia espacial horaria intra-red, debe decidirse explícitamente que §4.3.4 quede dedicada a **geometría cinemática, soporte espacial y contraste inter-red (FIUNA–serie institucional 2021)**, mientras §4.3.6 asume de forma exclusiva la **caracterización estadística y espaciotemporal de las series horarias de FIUNA v1** (evitando repartir la correlación horaria intra-red en dos subsecciones).
- **Recorte R4 — No añadir nuevas claves bibliográficas en esta etapa:** las claves ya consolidadas en `bibliografia/referencias.bib` (`shumway2011`, `brockwell2016`, `wilks2006`, `hsieh2023`, `tashman2000c7`, `bergmeir2018c7`, `recalde2021eamono`, `recalde2026eadatos`, `crilley2018eaopc`, `crilley2020eaopc`, `liou2020eatransiciones`) bastan íntegramente para fundamentar §4.3.6 junto con las ecuaciones ya presentes en el Capítulo 2. No es necesario incorporar ahora las cinco fuentes externas adicionales mencionadas al final de §5 de la propuesta.

---

## 3. Síntesis del dictamen y condiciones para aprobación

| Clasificación | Ítems | Acción recomendada antes de ejecutar o redactar §4.3.6 |
|---|---|---|
| **Objeciones metodológicas procedentes (corregir)** | **O1** (ACF/PACF con faltantes y Yule–Walker), **O2** (sobreajuste `hora×mes`, doble abril y `Estacion1` de 4 meses), **O3** (censura de duración de rachas por huecos y colisión con `E01`–`E15`), **O4** (improcedencia sanitaria de 15/25/35 $\mu\text{g}\,\text{m}^{-3}$ sobre OPC–N2 horario crudo), **O5** (fuga hacia `fold_1..3` dentro de `desarrollo_completo` y orden cronológico Modalidad 1 → congelamiento §4.6 → Modalidad 2). | Incorporar las cinco correcciones en el diseño de §4.3.6 antes de escribir scripts de análisis. |
| **Precisiones científicas (incorporar)** | **P1** (oposición de fase a $h=12$ vs $24\text{ h}$, soporte `comun_5h` y cota $\Delta_h c_t \ge -c_t$), **P2** (cancelación direccional en CCF incondicional y efecto común de HR). | Integrarlas en las reglas de cálculo e interpretación de los Bloques C y E. |
| **Recortes de proporcionalidad y deslinde (aplicar)** | **R1** (mover dispersión intra-celda WRF a §4.7.1), **R2** (reducir a 4 diagnósticos esenciales sin explosión combinatoria), **R3** (deslinde neto con §4.3.4), **R4** (usar solo claves existentes en `referencias.bib`). | Acotar el programa ejecutable a un único expediente sobrio y reproducible. |

**Dictamen final:** La propuesta de §4.3.6 es **pertinente y aprobable con modificaciones acotadas** (O1–O5, P1–P2 y R1–R4). Con estos ajustes y recortes, §4.3.6 cerrará con rigor la brecha metodológica detectada en el Capítulo 4, respetará íntegramente los teoremas y contraejemplos ya demostrados en `C1`–`C7` y la reserva experimental 2A, y mantendrá una escala proporcionada a la tesis de maestría.

**Se detiene aquí para discusión con el investigador.**
