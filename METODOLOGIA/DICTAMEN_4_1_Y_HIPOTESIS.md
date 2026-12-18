# Dictamen independiente — §4.1 y las tres hipótesis de trabajo

**18 de diciembre de 2026 · Para discusión con el investigador.** Revisión científica y metodológica de la propuesta de §4.1 de `METODOLOGIA/PROPUESTA_ESTRUCTURA_CAPITULO_4.md` y de las tres hipótesis reformuladas ("Hipótesis por contrastar" de `CONSOLIDACION_FINAL_BRECHAS.md`). Base: los documentos de `METODOLOGIA/`, la consolidación final de brechas, el `REGISTRO_HIPOTESIS_ESTIMANDOS_C7.tsv` y el manuscrito vigente (título, objetivos y `main.tex`). No se reabre la discusión de las brechas aprobadas, no se ejecutan búsquedas ni experimentos, no se modifica el manuscrito ni se realizan commits.

---

## 1. Objeto evaluado

Las tres hipótesis reformuladas son las siguientes (una por eje):

- **Eje I — Caracterización.** "Señales compartidas por varios sitios pueden conservar información sobre episodios regionales aun si existen discrepancias de magnitud. La profundización de la capa de mezcla puede favorecer la dilución de partículas superficiales o la incorporación de aerosol en altura."
- **Eje II — Predicción horaria.** "Las condiciones atmosféricas pueden modificar el valor de la historia local y de las covariables. Una señal de transporte o de cambio de mezcla conocida al corte podría mejorar la anticipación de determinadas transiciones. La conveniencia de añadir variables y modelos flexibles debe decidirse a partir del resultado, incluida la posibilidad de que las mejoras sean marginales."
- **Eje III — Integración físico-estadística.** "La evolución temporal simulada o la masa de aerosol integrada en columna pueden conservar información de interés superficial aun si las simulaciones de concentración en el primer nivel resultan sesgadas. […] Un mejor ajuste de amplitud puede coexistir con desfases de llegada o disipación."

El esquema §4.1 consta de cuatro subsecciones: planteamiento y ejes (4.1.1), dominios y variable objetivo (4.1.2), preguntas e hipótesis (4.1.3) y alcance de inferencia y reproducibilidad (4.1.4).

---

## 2. Evaluación puntual

**2.1 Coherencia con el título y los objetivos.** Alta en lo estructural: los tres ejes reproducen fielmente el título bipartito (caracterización + predicción horaria) más su articulación. Dos desajustes puntuales: (a) el *objetivo original* registrado en `ESTADO_TESIS.md` es estrictamente predictivo y no recoge la primera mitad del título; al redactar Objetivos debe elevarse la caracterización a objetivo de primer orden, no a preprocesamiento. (b) El título usa "contaminantes atmosféricos" (plural) mientras el objetivo predictivo es PM₂,₅ (singular); §4.1.2 debe justificar esa asimetría (las fracciones PM₁/PM₁₀ y los gases informan conjuntamente; la predicción se concentra en PM₂,₅).

**2.2 Pertinencia y contrastabilidad de las tres hipótesis.** Todas son pertinentes. En contrastabilidad hay grados: H2 (incremento ΔR_h por ablación) y la primera cláusula de H3 (transferencia de información vertical/temporal) son directamente contrastables con el diseño ya definido (4.6.4, 4.8.3). H1b (mezcla que diluye *o* incorpora) es signo-neutra y físicamente correcta, pero su evidencia decisiva es vertical (perfiles, sondeos, AOD frente a superficie) y no superficial; tal como está redactada se acerca más a un mecanismo interpretativo que a una hipótesis contrastable con los datos garantizados.

**2.3 Correspondencia hipótesis–recursos.** Honesta y bien graduada: H1↔FIUNA/MADES/trayectorias/CHIMERE/AOD; H2↔EXP01–04, FIRMS/PyroTrack (latencia pendiente), HYSPLIT; H3↔E01–E15 (integridad pendiente). La asimetría es que H3 tiene puertas de viabilidad explícitas (auditoría de inventario, transferencia intra-red, no mezclar FIUNA/MADES) mientras H1b carece de una puerta equivalente pese a depender de perfiles verticales que pueden no recuperarse.

**2.4 Distinción caracterización / predicción / estimación físico-estadística.** Lograda mediante la taxonomía de cuatro resultados temporales de §4.1.4 (reconstrucción, corrección retrospectiva, predictibilidad condicionada, pronóstico genuino), que es el instrumento que impide la fuga de información. Único residuo: las hipótesis H2 y H3 no portan en su propia redacción la etiqueta de procedencia ("ex ante" vs "condicionada a reconstrucción"); esa etiqueta vive solo en 4.1.4 y conviene hacerla visible en 4.1.3.

**2.5 Interpretación de resultados negativos.** Correctamente prevista: §4.1.3 declara resultados positivos, negativos e inconclusos; H2 admite explícitamente mejoras marginales; la consolidación final afirma que los resultados negativos son válidos. Falta solo explicitar, por eje, *qué enseña* un resultado nulo (véase sugerencia S3).

**2.6 Coherencia esquema metodológico ↔ tres ejes.** Sólida. La tabla de §1 mapea Eje I→4.2–4.5, Eje II→4.6, Eje III→4.7 y 4.8 como protocolo común; 4.5 (cadena WRF–CHIMERE) es reutilizada por 4.7 sin duplicación. Un matiz de claridad: 4.5 sirve simultáneamente al Eje I (verificación física) y al Eje III (insumo supervisado); conviene que 4.1.1 lo declare para evitar que el lector perciba ambigüedad de pertenencia.

**2.7 Precisión, naturalidad y economía.** Redacción natural y económica. El lenguaje "pueden/podría" es honesto pero impreciso como enunciado de hipótesis: no delimita qué observación la refutaría. Cada hipótesis agrupa dos o tres enunciados de géneros distintos (hipótesis + cautela + compromiso de decisión); separarlos mejoraría economía y precisión sin alargar el texto.

---

## 3. Dictamen

### Objeciones científicas

- **O1. H1b (capa de mezcla: dilución o incorporación) no es contrastable con los datos garantizados.** Su evidencia decisiva exige estructura vertical (perfiles, sondeos, AOD). Si esa evidencia no se recupera, H1b queda como mecanismo interpretativo no refutable en superficie y debe presentarse como tal, no como hipótesis empírica de la tesis. El resto de H1 (coherencia espacial frente a discrepancias de magnitud) sí es contrastable en superficie y debe ser el núcleo contrastable del Eje I.

- **O2. Las tres hipótesis mezclan tres géneros epistémicos sin delimitarlos.** En cada eje conviven (i) una hipótesis sustantiva, (ii) una cautela ya documentada en la literatura (p. ej., "mejor ajuste de amplitud puede coexistir con desfase" es resultado conocido de Petetin/ARGENCON, no una hipótesis propia) y (iii) un compromiso metodológico ("decidir a partir del resultado"). Sin separarlas, no queda claro qué se está afirmando como contribución y qué se está reconociendo como riesgo. Esto no invalida las hipótesis; afecta a su precisión (véase C2).

- **O3. Dependencia no declarada entre H2 y la clasificación del Eje I.** H2 afirma que "las condiciones atmosféricas pueden modificar el valor de la historia local"; su contrastación estratificada presupone que el Eje I puede clasificar esas condiciones con evidencia física. Esa dependencia debe constar en 4.1.3; de lo contrario, un resultado de H2 "por régimen" podría heredar sin advertencia la indeterminación de la clasificación de Eje I.

### Correcciones necesarias

- **C1.** Elevar la caracterización a objetivo explícito de primer orden al redactar Objetivos, y justificar en §4.1.2 la asimetría plural (contaminantes) / singular (PM₂,₅) del título. Sin esto, la primera mitad del título carece de anclaje en objetivos.

- **C2.** En §4.1.3, separar formalmente por eje: (a) hipótesis sustantiva, (b) cautela o condición de viabilidad, (c) compromiso de decisión. Trasladar las cautelas (desfase amplitud/fase; mejoras marginales) fuera del enunciado de hipótesis y presentarlas como riesgos declarados. Es la corrección de mayor efecto sobre la claridad del capítulo.

- **C3.** Dotar a H1b de una puerta de viabilidad análoga a las de H3 (auditoría de perfiles/vertical): si no se recupera evidencia vertical, H1b se degrada a mecanismo interpretativo y H1 se sostiene solo sobre la coherencia superficial. Esto hace que la contratabilidad de H1 quede calibrada a los recursos reales.

- **C4.** Hacer visible en 4.1.3 la etiqueta de procedencia temporal de cada hipótesis ("ex ante" para H2; "predictibilidad condicionada a reconstrucción" para H3), en coherencia con 4.1.4, para que el lector no confunda el pronóstico genuino con la estimación condicionada.

### Sugerencias opcionales

- **S1.** En 4.1.2, fijar como primaria la unidad estación-hora y como objetivo la concentración horaria de PM₂,₅, relegando estación/celda/región/episodio y las demás fracciones a roles auxiliares explícitos; así la subsección no degenera en inventario.

- **S2.** Sustituir el verbo "conservar información" de H1 por su versión operativa (coherencia espacial de los cambios horarios con discrepancias de magnitud documentadas), alineando el enunciado con el contraste que 4.4.5 y 4.8 efectivamente ejecutan.

- **S3.** Añadir, por eje, una línea que fije qué concluye un resultado nulo: Eje I — la variabilidad es predominantemente local/no regional; Eje II — las covariables atmosféricas/ígneas no superan la historia local en Paraguay; Eje III — los campos reconstruidos no transfieren fuera del episodio de ajuste. Cada nulo es un resultado publicable y deja la tesis robusta ante la ausencia de señal.

- **S4.** Declarar en 4.1.1 el doble servicio de la cadena WRF–CHIMERE (verificación física del Eje I e insumo supervisado del Eje III), evitando ambigüedad de pertenencia.

---

## 4. Valoración global

La propuesta de §4.1 y las tres hipótesis son **científicamente sólidas, pertinentes y fieles al título y al nivel de maestría**. La arquitectura de tres ejes con un único blanco (concentración horaria de PM₂,₅) y una única disciplina temporal (4.1.4) es correcta y evita tanto la dispersión como el reduccionismo. Los problemas identificados son de **precisión de enunciado y de calibración de la contrastabilidad a los recursos** (H1b sin puerta de viabilidad; mezcla de géneros epistémicos en cada hipótesis), no de pertinencia ni de viabilidad global. Con las correcciones C1–C4, §4.1 queda listo para redactar y las tres hipótesis quedan formuladas de modo falsable y económicamente preciso.

**Se detiene aquí para discusión con el investigador.**
