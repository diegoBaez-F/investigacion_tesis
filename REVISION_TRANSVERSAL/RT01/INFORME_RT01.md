# Informe RT-01 — Consolidación del estado de verificación científica

**Revisión transversal de la memoria · Unidad RT-01**
**Fecha:** 5 de diciembre de 2026
**Alcance:** inventario y clasificación de las comprobaciones científicas existentes, su grado de validación y los pendientes heredados.
**Resultado:** `MAPA_EVIDENCIA_CIENTIFICA.tsv`, `REGISTRO_PENDIENTES.tsv` e `INFORME_RT01.md`.

---

## 1. Propósito y límites

RT-01 no repite auditorías bibliográficas ni matemáticas, no abre libros completos, no ejecuta OCR y no reproduce los controles numéricos ya documentados. Su función es responder cuatro preguntas con la evidencia disponible:

1. Qué comprobaciones científicas existen y dónde están registradas.
2. Cuáles tienen validación independiente y cuáles solo fueron revisadas por el autor o por el agente redactor.
3. Qué limitaciones tienen esas comprobaciones.
4. Qué queda pendiente y a qué unidad puede asignarse.

La unidad no modifica el manuscrito, no altera los resultados de revisión previos y no realiza commits ni sincronizaciones. El repositorio del manuscrito permaneció limpio durante el trabajo.

---

## 2. Método

### 2.1 Fuentes priorizadas

Se leyeron y cotejaron:

- `ESTADO_TESIS.md`, como registro histórico de aprobación de los bloques atmosféricos y de C1–C7.
- `AGENTS.md`, para los criterios de rigor y de manejo de fuentes.
- Los registros de afirmaciones, contraejemplos, hallazgos y matrices de validación de C1–C7 bajo `/home/dbaez/investigacion_tesis/IA/`.
- Los informes finales de consolidación de C3–C7 y las dos validaciones independientes de C3.
- Los resultados de la revisión previa en `REVISION_TRANSVERSAL/OPENCODE/DEEPSEEK/resultados/`: verificación numérica, verificación estructural, cobertura de citas y verificación de localizadores.
- `REGISTRO_HALLAZGOS.tsv`, con los catorce hallazgos H-01–H-14.

Se usaron como autoridad los archivos consolidados (`consolidacion/`, `INFORME_FINAL_*`) y se ignoraron las versiones intermedias superadas.

### 2.2 Taxonomía de validación

Para no confundir una comprobación documentada con una validación independiente, se adoptó una escala ordinal:

| Nivel | Denominación | Significado |
|---|---|---|
| N0 | Sin comprobación | No hay registro de verificación. |
| N1 | Comprobación del autor | Lectura directa, aprobación o auditoría numérica del propio investigador. |
| N2 | Comprobación del agente redactor | Reconstrucciones y controles de Codex u otro agente que produjo el bloque. |
| N3 | Auditoría independiente focalizada | Tercero distinto del redactor examina un subconjunto explícito. |
| N4 | Validación independiente parcial o complementaria | Tercero examina la mayor parte del bloque, con pendientes acotados. |
| N5 | Validación independiente integral | Tercero examina todas las afirmaciones y cierra el dictamen. |

Una aprobación del investigador es N1 aunque sea definitiva. Un dictamen de Carbon, Antigravity o DeepSeek es N3 o N4 según su cobertura. La reejecución numérica transversal es una validación independiente de los ejemplos listados, no de todas las afirmaciones.

### 2.3 Criterio de registro

Cada fila de `MAPA_EVIDENCIA_CIENTIFICA.tsv` identifica el bloque, la ubicación en el manuscrito, la evidencia documental, el tipo y alcance de la comprobación, el grado de validación, si hubo validación independiente, sus limitaciones, el trabajo pendiente y la unidad sugerida.

Cada fila de `REGISTRO_PENDIENTES.tsv` añade una clasificación crítica: `real`, `duplicado`, `cerrado/informativo` o `referencia inexistente`. Esa columna es la que permite separar los problemas científicos de los defectos de la propia auditoría inicial.

---

## 3. Infraestructura de revisión existente

La revisión no parte de cero. Existe un conjunto documental disperso pero verificable:

- **Bloques atmosféricos (§2.1–§2.3):** registro cronológico en `ESTADO_TESIS.md`, notas científicas en `notas/`, figuras con SHA-256 y controles numéricos en `verificacion_numerica.txt`. Los siete bloques de §2.3 tienen aprobación definitiva del autor.
- **C1:** 60 afirmaciones en `IA/C1/CODEX/consolidacion/REGISTRO_AFIRMACIONES_C1.tsv`, matriz de confrontación con Carbon y dictamen independiente focalizado.
- **C2:** 74 afirmaciones, 40 contraejemplos y 48 discrepancias; matriz con estado de validación independiente diferido.
- **C3:** 20 afirmaciones con dos validaciones independientes: Antigravity (parcial) y DeepSeek (complementaria, completa).
- **C4–C7:** consolidación de Codex con registros de afirmaciones (15, 17, 23 y 42 identificadores respectivamente) y validación externa integral diferida. C4 tiene una validación DeepSeek iniciada pero no concluida.
- **Revisión transversal previa:** verificación numérica de aproximadamente 100 controles, verificación estructural del capítulo 2, cobertura de 71 entradas bibliográficas y cotejo de localizadores en PDF locales.

---

## 4. Mapa de evidencia: síntesis

El detalle está en `MAPA_EVIDENCIA_CIENTIFICA.tsv` (21 filas). La síntesis por bloque es:

| Bloque | Afirmaciones / elementos | Evidencia principal | Nivel | Validación independiente |
|---|---|---|---|---|
| §2.1 Calidad del aire | Marco conceptual | Lectura del autor, Codex | N1–N2 | No |
| §2.2 Material particulado | 5 bloques, identidades sintéticas | Autor, Codex, controles | N1–N2 | No |
| §2.3 Bloque 1 | Transporte y continuidad | Autor, Codex | N1–N2 | No |
| §2.3 Bloque 2 | Termodinámica de parcela | Auditoría numérica del autor, Codex | N1–N2 | Parcial (autor) |
| §2.3 Bloque 3 | Viento y circulaciones | Carbon, Codex, autor | N3 | Focalizada |
| §2.3 Bloque 4 | Turbulencia y cierres | Carbon, Codex, autor | N3 | Focalizada |
| §2.3 Bloque 5 | Capa límite y ciclo diurno | Autor, Codex, controles | N1–N2 | No |
| §2.3 Bloque 6 | Dispersión y trayectorias | Carbon, Codex, autor | N3 | Focalizada |
| §2.3 Bloque 7 | Transporte regional y remoción | Carbon, Codex, autor | N3 | Focalizada |
| C1 | 60 afirmaciones | Codex, Carbon focalizado | N3 | Parcial |
| C2 | 74 afirmaciones | Codex, autor | N2 | Diferida |
| C3 | 20 afirmaciones | Antigravity y DeepSeek | N4 | Sí, complementaria |
| C4 | 15 afirmaciones | Codex; DeepSeek iniciada | N2 | No concluida |
| C5 | 17 afirmaciones | Codex | N2 | Diferida |
| C6 | 23 afirmaciones | Codex | N2 | Diferida |
| C7 | 42 identificadores | Codex | N2 | Diferida |
| Verificación numérica | ~100 controles | Reejecución transversal | N3 | Sí, acotada |
| Verificación estructural | 256 etiquetas, 214 ecuaciones | Comprobación determinista | N4 | Sí, estructural |
| Cobertura bibliográfica | 71 entradas; las 13 claves antes sin correspondencia tienen ejemplar local | Cotejo de disponibilidad | N3 | Localizadores pendientes según su registro |
| Localizadores | 386 OK, 22 REV, 5 MAPA, 11 PENDIENTE | Cotejo en PDF | N3 | Parcial |
| Compilación | XeLaTeX + Biber | Logs | — | No aplica |

La lectura central es que **solo C3 alcanza una validación independiente de nivel N4**. C1 y los bloques 3, 4, 6 y 7 de §2.3 llegan a N3. El resto se sostiene en la aprobación del autor y en las reconstrucciones del agente redactor.

---

## 5. Análisis crítico de los catorce hallazgos iniciales

El registro H-01–H-14 no es homogéneo. Clasificación tras verificar el estado actual del manuscrito:

| Clase | Hallazgos | Observación |
|---|---|---|
| Problemas reales y accionables | H-01, H-02, H-03, H-04, H-05, H-06, H-07, H-08, H-09 | Verificados en el manuscrito actual, salvo H-09, que es probable y depende de la composición. |
| Diagnóstico de disponibilidad rectificado | H-10 | Las trece claves quedaron vinculadas a ejemplares locales. La referencia histórica a la auditoría sigue sin localizarse. |
| Duplicado | H-12 | Es una ocurrencia de H-03, no un hallazgo independiente. |
| Cerrados o informativos | H-11, H-13, H-14 | No requieren acción; documentan delimitaciones correctas. |

### 5.1 Hallazgos reales

- **H-01** sigue presente en `capitulos/02_procesos_estocasticos.tex`, línea 294: «la autocorrelación poblacional a uno». La verificación numérica confirma que la autocorrelación poblacional a desfase uno es 1/2. Es un error de redacción con efecto matemático local; la corrección no altera fórmulas.
- **H-02** sigue presente en `capitulos/02_generalizacion_modelos_referencia.tex`, línea 34, como literal «(2.156)». Coincide hoy con `eq:c2_riesgo_cuadratico`, pero es frágil ante renumeración.
- **H-03** se confirma: 29 ocurrencias de PM2.5 en cinco variantes tipográficas. La forma dominante es `\text{PM}_{2{,}5}` (23).
- **H-04** se confirma: tres estilos de espaciado antes de `%`; el caso sin espacio está en `02_preentrenamiento_transferencia.tex`, línea 112.
- **H-05** se confirma: 109 etiquetas huérfanas de 256, de las cuales 102 son de ecuación y 7 de sección.
- **H-06** sigue pendiente y es el único bloqueo legal de la versión definitiva: permisos de las figuras 2.2, 2.4 y 2.6.
- **H-07** y **H-08** son avisos técnicos preexistentes, no fatales y reproducibles; no afectan el contenido científico.
- **H-09** es probable y depende de la composición futura; no conviene intervenir los bloques aprobados.

### 5.2 El caso H-10

H-10 consignó quince presuntas ausencias y remitió a `AUDITORIA_BIBLIOGRAFICA_TRANSVERSAL.md`, documento que sigue sin localizarse en los repositorios consultados. El resultado histórico `citas_por_clave.txt` marcó trece entradas como `[AUSENTE]` por falta de correspondencia en `ARCHIVO`. Esa etiqueta no comprobaba la ausencia de un ejemplar en disco.

Las trece claves corregidas son: `aluie2013`, `freitas2007plumerise`, `cho2014c5`, `oreshkin2020c5`, `challu2023c5`, `ba2016c5`, `xiong2020c5`, `GoogleTimesFM10Card`, `menut2021c7`, `glahnlowry1972c7`, `clarkwest2005c7`, `thorarinschuhen2018c7` y `strobl2008c7`.

Actualmente las trece fuentes están disponibles en la biblioteca y sus claves resuelven a los ejemplares comprobados. Aluie y Freitas tienen PDF propios. El capítulo de Thorarinsdottir y Schuhen está en `Vannitsem2018.pdf`. Cuatro copias se incorporaron desde `/tmp` con las huellas de C7 y seis fuentes se recuperaron según C5 y C6. La ficha de TimesFM se conserva en Markdown en la revisión registrada. Las rutas, versiones y huellas de las diez incorporaciones constan en [REGISTRO_INCORPORACION_RT01.tsv](/home/dbaez/biblioteca_tesis/inteligencia_artificial/REGISTRO_INCORPORACION_RT01.tsv).

El cotejo actual cierra P-BIB-13 en cuanto a disponibilidad. La comprobación de localizadores, cuando proceda, pertenece a P-LOC. Los resultados automáticos originales permanecen como evidencia de la corrida previa.

### 5.3 Duplicaciones y cierres

- **H-12** es la ocurrencia de `\mathrm{PM}_{2,5}` en `02_integracion_validacion.tex`, línea 4. Pertenece al conteo de H-03 y no debe tratarse por separado.
- **H-11, H-13 y H-14** documentan decisiones correctas: uso cualitativo de una figura, frontera entre marco y metodología, y distinción entre decisiones del modelo y resultados del artículo. No son defectos.

### 5.4 Límites de cobertura de la auditoría inicial

La auditoría que produjo H-01–H-14 fue principalmente editorial y estructural. No evaluó:

- La corrección de las derivaciones matemáticas de C1–C7.
- El estado de la validación independiente de cada bloque.
- La suficiencia de los localizadores bibliográficos más allá de la disponibilidad del archivo.
- La consistencia entre los registros de afirmaciones y el texto compuesto.

RT-01 cubre ese vacío con el mapa de evidencia y el registro de pendientes, pero no sustituye las validaciones científicas que siguen abiertas.

---

## 6. Cobertura de validación independiente

### 6.1 C1

De las 74 filas de la matriz (60 afirmaciones originales y 14 de seguimiento), el estado registrado en Carbon es: 25 `no_examinado`, 17 `preliminar`, 11 `formal_examinado`, 13 `mención sin respuesta completa`, 4 `subpregunta sin respuesta explícita`, 3 `formal_parcial` y 1 `formal_enumerado_sin_demostración`. Carbon emitió cuatro dictámenes analíticos completos y suspendió la validación integral por restricciones de recursos. La cobertura independiente es focalizada, no integral.

### 6.2 C2

Las 74 filas de la matriz declaran, sin excepción, validación independiente «diferida, complementaria y no bloqueante». No hay dictamen independiente. La consolidación de Codex y la aprobación del investigador son sólidas, pero no equivalen a validación externa.

### 6.3 C3

Es el bloque mejor cubierto. Antigravity produjo una validación parcial con V6 pendiente; DeepSeek completó una validación complementaria que cubrió V6, los complementos estadísticos y el cotejo bibliográfico. El dictamen es favorable condicionado a tres correcciones: F-01 (alcance e interpretación), F-02 (doble conteo de la pérdida lineal) y F-04 (alcance de la cita a Wilks). F-06 y F-07 son opcionales. La validación es de nivel N4.

### 6.4 C4

Codex consolidó 15 afirmaciones. DeepSeek dejó únicamente un estado inicial con comprobaciones preliminares y una lista de pasos siguientes; no hay matriz, informe ni dictamen. La validación externa integral sigue diferida.

### 6.5 C5, C6 y C7

Solo existe consolidación de Codex. Los tres informes finales declaran la validación externa integral diferida. C7 mantiene además abierta la discusión sobre la corrección de CHIMERE mediante IA. No hay validación independiente archivada.

### 6.6 Bloques atmosféricos

Los siete bloques de §2.3 fueron aprobados por el autor. La validación independiente es desigual: los bloques 3, 4, 6 y 7 tienen auditorías focalizadas de Carbon; los bloques 1, 2 y 5 se sostienen en lectura del autor, controles de Codex y, en el bloque 2, una auditoría numérica del propio autor. No existe una validación independiente integral de §2.1–§2.3.

---

## 7. Pendientes priorizados

El registro completo está en `REGISTRO_PENDIENTES.tsv` (32 filas). La prioridad se ordena por impacto científico y por bloqueo de la versión definitiva:

### Prioridad alta

1. **P-ATM-VAL / P-C1-VAL / P-C2-VAL / P-C4-VAL / P-C5-VAL / P-C6-VAL / P-C7-VAL.** Definir y ejecutar la validación independiente que falta. C2 y C5–C7 no tienen ninguna; C1 y C4 están incompletas.
2. **P-BIB-AUDIT / H-10.** Aclarar la referencia histórica a la auditoría no localizada. P-BIB-13 está cerrado en disponibilidad y el cotejo de localizadores queda en P-LOC.
3. **H-06.** Obtener los permisos de las figuras de terceros o sustituirlas. Es el único pendiente que bloquea legalmente la versión definitiva.

### Prioridad media

4. **P-C3-F01 / P-C3-F02 / P-C3-F04.** Aplicar las correcciones condicionantes de C3 y recompilar.
5. **H-01 / H-02.** Corregir la redacción de la autocorrelación y la referencia cruzada manual.
6. **P-BIB-FIELDS / P-LOC.** Completar campos bibliográficos y revisar los localizadores REV, MAPA y PENDIENTE.

### Prioridad baja

7. **H-03/H-12 / H-04 / H-05 / P-EST-LABELS.** Unificar notación, espaciado, etiquetas huérfanas y citas consecutivas.
8. **H-07 / H-08 / H-09.** Avisos técnicos y paginación, a resolver con la plantilla institucional.
9. **P-C3-F06 / P-C3-F07 / P-NUM-EXT.** Mejoras opcionales y extensión de la verificación numérica.

---

## 8. Guía para asignar unidades científicas

Las siguientes unidades agrupan los pendientes por tipo de trabajo y permiten que otro agente las tome sin reconstruir la historia. Cada fila del mapa y del registro remite a una de ellas.

| Unidad | Contenido | Pendientes incluidos | Requisito de cierre |
|---|---|---|---|
| **RT01-A** | Correcciones editoriales menores del manuscrito | H-01, H-02, H-03/H-12, H-04; verificación de H-11, H-13, H-14 | Diff acotado, compilación limpia, sin cambios científicos |
| **RT01-B** | Higiene estructural y técnica | H-05, H-06, H-07, H-08, H-09, P-EST-LABELS | Etiquetas depuradas, permisos archivados, avisos documentados |
| **RT01-C** | Cierre bibliográfico | H-10, P-BIB-13, P-BIB-AUDIT, P-BIB-FIELDS, P-LOC | Disponibilidad de las trece fuentes comprobada; revisión de los campos, localizadores aplicables y referencia histórica pendiente |
| **RT01-D** | Validación independiente de C1 y C2; extensión numérica | P-C1-VAL, P-C2-VAL, P-NUM-EXT | Matriz y dictamen independiente, o alcance acotado formalmente |
| **RT01-E** | Correcciones y cierre de C3 | P-C3-F01, P-C3-F02, P-C3-F04, P-C3-F06, P-C3-F07 | Correcciones aplicadas y recompilación verificada |
| **RT01-F** | Validación independiente de C4 | P-C4-VAL | Matriz, informe y dictamen DeepSeek completos |
| **RT01-G** | Validación externa de C5, C6 y C7 | P-C5-VAL, P-C6-VAL, P-C7-VAL | Dictamen externo por bloque; decisión sobre CHIMERE |
| **RT01-H** | Validación independiente de los bloques atmosféricos | P-ATM-VAL | Alcance definido y auditoría de §2.1–§2.3 |

### 8.1 Qué puede cerrarse sin nueva ciencia

RT01-A y RT01-B son ejecutables con el material actual. No requieren nuevas fuentes ni nuevas derivaciones. RT01-C ya dispone de los trece ejemplares. Queda revisar los campos y localizadores aplicables y aclarar la referencia histórica de H-10.

### 8.2 Qué exige un tercero independiente

RT01-D, RT01-F, RT01-G y RT01-H no pueden resolverse con una nueva lectura del propio Codex o del autor. Requieren un agente o revisor distinto que examine las afirmaciones y emita matriz y dictamen. La experiencia de C3 muestra que dos validaciones complementarias son preferibles a una sola.

### 8.3 Qué no debe hacerse

- No declarar validado un bloque por la aprobación del autor.
- No usar la reejecución numérica de ejemplos como validación integral.
- No citar `AUDITORIA_BIBLIOGRAFICA_TRANSVERSAL.md` mientras no exista.
- No aplicar correcciones de C3 sin recompilar y verificar la numeración.

---

## 9. Limitaciones de RT-01

1. **No es una auditoría científica nueva.** Clasifica lo existente; no verifica derivaciones ni localizadores por cuenta propia.
2. **Depende de la calidad de los registros previos.** Si una matriz declara un estado sin evidencia suficiente, RT-01 lo refleja pero no lo corrige.
3. **El diagnóstico inicial contó trece claves sin correspondencia y H-10 declaró quince presuntas ausencias.** Las trece claves del resultado histórico tienen ahora correspondencia y ejemplar local comprobados. El documento referido por H-10 sigue sin localizarse.
4. **La escala N0–N5 es operativa.** No sustituye un dictamen formal; solo distingue niveles de independencia.
5. **El estado del manuscrito se verificó en el HEAD actual.** Los números de línea pueden desplazarse con futuras incorporaciones.
6. **El cotejo posterior de disponibilidad es documental.** Se comprobaron rutas, metadatos y huellas de estas trece fuentes. Las afirmaciones científicas y los localizadores conservan el estado de sus comprobaciones previas.

---

## 10. Entregables

- `MAPA_EVIDENCIA_CIENTIFICA.tsv` — 21 filas, 11 columnas. Una fila por bloque científico y por tipo de comprobación transversal.
- `REGISTRO_PENDIENTES.tsv` — 32 filas, 12 columnas. Incluye los catorce hallazgos iniciales con su clasificación crítica, los pendientes de validación por bloque, los bibliográficos y los editoriales.
- `INFORME_RT01.md` — este documento.

Los tres archivos residen en `/home/dbaez/investigacion_tesis/REVISION_TRANSVERSAL/RT01/`. No se modificó el manuscrito, no se alteraron los resultados previos y no se realizaron commits.
