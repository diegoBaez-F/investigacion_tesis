# C2 · Arquitectura expositiva

**Estado:** propuesta preliminar de composición. No modifica el manuscrito ni los registros de Codex.
**Base:** `CODEX/consolidacion/CONSOLIDACION_CIENTIFICA_C2.md` y `CODEX/consolidacion/MATRIZ_ESTADO_VALIDACION_C2.tsv`.
**Alcance:** fija el punto de inserción, la jerarquía, el orden lógico, las dependencias respecto de C1, las transiciones y la compatibilidad notacional. No selecciona todavía las 74 afirmaciones ni redacta la sección.

## 0. Resumen ejecutivo

- C2 se incorpora como **Sección 2.5**, inmediatamente después de C1, al final del capítulo 2.
- Se propone **una sola sección visible** con cuatro bloques internos: U01, U02, U03 y U04.
- El orden es **información → objetivo y ley → decisión → evaluación probabilística**.
- La sección no repite la física de §2.1–2.3 ni la teoría de procesos, condicionamiento y ergodicidad de C1; las usa y las referencia.
- El principal riesgo editorial es la **colisión de notación** con §2.1 y C1, no la falta de contenido.
- La selección individual de afirmaciones, contraejemplos y demostraciones se difiere a la etapa siguiente.

## 1. Punto de incorporación

### 1.1. Estado actual del manuscrito

- El capítulo 2 contiene §2.1 Calidad del aire, §2.2 Material particulado, §2.3 Meteorología y transporte, y §2.4, que es C1.
- C1 está en `capitulos/02_procesos_estocasticos.tex`, comienza con `\section[...]{...}` y termina en la línea 312.
- El capítulo 2 incluye C1 mediante `\input{capitulos/02_procesos_estocasticos}` en `capitulos/02_marco_teorico.tex:1662`.
- El capítulo 3 se incluye desde `main.tex:54`; no se debe crear un capítulo nuevo para C2.
- La numeración vigente llega a la ecuación `(2.143)`, la figura `2.17` y la tabla `2.3`.
- C1 ocupa aproximadamente las páginas impresas 90–103 y PDF 91–104.

### 1.2. Inserción propuesta

1. Crear `capitulos/02_fundamentos_probabilisticos_pronostico.tex`.
2. Añadir al final de `capitulos/02_marco_teorico.tex`, después de la línea 1662:
   ```latex
   \input{capitulos/02_fundamentos_probabilisticos_pronostico}
   ```
3. Abrir el archivo nuevo con una sección, no con un capítulo:
   ```latex
   \section[Formulación probabilística del pronóstico, la decisión y la evaluación]{Formulación probabilística del pronóstico,\\la decisión y la evaluación}
   \label{sec:formulacion_probabilistica_pronostico}
   ```
4. Mantener la numeración automática. C2 comenzaría en `(2.144)`, `Figura 2.18` y `Tabla 2.4`.
5. No forzar `\clearpage`. Usar `samepage` solo donde una transición o un ejemplo no deba partirse.

### 1.3. Lo que no conviene hacer

- No convertir C2 en un capítulo independiente: rompería la continuidad §2.1–2.5 y desplazaría Metodología.
- No insertar C2 antes de C1: C2 presupone información, condicionamiento, proyección y ergodicidad.
- No renumerar a mano ecuaciones, figuras ni tablas.
- No modificar C1 salvo una intervención localizada y autorizada; la arquitectura de C2 no requiere reescribir C1.

## 2. Función científica de C2

C1 termina con tres preguntas abiertas: **cuándo** se emite el pronóstico, **qué** registro se quiere predecir y **cómo** se evaluará su error. C2 responde a esas preguntas en el nivel poblacional y condicional.

La sección cumple cuatro funciones:

1. **Fijar la información admisible** al corte, con sus relojes, versiones, procedencia y no anticipación.
2. **Definir el objeto de predicción** y la ley condicionada que lo describe, incluyendo funcionales, imágenes y propagación.
3. **Formular la decisión** como elección de una acción o regla frente a una pérdida y un riesgo.
4. **Formular la evaluación** de una ley emitida mediante reglas de puntuación propias, calibración y comparación de riesgos.

C2 no es un manual de métodos ni una revisión bibliográfica. Es el puente formal entre los fundamentos de C1 y la metodología empírica de C3. Tampoco anticipa resultados, comparaciones de modelos ni valores de información: esos pertenecen a capítulos posteriores.

## 3. Estructura jerárquica

### 3.1. Niveles

- **Nivel 1:** Sección 2.5.
- **Nivel 2:** cuatro bloques internos, A–D, correspondientes a U01–U04.
- **Nivel 3:** movimientos internos A.1–A.4, B.1–B.4, C.1–C.6 y D.1–D.6.
- **Nivel 4:** párrafos y ecuaciones.

En la primera versión se recomienda **no usar `\subsection` visibles**. La prosa de §2.1–2.4 es continua y C1 tampoco fragmenta con subtítulos. Los bloques se anuncian con transiciones y, si la extensión lo exige, se evalúa después convertir A–D en subtítulos.

### 3.2. Mapa de bloques

| Bloque | Unidad | Afirmaciones | Pregunta rectora | Función expositiva | Salida |
| --- | --- | ---: | --- | --- | --- |
| **A** | U01 | 19 | ¿Qué se sabe y cuándo? | Información disponible, procedencia y admisibilidad | Conjunto de información \(\mathcal G_n\) y entradas admisibles |
| **B** | U02 | 15 | ¿Qué se predice y con qué ley? | Objetivo, ley condicionada, funcionales y propagación | Ley \(\mathsf Q_n\) del objetivo y de sus funcionales |
| **C** | U03 | 20 | ¿Qué acción es óptima y con qué riesgo? | Pérdida, riesgo, decisión y selección medible | Regla óptima y riesgo asociado |
| **D** | U04 | 20 | ¿Cómo se evalúa una ley emitida? | Pronóstico probabilístico, puntuación, calibración y comparación | Criterios de evaluación y puente a C3 |

La tabla no asigna afirmaciones individuales a párrafos. Solo fija la función de cada unidad y su producto expositivo.

### 3.3. Justificación de la jerarquía

- **Continuidad:** C2 sigue siendo parte del marco teórico y no interrumpe el paso de C1 a Metodología.
- **Legibilidad:** cuatro bloques con una pregunta cada uno evitan que la sección se lea como un catálogo de resultados.
- **Trazabilidad:** cada bloque corresponde a una unidad científica ya aprobada y conserva su alcance.
- **Flexibilidad:** los movimientos internos permiten crecer o recortar sin rehacer la estructura.
- **Compatibilidad:** la ausencia de subtítulos mantiene el estilo del capítulo y facilita la transición desde C1.

## 4. Orden lógico de exposición

### 4.1. Orden global

\[
\text{C1}
\;\longrightarrow\;
\text{A (U01)}
\;\longrightarrow\;
\text{B (U02)}
\;\longrightarrow\;
\text{C (U03)}
\;\longrightarrow\;
\text{D (U04)}
\;\longrightarrow\;
\text{C3}.
\]

La razón es que cada bloque presupone el anterior:

- Sin información admisible no se puede definir una ley condicionada.
- Sin objetivo y ley no se puede definir una pérdida ni un riesgo.
- Sin pérdida y riesgo no se puede decidir qué acción es óptima.
- Sin ley emitida y acción no se puede puntuar un pronóstico probabilístico.

D y C se conectan en ambos sentidos: una regla de puntuación es una pérdida sobre leyes, y una ley emitida es una acción. Esa reciprocidad debe explicarse una sola vez y no repetirse.

### 4.2. Orden interno

| Bloque | Movimientos |
| --- | --- |
| **A** | A.1 relojes y objeto · A.2 mensajes, versiones y filtración · A.3 selección, composición y procedencia · A.4 admisibilidad y no anticipación |
| **B** | B.1 del soporte físico al objetivo · B.2 ley al corte y ley condicionada · B.3 funcionales, imágenes y marginales · B.4 propagación y transiciones |
| **C** | C.1 acciones, reglas y pérdida · C.2 riesgo condicionado y poblacional · C.3 decisión cuadrática y media · C.4 cuantiles y pinball · C.5 excedencia, alerta y costos · C.6 selección medible y decisiones conjuntas |
| **D** | D.1 ley emitida como acción · D.2 propiedad estricta y calibración · D.3 Brier y excedencia · D.4 log-score y KL · D.5 CRPS · D.6 marginales, conjunta y funcionales |

### 4.3. Dependencias transversales

```text
C1 §2.4
   │
   ▼
A  U01  ──────────────┐
   │                  │
   ▼                  │
B  U02  ───────┐      │
   │           │      │
   ▼           ▼      │
C  U03  ◄──────┘      │
   │                  │
   ▼                  │
D  U04  ◄─────────────┘
   │
   ▼
C3 / Metodología
```

- **A → B:** \(\mathcal G_n\) y la procedencia fijan qué ley condicionada tiene sentido.
- **B → C:** \(\mathsf Q_n\) y la pérdida determinan el riesgo de cada acción.
- **C → D:** una ley emitida es una acción medible; su riesgo se integra bajo \(\mathsf Q_n\).
- **D → C:** una regla de puntuación propia es una pérdida sobre leyes; su óptimo es la ley verdadera en la clase.
- **A → D:** la calibración se evalúa con la información efectivamente usada; no se puede separar del corte.
- **B → D:** marginales y acoplamiento condicionan qué se puede identificar y comparar.

### 4.4. Órdenes alternativos y por qué no se adoptan

- **Empezar por las reglas de puntuación:** presupone que ya existe una ley emitida y una acción; además separaría D de C, que es su origen conceptual.
- **Empezar por las decisiones:** presupone el objetivo y la ley; produciría un salto desde C1 a C3 sin pasar por B.
- **Empezar por los datos:** A ya lo hace, pero no puede quedarse ahí: la sección debe llegar a la evaluación.
- **Separar U03 y U04 en capítulos:** duplicaría la noción de riesgo y perdería la reciprocidad entre decisión y puntuación.
- **Ordenar por tipo de resultado matemático:** mezclaría existencia, medibilidad, finitud y optimalidad, y dificultaría la lectura.

## 5. Dependencias respecto de C1

### 5.1. Dependencias formales

| C1 | Contenido que C2 hereda | Uso en C2 | Precaución |
| --- | --- | --- | --- |
| `(2.120)–(2.123)` | Registro, información, filtración y acceso | A.1–A.4 | No redefinir el registro; C2 añade relojes y procedencia |
| `(2.130)–(2.132)` | Esperanza condicional, torre, Jensen y núcleo regular | B.2–B.4, C.2 | Citar, no volver a demostrar |
| `(2.133)–(2.135)` | Proyección afín y brecha de riesgo | C.3 | Usar como contraste, no como punto de partida |
| `(2.136)` | Cambio de ley con igual media | C.2–C.3 | Recordar que la media no identifica la ley |
| `(2.137)–(2.143)` | Ergodicidad y estimación | No se reabre | C2 trabaja en nivel poblacional; la estimación pertenece a C3 |
| §2.1 `(2.6)–(2.8)` | Agregación física y promedios | B.1 | No trasladar la medida de caudal a otros promedios |
| C1 `(2.121)` | Ponderación por caudal | B.1 | Mantener numerador y denominador del mismo operador |
| §2.2 | Medición y selección granulométrica de PM\(_{2.5}\) | A.1, B.1 | El objetivo es un registro procesado, no la concentración “verdadera” sin procedencia |
| Figura `2.17` | Predicción afín y brecha condicional | C.3 | Referenciar si aclara; no repetir la figura |

### 5.2. Qué hereda C2

- La distinción entre **información** y **registro**.
- La noción de **ley condicionada** y de **núcleo regular**.
- La **propiedad de torre** para ampliaciones de información y propagación.
- La **desigualdad de Jensen** para retransformaciones.
- La **proyección afín** como caso de referencia, no como solución general.
- La diferencia entre **nivel poblacional** y **nivel muestral**.
- La advertencia de que **media y ley** son objetos distintos.

### 5.3. Qué no debe repetir C2

- La derivación de la esperanza condicional y del núcleo regular.
- La demostración de la propiedad de torre.
- La construcción de la proyección afín y de la identidad de riesgo.
- La teoría de ergodicidad, autocovarianza y estimación consistente.
- La física de transporte, deposición, capa límite y selección granulométrica.
- Los ejemplos de dependencia temporal de C1, salvo una referencia breve cuando B los necesite.

### 5.4. Qué debe delimitar C2

- \(\mathcal G_n\) de C2 no es la \(\mathcal I\) invariante de C1.
- \(\mathsf Q_n\) de C2 no es la masa \(Q_i(t)\) de §2.1.
- \(\mathcal R\) de C2 no es la remoción \(R_i\) de §2.1.
- \(\mathsf S\) de C2 no es el operador de desplazamiento \(S\) de C1.
- \(\ell_\tau\) de C2 no es la concentración \(\rho(t)\) de §2.1.
- \(\mathsf T_{n,j}\) de C2 no es la temperatura \(T\) de §2.1.
- \(\varphi\) de C2 no es la gravedad \(g\) de §2.1.
- \(\delta\) de C2 es una regla; \(\delta_x\) es la masa puntual de Dirac.

## 6. Bloque A — U01: información disponible, procedencia y admisibilidad

### 6.1. Función

Fijar qué información existe realmente al corte \(u_n\), con qué relojes, versiones y procedencia, y qué entradas son admisibles para un pronóstico emitido en \(e_n\). El bloque responde a la pregunta **qué se sabe y cuándo**.

### 6.2. Movimientos

**A.1. Relojes y objeto.** Distinguir validez nominal, publicación, acceso efectivo, emisión y verificación. Introducir \(u_n\), \(e_n\), \(t_k\) y \(Y_{n,h}\). Dejar claro que la antelación física se mide respecto de extremos, corte o entrega según la pregunta, y que \(k=n+h\) es solo un caso de alineación.

**A.2. Mensajes, versiones y filtración.** Representar llegada, contenido y mensaje marcado: \(\mathsf M_i(u)\), \(\mathsf D_i\), \(\mathsf W_i(u)\), \(\mathsf A_i\). Construir \(\mathcal G_u^{\mathrm{disp}}\) y mostrar que el truncamiento recupera el historial. Usar CE14 solo para separar instantánea y mensaje marcado, no para repetir toda la teoría de filtración.

**A.3. Selección, composición y procedencia.** Tratar prioridad, máximo, empates y ausencia. Distinguir \(\mathcal G_u^{\mathrm{ret}}\) y \(\widetilde{\mathcal G}_u^{\mathrm{disp}}\). Explicar la composición medible de entradas, elecciones y artefacto, y separar la conclusión matemática de la auditoría operativa. CE05 y CE06 son los controles de alcance.

**A.4. Admisibilidad y no anticipación.** Definir entradas admisibles, regímenes retrospectivos y el uso legítimo de información ya disponible al emitir. Advertir contra el oráculo. Cerrar con \(\mathcal G_n\) como información de emisión y con la lista de objetos que aún no están definidos: objetivo, ley, pérdida y evaluación.

### 6.3. Qué debe quedar claro

- Una salida medible no es automáticamente una salida admisible.
- La procedencia y el plazo son parte de la admisibilidad, no un comentario posterior.
- Una instantánea puede ser medible y perder información; un mensaje marcado puede conservarla.
- La información futura no es automáticamente ilegítima: depende de si ya estaba disponible al emitir.
- El corte de uso y el corte de ajuste son distintos.

### 6.4. Transición a B

> Una vez fijado qué información existe al corte, queda definir qué objeto se predice y qué ley lo describe.

## 7. Bloque B — U02: objetivo, ley condicionada y propagación

### 7.1. Función

Definir el objeto de predicción \(Y_{n,h}\), su ley condicionada \(\mathsf Q_n=\mathcal L(Y_{n,h}\mid\mathcal G_n)\) y la forma de obtener leyes de funcionales, imágenes y estados. El bloque responde a la pregunta **qué se predice y con qué ley**.

### 7.2. Movimientos

**B.1. Del soporte físico al objetivo.** Partir de \(\rho(t)\), la ventana \(I_k\) y el operador de observación. Definir \(Y_{n,h}\) como registro procesado con ventana y versión declaradas. Introducir \(\mathbf Y_n\), los pesos de agregación y la descomposición \(Y_{\mathrm{pas}}+Y_{\mathrm{rem}}\). No confundir el promedio ideal con la lectura efectivamente disponible.

**B.2. Ley al corte y ley condicionada.** Definir \(\mathsf Q_n\) mediante un núcleo regular. Distinguir la ley de la densidad: puede no existir densidad. Introducir la CDF \(F_{\mathsf Q_n}\) y dejar claro que \(\mathsf Q_n\) es el objeto que se pronostica, no una consecuencia automática de la media.

**B.3. Funcionales, imágenes y marginales.** Para una transformación \(\varphi\), usar la ley imagen \(\varphi_\#\mathsf Q_n\). Tratar CDF, inversa generalizada y cuantiles. Distinguir marginales de ley conjunta: las marginales no fijan el acoplamiento. Usar CE18 para máximo, recuento, unión y media de un funcional. Distinguir momentos finitos de riesgos extendidos.

**B.4. Propagación y transiciones.** Introducir la historia auxiliar \(\mathscr H_{n,j}\), el núcleo \(\mathsf T_{n,j}\) y la ley del estado \(\mathcal L_{n,j}=\mathcal L(X_{n,j}^{\mathrm{est}}\mid\mathcal G_n)\). Aplicar torre para propagar. Mostrar que iterar medias no es propagar leyes (CE22–CE23). Tratar retransformación y Jensen (CE19). Distinguir incertidumbre inicial de innovación.

### 7.3. Qué debe quedar claro

- El objetivo es un registro procesado, no una magnitud física sin procedencia.
- La ley condicionada puede existir sin densidad.
- Una media no identifica una ley; dos leyes con igual media pueden dar decisiones distintas.
- Las marginales no determinan el acoplamiento.
- Un funcional no lineal puede requerir la ley conjunta o un pronóstico directo.
- La propagación de una ley no es la evaluación de la transición en un estado medio.

### 7.4. Transición a C

> La ley condicionada describe el resultado posible; decidir exige una pérdida, una acción admisible y un riesgo.

## 8. Bloque C — U03: pérdida, riesgo y decisión

### 8.1. Función

Formular la decisión como elección de una acción o regla frente a una pérdida, definir el riesgo condicionado y poblacional, y establecer cuándo existe una regla óptima medible. El bloque responde a la pregunta **qué acción es óptima y con qué riesgo**.

### 8.2. Movimientos

**C.1. Acciones, reglas y pérdida.** Introducir el espacio de acciones, las reglas deterministas y aleatorizadas, y la pérdida \(L(\omega,a,y)\). Exigir medibilidad conjunta. Distinguir una acción puntual de una regla.

**C.2. Riesgo condicionado y poblacional.** Definir \(r_n(\omega,a)\) y \(\mathcal R(\delta)\). Enunciar la optimalidad bayesiana y el converso bajo referencia finita. Tratar riesgos extendidos y finitud condicionada frente a global (CE25, CE33). No prometer que toda esperanza existe.

**C.3. Decisión cuadrática y media.** Completar el cuadrado y obtener media condicionada más varianza. Distinguir el mínimo en un conjunto de acciones de la alcanzabilidad del ínfimo (CE24). Usar la proyección afín de C1 como contraste, no como solución universal.

**C.4. Cuantiles y pinball.** Definir \(\ell_\tau\) y su subgradiente. Identificar el conjunto de óptimos y el representante inferior. Tratar átomos, mesetas y no unicidad (CE26–CE28). Discutir equivarianza y sus límites (CE20–CE21). No usar continuidad como prueba de unicidad.

**C.5. Excedencia, alerta y costos.** Definir el evento \(J\), su probabilidad \(q\) y el umbral de acción \(p^\star\). Comparar costos de falsos positivos y falsos negativos. Tratar empates y costos nulos antes de dividir. Distinguir la probabilidad física de la regla de alerta. CE29 y CE30 separan media, evento y costos.

**C.6. Selección medible y decisiones conjuntas.** Pasar de decisiones marginales a decisiones conjuntas. Distinguir factibilidad de estructura de dependencia (CE31). Tratar máximo de decisiones marginales y funcionales (CE32). Cerrar con la diferencia entre existencia, selección medible y realización operativa.

### 8.3. Qué debe quedar claro

- Una pérdida no es una métrica de evaluación: es el objeto que define la decisión.
- El riesgo condicionado y el poblacional son distintos.
- La existencia de un ínfimo no garantiza una acción óptima alcanzable.
- El cuantil inferior es una selección medible, no la única posible.
- La probabilidad de excedencia no es la decisión de alertar.
- Las decisiones marginales pueden no ser factibles conjuntamente.
- Una regla aleatorizada requiere controlar la dependencia entre semilla y costos.

### 8.4. Transición a D

> Una regla se evalúa por su riesgo; para comunicar y comparar pronósticos probabilísticos hace falta puntuar leyes, no solo acciones.

## 9. Bloque D — U04: pronóstico probabilístico y reglas de puntuación

### 9.1. Función

Formular la ley emitida como una acción medible, definir reglas de puntuación propias, distinguir calibración de optimalidad y comparar leyes y funcionales. El bloque responde a la pregunta **cómo se evalúa una ley emitida**.

### 9.2. Movimientos

**D.1. Ley emitida como acción.** Definir \(\widehat{\mathsf Q}_n\) como ley emitida y como acción medible. Definir el riesgo de una ley bajo \(\mathsf Q_n\). Introducir la regla de puntuación \(\mathsf S(P,y)\) y su riesgo \(\mathcal R_{\mathsf S}(P;\mathsf Q)\). Dejar claro que puntuar una ley no es lo mismo que decidir una acción.

**D.2. Propiedad estricta y calibración.** Definir entropía \(H_{\mathsf S}(\mathsf Q)\) y exceso \(D_{\mathsf S}(\mathsf Q,P)\). Enunciar propiedad estricta y su consecuencia: en la clase, el óptimo es la ley verdadera. Aclarar que la propiedad estricta es una condición dentro de una clase de leyes y no agota la evaluación. Distinguir calibración, optimalidad condicionada y rendimiento (CE34). No afirmar que una probabilidad calibrada usa toda la información.

**D.3. Brier y excedencia.** Desarrollar el Brier escalar y el de dos categorías. Mostrar la descomposición y la relación con la probabilidad de excedencia. Distinguir la probabilidad que se puntúa de la decisión que se toma con costos. Tratar los extremos y la duplicación de convención.

**D.4. Log-score y KL.** Definir la pérdida logarítmica con una medida de referencia \(\nu_{\mathrm{ref}}\). Distinguir densidad, soporte y masa puntual. Estudiar el orden de KL y el signo de la diferencia. Tratar riesgos extendidos y dominios de finitud (CE35–CE38). No usar la resta de riesgos si las partes no son integrables.

**D.5. CRPS.** Partir de la CDF, integrar pinball en todos los niveles y obtener la representación por Brier. Exigir primer momento finito cuando corresponda. Distinguir el riesgo puntual del auto-riesgo (CE39). Tratar pronósticos por cuantiles, leyes empíricas y pares de realizaciones. No convertir la regla de energía en el criterio principal: el alcance de C2 es escalar y la evaluación vectorial pertenece a otra discusión.

**D.6. Marginales, conjunta y funcionales.** Sumar puntuaciones marginales y distinguir marginales activas de ley completa. Tratar acoplamiento, máximo, alerta y funcionales (CE18, CE32, CE40). Explicar qué identifica un número finito de cuantiles y qué no. Cerrar con el alcance de la evaluación y el puente a C3.

### 9.3. Qué debe quedar claro

- Una regla de puntuación es una pérdida sobre leyes, no una decisión sobre acciones.
- Propiedad estricta no es lo mismo que calibración ni agota la evaluación.
- Calibración no es lo mismo que optimalidad condicionada.
- Una ley puede ser calibrada y no usar información relevante.
- La pérdida logarítmica requiere declarar la medida de referencia y el dominio.
- CRPS no es una métrica universal: su dominio y su interpretación deben declararse.
- Un número finito de cuantiles no identifica una CDF.
- Las marginales no identifican el acoplamiento ni el desempeño de un funcional.

### 9.4. Transición a C3

> C2 fija el objeto, la decisión y el criterio poblacional de evaluación. La metodología debe elegir estimadores, referencias, protocolos de verificación y comparaciones empíricas.

## 10. Hilos transversales

| Hilo | A | B | C | D | Regla de exposición |
| --- | --- | --- | --- | --- | --- |
| **Existencia, medibilidad y realización** | Selección de mensajes y composición | Núcleo y ley condicionada | Existencia de óptimo y selección medible | Regla de puntuación medible | Distinguir siempre los tres niveles; no usar “existe” como sinónimo de “se puede implementar” |
| **Finitud y riesgos extendidos** | Integrabilidad de entradas | Momentos y leyes imagen | Riesgo finito o infinito | Log-score y CRPS | Declarar el dominio de cada esperanza y separar finitud casi segura de integrabilidad |
| **Dependencia y acoplamiento** | Información conjunta disponible | Marginales frente a ley conjunta | Decisiones conjuntas y restricciones | Puntuaciones marginales y funcionales | No inferir acoplamiento desde marginales; usar CE18 como control |
| **Cuantiles** | — | Inversa generalizada | Pinball y conjunto de óptimos | CRPS y cuantiles emitidos | Mantener una sola definición de cuantil y recordar la selección inferior |
| **Calibración, optimalidad y rendimiento** | Información usada al emitir | Ley verdadera | Regla óptima | Puntuación propia | Separar los tres conceptos en D y no anticiparlos en C |
| **No anticipación y procedencia** | Relojes y acceso | Objeto y ventana | Acción al corte | Evaluación con información admisible | Recordar A en B y D; no convertir la evaluación en un ejercicio con oráculo |
| **Poblacional frente a muestral** | Entradas observadas | Ley poblacional | Riesgo poblacional | Puntuación poblacional | C2 no estima; C3 estima |

## 11. Compatibilidad notacional

### 11.1. Principio

C2 conserva la notación de C1 y de §2.1–2.3 siempre que sea posible. Cuando un símbolo ya tiene un uso estable, C2 adopta una variante local con subíndice, caligrafía o sans-serif. No se propone renombrar C1 ni §2.1–2.3. Las adaptaciones son editoriales, no cambios científicos.

### 11.2. Notación heredada que conviene conservar

| Objeto | Símbolo |
| --- | --- |
| Espacio de probabilidad | \((\Omega_{\mathrm{prob}},\mathcal F,\mathbb P)\) |
| Dominio físico | \(\Omega(t)\) |
| Concentración física | \(\rho(t)\), \(\rho_i(\mathbf{x},t)\) |
| Masa | \(Q_i(t)\) |
| Registro | \(Y_k\), \(Y_{n,h}\) |
| Información al corte | \(\mathcal G_n\) |
| Media condicionada | \(\mathbb E[\,\cdot\mid\mathcal G_n]\) |
| Ley de un vector o de una variable | \(\mathcal L(Y)\), \(\mathcal L(Y\mid\mathcal G_n)\) |
| Núcleo regular | \(K\) o el núcleo declarado en C1 |
| Información invariante | \(\mathcal I\) |
| Desplazamiento | \(S\) |
| Proyección a la coordenada | \(\pi_n\) |

### 11.3. Colisiones y resoluciones propuestas

| Objeto | Uso previo | Propuesta para C2 | Motivo |
| --- | --- | --- | --- |
| Ley condicionada | \(Q_i(t)\) masa en §2.1 | \(\mathsf Q_{n,h}\) o \(\mathsf Q_n\) | La sans-serif distingue la ley de la masa |
| Ley emitida | \(P\) presión en §2.1 | \(\widehat{\mathsf Q}_{n,h}\) | Evita la presión y la ley física |
| Núcleo de transición | \(T\) temperatura en §2.1 | \(\mathsf T_{n,j}\) | La sans-serif evita la temperatura |
| Ley del estado | \(\mu_n\) media en C1; \(\pi_n\) proyección en C1 | \(\mathcal L_{n,j}=\mathcal L(X_{n,j}^{\mathrm{est}}\mid\mathcal G_n)\) | Evita la media y la proyección |
| Riesgo | \(R_i\) remoción en §2.1 | \(\mathcal R(\delta)\) | La caligrafía distingue el riesgo |
| Puntuación | \(S\) desplazamiento en C1 | \(\mathsf S(P,y)\) | La sans-serif evita el operador de desplazamiento |
| Pérdida | \(L\) longitud en §2.1 | \(\ell(a,y)\) | La minúscula evita la longitud |
| Pinball | \(\rho(t)\) concentración | \(\ell_\tau(a,y)\) | Evita la concentración física |
| Medida de referencia | \(\lambda\) recorrido libre medio o tasa de decaimiento | \(\nu_{\mathrm{ref}}\) | Evita el recorrido libre y la tasa |
| Contenido de dato | \(D\) difusividad | \(\mathsf D_i\) | La sans-serif evita la difusividad |
| Llegada de mensaje | \(M\) masa o muestra | \(\mathsf M_i(u)\) | La sans-serif evita la masa |
| Mensaje marcado | \(W\) peso de selección | \(\mathsf W_i(u)\) | La sans-serif evita el peso |
| Tiempo de acceso | \(A\) amplitud | \(\mathsf A_i\) | La sans-serif evita la amplitud |
| Transformación | \(g\) gravedad | \(\varphi\) | Evita la gravedad |
| Número de horizontes | \(H\) altura de escala | \(N_h\) o \(m\) | Evita la altura |
| Regla de decisión | \(\delta_a\) Dirac | \(\delta\) | Se distingue por el subíndice \(a\) de la masa puntual |
| Nivel cuantílico | \(\tau_i\) tiempo de residencia | \(\tau\) | Se conserva \(\tau_i\) con su subíndice en §2.1; C2 no lo usa |

### 11.4. Convenciones de ecuaciones y referencias

- Numerar solo las ecuaciones que se citen o que fijen una definición.
- Usar `\label{eq:...}` con prefijos semánticos: `eq:ley_condicionada`, `eq:riesgo_pinball`, `eq:crps`.
- Referenciar C1 por ecuación, no repetir su derivación.
- No cambiar la etiqueta `sec:fundamentos_pronostico` de C1.
- Etiquetar C2 como `sec:formulacion_probabilistica_pronostico`.
- Reservar `fig:` y `tab:` para objetos que realmente se incluyan; no crear etiquetas huérfanas.

### 11.5. Nota sobre la consolidación

La consolidación usa \(Q_n\), \(P_n\), \(S\), \(R\), \(L\), \(\rho_\tau\), \(\mu_{n,j}\), \(T_{n,j}\), \(\lambda\), \(g\), \(H\), \(D_i\), \(M_i\), \(W_i\) y \(A_i\). Esa notación es internamente coherente y debe conservarse en los registros de Codex. Las variantes de esta sección son solo para el manuscrito, donde esos símbolos ya tienen usos físicos o estadísticos.

## 12. Riesgos de composición y mitigaciones

| Riesgo | Manifestación | Mitigación |
| --- | --- | --- |
| **Solapamiento con C1** | Repetir condicionamiento, torre, proyección o ergodicidad | Citar C1 y usar solo lo necesario para C2 |
| **Solapamiento con C3** | Convertir C2 en un manual de estimadores, baselines o validación | Mantener C2 en nivel poblacional; dejar estimación y protocolos a C3 |
| **Catálogo de resultados** | Sucesión de afirmaciones sin hilo narrativo | Una pregunta por bloque y una transición al final de cada bloque |
| **Exceso de formalismo** | Demasiadas definiciones antes de la primera idea sustantiva | Abrir cada bloque con el problema y introducir la notación a medida |
| **Notación sobrecargada** | Símbolos que cambian de significado entre §2.1, C1 y C2 | Tabla de notación y variantes locales; no redefinir C1 |
| **Marginales tratadas como conjuntas** | Inferir acoplamiento o desempeño de funcionales desde marginales | CE18 como control explícito en B, C y D |
| **Finitud no declarada** | Usar esperanzas o diferencias de riesgo sin dominio | Declarar dominios y distinguir riesgos extendidos |
| **Existencia confundida con implementación** | Afirmar que un óptimo existe porque el ínfimo es finito | Distinguir existencia, selección medible y realización |
| **Calibración confundida con optimalidad** | Presentar una probabilidad calibrada como pronóstico óptimo | CE34 y separación conceptual en D |
| **Anticipación de resultados** | Incluir comparaciones empíricas o valores de información | C2 solo define objetos y criterios; los resultados van a C3–C7 |

## 13. Criterios de composición

### 13.1. Prosa y estructura

- Escribir en prosa continua, con párrafos que desarrollen una sola idea.
- Abrir cada bloque con la pregunta que responde y cerrarlo con la transición al siguiente.
- No usar listas dentro del manuscrito salvo para enumerar objetos matemáticos o pasos de una definición.
- Evitar encabezados internos en la primera versión; si la extensión supera 18 páginas, evaluar subtítulos solo para B y C.

### 13.2. Ecuaciones

- Incluir una ecuación cuando fije una definición, una identidad o una condición que se usará después.
- No incluir cálculos intermedios que no se reutilicen.
- Agrupar relaciones relacionadas en un mismo bloque matemático.
- Dejar las demostraciones largas fuera del cuerpo; en el texto, explicar qué hipótesis fija cada resultado.

### 13.3. Demostraciones

- Las demostraciones completas no van al cuerpo de la tesis.
- Se conserva el argumento que explica por qué una hipótesis es necesaria.
- Las pruebas de existencia, medibilidad y finitud se resumen en una frase precisa y se remiten al material de estudio.
- La selección concreta de qué demostraciones resumir se difiere a la etapa de selección de afirmaciones.

### 13.4. Contraejemplos

- No se seleccionan ahora los 40 contraejemplos.
- En el cuerpo se usan solo los que separan hipótesis necesarias o evitan una conclusión falsa.
- Los contraejemplos largos van a notas o material de respaldo.
- CE14, CE18, CE24, CE29, CE34, CE39 y CE40 son candidatos naturales por su función estructurante, pero su inclusión final se decidirá con la selección de afirmaciones.

### 13.5. Figuras y tablas

- No se requieren figuras nuevas obligatorias.
- Una tabla de síntesis de objetos y decisiones puede ayudar al final de C2; su necesidad se evaluará después de la primera redacción.
- Si se incluye una figura, debe aclarar una distinción que la prosa no resuelve con la misma economía.
- Reservar la numeración disponible: figuras desde 2.18, tablas desde 2.4.

### 13.6. Extensión orientativa

| Bloque | Contenido | Páginas estimadas |
| --- | --- | --- |
| A | U01, cuatro movimientos | 2,5–3,5 |
| B | U02, cuatro movimientos | 3,5–4,5 |
| C | U03, seis movimientos | 3,5–4,5 |
| D | U04, seis movimientos | 3,5–4,5 |
| **Total** | **Una sección, cuatro bloques** | **13–17** |

La estimación es preliminar y supone composición en prosa continua, sin anexos. Se ajustará después de la selección de afirmaciones y de la primera redacción.

## 14. Cuestiones que requieren decisión del investigador

1. **Título.** Se propone «Formulación probabilística del pronóstico, la decisión y la evaluación». Alternativas: «Fundamentos probabilísticos de la predicción y su evaluación» y «Formulación probabilística del pronóstico y evaluación de pronósticos».
2. **Jerarquía visible.** Se recomienda una sola sección con bloques internos sin `\subsection`. Si se prefieren subtítulos, conviene limitarlos a los cuatro bloques A–D.
3. **Notación de leyes.** Se recomienda \(\mathsf Q_n\) y \(\widehat{\mathsf Q}_n\) para evitar la masa \(Q_i(t)\) y la presión \(P\). Si se prefiere la notación de la consolidación, usar \(Q_n\) y \(\widehat P_n\) con declaración local.
4. **Puntuación y riesgo.** Se recomienda \(\mathsf S\) para la regla de puntuación y \(\mathcal R\) para el riesgo. Si se conserva \(S\) y \(R\), deben declararse localmente y no usarse en los mismos párrafos que el desplazamiento o la remoción.
5. **Pérdida y pinball.** Se recomienda \(\ell\) y \(\ell_\tau\). Si se conserva \(L\) y \(\rho_\tau\), hay que separar explícitamente la longitud y la concentración física.
6. **Transformación y núcleo.** Se recomienda \(\varphi\) para transformaciones y \(\mathsf T_{n,j}\) para el núcleo de transición.
7. **Ley del estado.** Se recomienda no introducir \(\mu_{n,j}\); usar \(\mathcal L_{n,j}\) o la expresión completa, para no confundir con la media \(\mu_n\) ni con la proyección \(\pi_n\) de C1.
8. **Medida de referencia.** Se recomienda \(\nu_{\mathrm{ref}}\) en lugar de \(\lambda\), que ya tiene usos físicos.
9. **Tabla de síntesis.** Decidir si C2 termina con una tabla de objetos, decisiones y criterios, o si la síntesis se deja a la transición hacia C3.
10. **Puente a C3 y C7.** Decidir cuánto explicar al final sobre estimación, baselines y valor de información sin invadir los capítulos posteriores.

## 15. Trazabilidad y siguiente etapa

### 15.1. Fuentes consultadas

- `CODEX/consolidacion/CONSOLIDACION_CIENTIFICA_C2.md`
- `CODEX/consolidacion/MATRIZ_ESTADO_VALIDACION_C2.tsv`
- `capitulos/02_marco_teorico.tex`, §2.1–2.3 y línea de inclusión de C1
- `capitulos/02_procesos_estocasticos.tex`, C1 completo
- `main.tex`, `main.toc` y `main.aux` para estructura y numeración
- `AGENTS.md` y `ESTADO_TESIS.md` para convenciones y continuidad
- `IA/C1/CODEX/composicion/PROPUESTA_COMPOSICION_C1.md` como referencia de estilo

### 15.2. Lo que no se hizo

- No se seleccionaron individualmente las 74 afirmaciones.
- No se asignaron afirmaciones a párrafos.
- No se eligieron los contraejemplos definitivos.
- No se redactó la sección.
- No se modificó el manuscrito.
- No se modificaron los registros de Codex.
- No se hicieron commits.

### 15.3. Siguiente etapa

1. Aprobar o ajustar esta arquitectura, el título y las convenciones notacionales.
2. Seleccionar, a partir de la matriz, qué afirmaciones y contraejemplos pasan al cuerpo, cuáles se resumen y cuáles quedan en respaldo.
3. Redactar C2 por bloques, comenzando por A y B, y verificar la compilación y la numeración después de cada bloque.
