# C2 · Arquitectura expositiva

**Estado.** Copia de trabajo de la arquitectura aprobada, con las remisiones y formulaciones armonizadas tras la auditoría. [Propuesta rectora](PROPUESTA_COMPOSICION_C2.md)
**Base:** `CODEX/consolidacion/CONSOLIDACION_CIENTIFICA_C2.md` y `CODEX/consolidacion/MATRIZ_ESTADO_VALIDACION_C2.tsv`.
**Procedencia.** La versión base, el antecedente y el antecedente de rectificación se conservan íntegros en [OPENCODE/composicion](../../OPENCODE/composicion/). La [auditoría](AUDITORIA_COMPOSICION_OPENCODE_C2.md) registra sus huellas.
**Alcance:** fija el punto de incorporación, la jerarquía, el orden lógico, las dependencias respecto de C1, las transiciones, la compatibilidad notacional y las precisiones CC2. La selección editorial de las 74 afirmaciones se desarrolla en `MATRIZ_SELECCION_EDITORIAL_C2.tsv`.

## Registro de rectificaciones

1. **Incorporación.** C2 se mantiene inmediatamente después de C1. No se fija todavía como Sección 2.5.
2. **Agrupación y numeración.** La arquitectura de referencia agrupa C1–C3 en §2.4, C4–C6 en §2.5 y C7 en §2.6. La numeración definitiva queda pendiente y no se hard-codea en esta propuesta.
3. **C3.** C3 es un bloque del marco teórico sobre generalización y modelos estadísticos de referencia. No equivale al capítulo de Metodología. Después de C3 quedan todavía C4–C7 dentro del marco teórico; Metodología es posterior.
4. **Título.** Se adopta provisionalmente «Formulación matemática del pronóstico y su evaluación».
5. **Notación.** Se conserva preferentemente la notación aprobada en la consolidación de C2. Las variantes se introducen solo cuando exista una ambigüedad efectiva con C1 o con los fundamentos atmosféricos.
6. **Demostraciones.** No se adopta una prohibición general de incluir demostraciones completas en el manuscrito. La profundidad se decide por afirmación.
7. **Extensión.** La estimación de 13–17 páginas es solo una referencia preliminar y no una restricción.
8. **Precisiones CC2.** Se incorporan las siete precisiones aprobadas, con atención especial a CC2-04, CC2-05 y CC2-06.
9. **Selección editorial.** Se examinan individualmente las 74 afirmaciones y se registran en una matriz TSV uniforme, por unidades y con persistencia progresiva.
10. **Alcance de esta etapa.** La composición, la selección ya aprobada y las especificaciones analíticas se someten a aprobación antes de intervenir el manuscrito o producir las figuras.

## 0. Resumen ejecutivo

- C2 se incorpora **inmediatamente después de C1**; la numeración y el nivel LaTeX quedan pendientes.
- Se propone **una sola unidad expositiva** con cuatro bloques internos: U01, U02, U03 y U04.
- El orden es **información → objetivo y ley → decisión → evaluación probabilística**.
- La sección no repite la física de §2.1–2.3 ni la teoría de procesos, condicionamiento y ergodicidad de C1; las usa y las referencia.
- El principal riesgo editorial es la **colisión de notación** con §2.1 y C1, no la falta de contenido.
- La notación de la consolidación es la referencia preferente; las variantes son excepciones locales por ambigüedad efectiva.
- La selección individual de afirmaciones, contraejemplos y demostraciones se registra en `MATRIZ_SELECCION_EDITORIAL_C2.tsv`.

## 1. Punto de incorporación

### 1.1. Estado actual del manuscrito

- El capítulo 2 contiene §2.1 Calidad del aire, §2.2 Material particulado, §2.3 Meteorología y transporte, y §2.4, que es C1.
- C1 está en `capitulos/02_procesos_estocasticos.tex`, comienza con `\section[...]{...}` y termina en la línea 312.
- El capítulo 2 incluye C1 mediante `\input{capitulos/02_procesos_estocasticos}` en `capitulos/02_marco_teorico.tex:1662`.
- El capítulo 3 se incluye desde `main.tex:54`; no se debe crear un capítulo nuevo para C2.
- La numeración vigente llega a la ecuación `(2.143)`, la figura `2.17` y la tabla `2.3`.
- C1 ocupa aproximadamente las páginas impresas 90–103 y PDF 91–104.
- La agrupación prevista C1–C3 en §2.4, C4–C6 en §2.5 y C7 en §2.6 es la referencia arquitectónica. La estructura LaTeX actual todavía no la refleja y su numeración definitiva está pendiente.

### 1.2. Inserción propuesta

1. Crear `capitulos/02_fundamentos_probabilisticos_pronostico.tex`.
2. Añadir al final de `capitulos/02_marco_teorico.tex`, después de la línea 1662:
   ```latex
   \input{capitulos/02_fundamentos_probabilisticos_pronostico}
   ```
3. Abrir el archivo con el título provisional «Formulación matemática del pronóstico y su evaluación». No decidir todavía si será `\section`, `\subsection` o bloque interno: depende de la agrupación C1–C3 en §2.4.
4. No fijar la numeración de C2. La numeración vigente llega a `(2.143)`, pero el inicio definitivo depende de la reestructuración C1–C3.
5. No forzar `\clearpage`. Usar `samepage` solo donde una transición o un ejemplo no deba partirse.

### 1.3. Lo que no conviene hacer

- No fijar C2 como Sección 2.5 ni como una sección independiente antes de resolver la agrupación C1–C3.
- No convertir C2 en un capítulo aparte: rompería la continuidad del bloque C1–C3 y desplazaría la discusión.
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

C2 no es un manual de métodos ni una revisión bibliográfica. Es el puente formal entre C1 y C3, que trata generalización y modelos estadísticos de referencia; después de C3 quedan C4–C7 dentro del marco teórico y Metodología es posterior. Tampoco anticipa resultados, comparaciones de modelos ni valores de información: esos pertenecen a capítulos posteriores.

### 2.1. Precisiones CC2 incorporadas

| Código | Precisión aprobada | Consecuencia expositiva |
| --- | --- | --- |
| **CC2-01** | U01-02.c comprime «la selección por prioridad es medible si hay máximo». La prueba usa un catálogo numerable, marcas observables y un máximo o una alternativa medible declarada. La medibilidad matemática se separa de la auditoría de ejecución. | A.2 y A.3, A-DEM-01–04. |
| **CC2-02** | Algunas dependencias reúnen un fundamento y un contraste pedagógico. Las cotas de dos eventos de U02-03.c no usan la identidad de medias; la CDF de U02-03.d precede a la equivarianza; la prueba pinball de U03-03.a no requiere equivarianza. | B.3, B.4 y C.4; enlazar cada resultado con su hipótesis real y no con una dependencia decorativa. |
| **CC2-03** | El control de U02-02.a alude a ventanas disjuntas; el de U02-02.c distingue supremo puntual y esencial. La continuidad no recupera información perdida por promedios finitos. | B.1; precisar la medida de la unión y el soporte efectivo. |
| **CC2-04** | La normalidad condicionada es suficiente para obtener el factor \(\exp(s^2/2)\). La prueba complementaria muestra que el mismo valor es posible con una ley discreta. | B.3 y B-DEM-03, con el factor interpretado bajo la ley condicionada. |
| **CC2-05** | La combinación debe ser admisible y pertenecer al conjunto de minimizadores del riesgo escalar para el funcional. | C.6 y C-DEM-06. La selección concreta y el espacio vectorial de acciones responden a preguntas distintas. |
| **CC2-06** | Un peso cero puede dejar una marginal identificada por restricciones de clase. Formular la identificación directa de marginales activas o de la ley imagen; la ley completa requiere inyectividad en la clase. | D.6; no afirmar identificación de la ley completa sin inyectividad. |
| **CC2-07** | Usar identificadores completos y localizadores por líneas; conservar las versiones bibliográficas efectivamente cotejadas aunque el nombre del archivo use otro año. | Todas las filas de la matriz de selección; columna de localizador. |

Las precisiones **CC2-04**, **CC2-05** y **CC2-06** son las más delicadas porque modifican el enunciado del resultado, no solo su referencia. Deben quedar visibles en la redacción y en la matriz de selección.

## 3. Estructura jerárquica

### 3.1. Niveles

- **Nivel 1:** bloque C2 dentro de §2.4; nivel LaTeX y numeración pendientes.
- **Nivel 2:** cuatro bloques internos, A–D, correspondientes a U01–U04.
- **Nivel 3:** movimientos internos A.1–A.4, B.1–B.4, C.1–C.6 y D.1–D.6.
- **Nivel 4:** párrafos y ecuaciones.

En la primera versión se recomienda **no usar `\subsection` visibles**. La prosa de §2.1–2.4 es continua y C1 tampoco fragmenta con subtítulos. Los bloques se anuncian con transiciones y, si la extensión lo exige, se evalúa después convertir A–D en subtítulos.

### 3.2. Mapa de bloques

| Bloque | Unidad | Afirmaciones | Pregunta rectora | Función expositiva | Salida |
| --- | --- | ---: | --- | --- | --- |
| **A** | U01 | 19 | ¿Qué se sabe y cuándo? | Información disponible, procedencia y admisibilidad | Conjunto de información \(\mathcal G_n\) y entradas admisibles |
| **B** | U02 | 15 | ¿Qué se predice y con qué ley? | Objetivo, ley condicionada, funcionales y propagación | Ley \(Q_n\) del objetivo y de sus funcionales |
| **C** | U03 | 20 | ¿Qué acción es óptima y con qué riesgo? | Pérdida, riesgo, decisión y selección medible | Regla óptima y riesgo asociado |
| **D** | U04 | 20 | ¿Cómo se evalúa una ley emitida? | Pronóstico probabilístico, puntuación, calibración y comparación | Criterios de evaluación y puente a C3 (generalización y modelos de referencia) |

La tabla no asigna afirmaciones individuales a párrafos. Solo fija la función de cada unidad y su producto expositivo.

### 3.3. Justificación de la jerarquía

- **Continuidad:** C2 sigue siendo parte del marco teórico y no interrumpe el paso de C1 a C3; después de C3 quedan C4–C7 dentro del marco teórico y luego Metodología.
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
\text{C3}
\;\longrightarrow\;
\text{C4–C7}
\;\longrightarrow\;
\text{Metodología}.
\]

C3 es el bloque de generalización y modelos estadísticos de referencia; después de C3 quedan C4–C7 dentro del marco teórico y Metodología es el capítulo siguiente. La razón es que cada bloque presupone el anterior:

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
C3 (generalización y modelos de referencia)
   │
   ▼
C4–C7 (resto del marco teórico)
   │
   ▼
Metodología
```

- **A → B:** \(\mathcal G_n\) y la procedencia fijan qué ley condicionada tiene sentido.
- **B → C:** \(Q_n\) y la pérdida determinan el riesgo de cada acción.
- **C → D:** una ley emitida es una acción medible; su riesgo se integra bajo \(Q_n\).
- **D → C:** una regla de puntuación propia es una pérdida sobre leyes; su óptimo es la ley verdadera en la clase.
- **A → D:** la calibración se evalúa con la información efectivamente usada; no se puede separar del corte.
- **B → D:** marginales, acoplamiento y restricciones de identificación condicionan qué se puede identificar y comparar.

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
| `(2.137)–(2.143)` | Ergodicidad y estimación | No se reabre | C2 trabaja en nivel poblacional; la estimación pertenece a Metodología y C3 formula generalización y modelos de referencia |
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
- \(Q_n\) de C2 no es la masa \(Q_i(t)\) de §2.1.
- \(R\) de C2 no es la remoción \(R_i\) de §2.1.
- \(S\) de C2 no es el operador de desplazamiento \(S\) de C1.
- \(\rho_\tau\) de C2 no es la concentración \(\rho(t)\) de §2.1.
- \(T_{n,j}\) de C2 no es la temperatura \(T\) de §2.1.
- \(g\) de C2 no es la gravedad \(g\) de §2.1.
- \(\delta\) de C2 es una regla; \(\delta_a\) es la masa puntual de Dirac.

La notación de la consolidación es la referencia. Si dos de estos usos coinciden en el mismo pasaje, se aplica la variante local correspondiente de 11.3; fuera de ese caso, no se introduce una variante.

## 6. Bloque A — U01: información disponible, procedencia y admisibilidad

### 6.1. Función

Fijar qué información existe realmente al corte \(u_n\), con qué relojes, versiones y procedencia, y qué entradas son admisibles para un pronóstico emitido en \(e_n\). El bloque responde a la pregunta **qué se sabe y cuándo**.

### 6.2. Movimientos

**A.1. Relojes y objeto.** Distinguir validez nominal, publicación, acceso efectivo, emisión y verificación. Introducir \(u_n\), \(e_n\), \(t_k\) y \(Y_{n,h}\). Dejar claro que la antelación física se mide respecto de extremos, corte o entrega según la pregunta, y que \(k=n+h\) es solo un caso de alineación.

**A.2. Mensajes, versiones y filtración.** Representar llegada, contenido y mensaje marcado: \(M_i(u)\), \(D_i\), \(W_i(u)\), \(A_i\). Construir \(\mathcal G_u^{\mathrm{disp}}\) y mostrar que el truncamiento recupera el historial. Usar CE14 solo para separar instantánea y mensaje marcado, no para repetir toda la teoría de filtración.

**A.3. Selección, composición y procedencia.** Tratar prioridad observable, existencia de máximo o política alternativa, empates y ausencia. Distinguir \(\mathcal G_u^{\mathrm{ret}}\) y \(\widetilde{\mathcal G}_u^{\mathrm{disp}}\). Explicar la composición medible de entradas, elecciones y artefacto, y separar la conclusión matemática de la auditoría operativa. CE05 y CE06 son los controles de alcance.

**A.4. Admisibilidad y no anticipación.** Definir entradas admisibles, regímenes retrospectivos y el uso legítimo de información ya disponible al emitir. Advertir contra el oráculo. Cerrar con \(\mathcal G_n=\mathcal G^{\rm disp}_{u_n}\) como información al corte. Distinguir adaptación al corte, previsibilidad respecto del corte anterior y disponibilidad de la salida para \(e_n\).

### 6.3. Qué debe quedar claro

- Una salida medible no es automáticamente una salida admisible.
- La procedencia y el plazo son parte de la admisibilidad, no un comentario posterior.
- Una instantánea puede ser medible y perder información; un mensaje marcado puede conservarla.
- Una variable de validez futura es admisible cuando está efectivamente disponible al corte; la mera validez futura no la vuelve ilegítima.
- El corte de uso y el corte de ajuste son distintos.

### 6.4. Transición a B

> Una vez fijado qué información existe al corte, queda definir qué objeto se predice y qué ley lo describe.

## 7. Bloque B — U02: objetivo, ley condicionada y propagación

### 7.1. Función

Definir el objeto de predicción \(Y_{n,h}\), su ley condicionada \(Q_n=\mathcal L(Y_{n,h}\mid\mathcal G_n)\) y la forma de obtener leyes de funcionales, imágenes y estados. El bloque responde a la pregunta **qué se predice y con qué ley**.

### 7.2. Movimientos

**B.1. Del soporte físico al objetivo.** Partir de \(\rho(t)\), la ventana \(I_k\) y el operador de observación. Definir \(Y_{n,h}\) como registro procesado con ventana y versión declaradas. Introducir \(\mathbf Y_n\) y la condición general de reconstrucción mediante pesos. La descomposición \(Y_{\mathrm{pas}}+Y_{\mathrm{rem}}\) se desarrolla para el promedio físico ideal y la reponderación por caudal remite a C1 (2.121). El registro procesado conserva su operador propio.

**B.2. Ley al corte y ley condicionada.** Definir \(Q_n\) mediante un núcleo regular. Distinguir la ley de la densidad: puede no existir densidad. Introducir la CDF \(F_{Q_n}\) y dejar claro que \(Q_n\) es el objeto que se pronostica, no una consecuencia automática de la media.

**B.3. Funcionales, imágenes y marginales.** Para una transformación \(g\), usar la ley imagen \(g_\#Q_n\). Tratar CDF, inversa generalizada y cuantiles. Distinguir marginales de ley conjunta: en general, las marginales no determinan la ley conjunta; solo restricciones adicionales pueden identificarla. Usar CE18 para máximo, recuento, unión y media de un funcional. Distinguir momentos finitos de riesgos extendidos. Tratar Jensen y retransformación logarítmica (CE19).

**B.4. Propagación y transiciones.** Introducir la historia auxiliar \(\mathcal F_j\), el estado \(S_j\), el núcleo \(L_j(\omega,s,B)\) y la ley del estado \(\mu_j=\mathcal L(S_j\mid\mathcal G_n)\), abreviaturas a origen fijo. Exigir \(\mathcal G_n\otimes\mathcal E_j\)-medibilidad del núcleo para cada \(B\) y declarar si el estado inicial se conoce al corte. Aplicar torre para propagar. Mostrar que iterar medias no es propagar leyes (CE22–CE23). Distinguir incertidumbre inicial de innovación.

### 7.3. Qué debe quedar claro

- El objetivo es un registro procesado, no una magnitud física sin procedencia.
- La ley condicionada puede existir sin densidad.
- Una media no identifica una ley; dos leyes con igual media pueden dar decisiones distintas.
- En general, las marginales no determinan la ley conjunta; solo restricciones adicionales pueden identificarla.
- Un funcional no lineal puede requerir la ley conjunta o un pronóstico directo.
- La propagación de una ley no es la evaluación de la transición en un estado medio.

### 7.4. Transición a C

> La ley condicionada describe el resultado posible; decidir exige una pérdida, una acción admisible y un riesgo.

## 8. Bloque C — U03: pérdida, riesgo y decisión

### 8.1. Función

Formular la decisión como elección de una acción o regla frente a una pérdida, definir el riesgo condicionado y poblacional, y establecer cuándo existe una regla óptima medible. El bloque responde a la pregunta **qué acción es óptima y con qué riesgo**.

### 8.2. Movimientos

**C.1. Acciones, reglas y pérdida.** Introducir el espacio de acciones, las reglas deterministas y aleatorizadas, y la pérdida \(L(\omega,a,y)\). Exigir medibilidad conjunta. Distinguir una acción puntual de una regla.

**C.2. Riesgo condicionado y poblacional.** Definir \(r_n(\omega,a)\) y \(R(\delta)\). Enunciar la optimalidad bayesiana y el converso bajo referencia finita. Tratar riesgos extendidos y finitud condicionada frente a global (CE25, CE33). No prometer que toda esperanza existe.

**C.3. Decisión cuadrática y media.** Completar el cuadrado y obtener media condicionada más varianza. Distinguir el mínimo en un conjunto de acciones de la alcanzabilidad del ínfimo (CE24). Usar la proyección afín de C1 como contraste, no como solución universal.

**C.4. Cuantiles y pinball.** Definir \(\rho_\tau\) y su subgradiente. Identificar el conjunto de óptimos y el representante inferior. Tratar átomos, mesetas y no unicidad (CE26–CE28). Discutir equivarianza y sus límites (CE20–CE21). No usar continuidad como prueba de unicidad.

**C.5. Excedencia, alerta y costos.** Definir el evento \(J\), su probabilidad \(q\) y el umbral de acción \(p^\star\). Comparar costos de falsos positivos y falsos negativos. Tratar empates y costos nulos antes de dividir. Distinguir la probabilidad física de la regla de alerta. CE29 y CE30 separan media, evento y costos.

**C.6. Selección medible y decisiones conjuntas.** Pasar de decisiones marginales a decisiones conjuntas. Distinguir factibilidad de estructura de dependencia (CE31). Tratar el máximo de decisiones marginales como candidato a una acción escalar para el funcional (CE32). Formular su riesgo con la ley imagen y la pérdida correspondiente. Cerrar con la diferencia entre existencia, selección medible y realización operativa.

### 8.3. Qué debe quedar claro

- Una pérdida puede utilizarse para evaluar pronósticos sin constituir necesariamente una métrica matemática; en C, es el objeto que define la decisión.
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

**D.1. Ley emitida como acción.** Definir \(\widehat P_n\) como ley emitida y como acción medible. Definir el riesgo de una ley bajo \(Q_n\). Introducir la regla de puntuación \(S(P,y)\) y su riesgo \(R_S(P;Q)\). Dejar claro que puntuar una ley no es lo mismo que decidir una acción.

**D.2. Propiedad estricta y calibración.** Definir entropía \(H_S(Q)\) y exceso \(D_S(Q,P)\). Justificar concavidad en una clase convexa de verdades bajo las condiciones de afinidad de los riesgos. Enunciar propiedad estricta y su consecuencia: en la clase, el óptimo es la ley verdadera. Aclarar que la propiedad estricta es una condición dentro de una clase de leyes y no agota la evaluación. Distinguir calibración respecto de la probabilidad emitida, optimalidad condicionada y rendimiento (CE34). La calibración respecto de la probabilidad emitida no equivale a optimalidad respecto de toda la información disponible.

**D.3. Brier y excedencia.** Desarrollar el Brier escalar y el de dos categorías. Mostrar la descomposición y la relación con la probabilidad de excedencia. Distinguir la probabilidad que se puntúa de la decisión que se toma con costos. Tratar los extremos y la duplicación de convención.

**D.4. Log-score y KL.** Definir la pérdida logarítmica con referencia común \(\mu\). Distinguir densidad, soporte y masa puntual. Estudiar la orientación de KL, su identidad como exceso bajo autoentropía finita y el cambio de referencia. Para puntuaciones con signo, declarar el dominio de la integral bajo el núcleo y el de la esperanza global (CE35–CE38 y D-DEM-09).

**D.5. CRPS.** Partir de la CDF, integrar pinball en todos los niveles y obtener la representación por Brier. Distinguir el primer momento que regula el auto-riesgo y la finitud del CRPS puntual (CE39). Tratar cuantiles e indicar por separado medida empírica, CDF asociada y estimador con pares distintos para la ley subyacente. No convertir la regla de energía en el criterio principal: el alcance de C2 es escalar y la evaluación vectorial pertenece a otra discusión.

**D.6. Marginales, conjunta y funcionales.** Sumar puntuaciones marginales y distinguir identificación directa, identificación por restricciones de clase y recuperación de la ley completa por un mapa inyectivo. Tratar acoplamiento, máximo, alerta y funcionales (CE18, CE32, CE40). Explicar qué identifica un número finito de cuantiles y qué no. Cerrar con el alcance de la evaluación y el puente a C3.

### 9.3. Qué debe quedar claro

- Una regla de puntuación es una pérdida sobre leyes, no una decisión sobre acciones.
- Propiedad estricta no es lo mismo que calibración ni agota la evaluación.
- La calibración respecto de la probabilidad emitida no equivale a optimalidad respecto de toda la información disponible.
- Una ley puede ser calibrada y no usar información relevante.
- La pérdida logarítmica requiere declarar la medida de referencia y el dominio.
- CRPS no es una métrica universal: su dominio y su interpretación deben declararse.
- Un número finito de cuantiles no identifica una CDF.
- En general, las marginales no identifican la ley conjunta ni el desempeño de un funcional; restricciones adicionales pueden permitir esa identificación.

### 9.4. Transición a C3

> C2 fija el objeto, la decisión y el criterio poblacional de evaluación. C3 debe formular la generalización y los modelos estadísticos de referencia. Metodología elegirá estimadores, protocolos de verificación y comparaciones empíricas.

## 10. Hilos transversales

| Hilo | A | B | C | D | Regla de exposición |
| --- | --- | --- | --- | --- | --- |
| **Existencia, medibilidad y realización** | Selección de mensajes y composición | Núcleo y ley condicionada | Existencia de óptimo y selección medible | Regla de puntuación medible | Distinguir siempre los tres niveles; no usar “existe” como sinónimo de “se puede implementar” |
| **Finitud y riesgos extendidos** | Integrabilidad de entradas | Momentos y leyes imagen | Riesgo finito o infinito | Log-score y CRPS | Declarar el dominio de cada esperanza y separar finitud casi segura de integrabilidad |
| **Dependencia y acoplamiento** | Información conjunta disponible | Marginales frente a ley conjunta | Decisiones conjuntas y restricciones | Puntuaciones marginales y funcionales | No inferir la ley conjunta desde marginales; usar CE18 como control y declarar restricciones de identificación |
| **Cuantiles** | — | Inversa generalizada | Pinball y conjunto de óptimos | CRPS y cuantiles emitidos | Mantener una sola definición de cuantil y recordar la selección inferior |
| **Calibración, optimalidad y rendimiento** | Información usada al emitir | Ley verdadera | Regla óptima | Puntuación propia | Separar los tres conceptos en D y no anticiparlos en C |
| **No anticipación y procedencia** | Relojes y acceso | Objeto y ventana | Acción al corte | Evaluación con información admisible | Recordar A en B y D; no convertir la evaluación en un ejercicio con oráculo |
| **Poblacional frente a muestral** | Entradas observadas | Ley poblacional | Riesgo poblacional | Puntuación poblacional | C2 no estima; C3 formula generalización y modelos de referencia; Metodología estima |

## 11. Compatibilidad notacional

### 11.1. Principio

C2 conserva preferentemente la notación aprobada en la consolidación de C2. No se renombra C1 ni §2.1–2.3. Las variantes de 11.3 se usan solo cuando el símbolo de la consolidación coincide en el mismo pasaje con un uso de C1 o de los fundamentos atmosféricos. Fuera de ese caso, se mantiene la notación de la consolidación. Las adaptaciones son editoriales, no cambios científicos.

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

### 11.3. Colisiones y variantes locales

| Objeto | Notación de consolidación | Variante local admisible | Condición de uso |
| --- | --- | --- | --- |
| Ley condicionada | \(Q_n\) | \(\mathsf Q_n\) o \(Q_n^{\mathrm{ley}}\) | Si \(Q_i(t)\) masa aparece en el mismo pasaje |
| Ley emitida | \(\widehat P_n\) | \(\widehat{\mathsf Q}_n\) | Si \(P\) presión o período aparece en el mismo pasaje |
| Núcleo de transición | \(T_{n,j}\) | \(\mathsf T_{n,j}\) | Si \(T\) temperatura aparece en el mismo pasaje |
| Ley del estado | \(\mu_{n,j}\) | \(\mathcal L_{n,j}\) | Si \(\mu_n\) media o \(\mu\) viscosidad aparece en el mismo pasaje |
| Riesgo | \(R\) | \(\mathcal R\) | Si \(R_i\) remoción aparece en el mismo pasaje |
| Puntuación | \(S\) | \(\mathsf S\) | Si \(S\) desplazamiento aparece en el mismo pasaje |
| Pérdida | \(L\) | \(\ell\) | Si \(L\) longitud aparece en el mismo pasaje |
| Pinball | \(\rho_\tau\) | \(\ell_\tau\) | Si \(\rho(t)\) concentración aparece en el mismo pasaje |
| Medida de referencia | \(\mu\) en D | \(\nu_{\mathrm{ref}}\) | Si la medida coincide en el pasaje con \(\mu_j\) o la viscosidad \(\mu\). \(\lambda\) denota aquí longitud temporal de un conjunto de ventanas cuando corresponde |
| Contenido de dato | \(D_i\) | \(\mathsf D_i\) | Si \(D\) difusividad aparece en el mismo pasaje |
| Llegada de mensaje | \(M_i\) | \(\mathsf M_i\) | Si \(M\) masa o masa molar aparece en el mismo pasaje |
| Mensaje marcado | \(W_i\) | \(\mathsf W_i\) | Si \(W\) peso de selección aparece en el mismo pasaje |
| Tiempo de acceso | \(A_i\) | \(\mathsf A_i\) | Si \(A\) amplitud aparece en el mismo pasaje |
| Transformación | \(g\) | \(\varphi\) | Si \(g\) gravedad aparece en el mismo pasaje |
| Número de horizontes | \(H\) | \(N_h\) o \(m\) | Si \(H\) altura de escala aparece en el mismo pasaje |
| Regla de decisión | \(\delta\) | \(\delta\) | \(\delta_a\) se reserva para la masa puntual de Dirac |
| Nivel cuantílico | \(\tau\) | \(\tau\) | \(\tau_i\) de §2.1 conserva su subíndice |

### 11.4. Convenciones de ecuaciones y referencias

- Numerar solo las ecuaciones que se citen o que fijen una definición.
- Usar `\label{eq:...}` con prefijos semánticos: `eq:ley_condicionada`, `eq:riesgo_pinball`, `eq:crps`.
- Referenciar C1 por ecuación, no repetir su derivación.
- No cambiar la etiqueta `sec:fundamentos_pronostico` de C1.
- Usar una etiqueta provisional para C2, por ejemplo `sec:formulacion_matematica_pronostico_evaluacion`, hasta que se resuelva la agrupación C1–C3.
- Reservar `fig:` y `tab:` para objetos que realmente se incluyan; no crear etiquetas huérfanas.

### 11.5. Nota sobre la consolidación

Se preserva la notación de la consolidación. En B se abrevia a origen fijo \(\mathscr H_{n,j}\) por \(\mathcal F_j\), \(X^{\mathrm{est}}_{n,j}\) por \(S_j\), \(T_{n,j}\) por \(L_j\) y \(\mu_{n,j}\) por \(\mu_j\), como en el informe de U02. En D, \(R(P;Q)\) abrevia \(R_S(P;Q)\) cuando la puntuación está fijada y \(\mu\) es la referencia dominante. En C, \(q_n\) es la probabilidad verdadera dada la información al corte y \(\widehat p_n\) la emitida. \(P\) y \(F_P\) distinguen una ley y su CDF. Los índices de ecuaciones y demostraciones de la composición son independientes de los movimientos A.1–D.6 de esta arquitectura.

## 12. Riesgos de composición y mitigaciones

| Riesgo | Manifestación | Mitigación |
| --- | --- | --- |
| **Solapamiento con C1** | Repetir condicionamiento, torre, proyección o ergodicidad | Citar C1 y usar solo lo necesario para C2 |
| **Solapamiento con C3 y Metodología** | Convertir C2 en un manual de generalización, estimadores, baselines o validación | C2 se detiene en objetos y criterios poblacionales; C3 trata generalización y modelos de referencia; Metodología trata estimación y protocolos |
| **Catálogo de resultados** | Sucesión de afirmaciones sin hilo narrativo | Una pregunta por bloque y una transición al final de cada bloque |
| **Exceso de formalismo** | Demasiadas definiciones antes de la primera idea sustantiva | Abrir cada bloque con el problema y introducir la notación a medida |
| **Notación sobrecargada** | Símbolos que cambian de significado entre §2.1, C1 y C2 | Notación de consolidación preferente y variantes locales solo por ambigüedad efectiva; no redefinir C1 |
| **Marginales tratadas como conjuntas** | Inferir la ley conjunta o el desempeño de funcionales desde marginales sin restricciones de identificación | CE18 como control explícito en B, C y D |
| **Finitud no declarada** | Usar esperanzas o diferencias de riesgo sin dominio | Declarar dominios y distinguir riesgos extendidos |
| **Existencia confundida con implementación** | Afirmar que un óptimo existe porque el ínfimo es finito | Distinguir existencia, selección medible y realización |
| **Calibración confundida con optimalidad** | Presentar una probabilidad calibrada como pronóstico óptimo | CE34 y separación conceptual en D |
| **Anticipación de resultados** | Incluir comparaciones empíricas o valores de información | C2 solo define objetos y criterios; los resultados empíricos van a capítulos posteriores |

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
- Decidir caso por caso si una demostración larga va al cuerpo, a nota o a anexo; no hay una prohibición general de incluir demostraciones completas.

### 13.3. Demostraciones

- No se adopta una prohibición general de incluir demostraciones completas en el manuscrito.
- La decisión se toma por afirmación en la matriz de selección, según la profundidad necesaria para comprender y reconstruir el resultado.
- Una demostración completa puede ir al cuerpo cuando sea indispensable; las pruebas largas o repetitivas pueden ir a nota, anexo o material complementario.
- Se conserva el argumento que explica por qué una hipótesis es necesaria.
- Las pruebas de existencia, medibilidad y finitud pueden resumirse o desarrollarse según el caso.

### 13.4. Contraejemplos

- La selección de contraejemplos se registra por afirmación en la matriz; no se elimina ninguno del registro.
- En el cuerpo se usan solo los que separan hipótesis necesarias o evitan una conclusión falsa.
- Los contraejemplos largos van a notas o material de respaldo.
- La matriz aprobada indica los casos pertinentes por afirmación. CE33 conserva su prueba completa como respaldo y su consecuencia en el cuerpo.

### 13.5. Figuras y tablas

- Se conservan provisionalmente FIG-A1, FIG-B1, FIG-C1 y FIG-D1 con las especificaciones de la composición matemática.
- Una tabla de síntesis de objetos y decisiones puede ayudar al final de C2; su necesidad se evaluará después de la primera redacción.
- Si se incluye una figura, debe aclarar una distinción que la prosa no resuelve con la misma economía.
- No fijar numeración; reservar etiquetas y decidir la posición después de la agrupación C1–C3.

### 13.6. Extensión

No se fija un límite de páginas. La estimación previa de 13–17 páginas queda como referencia no vinculante y no condiciona la selección ni la profundidad. La matriz ya fija la selección. La extensión real dependerá de la redacción y de la inclusión de las figuras y demostraciones; 13–17 páginas describe la estimación de OpenCode previa a la composición final.

## 14. Cuestiones que permanecen abiertas

1. **Nivel LaTeX y numeración.** Decidir si C2 será `\section`, `\subsection` o bloque interno dentro de la agrupación C1–C3 en §2.4. La numeración definitiva depende de esa decisión.
2. **Jerarquía visible.** Decidir si se mantiene un bloque continuo sin subtítulos o si se usan subtítulos A–D.
3. **Tabla de síntesis.** Decidir si C2 termina con una tabla de objetos, decisiones y criterios.
4. **Puente a C3 y C7.** Decidir cuánto explicar sobre generalización, modelos de referencia y valor de información sin invadir esos bloques.

## 15. Trazabilidad y siguiente etapa

### 15.1. Fuentes consultadas

- `CODEX/consolidacion/CONSOLIDACION_CIENTIFICA_C2.md`
- `CODEX/consolidacion/MATRIZ_ESTADO_VALIDACION_C2.tsv`
- `capitulos/02_marco_teorico.tex`, §2.1–2.3 y línea de inclusión de C1
- `capitulos/02_procesos_estocasticos.tex`, C1 completo
- `main.tex`, `main.toc` y `main.aux` para estructura y numeración
- `AGENTS.md` y `ESTADO_TESIS.md` para convenciones y continuidad
- `IA/C1/CODEX/composicion/PROPUESTA_COMPOSICION_C1.md` como referencia de estilo

### 15.2. Alcance y estado

- La selección individual de las 74 afirmaciones se completó en `MATRIZ_SELECCION_EDITORIAL_C2.tsv` y se aprobó con modificaciones localizadas (sección 17).
- La propuesta de composición matemática se completó en `COMPOSICION_MATEMATICA_C2.md`, con bloques A–D, demostraciones por pasos, contraejemplos y especificaciones de figuras.
- No se asignaron afirmaciones a párrafos.
- No se redactó el manuscrito.
- No se generaron figuras.
- No se modificó C1.
- No se modificaron los registros de Codex.
- No se hicieron commits.

### 15.3. Siguiente etapa

1. Someter al investigador la composición rectificada y el registro de verificaciones de la propuesta rectora.
2. La decisión de jerarquía LaTeX, numeración, figuras incorporadas y redacción corresponde a la autorización posterior.

## 16. Matriz de selección editorial

La selección individual se registra en `MATRIZ_SELECCION_EDITORIAL_C2.tsv`. La matriz conserva las 74 afirmaciones y usa columnas uniformes:

| Columna | Contenido |
| --- | --- |
| `identificador_original` | Identificador de la matriz de validación, sin eliminar ni renombrar |
| `unidad` | U01, U02, U03 o U04 |
| `bloque` | A, B, C o D |
| `movimiento_expositivo` | A.1–A.4, B.1–B.4, C.1–C.6 o D.1–D.6 |
| `destino_editorial` | Cuerpo principal, cuerpo principal (síntesis), nota, material complementario o reservado para etapa posterior |
| `profundidad_desarrollo` | Completo, abreviado, observación, complementario o reservado |
| `justificacion_cientifica` | Función de la afirmación en la arquitectura |
| `dependencias_matematicas` | Dependencias consolidadas y referencias a C1 |
| `localizador_demostracion` | Informe, adenda y líneas de la demostración |
| `contraejemplos_pertinentes` | Casos que separan hipótesis o evitan una conclusión falsa |
| `precisiones_cc2_aplicables` | CC2-01 a CC2-07, con CC2-07 como precisión global de localizadores |
| `observaciones_de_seleccion` | Límites, riesgos de lectura y remisiones |

Criterios de integridad: 74 filas, 19 de U01, 15 de U02, 20 de U03 y 20 de U04; identificadores únicos; ninguna afirmación eliminada. La matriz se actualiza por unidades y se verifica después de cada unidad.


## 17. Registro de modificaciones de la selección editorial

Fecha de registro: 2026-12-04.

La selección editorial de las 74 afirmaciones queda aprobada con estas modificaciones localizadas:

| Identificador | Modificación aprobada | Estado en la matriz |
| --- | --- | --- |
| `C2-U01-02.b` | Conservar la demostración completa de la filtración mediante truncamiento de mensajes marcados | `cuerpo principal`; profundidad `completo` |
| `C2-U01-02.d` | Incorporar CE14 al cuerpo principal como observación desarrollada | `cuerpo principal`; profundidad `observación` |
| `C2-U02-04.a/b` | Situar Jensen y retransformación en B.3, armonizando arquitectura y matriz | Ambas filas en B.3; B.4 ya no duplica el tratamiento |
| `C2-U03-02.d` | Conservar la demostración completa de CE33 como material complementario y explicar su consecuencia científica en el cuerpo principal | `material complementario`; profundidad `completo`; consecuencia en C.2 |
| `C2-U03-03.b` | Distinguir medibilidad de los extremos del conjunto de cuantiles y unicidad del minimizador | Justificación y observación separadas |
| `C2-U04-03.c` | Desarrollar completamente la identidad entre KL y exceso de riesgo bajo hipótesis de integrabilidad | `cuerpo principal`; profundidad `completo` |
| `C2-U04-03.e` | Incorporar una observación breve sobre cambio de escala y medida de referencia | `nota`; profundidad `observación` |
| `C2-U04-04.f` | Incorporar las fórmulas de CRPS de la ley empírica y del estimador insesgado, con hipótesis; reservar la implementación experimental a Metodología | `cuerpo principal`; profundidad `completo`; implementación reservada |

Correcciones categóricas registradas en la arquitectura:

- Las marginales no determinan en general la distribución conjunta, salvo restricciones que permitan identificarla.
- Una pérdida puede utilizarse para evaluar pronósticos sin constituir necesariamente una métrica matemática.
- Una variable de validez futura es admisible cuando está efectivamente disponible al corte.
- La calibración respecto de la probabilidad emitida no equivale a optimalidad respecto de toda la información disponible.
- Después de C3 quedan todavía C4–C7 dentro del marco teórico.
