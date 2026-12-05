# C2 — Composición matemática

**Estado.** Composición matemática rectificada para aprobación del investigador. Se conservan los bloques y la selección editorial de OpenCode. La [propuesta rectora](PROPUESTA_COMPOSICION_C2.md) documenta su procedencia y las intervenciones.

**Fuentes primarias.** `CODEX/U01/INVESTIGACION_C2_U01.md`, `CODEX/U01/ADENDA_C2_U01.md`, `CODEX/U02/INVESTIGACION_C2_U02.md`, `CODEX/U02/ADENDA_C2_U02.md`, `CODEX/U03/INVESTIGACION_C2_U03.md`, `CODEX/U03/ADENDA_C2_U03.md`, `CODEX/U04/INVESTIGACION_C2_U04.md`, `CODEX/consolidacion/MATRIZ_ESTADO_VALIDACION_C2.tsv` y [matriz editorial rectificada](MATRIZ_SELECCION_EDITORIAL_C2.tsv).

**Regla de trabajo.** Los identificadores de ecuación son provisionales (`A-EQ-01`, `B-EQ-01`, etc.) y no sustituyen la numeración definitiva de LaTeX. Las demostraciones se describen por pasos y operaciones, no como una simple lista de resultados. Las figuras se especifican, pero no se generan.

**Orientación.** Salvo indicación contraria, las pérdidas se escriben en orientación de pérdida: valores menores son preferibles. La CDF es continua por la derecha. El cuantil inferior se escribe \(q^-_F(\tau)=\inf\{x:F(x)\ge\tau\}\). En cada origen \(\mathcal G_n=\mathcal G^{\mathrm{disp}}_{u_n}\), \(\mathcal F_j\) designa la historia auxiliar cuando se propagan estados, \(Q_n\) la ley verdadera condicionada del objeto declarado y \(\widehat P_n\) la emitida. Para leyes escalares fijas, \(F=F_P\) y \(G=F_Q\) son las CDF del pronóstico \(P\) y de la verdad \(Q\).

**Trazabilidad.** La matriz de selección conserva los 74 identificadores originales y las siete precisiones CC2. Este documento agrupa desarrollos; la matriz sigue siendo el registro individual de destino, profundidad, dependencias, localizador, contraejemplos y precisiones.

## 0. Criterios de composición

1. Cada bloque abre con la pregunta que responde y cierra con la transición al siguiente.
2. Cada ecuación seleccionada tiene una función argumental; no se incluyen cálculos intermedios que no se reutilicen.
3. Las pruebas de C1 se citan cuando bastan: condicionamiento, torre, proyección afín, ergodicidad y estimación no se reabren.
4. Las hipótesis de integrabilidad, dominación, medibilidad y existencia de selección se declaran antes de usar una identidad.
5. La matriz y el registro de casos fijan qué controles se exponen, sintetizan o conservan como respaldo. Las remisiones evitan repetir el mismo desarrollo.
6. No se fijan límites artificiales de extensión ni se decide todavía el nivel LaTeX de C2.

## Bloque A — Información disponible, procedencia y no anticipación

**Pregunta rectora.** ¿Qué se sabe al corte, qué se puede usar para emitir y qué operaciones conservan la admisibilidad?

### A.1. Secuencia de ecuaciones

| ID | Expresión | Hipótesis | Afirmaciones | Dependencias | Localizador | Función |
| --- | --- | --- | --- | --- | --- | --- |
| `A-EQ-01` | \(u_n\le e_n\), \(k=k(n,h)\), \(I_k=[a_k,b_k)\), \(Y_{n,h}=Y_{k,v_*}\); antelación \(t_k-u_n\), \(t_k-e_n\), \(a_k-e_n\) | Protocolo con origen, horizonte y versión de verificación; marcas comparables; convención de empates | U01-01.a, U01-01.b | C1 (2.120), (2.122); U02-01 | U01 líneas 15–38; U02 líneas 9–27; CE01, CE15 | Separar validez, acceso, emisión y verificación; fijar el objeto |
| `A-EQ-02` | \(M_i(u)=\mathbf1_{\{A_i\le u\}}\); \(W_i(u)=(A_i,D_i)\) si \(A_i\le u\), y \(W_i(u)=\bot\) si \(A_i>u\) | \(A_i\in\mathbb R\cup\{+\infty\}\) y \(D_i\) medibles; catálogo nominal numerable; la marca de acceso queda registrada y observable al recibir; \(\bot\) denota ausencia | U01-02.a | C1 (2.123) | U01 líneas 44–60; CE02, CE03 | Conservar llegada, versión y contenido; distinguir cero de ausencia |
| `A-EQ-03` | \(\mathcal G_u^{\mathrm{disp}}=\mathcal K_0\vee\sigma(W_i(u):i\in\mathcal J)\); \(s\le u\Rightarrow\mathcal G_s^{\mathrm{disp}}\subseteq\mathcal G_u^{\mathrm{disp}}\) | Política de retención y catálogo fijados; truncamiento medible; no se exige continuidad por la derecha | U01-02.b, U01-02.c, U01-02.d | U01-02.a; C1 (2.123) | U01 líneas 62–75; Adenda U01 líneas 5–14; CE14 | Construir la filtración de mensajes y su crecimiento |
| `A-EQ-04` | \(T_{s,u}W_i(u)=W_i(s)\) para \(s\le u\); \(\sigma(W_i(s))\subseteq\sigma(W_i(u))\) | \(W_i\) es mensaje marcado; \(\bot\) queda fijo; \(s,u\) finitos | U01-02.b, U01-02.d | `A-EQ-02`, `A-EQ-03` | U01 líneas 62–75; Adenda U01 líneas 5–14; CE14 | Demostrar la inclusión de filtraciones y el contraejemplo de instantánea |
| `A-EQ-05` | Con prioridad fija, la elección de \(i\) es \(\{M_i(u)=1\}\cap\bigcap_{j\succ i}\{M_j(u)=0\}\). Con prioridad por recepción se usan los sucesos de comparación de marcas recibidas. La salida es \(\widehat Y=f(\widehat\theta_u,\Phi_u)\) | Candidatos numerables; prioridades comparables y observables, desempate y máximo o política alternativa medible; \(f\) conjuntamente medible; artefacto y características medibles al corte | U01-02.c, U01-03.a | A-EQ-02–03 y medibilidad producto usada en C1 | U01 líneas 62–75 y 81–87; adenda U01 líneas 16–20; CE05, CE06 | Probar medibilidad de la selección y de la composición; separar salida y auditoría |
| `A-EQ-06` | \(\widetilde{\mathcal G}_u^{\mathrm{disp}}=\pi_\Omega^{-1}\mathcal G_u^{\mathrm{disp}}\vee\sigma(R_{\le u})\); \(\mathcal G_u^{\mathrm{ret}}=\mathcal G_u^{\mathrm{disp}}\vee\sigma(R^{\mathrm{post}})\); en cortes discretos, adaptación a \(\mathcal G_n\) y previsibilidad mediante \(\mathcal G_{n-1}\) | \(R_{\le u}\) es la semilla o el historial de sorteos autorizados disponible al corte; usar la filtración ampliada si corresponde; régimen retrospectivo declarado; auditoría separada de disponibilidad para emitir | U01-03.b–e, U01-05.a–c | `A-EQ-03`, `A-EQ-05`; U01-03 | U01 líneas 89–99 y 120–137; adenda U01 líneas 28–32; CE06, CE07, CE13 | Modelar aleatorización, adaptación y regímenes; separar aleatoriedad interna, ley del objetivo y oráculo |
| `A-EQ-07` | \(\Phi(s;u)\); media de ventana \(\lvert\mathcal N_s\rvert^{-1}\sum_{i\in\mathcal N_s}X_i\); interpolación \((1-\alpha)D_p+\alpha D_q\); normalización \((x-\widehat\mu)/\widehat\sigma\) | Índices, estadísticos y selección medibles en \(u\); \(\widehat\sigma>0\) o convenio declarado; cobertura, versión y denominador declarados; justificar procedencia de los insumos y del ajuste | U01-04.a–e | `A-EQ-03`, `A-EQ-05`; §2.1 (2.6)–(2.8); C1 (2.121) | U01 líneas 101–118; adenda U01 líneas 22–29; CE08–CE12 | Fijar condiciones de admisibilidad de ventanas, interpolación, normalización y agregación |
| `A-EQ-08` | \(Y_{n,h}=Y_{k,v_*}\), \(I_k=[a_k,b_k)\); el caso del promedio físico ideal se desarrolla en B-EQ-01 | Índice, soporte, corte y versión de verificación declarados | U01-05.a–c; enlace con U02-01 | `A-EQ-01`; C1 (2.132); U02-01 | U01 líneas 120–137; U02 líneas 9–27; CE15 | Fijar el objeto; la descomposición física completa se desarrolla en B y no se duplica aquí |

### A.2. Demostraciones

#### A-DEM-01 — Filtración mediante mensajes marcados (U01-02.b/d)

**Afirmaciones.** U01-02.b y U01-02.d. **Destino.** Cuerpo principal. CE14 se incluye como observación desarrollada.

1. Fijar el catálogo nominal \(\mathcal J\), la información inicial \(\mathcal K_0\) y \(A_i,D_i\). La llegada \(M_i(u)\) es la preimagen de \((-\infty,u]\). Antes de recibir basta observar la ausencia. Al recibir, \(W_i(u)\) requiere que la marca efectiva \(A_i\) quede observable y registrada.
2. Dar al espacio de mensajes la \(\sigma\)-álgebra producto en los pares y añadir el punto aislado \(\bot\). Para un conjunto medible de pares \(B\), la preimagen es \(\{A_i\le u\}\cap\{(A_i,D_i)\in B\}\). La preimagen de \(\{\bot\}\) es \(\{A_i>u\}\). Los rectángulos generan la \(\sigma\)-álgebra de los pares.
3. Definir \(\mathcal G_u^{\mathrm{disp}}\) como la \(\sigma\)-álgebra generada por \(\mathcal K_0\) y todos los \(W_i(u)\). Para \(s\le u\), definir el truncamiento \(T_{s,u}\) que deja \((a,d)\) si \(a\le s\) y envía a \(\bot\) en otro caso, con \(\bot\) fijo.
4. Comprobar \(W_i(s)=T_{s,u}(W_i(u))\). Por medibilidad de la composición, \(\sigma(W_i(s))\subseteq\sigma(W_i(u))\) y la inclusión se extiende a las \(\sigma\)-álgebras generadas. Si se usa una codificación binaria, la historia de todas las vistas hasta \(u\) también crece por inclusión de generadores, aunque dos instantáneas aisladas pueden perder información.
5. Para CE14, tomar \(\Omega=\{\omega_0,\omega_2\}\) con masa \(1/2\), \(D=7\), \(A(\omega_0)=0\), \(A(\omega_2)=2\). La instantánea \(V(u)=(M(u),M(u)D)\) da \(V(1)\in\{(1,7),(0,0)\}\) y \(V(2)=(1,7)\) en ambas realizaciones. Así \(\sigma(V(1))=\mathcal P(\Omega)\) y \(\sigma(V(2))\) es trivial; no hay recuperación casi segura de \(V(1)\) desde \(V(2)\). El mensaje \(W(2)\) sí conserva la marca y permite truncar a \(W(1)\).
6. La prueba prescinde de completitud y de continuidad por la derecha. Exige marcas disponibles como se definieron o un historial completo que permita reconstruir las vistas. Una marca estimada posteriormente requiere evidencia de qué se recibió y cuándo. Una instantánea medible al corte puede perder información temporal.

#### A-DEM-02 — Selección, composición y procedencia (U01-02.c/U01-03.a)

1. Para prioridad fija, el evento de elegir \(i\) es la llegada de \(i\) y la ausencia de todos los candidatos de mayor prioridad. Si la prioridad es temporal, intersectar en su lugar los eventos de no recepción de \(j\) o de prioridad de \(j\) inferior a la de \(i\) bajo marcas observadas y un desempate fijo. Cada comparación se hace en el evento de que ambos llegaron. Son intersecciones numerables de sucesos medibles. Con un conjunto no vacío se elige por máximo si este existe. Si no existe, usar la política alternativa declarada, por ejemplo devolver no selección o elegir la primera llegada de una enumeración fija de candidatos. El estado sin llegadas también se declara.
2. Si \(\widehat\theta_u\) y \(\Phi_u\) son medibles al corte, la pareja es medible en el espacio producto porque la preimagen de un rectángulo es la intersección de las dos preimágenes. Componer con \(f\) conjuntamente medible da la medibilidad de la salida.
3. Separar la conclusión matemática de la auditoría operativa. Una salida puede tener una representación admisible y, a la vez, haber sido calculada con un insumo posterior que se cancela (CE06). La medibilidad de la salida no certifica la procedencia.
4. Usar CE05 para mostrar que la medibilidad separada de las secciones no basta para la medibilidad conjunta. La hipótesis de composición debe ser conjunta, no meramente sección a sección.
5. El corte \(u=1\) admite todas las marcas \(A_i=1-1/i\), \(i\ge2\), aunque ninguna es máxima. La unión numerable de eventos de elección por máximo permite detectar el caso sin máximo. Un ajuste definido por un optimizador abstracto requiere una selección medible o una regla de cálculo medible.

#### A-DEM-03 — Operaciones de preparación y agregación (U01-04)

1. **Ventana.** Si una media requiere una lectura aún no recibida, no puede computarse por esa vía al corte. Un agregado entregado por separado o un valor recuperable con otra información se juzga por su propia procedencia. La fecha nominal de la ventana tampoco decide si sus insumos llegaron.
2. **Interpolación.** Con extremos \(p<s<q\), accesos \(A_p,A_q\le u\) y selección de \(p,q\) basada solo en la historia al corte, la combinación lineal es medible. La condición \(q>s\) no implica \(q>u\); elegir el siguiente valor válido con el archivo completo puede filtrar información.
3. **Normalización e imputación.** Un ajuste sobre el archivo final puede incorporar información posterior, como en CE10. Para negar la existencia de una representación al corte casi seguramente, dar masa positiva a ambos futuros con la misma vista pasada. CE06 distingue salida medible y ejecución con acceso indebido. Un archivo final puede servir para reconstruir versiones admisibles si conserva sus marcas y procedencia. Declarar política de imputación, faltantes, versión y dispersión nula.
4. **Agregación.** Una suma diaria completa no se vuelve disponible por llevar la marca del inicio del día. El parcial, el pronóstico del total y el total final son variables distintas. Si el denominador es aleatorio, debe declararse su cobertura y el caso cero.
5. **Etiquetas y ajuste.** Para un ajuste en \(\tau\), cada etiqueta debe corresponder a una versión admisible a \(\tau\). Un origen anterior no garantiza que su objetivo, que puede cubrir una ventana posterior, esté disponible. La selección de variables e hiperparámetros que depende de datos forma parte del estado ajustado.
6. **Límites.** Las condiciones son de información y de ejecución; la elección concreta de ventanas, transformaciones y parámetros para los experimentos se documenta en Metodología.

#### A-DEM-04 — Regímenes, adaptación y referencia oracular (U01-05)

1. Definir el régimen operativo por una regla admisible respecto de \(\mathcal G_{u_n}^{\mathrm{disp}}\), ampliada si corresponde con semilla o sorteos ya disponibles. Sus entradas, versión y ajuste deben acreditar procedencia y el cálculo debe terminar para \(e_n\). La verificación posterior evalúa la emisión ya fijada.
2. Definir la reconstrucción retrospectiva como el cálculo con las entradas que reproducen el estado al corte histórico. Para acreditar igualdad trayectoria a trayectoria se requieren la regla realmente usada y los sorteos relevantes o sus resultados guardados. Reproducir la ley de salida no reproduce una realización individual: dos ejecuciones pueden compartir la misma ley y diferir en la trayectoria.
3. Definir el régimen con información retrospectiva adicional por \(\mathcal G_u^{\mathrm{ret}}=\mathcal G_u^{\mathrm{disp}}\vee\sigma(R^{\mathrm{post}})\). Si \(R^{\mathrm{post}}\) incluye el objetivo o lo revela trivialmente, la regla que devuelve \(Y\) es admisible para ese conjunto, pero es una referencia oracular, no una prueba de anticipación.
4. Distinguir la geometría de una retrotrayectoria de la cronología de disponibilidad de los campos. Una trayectoria con llegada futura puede calcularse ex ante si los campos necesarios ya están disponibles y el cálculo termina antes de emitir; la misma llegada reconstruida con un campo consolidado posterior pertenece al tercer régimen (CE13).
5. **Adaptación y previsibilidad.** En los cortes discretos, un proceso \(Z_n\) es adaptado si \(Z_n\) es \(\mathcal G_n\)-medible para todo \(n\), y previsible si es \(\mathcal G_{n-1}\)-medible para \(n\ge1\). Un bit recibido justo en \(u_n\), independiente de la historia anterior y no degenerado, es un ejemplo de dato adaptado sin previsibilidad. Con semilla se usa la filtración ampliada declarada. La retención de sorteos garantiza su inclusión temporal, mientras su independencia cumple una función distinta al evaluar costos. La no anticipación controla la información al corte y admite dependencia respecto del objetivo. \(R_{\le u}\) describe la aleatoriedad interna y \(Q_n\) la ley condicionada del objetivo.
6. **Ampliación por unión frente a sustitución.** La ampliación \(\mathcal G_u^{\mathrm{disp}}\vee\sigma(R^{\mathrm{post}})\) garantiza inclusión de información, pero no sustituye entradas ni borra dependencias. Reemplazar una entrada operativa por su versión consolidada no produce automáticamente el mismo cálculo; hay que declarar la sustitución, su justificación y su efecto sobre la ley de salida. La unión es una operación monótona; la sustitución es una intervención sobre el registro y requiere análisis propio.
7. **Límites.** Las latencias y versiones de fuentes concretas requieren evidencia específica. La formulación no asigna a la tesis un régimen empírico concreto.

### A.3. Contraejemplos en el cuerpo principal

| Contraejemplo | Desarrollo asociado | Función en el cuerpo | Decisión de exposición |
| --- | --- | --- | --- |
| CE01 | `A-EQ-01` | Distinguir validez, acceso, emisión y verificación | Cuerpo principal; único ejemplo de relojes |
| CE02 | `A-EQ-02` | Distinguir cero auténtico de ausencia | Cuerpo principal; breve |
| CE04 | `A-EQ-03` | Mostrar que una ventana puede ser admisible y no formar filtración | Cuerpo principal; se referencia desde CE14 |
| CE14 | `A-EQ-03`, `A-EQ-04` | Instantánea binaria que pierde información | Cuerpo principal como observación desarrollada |
| CE05 | `A-EQ-05` | Medibilidad separada insuficiente para composición | Cuerpo principal; prueba lógica |
| CE06 | `A-EQ-05` | Salida medible con acceso indebido | Cuerpo principal; auditoría |
| CE07 | `A-EQ-06` | Dependencia legítima sin fuga de información | Cuerpo principal; breve |
| CE08 | `A-EQ-07` | Ventana centrada y retardo de recepción | Cuerpo principal |
| CE10 | `A-EQ-07` | Normalización con estadísticos del archivo final | Cuerpo principal; cálculo mínimo |
| CE12 | `A-EQ-07` | Etiqueta posterior y selección retrospectiva | Cuerpo principal |
| CE13 | `A-EQ-06`, `A-EQ-08` | Misma llegada, distinto régimen informativo | Cuerpo principal; cierre de A |

CE03, CE09 y CE11 se conservan en el registro y se referencian cuando aclaran una distinción; no se repiten como desarrollos independientes. Los catorce casos CE01–CE14 permanecen en `CODEX/REGISTRO_CONTRAEJEMPLOS_C2.md` y en los informes de U01.

### A.4. Figuras

#### FIG-A1 — Relojes, corte informativo y disponibilidad

- **Necesidad.** Propuesta para visualizar simultáneamente cronología de validez y de acceso.
- **Objetivo científico.** Mostrar un producto de validez futura que ya se recibió al corte y una observación de validez pasada que aún no llegó.
- **Construcción matemática.** Línea temporal con \(u_n=08{:}00\), \(e_n=08{:}05\), observación marcada a las 07:00 con \(A_i=08{:}20\), producto numérico válido a las 10:00 con \(A_j=07{:}50\), y objetivo \(I_k=[09{:}00,10{:}00)\).
- **Datos analíticos.** CE01. Antelación al inicio/cierre: 60/120 min desde el corte y 55/115 min desde la emisión. El producto recibido es admisible si corresponde a la versión declarada. La observación pasada llega después de emitir.
- **Paneles y variables.** Panel único con eje horario y carriles de validez y acceso efectivo. La adquisición, publicación y verificación solo se marcan si se especifican sus fechas sintéticas. Identificar \(u_n,e_n\) por líneas verticales y \(I_k\) por una banda.
- **Unidades y convenciones.** Tiempo en horas y minutos; marcas crecientes hacia la derecha; una marca con igual tiempo se ordena por la convención documentada.
- **Controles reproducibles.** Verificar \(07{:}50<08{:}00<08{:}05<08{:}20\), la posición de las dos marcas de validez y las cuatro antelaciones expresadas en minutos.
- **Afirmaciones asociadas.** U01-01.a, U01-01.b; `A-EQ-01`.
- **Justificación.** Una tabla de relojes puede enumerar definiciones, pero la figura muestra de inmediato por qué la validez futura no es una fuga y por qué una observación pasada puede faltar.

**Transición a B.** Una vez fijado qué información existe al corte, queda definir qué registro se predice y qué ley lo describe.

## Bloque B — Objetivo, ley condicionada y propagación

**Pregunta rectora.** ¿Qué se predice, con qué ley y qué propiedades se conservan al transformar, agregar o propagar?

### B.1. Secuencia de ecuaciones

| ID | Expresión | Hipótesis | Afirmaciones | Dependencias | Localizador | Función |
| --- | --- | --- | --- | --- | --- | --- |
| `B-EQ-01` | \(Y_{n,h}=Y_{k,v_*}\), \(I_k=[a_k,b_k)\). Para el promedio físico \(Y_{\mathrm{fis}}=Y_{\rm pas}+Y_{\rm rem}\), \(Y_{\rm pas}=\lvert I_k\rvert^{-1}\int_{I_k\cap(-\infty,u_n]}\rho(t)\,\mathrm dt\). Si \(Y_{\rm pas}\) es conocido al corte, \(Q_{n,\mathrm{fis}}(\omega,B)=\int \mathbf1_B(Y_{\rm pas}(\omega)+r)Q_{n,\mathrm{rem}}(\omega,\mathrm dr)\) | Versión del registro fijada; promedio ideal sobre soporte con duración positiva; \(\rho\) integrable en ese soporte; \(Y_{\rm pas}\) \(\mathcal G_n\)-medible y \(Q_{n,\mathrm{rem}}\) núcleo regular condicionado al mismo corte | U02-01.a, U02-01.b | `A-EQ-01`, `A-EQ-08`; C1 (2.132) | U02 líneas 9–27; CE15 | Separar registro objetivo y promedio ideal, y dar la ley al corte de este último cuando su parte transcurrida se conoce |
| `B-EQ-02` | \(\mathbf Y_n=(Y_{n,h_1},\ldots,Y_{n,h_H})\); \(g_w(\mathbf y)=\sum_j w_jy_j\), \(M(\mathbf y)=\max_jy_j\), \(N_b(\mathbf y)=\sum_j\mathbf1_{\{y_j>b\}}\), \(D_b(\mathbf y)=\lambda(\bigcup_{j:y_j>b}I_j)\) | \(H<\infty\); pesos fijos no negativos de suma uno; ventanas medibles; umbral \(b\) declarado | U02-02.a, U02-02.c | `B-EQ-01`; §2.1 (2.6)–(2.8) | U02 líneas 29–44; CE17 | Fijar funcionales y su medibilidad |
| `B-EQ-03` | \(\sum_jw_j A_j=\langle\rho\rangle_I\) para toda trayectoria acotada medible si y solo si \(\sum_j(w_j/\ell_j)\mathbf1_{I_j}=\mathbf1_I/\lvert I\rvert\) casi por doquier. Para una partición, \(w_j=\ell_j/\lvert I\rvert\) | Familia finita de ventanas medibles de duraciones \(\ell_j\in(0,\infty)\); pesos fijos; \(0<\lvert I\rvert<\infty\); la partición cubre \(I\) sin solapamiento positivo ni exceso fuera de \(I\), salvo conjuntos nulos. Para cada trayectoria usada deben existir las integrales | U02-02.b | B-EQ-02; §2.1 (2.6)–(2.8); C1 (2.120)–(2.121) para separar el registro y el caso con caudal | U02 líneas 46–62; CE16 | Reconstruir agregaciones temporales, caracterizar pesos y separar promedio físico de registro procesado |
| `B-EQ-04` | \(Q_{n,j}(\omega,B)=Q_n(\omega,\pi_j^{-1}B)\); \(Q_{n,g}(\omega,C)=Q_n(\omega,g^{-1}C)\); \(\mathbb P(M>b\mid\mathcal G_n)=1-Q_n(\omega,(-\infty,b]^H)\); \(\mathbb E[g_w(\mathbf Y_n)\mid\mathcal G_n]=\sum_jw_j\mathbb E[Y_{n,h_j}\mid\mathcal G_n]\) | Núcleo regular \(Q_n\) de \(\mathbf Y_n\) al corte; funcional \(g\) boreliano; espacio boreliano estándar para asegurar existencia; los objetivos de la identidad de medias son \(L^1\), con pesos acotados \(\mathcal G_n\)-medibles | U02-03.a, U02-03.b, U02-03.c | C1 (2.122), (2.130)–(2.132) | U02 líneas 64–96; CE18 | Obtener leyes imagen y eventos de funcionales |
| `B-EQ-05` | \(\mathbb P(A\cup B)=p_1+p_2-q_{12}\), \(\max(0,p_1+p_2-1)\le q_{12}\le\min(p_1,p_2)\); \(q^-_F(p)\le x\iff p\le F(x)\) | Indicadores con probabilidades marginales \(p_1,p_2\) e intersección \(q_{12}\); \(0<p<1\) para la inversa generalizada; CDF continua por la derecha | U02-03.c, U02-03.d | Inclusión–exclusión y no negatividad de celdas para las cotas; definición de CDF para la inversa generalizada; B-EQ-04 permite aplicar ambas a leyes al corte | U02 líneas 64–96; CE18, CE40 | Mostrar que las marginales no fijan la conjunta y qué sí fija la CDF |
| `B-EQ-06` | \(\varphi(\mathbb E[Y\mid\mathcal G_n])\le\mathbb E[\varphi(Y)\mid\mathcal G_n]\) | \(\varphi\) convexa y finita en un intervalo que contiene \(Y\) y su media condicional; \(Y,\varphi(Y)\in L^1\) | U02-04.a | C1 (2.131)–(2.132) | U02 líneas 98–108; CE19 | Base de Jensen y de la retransformación |
| `B-EQ-07` | \(\mathbb E[Y\mid\mathcal G_n]=e^{m_Z}\mathbb E[e^{Z-m_Z}\mid\mathcal G_n]\ge e^{m_Z}\), \(Z=\log Y\), \(m_Z=\mathbb E[Z\mid\mathcal G_n]\) | \(Y>0\) casi seguramente; \(Y,Z\in L^1\); exponencial interpretada bajo la ley condicional; normalidad solo si se postula | U02-04.b; CC2-04 | `B-EQ-06`; C1 (2.131)–(2.132) | U02 líneas 109–118; Adenda U02 líneas 5–15; CE19 | Retransformar la media logarítmica sin exigir normalidad |
| `B-EQ-08` | \(g(x)\in\mathcal Q_{F_{g(Y)}}(p)\) para \(x\in\mathcal Q_{F_Y}(p)\). Si \(q=q^-_{F_Y}(p)\), entonces \(g(q-)\le q^-_{F_{g(Y)}}(p)\le g(q)\), con igualdad con \(g(q)\) si \(g\) es continua por la izquierda en \(q\) | \(g:\mathbb R\to\mathbb R\) no decreciente; \(0<p<1\); \(g(q-)=\lim_{x\uparrow q}g(x)\) | U02-04.c | B-EQ-05 y definición del conjunto de cuantiles | U02 líneas 119–133; adenda U02 líneas 17–44; CE20, CE21 | Transformar cuantiles y delimitar la equivarianza |
| `B-EQ-09` | \(\mathbb E[S_{j+1}\mid\mathcal G_n]=\mathbb E[m_j(\omega,S_j)\mid\mathcal G_n]\); caso afín \(\bar S_{j+1}=A_j\bar S_j+b_j\) | \(\mathcal G_n\subseteq\mathcal F_0\subseteq\mathcal F_1\subseteq\cdots\), \(S_j\) adaptado, \(S_{j+1}\) integrable y \(\mathbb E[S_{j+1}\mid\mathcal F_j]=m_j(\omega,S_j)\); en el caso afín, \(S_j\in L^1\), coeficientes \(\mathcal G_n\)-medibles finitos y productos y traslaciones integrables por componente | U02-05.b | C1 (2.131), torre y extracción | U02 líneas 150–163; adenda U02 líneas 46–67; CE22, CE23 | Iterar medias y separar criterios suficientes |
| `B-EQ-10` | \(\mu_{j+1}(\omega,B)=\int L_j(\omega,s,B)\,\mu_j(\omega,\mathrm ds)\); ley del camino por composición de núcleos | \(L_j\) núcleo de probabilidad de \((\Omega\times E_j,\mathcal G_n\otimes\mathcal E_j)\) a \((E_{j+1},\mathcal E_{j+1})\). \(\mathbb E[\mathbf1_{\{S_{j+1}\in B\}}\mid\mathcal F_j]=L_j(\omega,S_j,B)\) para todo \(B\); \(\mu_j\) ley regular al corte | U02-05.c | Filtración auxiliar y torre de B-EQ-09; C1 (2.131)–(2.132) | U02 líneas 165–173; adenda U02 líneas 69–85 | Propagar leyes, declarar medibilidad conjunta y conservar dependencia |
| `B-EQ-11` | Directa \(f_j(\Phi_n)\); recursiva, reiterar una regla de un paso actualizando la historia de entrada con los resultados previos; salida múltiple \(F(\Phi_n)\in\mathbb R^H\); híbrida, combinar reglas de horizonte y resultados producidos en pasos previos | Reglas conjuntamente medibles; covariables futuras admisibles; una salida vectorial no especifica un núcleo conjunto | U02-05.a | `A-EQ-05`, `A-EQ-06`; U02-05 | U02 líneas 135–149 | Distinguir estrategias multihorizonte y acoplamiento |

### B.2. Demostraciones

#### B-DEM-01 — Reconstrucción de agregaciones temporales (U02-02.b)

1. Escribir \(A_j=\ell_j^{-1}\int_{I_j}\rho(t)\,\mathrm dt\). La combinación \(\sum_jw_j A_j\) integra \(\rho\) contra \(\sum_jw_j\mathbf1_{I_j}/\ell_j\), y el promedio grueso integra contra \(\mathbf1_I/|I|\). En el ejemplo ideal de B-EQ-01, si la parte transcurrida es conocida, obtener la ley al corte trasladando el núcleo de la parte restante por \(Y_{\rm pas}(\omega)\). La integración con ese parámetro medible se justifica primero por indicadores de rectángulos en la información y el resultado y luego por clase monótona. Si la parte transcurrida no es observable, permanece en la incertidumbre. Un registro procesado puede requerir otro operador.
2. **Suficiencia general.** Si la suma de densidades coincide con \(\mathbf1_I/\lvert I\rvert\) en casi todo punto, integrar contra \(\rho\) da la identidad para toda trayectoria integrable. Esta es la condición general de igualdad de densidades; la partición es solo un caso particular.
3. **Necesidad general.** Si la identidad vale para toda \(\rho\) acotada medible, tomar indicadores de los conjuntos donde la diferencia de densidades es positiva y negativa. La integral de la diferencia contra esos indicadores debe anularse; ambos conjuntos tienen medida nula. Así la igualdad de densidades es necesaria.
4. **Partición.** Para \(w_j=\ell_j/|I|\), la densidad suma las multiplicidades. Se requiere cubrir \(I\) una sola vez casi en todas partes y no añadir tramos exteriores de medida positiva. Para otros pesos cuenta la suma efectiva por tramo. Un hueco de medida positiva impide la reconstrucción universal.
5. CE16: dos trayectorias \((0,2,0)\) y \((2,0,2)\) dan las mismas medias en \([0,2)\) y \([1,3)\), pero medias \(2/3\) y \(4/3\) en \([0,3)\). Ningún funcional de los dos registros recupera la media gruesa para ambas.
6. **Promedio físico y registro.** El promedio uniforme usa la medida temporal de §2.1. C1 (2.121) usa la medida de caudal normalizado. Coinciden con caudal positivo constante. En el caso ponderado, si \(I_j\) particionan \(I\) y cada promedio tiene caudal integral positivo, usar pesos \(\int_{I_j}q_a/\int_Iq_a\) con el mismo integrando y la misma referencia de volumen. Un subintervalo de masa de caudal nula carece de promedio definido y se omite de la suma. Declarar integrabilidad del producto, cobertura y denominador. Para una duración de registros excedentes se mide la unión de las ventanas activas. La suma de longitudes coincide si y solo si el solapamiento de esas ventanas es nulo en medida. Un supremo físico y la duración física pueden diferir entre trayectorias con los mismos agregados, incluso si la continuidad permite igualar supremo puntual y esencial. El registro procesado puede incluir filtrado, retención, calibración o imputación.
7. **Hipótesis y límites.** La identidad no se extiende a cualquier transformación del registro. Si el operador de observación no es lineal o depende de la trayectoria, hay que componerlo explícitamente y declarar su efecto.

#### B-DEM-02 — Leyes imagen, dependencia y cuantiles (U02-03)

1. Partir del núcleo regular \(Q_n\) de \(\mathbf Y_n\). Una proyección, una combinación finita y el máximo son continuos en los registros reales. El recuento y la duración etiquetada son borelianos porque dependen de un patrón finito de indicadores de excedencia y a cada patrón corresponde un valor fijo. Para una coordenada o un funcional boreliano \(g\), definir \(Q_{n,j}\) y \(Q_{n,g}\) por preimagen. Cada uno es una probabilidad y medible en \(\omega\).
2. Para el máximo usar el complemento del ortante inferior cerrado: \(\mathbb P(M>b\mid\mathcal G_n)=1-Q_n(\omega,(-\infty,b]^H)\). Para dos eventos, por inclusión–exclusión su unión vale \(p_1+p_2-q_{12}\). Las masas de las cuatro celdas son \(q_{12},p_1-q_{12},p_2-q_{12},1-p_1-p_2+q_{12}\); exigir que sean no negativas produce las cotas de Fréchet y permite realizarlas con esas mismas celdas.
3. **Media ponderada.** Extraer los pesos \(w_j\) acotados y \(\mathcal G_n\)-medibles con \(Y_{n,h_j}\in L^1\), y sumar. Con pesos aún inciertos, la ley conjunta de pesos y objetivos basta para calcular la distribución de su combinación. Para calcular solo su esperanza bastan los momentos condicionales mixtos bien definidos, o una factorización justificada. La esperanza de \(N_b\) se reconstruye desde las marginales. La de \(D_b\) se obtiene por suma de duraciones ponderadas si las ventanas son disjuntas en medida. Con solapamiento, se requieren las probabilidades de unión que correspondan.
4. CE18: fijar dos Bernoulli de parámetro \(1/2\) y variar solo la intersección. Las masas conjuntas en \(00,01,10,11\) son \((q_{12},1/2-q_{12},1/2-q_{12},q_{12})\). La probabilidad de al menos una excedencia es \(1-q_{12}\), que toma \(1/2,3/4,1\) para igualdad, independencia y complementariedad. Las marginales y la media esperada de la trayectoria permanecen iguales.
5. Para la CDF, demostrar \(q^-_F(p)\le x\iff p\le F(x)\). La continuidad por la derecha da \(F(q^-_F(p))\ge p\). Todos los cuantiles inferiores determinan la CDF; un número finito de niveles no.
6. CE40: dos leyes con el mismo cuantil inferior en todos los niveles declarados pueden diferir en la CDF y en la probabilidad de exceder \(3/2\).
7. **Hipótesis y límites.** La ley conjunta basta para todos los funcionales; una colección de marginales solo basta para funcionales cuya ley o riesgo dependa de esas marginales. La identificación de la conjunta requiere restricciones adicionales.

#### B-DEM-03 — Jensen y retransformación logarítmica (U02-04.a/b; CC2-04)

1. Aplicar Jensen condicional a cada medida \(Q_n(\omega,\cdot)\). La convexidad estricta da igualdad solo donde la ley condicional es puntual, bajo las hipótesis de integrabilidad.
2. Para \(Y>0\), escribir \(Z=\log Y\) y \(m_Z=\mathbb E[Z\mid\mathcal G_n]\). La identidad algebraica es \(Y=e^{m_Z}e^{Z-m_Z}\).
3. Para justificar la extracción de \(e^{-m_Z}\), truncar \(H=e^{-m_Z}\) por \(H\wedge r\), extraer el factor acotado y usar convergencia monótona condicional cuando \(r\to\infty\). Resulta \(\mathbb E[e^{Z-m_Z}\mid\mathcal G_n]=e^{-m_Z}\mathbb E[Y\mid\mathcal G_n]<\infty\) casi seguramente.
4. La finitud casi segura del factor no exige que \(e^{Z-m_Z}\) sea integrable en el espacio completo. Por Jensen, el factor es al menos uno y la media geométrica \(e^{m_Z}\) es una cota inferior de la media aritmética.
5. **CE19.** Para \(Y\in\{1,9\}\) equiprobable, \(m_Z=\log3\), la media geométrica es 3, la aritmética 5 y el factor es \(5/3\). Ilustra la identidad general de retransformación.
6. **Caso normal.** Si \(Z\mid\mathcal G_n\sim\mathcal N(m_Z,s_Z^2)\), completar el cuadrado da \(e^{s_Z^2/2}\). La hipótesis es sobre la distribución al corte. Una distribución lognormal marginal de \(Y\) no justifica aplicarla condicionalmente.
7. **CC2-04, demostración complementaria.** Tomar información trivial y dos leyes simétricas centradas de varianza uno. La ley \(A\) da masas \(1/2\) a \(\pm1\) y \(M_A=\cosh1<e^{1/2}\), pues \(\log\cosh1=\int_0^1\tanh x\,\mathrm dx<1/2\). La ley \(B\) da masas \(1/(2b^2)\) a \(\pm b\) y \(1-1/b^2\) a 0 para \(b>1\). Entonces \(M_B=1+(\cosh b-1)/b^2\), que supera \(e^{1/2}\) para \(b\) suficientemente grande. Usar peso \(p=(e^{1/2}-M_A)/(M_B-M_A)\in(0,1)\) para \(B\) y \(1-p\) para \(A\). La mezcla discreta conserva media cero y varianza uno y satisface \(\mathbb E[e^Z]=e^{1/2}\). Con \(Y=e^Z\) se cumplen las hipótesis de retransformación. La igualdad del valor de la corrección no caracteriza la normalidad. Ver consolidación §4 y adenda U02 §1.
8. **Límites.** Se requiere \(Y,Z\in L^1\) y una unidad o referencia positiva para el logaritmo. La identidad es condicional; la integrabilidad global del factor no se presupone.

#### B-DEM-04 — Transformación del cuantil inferior (U02-04.c)

1. Para todo \(x\in\mathcal Q_{F_Y}(p)\), la monotonía da \(\{g(Y)<g(x)\}\subseteq\{Y<x\}\) y \(\{Y\le x\}\subseteq\{g(Y)\le g(x)\}\).
2. Por probabilidad, \(F_{g(Y)}(g(x)^-)\le F_Y(x^-)\le p\le F_Y(x)\le F_{g(Y)}(g(x))\). Esto prueba \(g(x)\in\mathcal Q_{F_{g(Y)}}(p)\). En particular, con \(q=q^-_{F_Y}(p)\), la selección inferior transformada es a lo sumo \(g(q)\).
3. Para \(t<g(q-)\) existe \(x<q\) con \(t<g(x)\). Entonces \(\{g(Y)\le t\}\subseteq\{Y<x\}\) y \(F_{g(Y)}(t)\le\mathbb P(Y<x)\le F_Y(x)<p\). Esto da \(g(q-)\le q^-_{F_{g(Y)}}(p)\). Si \(g(q-)=g(q)\) se obtiene la igualdad de las selecciones.
4. CE20: \(Y\sim\mathrm{Unif}(0,2)\), \(p=1/2\), \(g(x)=x+\mathbf1_{\{x\ge1\}}\). El conjunto de medianas transformado es \([1,2]\), la selección inferior es 1 y \(g(q)=2\). CE21: \(g(x)=\lfloor x\rfloor\) da conjunto \([0,1]\), selección inferior 0 y \(g(q)=1\).
5. **Límites.** La pertenencia al conjunto no implica que la selección inferior conmute con \(g\). La continuidad por la izquierda es suficiente para la igualdad de la selección inferior.

#### B-DEM-05 — Iteración de medias (U02-05.b)

1. Sean \(\mathcal G_n\subseteq\mathcal F_0\subseteq\mathcal F_1\subseteq\cdots\) y \(S_j\) adaptado. Por ejemplo, \(\mathcal F_j=\mathcal G_n\vee\sigma(S_0,\ldots,S_j)\) es una historia auxiliar. No se incorpora la observación posterior al conjunto operativo de emisión. Con \(S_0\) adaptado, \(\mathcal F_0=\mathcal G_n\) es el caso de estado inicial conocido y su ley inicial es puntual. Aplicar la torre con \(S_{j+1}\) integrable.
2. Si \(\mathbb E[S_{j+1}\mid\mathcal F_j]=m_j(\omega,S_j)\), obtener \(\mathbb E[S_{j+1}\mid\mathcal G_n]=\mathbb E[m_j(\omega,S_j)\mid\mathcal G_n]\), con \(m_j\) medible respecto de la información inicial y del estado.
3. Para \(m_j(\omega,s)=A_j(\omega)s+b_j(\omega)\) con \(S_j\in L^1\), coeficientes finitos conocidos al corte y cada producto y traslación integrables, extraer factores: \(\bar S_{j+1}=A_j\bar S_j+b_j\). Si \(S_j\) ya se conoce al corte, \(m_j(\omega,S_j)\) es medible respecto de \(\mathcal G_n\) y se puede aplicar directamente.
4. CE22: \(S_0=0\), \(S_{j+1}=S_j^2+\varepsilon_{j+1}\) con innovaciones iid equiprobables en \(\{0,2\}\). La media exacta a dos pasos es 3 y realimentar la media da 2. La diferencia es \(\operatorname{Var}(S_1)=1\).
5. CE23: \(S_0\) equiprobable en \(\{-1,1\}\), \(S_1=S_0^2\). La media exacta es 1; evaluar la transición en la media inicial da 0. La incertidumbre está en el estado inicial.
6. **Límites.** Son criterios suficientes. Una transformación no lineal puede dar igualdad para leyes particulares. Coeficientes futuros inciertos requieren su ley conjunta o condiciones adicionales.

#### B-DEM-06 — Propagación de leyes mediante núcleos (U02-05.c)

1. Suponer que \(L_j(\omega,s,\cdot)\) es una probabilidad y que para cada \(B\in\mathcal E_{j+1}\), \(L_j(\cdot,\cdot,B)\) es \(\mathcal G_n\otimes\mathcal E_j\)-medible. Adoptar la hipótesis de transición \(\mathbb E[\mathbf1_{\{S_{j+1}\in B\}}\mid\mathcal F_j]=L_j(\omega,S_j,B)\) casi seguramente para cada \(B\). Sea \(\mu_j\) una versión regular de la ley del estado al corte. La medibilidad conjunta es una hipótesis del núcleo.
2. Aplicar torre y la definición de \(\mu_j\): \(\mu_{j+1}(\omega,B)=\int L_j(\omega,s,B)\mu_j(\omega,\mathrm ds)\).
3. Para justificar la dependencia en \(\omega\), empezar con \(1_A(\omega)1_C(s)\), \(A\in\mathcal G_n\), \(C\in\mathcal E_j\). Extraer \(1_A\) y aplicar la definición de \(\mu_j\) a \(C\). Extender por clase monótona a integrandos acotados conjuntamente medibles.
4. El lado derecho es medible en \(\omega\) para cada \(B\) y define una probabilidad en \(B\) por convergencia monótona. Es un núcleo regular de \(S_{j+1}\).
5. Para el camino finito, usar cilindros. El indicador del camino hasta \(j\) es \(\mathcal F_j\)-medible. Sustituir el último indicador por \(L_j\), usando también la versión de la identidad para integrandos medibles con los parámetros de la historia por clase monótona. Repetir hacia atrás para obtener la ley del camino mediante \(\mu_0\) y los núcleos sucesivos. En espacios borelianos estándar, una clase generadora numerable permite identificar versiones de la ley simultáneamente salvo un conjunto nulo.
6. **Límites.** Se necesita la hipótesis de transición respecto de la historia auxiliar. Covariables futuras no observadas deben incorporarse al estado o integrarse bajo su ley condicional conjunta. Sustituirlas por una trayectoria fija es un cálculo condicionado adicional.

#### B-DEM-07 — Estrategias multihorizonte (U02-05.a)

1. Distinguir la forma de producir horizontes: directa, recursiva, salida múltiple o híbrida. La distinción no es una jerarquía de rendimiento.
2. Una salida vectorial de puntos o resúmenes marginales no especifica por sí sola un núcleo conjunto. Para evaluar un funcional de la trayectoria se requiere una ley conjunta, un acoplamiento declarado o un pronóstico directo del funcional.
3. Un modelo de estado puede realizar pasos intermedios aunque solo se soliciten algunos horizontes. La propagación de leyes no es la evaluación de la transición en un estado medio (CE22–CE23).
4. **Límites.** Las estrategias son representaciones de la tarea; su comparación empírica pertenece a Metodología.

### B.3. Contraejemplos en el cuerpo principal

| Contraejemplo | Desarrollo asociado | Función en el cuerpo | Decisión de exposición |
| --- | --- | --- | --- |
| CE15 | `B-EQ-01` | Separar ventana futura, en curso y concluida | Cuerpo principal; breve |
| CE16 | `B-EQ-03` | Medias solapadas que no identifican la media gruesa | Cuerpo principal; prueba de necesidad |
| CE17 | `B-EQ-02` | Máximo y duración física no identificados por registros agregados | Cuerpo principal; control de funcionales |
| CE18 | `B-EQ-04`, `B-EQ-05` | Marginales idénticas con leyes conjuntas distintas | Cuerpo principal; se reutiliza en D |
| CE19 | `B-EQ-07` | Media geométrica, media aritmética y factor de retransformación | Cuerpo principal; cálculo mínimo |
| CE20, CE21 | `B-EQ-08` | La selección inferior del cuantil no conmuta con una transformación monótona | Cuerpo principal; un solo párrafo con dos casos |
| CE22, CE23 | `B-EQ-09`, `B-EQ-10` | Iterar medias no es propagar leyes; incertidumbre inicial | Cuerpo principal; contraste conjunto |

Los nueve casos CE15–CE23 permanecen completos en el registro y en el informe de U02. CE18 y CE22–CE23 se referencian después en C y D sin volver a demostrarlos. **CC2-04** se aplica en B-DEM-03 y se ubica en el movimiento B.3 de la arquitectura. En este documento la figura se especifica en §B.4.

### B.4. Figuras

#### FIG-B1 — Marginales idénticas, leyes conjuntas distintas

- **Necesidad.** Propuesta para visualizar leyes conjuntas distintas con las mismas marginales.
- **Objetivo científico.** Mostrar que la distribución del máximo, la distribución de la media y la probabilidad de exceder el umbral cambian con el acoplamiento, conservando las dos marginales y la esperanza de la media.
- **Construcción matemática.** Tres copias de una tabla \(2\times2\) para \((Y_1,Y_2)\in\{0,1\}^2\): igualdad, independencia y complementariedad. Masas \((1/2,0,0,1/2)\), \((1/4,1/4,1/4,1/4)\) y \((0,1/2,1/2,0)\). Para cada una, calcular \(\mathbb P(M>1/2)\) y la ley de \((Y_1+Y_2)/2\).
- **Datos analíticos.** CE18. Probabilidades del máximo: \(1/2,3/4,1\). Leyes de la media en \((0,1/2,1)\): \((1/2,0,1/2)\), \((1/4,1/2,1/4)\), \((0,1,0)\). Media esperada de la trayectoria: \(1/2\) en los tres casos.
- **Paneles y variables.** Tres paneles, uno por acoplamiento. En cada uno, mostrar las masas de las celdas \(00,01,10,11\), una marca separada para \(\mathbb P(M>1/2)\) y tres barras para las masas de la media en \(0,1/2,1\). Usar la misma escala de probabilidad en los tres escenarios.
- **Unidades y convenciones.** Masas y probabilidades adimensionales; umbral \(b=1/2\); codificación \(0/1\); colores o tramas consistentes entre paneles.
- **Controles reproducibles.** Verificar que cada tabla suma uno, que las marginales son \(1/2,1/2\) y que la media esperada es \(1/2\). Los valores son racionales exactos.
- **Afirmaciones asociadas.** U02-03.c, U02-03.d; `B-EQ-04`, `B-EQ-05`; se reutiliza en U04-05.
- **Justificación.** Una tabla de marginales puede ser idéntica en los tres casos; la figura muestra que la información conjunta y los funcionales cambian. Es el control visual de CC2-06 y de la separación marginal/conjunta.

**Transición a C.** La ley condicionada describe el resultado posible; decidir exige una pérdida, una acción admisible y un riesgo.

## Bloque C — Pérdida, riesgo y decisión

**Pregunta rectora.** ¿Qué acción es óptima, con qué riesgo y bajo qué condiciones existe una regla medible?

### C.1. Secuencia de ecuaciones

| ID | Expresión | Hipótesis | Afirmaciones | Dependencias | Localizador | Función |
| --- | --- | --- | --- | --- | --- | --- |
| `C-EQ-01` | \(r_n(\omega,a)=\int_E L(\omega,a,y)Q_n(\omega,\mathrm dy)\); \(R(\delta)=\mathbb E[L(\omega,\delta(\omega),Y)]=\mathbb E[r_n(\omega,\delta(\omega))]\); \(\Delta_n(\delta;\omega)=r_n(\omega,\delta(\omega))-r_n(\omega,\delta^\star(\omega))\) | Pérdida no negativa y conjuntamente medible; \(\delta\) \(\mathcal G_n\)-medible; \(Q_n\) núcleo regular; riesgo de referencia finito para restar excesos | U03-01.a, U03-01.b, U03-01.c, U03-01.d | C1 (2.130)–(2.132); U01 | U03 líneas 9–32; CE24, CE33 | Definir riesgo condicionado, poblacional y exceso |
| `C-EQ-02` | \(r_{n,2}(\omega,a)=v_n(\omega)+(a-m_n(\omega))^2\); \(R_2(\delta)=R_2(m_n)+\mathbb E[(\delta-m_n)^2]\) | \(Y\in L^2\); \(m_n=\mathbb E[Y\mid\mathcal G_n]\), \(v_n=\mathbb E[(Y-m_n)^2\mid\mathcal G_n]\); acciones reales | U03-02.a, U03-02.b | C1 (2.133)–(2.135); `C-EQ-01` | U03 líneas 34–54; CE25, CE33 | Minimización cuadrática y descomposición poblacional |
| `C-EQ-03` | \(\min(u,\max(l,m_n))\) para \(A=[l,u]\); punto de \(A\) a distancia mínima de \(m_n\) | \(A\subseteq\mathbb R\) cerrado no vacío; \(m_n\) medible; pérdida cuadrática; para un problema aleatorio se requiere una selección medible de los óptimos | U03-02.c | `C-EQ-02` | U03 líneas 34–54; CE24, CE31 | Decisión cuadrática con acciones restringidas |
| `C-EQ-04` | \(\rho_\tau(u)=\tau u_+ +(1-\tau)(-u)_+\), \(L_\tau(a,y)=\rho_\tau(y-a)\); \(r'_{\tau,-}(a)=F(a^-)-\tau\), \(r'_{\tau,+}(a)=F(a)-\tau\) | \(0<\tau<1\); \(Y\in L^1\); derivación lateral bajo la integral por convergencia dominada | U03-03.a | `C-EQ-01`; U02-04; C1 (2.132) | U03 líneas 56–99; CE26–CE28 | Definir pinball y sus pendientes |
| `C-EQ-05` | \(\mathcal Q_F(\tau)=\{a:F(a^-)\le\tau\le F(a)\}=[q^-_F(\tau),q^+_F(\tau)]\), \(q^-_F(\tau)=\inf\{x:F(x)\ge\tau\}\), \(q^+_F(\tau)=\inf\{x:F(x)>\tau\}\). Para la variable transformada, B-EQ-08 da pertenencia al conjunto y las cotas de la selección inferior | \(0<\tau<1\), \(Y\in L^1\) y acciones reales para pinball. En la aplicación al riesgo transformado se exige \(g(Y)\in L^1\) | U03-03.b, U03-03.c, U03-03.d | C-EQ-04; B-EQ-08 para el caso de la transformación monótona | U03 líneas 82–99; adenda U02 líneas 17–44; CE20/21 y CE26–CE28 | Caracterizar minimizadores, medibilidad y unicidad |
| `C-EQ-06` | \(r_n(1)=c_{\mathrm{FP}}(1-q_n)\), \(r_n(0)=c_{\mathrm{FN}}q_n\); alertar si \(q_n>p^\star\), \(p^\star=c_{\mathrm{FP}}/(c_{\mathrm{FP}}+c_{\mathrm{FN}})\) | Costos finitos, no negativos y conocidos al corte; \(c_{\mathrm{FP}}+c_{\mathrm{FN}}>0\); \(q_n=\mathbb P(J=1\mid\mathcal G_n)\) | U03-04.a, U03-04.c | `C-EQ-01`; U02-03 | U03 líneas 101–130; CE29 | Derivar el umbral de alerta |
| `C-EQ-07` | \(Z_1=C_{\rm FP}\mathbf1_{\{J=0\}}\), \(Z_0=C_{\rm FN}\mathbf1_{\{J=1\}}\), \(r_i=\mathbb E[Z_i\mid\mathcal G_n]\). En \(T=\{r_0=r_1<\infty\}\), el riesgo mezclado es \(r_0+\mathbb E[DZ_1\mid\mathcal G_n]-\mathbb E[DZ_0\mid\mathcal G_n]\). Conserva el mínimo de las acciones fijas si y solo si las dos esperanzas de productos coinciden | Costos no negativos y esperanzas extendidas; selector \(D\in\{0,1\}\) medible en la información ampliada \(\widetilde{\mathcal G}_n\) y admisible; diferencia definida en \(T\) porque ambos productos tienen allí esperanzas condicionales finitas | U03-04.b; U03-04.d | `C-EQ-06`; U01-03; Adenda U03 líneas 85–101 | U03 líneas 101–130; Adenda U03 líneas 85–101; CE30 | Costos aleatorios y aleatorización en el empate; distinguir condición suficiente y condición exacta |
| `C-EQ-08` | \(m_{\mathcal G}=2^N\), \(\operatorname{Var}(Y\mid\mathcal G)=4^N\), \(r_{\mathcal G}(\delta)=4^N+(\delta-2^N)^2\), \(R(\delta^\star)=\mathbb E[4^N]=+\infty\) | \(N\) con masas \(3/4^k\); \(B\) Bernoulli \(1/2\) independiente; \(Y=2^{N+1}B\); \(\mathcal G=\sigma(N)\); pérdida cuadrática | U03-02.d | `C-EQ-02`; C1 (2.130)–(2.133); Adenda U03 líneas 5–81 | Adenda U03 líneas 5–81; CE33 | Mostrar óptimo condicionado único con riesgo poblacional infinito |
| `C-EQ-09` | \(L(\omega,\mathbf a,\mathbf y)=\sum_{j:w_j>0}w_j(\omega)L_j(a_j,y_j)\); \(r_n(\omega,\mathbf a)=\sum_{j:w_j>0}w_j(\omega)r_{n,j}(\omega,a_j)\); \(M_j(\omega)=\arg\min_{a_j\in A_j}r_{n,j}(\omega,a_j)\) si \(w_j(\omega)>0\), y \(M_j(\omega)=A_j\) si \(w_j(\omega)=0\); \(M_{\mathrm{cj}}=A_{\mathrm{cj}}\cap\prod_jM_j\) | Pesos no negativos finitos y conocidos; pérdidas marginales no negativas; mínimos marginales finitos en horizontes activos; \(A_{\mathrm{cj}}\subseteq\prod A_j\); selección medible factible | U03-05.a–d | `C-EQ-01`; C1 (2.131)–(2.132); U02-03; Adenda U03 líneas 103–113 | U03 líneas 132–155; Adenda U03 líneas 103–113; CE31 | Pérdidas separables, restricciones, definición de \(M_j\) y selección medible |
| `C-EQ-10` | \(g(\mathbb E[\mathbf Y_n\mid\mathcal G_n])=\mathbb E[g(\mathbf Y_n)\mid\mathcal G_n]\) si \(g\) es afín e integrable. Para una combinación escalar \(a_g=g(\boldsymbol\delta^\star)\), la optimalidad para el funcional requiere \(a_g\in\arg\min_{a\in A_g} r_{n,g}(\omega,a)\), donde \(r_{n,g}(\omega,a)=\int L_g(\omega,a,z)(g_\# Q_n)(\omega,\mathrm dz)\) | \(g\) boreliana, aplicable al resultado y a la combinación propuesta de acciones; \(L_g\) medible con riesgo definido; \(a_g\) debe ser admisible y medible; una pérdida sobre vectores exige su propio espacio de acciones | U03-05.c | B-EQ-04 para ley imagen; C-EQ-01 para riesgo; C-EQ-09 como contraste con problema vectorial | U03 líneas 132–155; adenda U03 líneas 103–113; consolidación §4, CC2-05; CE32 | Evaluar una combinación de decisiones para el funcional escalar y separar la pérdida vectorial |

### C.2. Demostraciones

#### C-DEM-01 — Riesgo condicionado, riesgo poblacional y exceso (U03-01.b/d)

1. Para una pérdida no negativa conjuntamente medible, probar primero la identidad condicional con \(1_D(\omega)1_B(y)\), \(D\in\mathcal G_n\), \(B\in\mathcal E\). Extender por clase monótona y aproximación de funciones no negativas.
2. Definir \(r_n(\omega,a)\) por integración respecto de \(Q_n\). Componer con \(\delta(\omega)\) y usar torre para obtener \(R(\delta)=\mathbb E[r_n(\omega,\delta(\omega))]\).
3. Si \(\delta^\star\) es una selección medible que minimiza \(r_n(\omega,\cdot)\) casi seguramente, integrar la desigualdad \(r_n(\omega,\delta^\star)\le r_n(\omega,\delta)\) para obtener \(R(\delta^\star)\le R(\delta)\).
4. Definir el exceso \(\Delta_n(\delta;\omega)\ge0\). Cuando \(R(\delta^\star)<\infty\), \(R(\delta)-R(\delta^\star)=\mathbb E\Delta_n(\delta;\omega)\). El exceso es cero si y solo si \(\delta\) minimiza casi seguramente el riesgo condicionado.
5. **Alcanzabilidad y selección.** Que exista el ínfimo no garantiza que se alcance (CE24) y la medibilidad del riesgo por sí sola no garantiza una selección general. En acciones finitas, tomar el mínimo de un número finito de riesgos medibles y elegir el primer minimizador en un orden fijo. Los eventos de elección son intersecciones de comparaciones medibles. Si el mínimo condicionado tiene riesgo global infinito, la comparación poblacional puede ser vacua.
6. **CE33.** La consecuencia científica se explica aquí: un óptimo condicionado único puede coexistir con riesgo poblacional infinito para toda regla. La demostración completa va al material complementario (C-DEM-05).

#### C-DEM-02 — Pérdida cuadrática y acciones restringidas (U03-02.a/c)

1. Para \(Y\in L^2\), definir \(m_n=\mathbb E[Y\mid\mathcal G_n]\) y \(v_n=\mathbb E[(Y-m_n)^2\mid\mathcal G_n]\). Desarrollar \((Y-a)^2=(Y-m_n)^2+2(Y-m_n)(m_n-a)+(m_n-a)^2\).
2. El término cruzado se anula por centrado de la medida condicional. Resulta \(r_{n,2}(\omega,a)=v_n(\omega)+(a-m_n(\omega))^2\).
3. Integrar y usar la identidad poblacional de C1 (2.133): \(R_2(\delta)=R_2(m_n)+\mathbb E[(\delta-m_n)^2]\). Para \(Y\in L^2\), una regla real tiene riesgo finito si y solo si es cuadrado-integrable.
4. **MSE, RMSE y MAE.** \(MSE=R_2\) tiene unidades del objetivo al cuadrado. \(RMSE=\sqrt{R_2}\) tiene las del objetivo y conserva el orden y los minimizadores si se aplica una sola raíz al mismo riesgo agregado. Promediar la raíz de cada pérdida cuadrática individual da \(MAE=\mathbb E|Y-a|\), con un criterio minimizado por las medianas en el caso integrable. La media y una mediana pueden coincidir. La identidad \(2\rho_{1/2}(y-a)=|y-a|\) recupera ese criterio.
5. Con \(A=\mathbb R\), \(m_n\) es la única regla óptima casi seguramente bajo el riesgo finito de referencia. Con \(A=[l,u]\), el recorte \(\min(u,\max(l,m_n))\) es medible y único. Para un cerrado no vacío existe al menos un punto de distancia mínima y puede haber empates. Con \(A\) abierto puede fallar la alcanzabilidad (CE24).
6. **CE25.** \(Y=2^N+B\), \(N\) con masas \(3/4^k\), \(B\) Bernoulli \(1/2\) independiente. \(\mathbb E Y=7/2\), \(\mathbb E Y^2=\infty\). Con información trivial, toda acción constante tiene riesgo infinito; con \(\mathcal G_n=\sigma(N)\), \(2^N+1/2\) tiene riesgo \(1/4\). El predictor no está en \(L^2\).
7. **Límites.** Para una ley dada y una acción real finita, \(\int(y-a)^2\,\mathrm dQ<\infty\) si y solo si \(\int y^2\,\mathrm dQ<\infty\), por las desigualdades de cuadrado de una suma en ambos sentidos. Aplicar esto por separado a cada ley condicional. Fuera de \(L^2\) global puede existir riesgo poblacional óptimo finito si el residuo es cuadrado-integrable (CE25 frente a CE33). La distancia ínfima a un conjunto de acciones puede no alcanzarse.

#### C-DEM-03 — Pinball, cuantiles y unicidad (U03-03.a/b)

1. Para \(a<y\), la pendiente de \(L_\tau(a,y)\) respecto de \(a\) es \(-\tau\); para \(a>y\), es \(1-\tau\). En \(a=y\), el cociente lateral izquierdo es \(-\tau\) y el derecho \(1-\tau\). En particular, \(2\rho_{1/2}(y-a)=\lvert y-a\rvert\), de modo que el riesgo absoluto es el doble del riesgo pinball en \(\tau=1/2\).
2. Los cocientes de diferencias están acotados por \(\max(\tau,1-\tau)\). La convergencia dominada permite derivar bajo la integral y obtener \(r'_{\tau,-}(a)=F(a^-)-\tau\), \(r'_{\tau,+}(a)=F(a)-\tau\).
3. Para una función convexa finita en \(\mathbb R\), \(a\) minimiza si y solo si \(r'_{\tau,-}(a)\le0\le r'_{\tau,+}(a)\). Esto equivale a \(F(a^-)\le\tau\le F(a)\). Por tanto, el conjunto de minimizadores es \(\mathcal Q_F(\tau)\).
4. Escribir \(\mathcal Q_F(\tau)=[q^-,q^+]\) con \(q^-=\inf\{x:F(x)\ge\tau\}\), \(q^+=\inf\{x:F(x)>\tau\}\). La unicidad equivale a \(q^-=q^+\). Si \(F(a^-)<\tau<F(a)\), el átomo \(a\) es el único óptimo.
5. **Medibilidad de los extremos.** Para el inferior, \(\{q^-<t\}=\bigcup_{q\in\mathbb Q,q<t}\{F(q)\ge\tau\}\). Para el superior se usa \(F(q)>\tau\). Ambos extremos tienen versiones medibles. La medibilidad de los extremos no implica unicidad.
6. **Unicidad.** La unicidad del minimizador es una propiedad de la ley condicional (o de la CDF), no una consecuencia de la medibilidad. La continuidad de \(F\) no excluye un intervalo de minimizadores (CE28); un salto estricto sí puede dar unicidad (CE26).
7. CE26: \(Y=0,2\) con masas \(1/4,3/4\), \(\tau=3/5\). \(F(2^-)=1/4<3/5<F(2)=1\), óptimo único 2, riesgo \(1/5\); decidir 0 da \(9/10\). CE27: masas iguales, \(\tau=1/2\), óptimos \([0,2]\), riesgo \(1/2\). CE28: mezcla de uniformes en \([0,1]\) y \([2,3]\), conjunto de medianas \([1,2]\), riesgo absoluto 1. Estos tres controles separan átomo, ley discreta y meseta continua.
8. **Imagen no decreciente.** Si \(a\in\mathcal Q_F(\tau)\) y \(g\) es no decreciente, B-DEM-04 da \(g(a)\in\mathcal Q_{F_{g(Y)}}(\tau)\). Si además \(g(Y)\) tiene primer momento absoluto finito, \(g(a)\) minimiza el riesgo pinball transformado. Si falta ese momento, la pertenencia al conjunto conserva su significado distribucional. Todas las acciones reales finitas tienen riesgo pinball infinito, ya que la pérdida domina \(\min(\tau,1-\tau)|g(Y)-a|\). CE20 y CE21 diferencian pertenencia y conmutación con la selección inferior.
9. **Límites.** Se supone \(A=\mathbb R\), \(Y\in L^1\) y, para la versión transformada, \(g(Y)\in L^1\). Un conjunto de acciones restringido exige minimizar el riesgo en ese conjunto. La selección inferior es una elección medible, no la única posible.

#### C-DEM-04 — Decisión de alerta y costos (U03-04.a/b)

1. Con costos de acierto nulos, escribir la matriz de pérdidas: no alertar cuesta \(c_{\mathrm{FN}}\) si \(J=1\); alertar cuesta \(c_{\mathrm{FP}}\) si \(J=0\). Los riesgos condicionados son \(c_{\mathrm{FP}}(1-q_n)\) y \(c_{\mathrm{FN}}q_n\).
2. Comparar los riesgos. Si \(c_{\mathrm{FP}}+c_{\mathrm{FN}}>0\), la diferencia cambia de signo en \(p^\star=c_{\mathrm{FP}}/(c_{\mathrm{FP}}+c_{\mathrm{FN}})\). Alertar si \(q_n>p^\star\), no alertar si \(q_n<p^\star\). En igualdad ambas acciones minimizan.
3. Tratar los casos límite antes de dividir: \(c_{\mathrm{FP}}=0<c_{\mathrm{FN}}\) alerta para \(q_n>0\); \(c_{\mathrm{FN}}=0<c_{\mathrm{FP}}\) omite para \(q_n<1\); ambos cero dejan cualquier acción óptima y el cociente indefinido.
4. **Costos aleatorios.** Integrar por separado \(Z_1=C_{\rm FP}(1-J)\) y \(Z_0=C_{\rm FN}J\). El producto de un costo esperado y una probabilidad requiere factorización justificada, por ejemplo independencia condicional bajo integrabilidad. CE30 verifica la inversión de la decisión cuando se factoriza sin fundamento. La probabilidad verdadera dada el corte, \(q_n\), determina el umbral teórico con costos fijos. Aplicar un umbral a una probabilidad emitida \(\widehat p_n\) es una regla que se evalúa aparte.
5. **Mezcla en empate finito.** En \(T=\{r_0=r_1<\infty\}\), el riesgo de \(D\) es \(\mathbb E[(1-D)Z_0+DZ_1\mid\mathcal G_n]=r_0+\mathbb E[DZ_1\mid\mathcal G_n]-\mathbb E[DZ_0\mid\mathcal G_n]\). Las dos esperanzas de productos son finitas allí, por \(0\le D\le1\). La igualdad de esas esperanzas es la condición necesaria y suficiente para este selector. La expresión como esperanza de una diferencia con signo requiere integrabilidad o localización. La independencia condicional de la semilla respecto de \((J,C_{\mathrm{FP}},C_{\mathrm{FN}})\) es suficiente. Si los costos son conocidos al corte, basta independencia respecto de \(J\). También basta que las dos medias de costo permanezcan iguales bajo \(\widetilde{\mathcal G}_n\), aunque ambas cambien. Esta igualdad en la historia ampliada es necesaria para que **todo** selector de esa historia conserve el empate. Por torre y localización en \(T\cap\{r_0+r_1\le m\}\), un selector del signo positivo o negativo de la diferencia entre medias detecta cualquier discrepancia de probabilidad positiva. La suficiencia de media invariante o independencia no es un requisito para un selector dado. La revisión operativa examina, además, si la semilla era accesible y admisible. Si revela \(J\), el caso es oracular.
6. CE29: media 1 en ambos casos, umbral físico \(3/2\), \(c_{\mathrm{FP}}=1\), \(c_{\mathrm{FN}}=2\), \(p^\star=1/3\). La ley puntual en 1 da \(q_n=0\) y omite; la ley equiprobable en \(\{0,2\}\) da \(q_n=1/2\) y alerta.
7. **Límites.** Los costos deben ser conocidos al corte o integrarse con su ley. La probabilidad \(q_n\) no es la decisión. La matriz de Wilks se recupera restando \(C\) en la columna con evento, bajo \(0<C<L\), con umbral \(C/L\).

#### C-DEM-05 — CE33 completo (material complementario)

**Afirmación.** U03-02.d. **Destino.** Demostración completa en material complementario; consecuencia científica en C.2.

1. Normalizar \(N\): \(\sum_{k\ge1}3/4^k=1\). Dado \(N=k\), \(Y=2^{k+1}B\) toma \(0\) y \(2^{k+1}\) con probabilidad \(1/2\).
2. Calcular \(m_{\mathcal G}=\mathbb E[Y\mid\mathcal G]=2^N\), \(\mathbb E[Y^2\mid\mathcal G]=2\cdot4^N\), \(\operatorname{Var}(Y\mid\mathcal G)=4^N\).
3. Calcular los momentos globales: \(\mathbb E Y=\sum_{k\ge1}3/2^k=3\), \(\mathbb E Y^2=\sum_{k\ge1}6=+\infty\).
4. Para una acción admisible \(\delta\), la media de las dos pérdidas cuadráticas dado \(N=k\) es \(4^N+(\delta-2^N)^2\). El mínimo condicionado es único en \(\delta^\star=2^N\), medible.
5. Integrar pérdidas no negativas: \(R(\delta)\ge R(\delta^\star)=\mathbb E[r_{\mathcal G}(\delta^\star)]=\mathbb E[4^N]=\sum_{k\ge1}3=+\infty\), con \(r_{\mathcal G}(\delta^\star)=4^N\). Todas las reglas admisibles tienen riesgo poblacional infinito; la resta de excesos poblacionales es indeterminada.
6. Comparar con CE25: allí el residuo \(B-1/2\) tiene varianza \(1/4\), integrable; aquí el residuo \(2^N(2B-1)\) tiene varianza \(4^N\), no integrable. La diferencia no es la finitud condicionada, sino la integrabilidad de la varianza condicionada.
7. **Controles.** Para \(M\ge1\), las sumas parciales de \(\mathbb E[Y\mathbf1_{\{N\le M\}}]\), \(\mathbb E[Y^2\mathbf1_{\{N\le M\}}]\) y \(\mathbb E[r_{\mathcal G}(\delta^\star)\mathbf1_{\{N\le M\}}]\) son \(3(1-2^{-M})\), \(6M\) y \(3M\). La última usa el riesgo condicionado \(r_{\mathcal G}(\delta^\star)=4^N\), no el riesgo poblacional \(R(\delta^\star)\), que ya es infinito. La divergencia se prueba por convergencia monótona.
8. **Lectura.** El riesgo condicionado tiene minimizador único y medible. En sentido extendido toda regla admisible tiene el mismo riesgo poblacional \(+\infty\). Ninguna tiene riesgo finito y la comparación poblacional no identifica una regla.

#### C-DEM-06 — Pérdidas separables, restricciones y funcionales (U03-05)

1. Para \(L=\sum_{j:w_j>0}w_jL_j\), usar extracción de pesos conocidos e integración de funciones no negativas para obtener \(r_n=\sum_{j:w_j>0}w_jr_{n,j}\). Los pesos cero se excluyen antes de multiplicar. Con pesos inciertos se integran los productos peso–pérdida respecto de la ley correspondiente, salvo una factorización justificada.
2. En el producto \(A=\prod_jA_j\), si existen selecciones medibles óptimas para los horizontes activos, la regla compuesta minimiza la suma. La prueba resta los mínimos finitos y usa que una suma de términos no negativos es cero solo si todos lo son.
3. **Restricciones.** Con \(A_{\mathrm{cj}}\subseteq\prod_jA_j\), definir \(M_j(\omega)\) como el conjunto de óptimos marginales si \(w_j(\omega)>0\), y como \(A_j\) si \(w_j(\omega)=0\). La cota marginal se alcanza si y solo si \(M_{\mathrm{cj}}=A_{\mathrm{cj}}\cap\prod_jM_j\) es no vacío. La no vacuidad puntual no basta para una regla: se necesita una selección \(\mathcal G_n\)-medible.
4. Para acciones finitas o numerables, enumerar y elegir la primera candidata que pertenezca a \(M_{\mathrm{cj}}\). Los eventos de pertenencia son medibles si los mínimos marginales lo son. Para conjuntos no numerables se requiere un argumento adicional.
5. **CE31.** Objetivos deterministas \((0,2)\), pérdida cuadrática y pesos unitarios. Sin restricción, el óptimo es \((0,2)\) con riesgo 0; con \(a_1=a_2=t\), el riesgo es \(t^2+(t-2)^2=2(t-1)^2+2\), óptimo \((1,1)\) y riesgo 2. La restricción cambia la optimización, no la forma separable del riesgo.
6. **CE32 y funcionales.** Dos trayectorias \((0,2)\) y \((2,0)\) equiprobables tienen medias marginales 1, pero el máximo es siempre 2. Combinar las medias da 1 y riesgo cuadrático 1; decidir 2 da riesgo 0. Cambiar el acoplamiento a \((0,0)\) o \((2,2)\) cambia la media del máximo a 1.
7. **CC2-05.** La combinación escalar \(a_g=g(\boldsymbol\delta^\star)\) de decisiones marginales es óptima para el funcional \(g(\mathbf Y_n)\) si es admisible y pertenece casi seguramente al conjunto de mínimos del riesgo \(r_{n,g}\) en \(A_g\), calculado con \(g_\#Q_n\) y \(L_g\) declarada. Esto se deduce de la definición de ese problema y no exige coincidir con otra selección concreta. Si el óptimo es único, la pertenencia se reduce a igualdad. Para una pérdida de trayectoria se trabaja en el espacio vectorial correspondiente. El requisito de selección medible se conserva tanto para el funcional como para el problema vectorial.

### C.3. Contraejemplos en el cuerpo principal

| Contraejemplo | Desarrollo asociado | Función en el cuerpo | Decisión de exposición |
| --- | --- | --- | --- |
| CE24 | `C-EQ-01`, `C-EQ-03` | Ínfimo no alcanzado por restricción de acciones | Cuerpo principal; breve |
| CE25 | `C-EQ-02` | Segundo momento global infinito y riesgo condicionado finito | Cuerpo principal; contraste con CE33 |
| CE26 | `C-EQ-05` | Átomo que cruza el nivel: minimizador único | Cuerpo principal; cálculo exacto |
| CE27 | `C-EQ-05` | Intervalo de minimizadores en ley discreta | Cuerpo principal; junto con CE26 |
| CE28 | `C-EQ-05` | Ley continua con intervalo de medianas | Cuerpo principal; junto con CE27 |
| CE29 | `C-EQ-06` | Misma media, decisiones de alerta opuestas | Cuerpo principal |
| CE30 | `C-EQ-07` | Factorización inválida de costos aleatorios | Cuerpo principal |
| CE31 | `C-EQ-09` | Restricción conjunta excluye el óptimo marginal | Cuerpo principal |
| CE32 | `C-EQ-09`, `C-EQ-10` | Decisiones marginales no determinan el funcional | Cuerpo principal |
| CE33 | `C-EQ-08` | Óptimo condicionado único con riesgo poblacional infinito | Demostración completa en material complementario; consecuencia en C.2 |

CE20 y CE21 se citan desde B para la transformación de cuantiles. CE24 y CE31 se usan para distinguir ínfimo, alcanzabilidad y restricción. Los casos CE24–CE33 permanecen completos en el registro y en los informes de U03.

### C.4. Figuras

#### FIG-C1 — Pérdidas, umbrales y minimizadores

- **Necesidad.** Propuesta para comparar la geometría de los riesgos y de sus espacios de acciones.
- **Objetivo científico.** Mostrar la geometría del riesgo cuadrático, pinball y alerta, y distinguir mínimo único, intervalo de minimizadores y umbral de costos.
- **Construcción matemática.** Panel (a): dos curvas \(r_2(a)=1/4+(a-m)^2\) sobre una escala común. Para \(m=1\) y \(A=[0,2]\), el recorte es inactivo. Para \(m=3\) con el mismo \(A\), el mínimo sin restricción es 3 y el óptimo admisible se recorta a 2. Mostrar fuera de \(A\) la continuación de la curva y señalar la frontera. Panel (b): pinball CE26 y CE27. Panel (c): alerta con costos 1 y 2 y probabilidad \(p\) en abscisa. Panel (d): riesgo restringido CE31, \(t^2+(t-2)^2\).
- **Datos analíticos.** En (a) el mínimo inactivo es \(1/4\) en 1. En el caso activo, el mínimo sin restricción es \(1/4\) en 3 y el restringido es \(5/4\) en 2. CE26 da \(r_\tau(2)=1/5\) y \(r_\tau(0)=9/10\). CE27 da \(1/2\) en todo \([0,2]\). Los riesgos de alerta se igualan en \((p,r)=(1/3,2/3)\). En CE31, el mínimo restringido es 2 en \(t=1\). El óptimo \((0,2)\) con riesgo 0 pertenece al espacio vectorial sin restricción y se anota fuera del eje de acciones escalares.
- **Paneles y variables.** Cuatro paneles. Ejes: acción \(a\) o probabilidad \(p\) en el eje horizontal; riesgo en el vertical. Marcar minimizadores con líneas verticales o bandas.
- **Unidades y convenciones.** En (a) y (d) riesgo en concentración al cuadrado. En (b) concentración. En (c) unidades de costo, con probabilidad adimensional. Usar la misma unidad de acción de concentración en (a), (b) y (d).
- **Controles reproducibles.** Evaluar el recorte y la distancia al intervalo para \(m=1,3\). Reproducir pendientes laterales y valores de CE26/27, el cruce de riesgos de alerta y el cuadrado completado \(2(t-1)^2+2\) de CE31.
- **Afirmaciones asociadas.** U03-02.a–c, U03-03.a–b, U03-04.a, U03-05.a–c; `C-EQ-02`–`C-EQ-09`.
- **Justificación.** La figura hace visible que el “óptimo” puede ser un punto, un intervalo o un umbral, y que la media no es una decisión universal.

**Transición a D.** Una regla se evalúa por su riesgo; para comunicar y comparar pronósticos probabilísticos hace falta puntuar leyes, no solo acciones.

## Bloque D — Pronóstico probabilístico y reglas de puntuación

**Pregunta rectora.** ¿Cómo se evalúa una ley emitida, qué identifica cada puntuación y qué información queda indeterminada?

### D.1. Secuencia de ecuaciones

| ID | Expresión | Hipótesis | Afirmaciones | Dependencias | Localizador | Función |
| --- | --- | --- | --- | --- | --- | --- |
| `D-EQ-01` | \(S(P,y)\); \(R(P;Q)=\int S(P,y)Q(\mathrm dy)\); \(H(Q)=R(Q;Q)\); \(D_S(Q,P)=R(P;Q)-H(Q)\) | Clase de pronósticos y verdades declarada, con \(Q\) admisible; orientación de pérdida; riesgos comparables; \(H(Q)\) finito para definir el exceso; convexidad de la clase de verdades y linealidad justificada en \(Q\) para la concavidad | U04-01.a, U04-01.b | C1 (2.130)–(2.132); U03-01 | U04 líneas 9–25; CE34 | Definir regla propia, entropía y exceso |
| `D-EQ-02` | \(k^\pm(\omega)=\int L^\pm(\omega,y)Q_n(\omega,\mathrm dy)=\mathbb E[L^\pm(\omega,Y)\mid\mathcal G_n](\omega)\), con \(L(\omega,y)=S(\widehat P_n(\omega),y)\). La integral con signo es \(k^+-k^-\) en el dominio definido | \(L\) es medible en \(\mathcal G_n\otimes\mathcal E\). No negativa o con partes tratadas por separado; la integral bajo el núcleo necesita al menos una parte finita para ese \(\omega\); la interpretación ordinaria exige \(L^1\) y la extendida global requiere al menos una parte global integrable | U04-01.c | `D-EQ-01`; C1 (2.132); U03-01 | U04 líneas 9–40; C1 (2.132); D-DEM-09 y control complementario | Separar integración puntual bajo el núcleo, esperanza condicional e integración global |
| `D-EQ-03` | \(S_{\mathrm B}(p,j)=(p-j)^2\); \(R_{\mathrm B}(p;q)=q(1-p)^2+(1-q)p^2=q(1-q)+(p-q)^2\) | \(p,q\in[0,1]\); \(J\in\{0,1\}\); orientación de pérdida | U04-01.d, U04-02.a | `D-EQ-01` | U04 líneas 42–60; CE34 | Propiedad estricta de Brier y descomposición |
| `D-EQ-04` | \((p-j)^2+((1-p)-(1-j))^2=2(p-j)^2\) | Dos categorías complementarias; misma probabilidad \(p\); etiqueta \(j\) | U04-02.b | `D-EQ-03` | U04 líneas 42–60; CE34 | Distinguir Brier escalar de la suma categórica |
| `D-EQ-05` | \(S_{\log}(P,y)=-\log f(y)\); \(D_{\mathrm{KL}}(Q\Vert P)=\int_{\{g>0\}}g\log(g/f)\,\mathrm d\mu\) | Medida dominante común \(\mu\), \(\sigma\)-finita; \(P,Q\ll\mu\); densidades \(f,g\); convenciones \(0\log0=0\), \(g\log(g/0)=+\infty\) | U04-03.a, U04-03.b | `D-EQ-01`; C1 (2.132) | U04 líneas 62–93; CE35–CE38 | Definir pérdida logarítmica y KL |
| `D-EQ-06` | \(R_{\log}(P;Q)=H_{\log}(Q)+D_{\mathrm{KL}}(Q\Vert P)\), \(H_{\log}(Q)=-\int g\log g\,\mathrm d\mu\) | \(Q\ll P\) o KL infinita; \(\int g\lvert\log g\rvert\,\mathrm d\mu<\infty\); referencia común; versión conjuntamente medible para pronósticos aleatorios | U04-03.c, U04-03.d | `D-EQ-05`; C1 (2.132) | U04 líneas 86–93; CE35–CE38 | Identidad entre KL y exceso bajo integrabilidad |
| `D-EQ-07` | Si se transporta la medida dominante, \(-\log f_T(Ty)=-\log f(y)\); si se mantiene Lebesgue en ambas escalas, \(-\log f_T(Ty)=-\log f(y)+\log\lvert T'(y)\rvert\); KL invariante bajo transporte invertible | \(T\) bimedible e invertible. En el primer caso, transportar la referencia. Con Lebesgue en ambas escalas reales, usar \(T\) diferenciable con inversa diferenciable y jacobiano no nulo. Para trasladar riesgos esperados, la comparación debe estar definida y es suficiente que el ajuste sea integrable bajo \(Q\) | U04-03.e | `D-EQ-05`, `D-EQ-06`; U02-04 | U04 líneas 99–110, C2-DOC-046; CE37 | Distinguir transporte de la medida dominante y cambio de escala con Lebesgue fijo |
| `D-EQ-08` | \(\operatorname{CRPS}(F,y)=\int_{\mathbb R}(F(z)-\mathbf1_{\{y\le z\}})^2\,\mathrm dz\) | \(F\) CDF en \(\mathbb R\); integral no negativa en sentido extendido; \(\mathcal P_1\) para finitud de las tres representaciones | U04-04.a | `D-EQ-03`; U02-03 | U04 líneas 112–124; CE39 | Definir CRPS como Brier integrado |
| `D-EQ-09` | \(\lvert a-b\rvert=\int_{\mathbb R}(\mathbf1_{\{a\le z\}}-\mathbf1_{\{b\le z\}})^2\,\mathrm dz\); \(\operatorname{CRPS}(F,y)=\mathbb E\lvert X-y\rvert-\frac12\mathbb E\lvert X-X'\rvert\) | \(X,X'\) copias independientes con CDF \(F\); \(F\in\mathcal P_1\); Tonelli; versiones integrables | U04-04.b | `D-EQ-08`; U02-03 | U04 líneas 126–145; CE39 | Representación por diferencias absolutas |
| `D-EQ-10` | \(\operatorname{CRPS}(F,y)=2\int_0^1\rho_\tau(y-q^-_F(\tau))\,\mathrm d\tau\) | \(q^-_F\) cuantil inferior; Tonelli para la igualdad de integrales no negativas incluso fuera de \(\mathcal P_1\); \(\mathcal P_1\) garantiza finitud y la representación separada por resta de distancias | U04-04.c; CC2-02 | `D-EQ-08`; `C-EQ-04`; U02-03 | U04 líneas 147–159; CE39 | Representación por cuantiles y factor 2 |
| `D-EQ-11` | \(R_{\rm CRPS}(F;G)=\int G(1-G)+\int(F-G)^2\); \(H_{\rm CRPS}(G)=\int G(1-G)<\infty\) si y solo si \(\mathbb E_G\lvert Y\rvert<\infty\). Para \(F,G\in\mathcal P_1\), el exceso es \(\int(F-G)^2\) | \(F,G\) CDF continuas a la derecha; \(G\) verdadera; descomposición como suma extendida por Tonelli; primer momento absoluto finito de ambas para el exceso finito y propiedad estricta en \(\mathcal P_1\) | U04-04.d, U04-04.e | `D-EQ-08`–`D-EQ-10`; CE39 | U04 líneas 161–174; CE39 | Propiedad estricta de CRPS y dominio |
| `D-EQ-12` | \(\operatorname{CRPS}(F_m,y)=\frac1m\sum_i\lvert x_i-y\rvert-\frac1{2m^2}\sum_{i,j}\lvert x_i-x_j\rvert\); \(\widehat{\operatorname{CRPS}}_m(F,y)=\frac1m\sum_i\lvert x_i-y\rvert-\frac1{2m(m-1)}\sum_{i\ne j}\lvert x_i-x_j\rvert\) | \(P_m=m^{-1}\sum_i\delta_{x_i}\) y \(F_m(z)=m^{-1}\sum_i\mathbf1_{\{x_i\le z\}}\). Para estimar el criterio de \(F\), \(m\ge2\), copias iid de \(F\in\mathcal P_1\) y \(y\) fijo o hipótesis iid condicional dado \(F,y\). Implementación experimental reservada | U04-04.f | `D-EQ-09`, `D-EQ-11`; U02-03 | U04 líneas 176–187 y 282–297 | Fórmulas de ley empírica y estimador insesgado |
| `D-EQ-13` | \(S_{\mathrm m}(P,\mathbf y)=\sum_{j:w_j>0}w_jS_j(P_j,y_j)\); \(D_{\mathrm m}(Q,P)=\sum_{j:w_j>0}w_jD_{S_j}(Q_j,P_j)\) | Pesos no negativos, finitos y conocidos al corte; puntuaciones propias en clases marginales y estrictamente propias para identificación directa; referencia finita para excesos; para identificar la ley completa se requiere inyectividad del mapa de evaluación en la clase | U04-05.a, U04-05.b | `D-EQ-01`; U02-03; U03-05; CC2-06 | U04 líneas 189–215; CE18, CE32 | Identificación marginal y separación de acoplamiento |
| `D-EQ-14` | \(P=\tau_k\delta_0+(1-\tau_k)\delta_1\), \(Q=\tau_k\delta_0+(1-\tau_k)\delta_2\); mismos cuantiles inferiores en niveles \(\tau_1<\cdots<\tau_k\), CDF distinta | Niveles finitos declarados; \(0<\tau_k<1\); cuantil inferior; leyes en \(\mathbb R\) | U04-05.c | `D-EQ-13`; `B-EQ-05`; CE40 | U04 línea 213 (CE40) | Mostrar que un número finito de cuantiles no identifica la CDF |

### D.2. Demostraciones

#### D-DEM-01 — Regla propia, entropía, Brier y calibración (U04-01/U04-02)

1. Fijar la clase \(\mathcal P\) y la orientación de pérdida. Cuando se fija \(S\), escribir \(R(P;Q)=R_S(P;Q)\), \(H(Q)=H_S(Q)=R(Q;Q)\) y \(D_S(Q,P)=R(P;Q)-H(Q)\) donde la resta existe. La propiedad exige que \(Q\) minimice el riesgo y la estrictitud, que el empate implique \(P=Q\) como medidas.
2. **Entropía generalizada.** Si la regla es propia con \(Q\) admisible, \(H(Q)=\inf_{P\in\mathcal P}R(P;Q)\). Para riesgos finitos y una clase convexa de verdades, el riesgo de cada \(P\) es afín en \(Q\). Tomar el ínfimo da \(H(tQ_1+(1-t)Q_2)\ge tH(Q_1)+(1-t)H(Q_2)\) para \(t\in[0,1]\). También puede probarse con \(P=Q_t\) y los dos riesgos cruzados en el dominio regular, donde los auto-riesgos son finitos y los cruzados están definidos sin valores \(-\infty\), de modo que la combinación no incurre en cancelaciones indefinidas. La propiedad estricta se examina aparte.
3. Para Brier binario, desarrollar \(R_{\mathrm B}(p;q)=q(1-p)^2+(1-q)p^2=q(1-q)+(p-q)^2\). El primer término no depende de \(p\); el segundo se anula solo en \(p=q\). La estrictitud vale en todo \([0,1]\).
4. Evaluar las cuatro esquinas: \((p,q)=(0,0),(1,1)\) dan riesgo 0; \((0,1),(1,0)\) dan riesgo 1. La suma de las dos categorías complementarias es \(2(p-j)^2\), que conserva el minimizador y duplica el riesgo.
5. **Calibración binaria.** Si \(p\) es la probabilidad emitida y \(J\) el indicador del evento, una condición de calibración es \(\mathbb E[J\mid\sigma(p)]=p\). Es una propiedad de la probabilidad emitida frente a la frecuencia observada; no exige que \(p\) use toda la información de \(\mathcal G_n\).
6. **CE34.** \(V\) equiprobable en \(\{0,1\}\), \(q(V=0)=1/4\), \(q(V=1)=3/4\). El pronóstico constante \(p=1/2\) está calibrado respecto de sí mismo, con riesgo \(1/4\). El pronóstico condicionado a \(V\) tiene riesgo \(3/16\). La calibración respecto de la probabilidad emitida no equivale a optimalidad respecto de toda la información disponible.
7. **Límites.** Brier evalúa una probabilidad; la alerta de U03-04 evalúa una acción con costos. Una probabilidad calibrada puede no usar información relevante. La propiedad estricta es una condición dentro de una clase declarada.

#### D-DEM-02 — Pérdida logarítmica, KL e integrabilidad (U04-03.b/c)

1. Definir \(D_{\mathrm{KL}}(Q\Vert P)\) por el cociente de densidades. En \(\{0<g<f\}\), escribir \(t=g/f\) y usar \(t\log(1/t)\le1/e\). Esto acota la parte negativa de la integral y permite definir KL en sentido extendido.
2. Si \(Q\not\ll P\), hay masa verdadera en \(\{f=0\}\) y \(D_{\mathrm{KL}}=+\infty\). Si \(Q\ll P\), la densidad relativa es positiva \(Q\)-casi seguramente, pero la divergencia puede ser infinita por la cola del cociente.
3. Usar \(-\log s\ge1-s\) con \(s=f/g\) sobre \(\{g>0\}\). Resulta \(D_{\mathrm{KL}}(Q\Vert P)\ge1-\int_{\{g>0\}}f\,\mathrm d\mu\ge0\). La igualdad exige \(f=g\) \(Q\)-casi seguramente y \(P=Q\).
4. **Identidad con exceso.** Si \(\int g\lvert\log g\rvert\,\mathrm d\mu<\infty\), escribir \(-\log f=-\log g+\log(g/f)\) sobre \(\{g>0\}\). El primer sumando es integrable bajo \(Q\); el segundo tiene parte negativa finita. Entonces \(R_{\log}(P;Q)=H_{\log}(Q)+D_{\mathrm{KL}}(Q\Vert P)\) está bien definida, eventualmente con \(+\infty\) para \(P\).
5. **CE35.** \(Q=(1,0)\), \(P=(1/2,1/2)\): el exceso es \(\log2\), \(Q\ll P\), pero \(P\not\ll Q\) y \(\mathrm{KL}(P\Vert Q)=+\infty\). Invertir el orden cambia el valor. Una masa verdadera en un punto con densidad pronosticada cero da pérdida infinita.
6. **CE36.** \(Q\) reparte \(2^{-k}\) entre \(2^{2^k}\) símbolos; \(P=\frac12Q+\frac12\delta_\star\). \(\mathrm{KL}(Q\Vert P)=\log2\), pero ambos riesgos bajo \(Q\) son \(+\infty\). La KL finita no garantiza una resta de riesgos.
7. **CE38.** Densidades con bloques de masa \(2^{-k}\) y alturas \(h_k=2^{(-1)^k2^k}\). Cada bloque aporta \((-1)^{k+1}\log2\) a la autoentropía; las partes positiva y negativa divergen. \(\mathrm{KL}(Q\Vert Q)=0\), pero la autoesperanza logarítmica es indefinida.
8. **CE37 y escala.** Para \(T\) invertible y bimedible, al transportar \(\mu\) a \(T_\#\mu\), la densidad transformada se evalúa como \(f_T(Ty)=f(y)\) casi por doquier. Si se mantiene Lebesgue en las dos escalas y \(T\) es un cambio regular de coordenada real, se añade \(\log|T^{\prime}(y)|\) a cada pérdida. Con \(Q\) uniforme en \((0,1/2)\), \(P\) uniforme en \((0,1)\) y \(T(y)=4y\), los riesgos \(-\log2,0\) pasan a \(\log2,\log4\) con Lebesgue en ambas escalas. El exceso es \(\log2\). El término común cancela en diferencias definidas. Para trasladar riesgos esperados basta su integrabilidad bajo \(Q\) y que las comparaciones originales estén definidas. El cociente transportado prueba la invariancia de KL aun cuando la diferencia de riesgos sea indefinida. Una transformación no invertible puede redefinir el objeto evaluado.
9. **Límites.** Una referencia dominante común no garantiza autoentropía finita. La identidad KL–exceso aquí probada usa integrabilidad absoluta de \(\log g\) bajo \(Q\). En pronósticos aleatorios se requieren versiones conjuntamente medibles cuando se usan densidades. CE38 explica por qué la integral con signo puede carecer de definición global. D-DEM-09 distingue ese caso de una integral que existe para cada \(\omega\) bajo su núcleo.

#### D-DEM-03 — CRPS como integral de Brier (U04-04.a)

1. Para cada umbral \(z\), el pronóstico del evento \(\{Y\le z\}\) es \(F(z)\) y la etiqueta realizada es \(j_z=\mathbf1_{\{y\le z\}}\). El integrando \((F(z)-j_z)^2\) es exactamente el Brier escalar de ese umbral.
2. Integrar sobre \(z\). La integral es no negativa y está definida en sentido extendido para toda CDF. En forma de colas, \(\operatorname{CRPS}(F,y)=\int_{-\infty}^yF(z)^2\,\mathrm dz+\int_y^\infty(1-F(z))^2\,\mathrm dz\).
3. La formulación con el evento complementario produce la misma pérdida al complementar probabilidad y etiqueta. Usar la suma de las dos categorías duplicaría la puntuación integrada; por eso se usa el Brier escalar.
4. **Límites.** CRPS tiene unidades del objetivo por la integración en \(z\). La integral puntual puede ser finita fuera de \(\mathcal P_1\), pero las comparaciones esperadas y la propiedad estricta se formulan en \(\mathcal P_1\).

#### D-DEM-04 — CRPS por diferencias absolutas (U04-04.b)

1. Para \(a,b\in\mathbb R\), probar \(\lvert a-b\rvert=\int(\mathbf1_{\{a\le z\}}-\mathbf1_{\{b\le z\}})^2\,\mathrm dz\). La diferencia de indicadores vale uno exactamente entre \(a\) y \(b\), salvo extremos de longitud nula.
2. Sean \(X,X'\) copias independientes con CDF \(F\). Por Tonelli, \(\mathbb E\lvert X-y\rvert=\int[F(z)(1-j_z)+(1-F(z))j_z]\,\mathrm dz\).
3. Para dos copias, \(\frac12\mathbb E\lvert X-X'\rvert=\int F(z)(1-F(z))\,\mathrm dz\). La independencia da probabilidad \(F(z)(1-F(z))\) para cada orden de discrepancia.
4. Restar los integrandos: \(F^2-2Fj_z+j_z=(F-j_z)^2\), porque \(j_z^2=j_z\). Resulta \(\operatorname{CRPS}(F,y)=\mathbb E\lvert X-y\rvert-\frac12\mathbb E\lvert X-X'\rvert\).
5. En \(\mathcal P_1\), ambas esperanzas son finitas por desigualdad triangular. Para \(P=\delta_a\), la segunda esperanza es cero y la primera vale \(\lvert a-y\rvert\).
6. **Límites.** La representación por resta requiere primer momento finito. Fuera de \(\mathcal P_1\), la integral de Brier y la de pinball pueden seguir definidas en sentido extendido, pero no siempre se pueden restar las esperanzas.

#### D-DEM-05 — CRPS por cuantiles y factor 2 (U04-04.c)

1. Para \(a=q^-_F(\tau)\), escribir la pérdida pinball como una integral de indicadores: \(\rho_\tau(y-a)=\tau\int_{-\infty}^y\mathbf1_{\{a\le z\}}\,\mathrm dz+(1-\tau)\int_y^\infty\mathbf1_{\{a>z\}}\,\mathrm dz\).
2. Usar la equivalencia \(q^-_F(\tau)\le z\iff\tau\le F(z)\), válida también en saltos por continuidad derecha. Para \(z<y\), integrar \(\tau\) en \([0,F(z)]\): \(\int_0^{F(z)}\tau\,\mathrm d\tau=F(z)^2/2\).
3. Para \(z\ge y\), integrar \((1-\tau)\) en \([F(z),1]\): \(\int_{F(z)}^1(1-\tau)\,\mathrm d\tau=(1-F(z))^2/2\).
4. Aplicar Tonelli a los integrandos no negativos y cambiar el orden de integración. Resulta \(\operatorname{CRPS}(F,y)=2\int_0^1\rho_\tau(y-q^-_F(\tau))\,\mathrm d\tau\).
5. La elección de \(z=y\) como inicio del intervalo superior no altera la integral. La equivalencia en términos de \(F(z)\) trata directamente átomos y tramos planos; no se usa una inversa ordinaria ni se exige continuidad estricta.
6. **Límites.** La igualdad de las integrales no negativas vale también en sentido extendido. La representación por resta de esperanzas absolutas requiere \(\mathcal P_1\). El factor 2 es parte de la convención de pinball de U03.

#### D-DEM-06 — Propiedad estricta de CRPS (U04-04.d)

1. Para cada umbral \(z\), la etiqueta \(\mathbf1_{\{Y\le z\}}\) es Bernoulli de parámetro \(G(z)\). Por la identidad de Brier y Tonelli, \(R_{\mathrm{CRPS}}(F;G)=\int G(1-G)+\int(F-G)^2\).
2. La primera integral es \(H_{\rm CRPS}(G)=\tfrac12\mathbb E|Y-Y^\prime|\), con copias independientes, en sentido extendido. En la cola izquierda donde \(G\le1/2\), \(G/2\le G(1-G)\le G\). En la derecha donde \(G\ge1/2\), \((1-G)/2\le G(1-G)\le1-G\). Un intervalo central acotado aporta una cantidad finita. Por la identidad de la esperanza vía las dos colas, \(H_{\rm CRPS}(G)<\infty\) equivale a \(\mathbb E_G|Y|<\infty\).
3. Para \(F,G\in\mathcal P_1\), ambos riesgos son finitos. Restar: \(R_{\mathrm{CRPS}}(F;G)-R_{\mathrm{CRPS}}(G;G)=\int(F-G)^2\ge0\).
4. Si la integral es cero, \(F=G\) Lebesgue-casi por doquier. Para cada \(x\), elegir \(z_m\downarrow x\) con \(z_m>x\) fuera del conjunto nulo; por continuidad derecha, \(F(x)=G(x)\). La CDF identifica la ley, así que la propiedad es estricta en \(\mathcal P_1\).
5. **CE39.** Ley no negativa con cola \((1+z)^{-3/4}\). \(\mathbb E X=+\infty\), pero \(\operatorname{CRPS}(F,0)=\int_0^\infty(1+z)^{-3/2}\,\mathrm dz=2\). La puntuación puntual puede ser finita fuera de \(\mathcal P_1\); el auto-riesgo es infinito. La descomposición como suma sigue valiendo en sentido extendido, pero no siempre se puede restar.
6. **Límites.** La propiedad estricta se formula en \(\mathcal P_1\). Fuera de esa clase, la finitud puntual no garantiza comparaciones esperadas ni unicidad.

#### D-DEM-07 — Ley empírica y estimador insesgado (U04-04.f)

1. La medida empírica es \(P_m=m^{-1}\sum_{i=1}^m\delta_{x_i}\) y su CDF es \(F_m(z)=m^{-1}\sum_i\mathbf1_{\{x_i\le z\}}\). Aplicar la representación por distancias con \(P_m\). La primera suma es \(m^{-1}\sum_i|x_i-y|\), la segunda \((2m^2)^{-1}\sum_{i,j}|x_i-x_j|\), con pares ordenados y diagonales nulas.
2. Si \(x_1,\ldots,x_m\) son realizaciones iid de \(F\in\mathcal P_1\) y se quiere estimar \(\operatorname{CRPS}(F,y)\) para un \(y\) fijo, usar \(m\ge2\) y el denominador \(2m(m-1)\) con suma sobre \(i\ne j\). Cada par fuera de la diagonal tiene la ley de \(\lvert X-X'\rvert\), y el estimador es insesgado.
3. La misma construcción vale condicionalmente si, en el problema con observación aleatoria, las simulaciones son iid de \(F\) dadas la ley y la observación. Emplear la fórmula de \(F_m\) para ese segundo fin introduce un sesgo \(+\mathbb E\lvert X-X'\rvert/(2m)\).
4. La identidad de la ley empírica es exacta con un conjunto dependiente o determinista. La justificación del estimador insesgado requiere las hipótesis declaradas sobre sus pares.
5. **Reserva experimental.** La implementación, el protocolo de validación, el sesgo empírico y las comparaciones con datos se reservan a Metodología. C2 solo fija las fórmulas y sus hipótesis.

#### D-DEM-08 — Identificación marginal, conjunta y funcionales (U04-05)

1. Para una suma de puntuaciones marginales con pesos activos, expandir el exceso: \(D_{\mathrm m}(Q,P)=\sum_{j:w_j>0}w_jD_{S_j}(Q_j,P_j)\). Cada término es no negativo.
2. Si todas las \(S_j\) activas son estrictamente propias y todos los pesos son positivos, la suma es cero si y solo si \(P_j=Q_j\) para todo \(j\). Esto identifica la colección de marginales activas.
3. **CC2-06.** Un peso cero excluye un término de la puntuación y por ello no controla directamente esa marginal. Puede quedar determinada por restricciones de clase, por ejemplo si dos marginales deben coincidir. Una regla estrictamente propia aplicada a \(g_\#P\) identifica directamente la ley imagen. La ley completa se identifica si el mapa hacia las marginales activas o hacia la ley imagen es inyectivo en la clase declarada.
4. **Acoplamiento.** CE18 y CE32 dan diferentes leyes conjuntas y diferentes leyes del máximo. Si las marginales activas coinciden, la suma de sus puntuaciones coincide para toda realización vectorial. Una evaluación del funcional requiere su ley imagen o un pronóstico directo de ese objeto.
5. **CE40.** Con niveles finitos \(\tau_1<\cdots<\tau_k\), las leyes \(P=\tau_k\delta_0+(1-\tau_k)\delta_1\) y \(Q=\tau_k\delta_0+(1-\tau_k)\delta_2\) tienen el mismo cuantil inferior en todos los niveles declarados, pero distinta CDF y distinta probabilidad de exceder \(3/2\). Un número finito de cuantiles no identifica la CDF.
6. **Límites.** En una clase con más de un acoplamiento para las marginales activas, la suma marginal no los distingue. Para un funcional la identificación directa se refiere a su ley imagen, con la condición de inyectividad ya indicada para recuperar la ley de origen. La regla de energía para leyes vectoriales queda como referencia localizada.

#### D-DEM-09 — Integración condicionada de puntuaciones con signo (U04-01.c)

1. Sea \(L(\omega,y)=S(\widehat P_n(\omega),y)\) conjuntamente medible. La identidad de integración para \(L^\pm\ge0\) sale de C1 (2.132) con rectángulos de \(\mathcal G_n\otimes\mathcal E\) y convergencia monótona. Da \(k^\pm(\omega)\) extendidos, cada uno medible al corte.
2. La integral puntual bajo el núcleo está definida como \(k^+-k^-\) donde al menos una parte es finita. Es una esperanza condicional ordinaria cuando \(\mathbb E|L(\omega,Y)|<\infty\). Si al menos una de \(\mathbb E[L^\pm(\omega,Y)]\) es finita, la esperanza condicional con signo se puede interpretar globalmente en sentido extendido y aplicar la torre en ese dominio.
3. Si ambas partes globales son infinitas pero finitas bajo el núcleo casi seguramente, definir la diferencia solo como integral condicionada puntual. Para \(A_m=\{k^++k^-\le m\}\), integrar \(L\) localizado a \(A_m\), con extensión por cero fuera, produce una pérdida integrable y esperanza condicional igual a \(k^+-k^-\) en \(A_m\), cero fuera. Las \(A_m\) cubren el dominio de finitud de ambas partes. La esperanza global de la pérdida original es indefinida y esa diferencia localizada no la reemplaza.
4. **Control adicional de auditoría, material complementario.** Con \(N\) de masas \(2^{-k}\), \(k\ge1\), \(\varepsilon=\pm1\) equiprobable independiente y \(L=2^N\varepsilon\), dada \(\sigma(N)\) se obtiene \(k^+=k^-=2^{N-1}\). La integral puntual vale cero. Las dos integrales globales son \(\sum_{k\ge1}2^{-k}2^{k-1}=+\infty\). Este control no es parte de CE01–CE40.

Fuente: C1 (2.132), U04 líneas 9–40 y [auditoría, §6](AUDITORIA_COMPOSICION_OPENCODE_C2.md).

### D.3. Contraejemplos en el cuerpo principal

| Contraejemplo | Desarrollo asociado | Función en el cuerpo | Decisión de exposición |
| --- | --- | --- | --- |
| CE34 | `D-EQ-03`, `D-EQ-04` | Calibración respecto del pronóstico sin optimalidad informativa | Cuerpo principal; ejemplo central de D.2 |
| CE35 | `D-EQ-05` | Masa nula y orden de KL | Cuerpo principal; cálculo breve |
| CE36 | `D-EQ-06` | KL finita con riesgos infinitos y resta indefinida | Cuerpo principal; junto con CE38 |
| CE37 | `D-EQ-07` | Cambio de escala y medida de referencia | Cuerpo principal; observación breve |
| CE38 | `D-EQ-06` | Autoesperanza logarítmica indefinida | Cuerpo principal; junto con CE36 |
| CE39 | `D-EQ-11` | CRPS puntual finito con primer momento infinito | Cuerpo principal; límite de \(\mathcal P_1\) |
| CE40 | `D-EQ-14` | Cuantiles finitos sin identificación de la CDF | Cuerpo principal; cierre de D |

CE18 y CE32 se referencian desde B y C para el acoplamiento y los funcionales; no se repiten. Los casos CE34–CE40 permanecen completos en el registro y en el informe de U04.

### D.4. Figuras

#### FIG-D1 — Integrandos de CRPS por umbrales y por cuantiles

- **Necesidad.** Propuesta para comparar el integrando por umbrales con el integrando por cuantiles.
- **Objetivo científico.** Mostrar que CRPS integra la discrepancia cuadrática entre la CDF pronosticada y la CDF puntual del valor observado, y que la representación por pinball usa la misma área con factor 2.
- **Construcción matemática.** En (a) y (b) usar \(F\) con masas \(1/4,1/2,1/4\) en \(0,2,4\) y la CDF puntual \(j_y(z)=\mathbf1_{\{y\le z\}}\), con \(y=2\) y \(y=3\), respectivamente. Mostrar \(F\) y \(j_y\) como escalones. En una franja con la misma abscisa, dibujar y sombrear solo debajo de \((F-j_y)^2\), cuya altura es el cuadrado de la distancia vertical \(|F-j_y|\). En (c) graficar \(2\rho_\tau(y-q^-_F(\tau))\) para \(y=3\).
- **Datos analíticos.** CRPS es \(1/4\) en \(y=2\) y \(3/4\) en \(y=3\). En \(y=3\), las alturas cuadráticas en \([0,2),[2,3),[3,4)\) son \(1/16,9/16,1/16\). La distancia vertical sin cuadrar integra \(3/2\) y no corresponde a la puntuación. El integrando cuantílico para \(y=3\) es \(6\tau,2\tau,2(1-\tau)\) en los tramos delimitados por \(1/4,3/4\), salvo extremos. Las áreas son \(3/16,8/16,1/16\). Para \(G=(\delta_0+\delta_4)/2\) se verifican \(R(F;G)=5/4\), \(H(G)=1\), exceso \(1/4\). CE39 permanece como control separado de dominio.
- **Paneles y variables.** Tres paneles. (a) y (b) con \(z\) en unidades de concentración y alturas de CDF y del integrando de Brier adimensionales. En (c), \(\tau\) es adimensional y el integrando pinball tiene unidades de concentración.
- **Unidades y convenciones.** CRPS en unidades de concentración; Brier adimensional; CDF continua por la derecha; cuantil inferior; orientación de pérdida.
- **Controles reproducibles.** Calcular las alturas cuadradas y multiplicar por las longitudes de los tramos. Repetir por distancias y por integración de pinball para \(y=2,3\). Comprobar \(5/4-1=1/4\) y separar la integral de la distancia vertical del CRPS.
- **Afirmaciones asociadas.** U04-04.a–d; `D-EQ-08`–`D-EQ-11`.
- **Justificación.** La figura conecta la definición por umbrales, la representación por distancias y la representación por cuantiles, y hace visible por qué el factor 2 pertenece a la convención pinball.

## Integridad, remisiones y alcance

La [matriz de selección](MATRIZ_SELECCION_EDITORIAL_C2.tsv) registra 74 afirmaciones originales y su destino. Los conteos por bloque son 19, 15, 20 y 20. Las 43 filas de ecuaciones las enlazan mediante 82 asociaciones y recuperan los 74 identificadores distintos. Algunas afirmaciones aparecen en más de una fila porque cumplen funciones diferentes. El enlace documental tampoco implica que cada afirmación deba expresarse mediante una fórmula o recibir su demostración completa en el cuerpo. Las pruebas nuevas, las pruebas abreviadas, las definiciones y los controles conservan los destinos de la matriz.

Las referencias a los casos CE01–CE40 remiten al [registro original](../REGISTRO_CONTRAEJEMPLOS_C2.md). El control de mezcla de CC2-04 está en B-DEM-03. El control de una pérdida con partes condicionales finitas y riesgo global indefinido está en D-DEM-09, como material complementario.

| Precisión | Aplicación efectiva |
| --- | --- |
| CC2-01 | A-DEM-01–04. Retención y observabilidad de marcas, máximo o política alternativa, medibilidad y procedencia. |
| CC2-02 | B-DEM-02, B-DEM-05, C-DEM-03 y D-DEM-05. Fréchet sin identidad de medias, torre para transición, inversa generalizada y pinball sin equivarianza. |
| CC2-03 | B-EQ-02–03 y B-DEM-01. Densidades de reconstrucción, duración por unión y separación entre supremo físico y agregados. |
| CC2-04 | B-DEM-03, en el movimiento B.3 de la arquitectura. Factor integrable condicionalmente y control discreto de la no necesidad de normalidad. |
| CC2-05 | C-EQ-10 y C-DEM-06. Pertenencia al conjunto de mínimos del riesgo escalar definido por el funcional. |
| CC2-06 | D-EQ-13 y D-DEM-08. Identificación directa, restricciones de clase e inyectividad. |
| CC2-07 | La matriz indica identificadores completos y localizadores de los informes y adendas. Las remisiones cruzadas conservan los números provisionales de ecuaciones y de pruebas, distintos de los movimientos de la arquitectura. |

Los ocho [itinerarios de estudio íntegros](../consolidacion/CONSOLIDACION_CIENTIFICA_C2.md#6-itinerario-de-reconstrucción-para-estudio-personal) permanecen en §6.1–6.8 de la consolidación. La [propuesta rectora](PROPUESTA_COMPOSICION_C2.md) enlaza cada itinerario con sus pruebas de esta composición y registra los controles. La validación independiente permanece diferida, complementaria y no bloqueante. La numeración y jerarquía LaTeX se decidirán al aprobar la incorporación al manuscrito.
