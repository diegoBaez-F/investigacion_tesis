# Dictamen científico, matemático y documental independiente — Propuesta de §4.3.2 (Integridad, repetición y construcción del producto intermedio)

**19 de diciembre de 2026 · Para discusión con el investigador.**

**Objeto evaluado:** `METODOLOGIA/PROPUESTA_4_3_2.md` (sin modificaciones; no se alteró la propuesta ni el manuscrito).

**Fuentes cotejadas (modo lectura, sin reejecutar experimentos):** `construir_producto.py`, `verificar_producto.py`, `validar_independiente.py`, `REGISTRO_DECISIONES.tsv`, `BALANCE_REGISTROS.tsv`, `LIMITES_RETICULA.tsv`, `ESQUEMA_DATOS.md`, `ESPECIFICACION_METODOLOGICA.md`, `RESULTADOS_VERIFICACION.md`, `VERIFICACION.json`, `VERIFICACION_INDEPENDIENTE.json`, `SHA256SUMS.txt`, y los expedientes `DUPLICADOS_IDENTICOS`, `DUPLICADOS_RESIDUALES`, `RETROCESOS_RESIDUALES`, `VALORES_AMBIGUOS_PM10`, `COBERTURA_RAW`, `PROCESAMIENTO_INTERMEDIO`, `MARCAS_TEMPORALES_REPETIDAS`, `REFERENCIA_TEMPORAL`; junto con `CONSOLIDACION_4_3_1.md`, `INCORPORACION_4_3_1.md` y `DICTAMEN_4_3_1.md` para la continuidad con §4.3.1.

**Restricciones respetadas:** no se modificó la propuesta ni el manuscrito; no se realizaron commits ni pushes; no se inició §4.3.3; no se reejecutó ningún experimento ni se reconstruyó investigación ya realizada. El acceso a `cluster` permanece suspendido.

---

## 1. Valoración general

La propuesta es **fiel a los procedimientos efectivamente ejecutados y verificados** en `fiuna_intermedio_propio_v1`. Las tres ecuaciones reproducen con exactitud las funciones `consolidate`, `grid` y el balance de `process_file` de `construir_producto.py`; la Tabla A–E refleja el esquema real (claves, columnas, `decimal128(18,6)` y manejo de nulos); y los resultados cuantitativos reservados en la Sección 5 coinciden, cifra por cifra, con `VERIFICACION.json`, `VERIFICACION_INDEPENDIENTE.json` y los expedientes específicos, sin mezclar conteos de etapas distintas.

Tras el cotejo línea a línea y la **recomputación independiente de todos los totales** de `BALANCE_REGISTROS.tsv` y `LIMITES_RETICULA.tsv`, **no se detectan errores científicos ni matemáticos comprobados**. Lo que se identifica es una ambigüedad de redacción puntual en la Sección 4 (una *precisión necesaria* de bajo impacto), un conjunto de *limitaciones metodológicas reales* que la propuesta ya reconoce y delimita correctamente, y *sugerencias editoriales opcionales*.

---

## 2. Clasificación de hallazgos

### A. Errores científicos o matemáticos comprobados

**Ninguno.** Las tres ecuaciones (4.5)–(4.7) reproducen signo, unidad, índice y supuestos de `construir_producto.py`; la Tabla A–E es fiel al esquema; los 26 recuentos de la Sección 5 cotejados son exactos; los seis SHA-256 citados coinciden; los números de línea citados (`consolidate` ll. 180–210, `grid` ll. 327–342, `assert` l. 316, concatenación ll. 366–368) son correctos; y la expresión regular `r'\d\.\d{3}\.\d{3}'` está efectivamente en `auditar_estructura.py` l. 116.

### B. Precisiones necesarias

1. **P1 · «22 de marzo» en la Sección 4 (fila D04–D05).** La tabla de decisiones dice *«Bloques compensatorios (22 de marzo + bloque de 6 filas de Cerrito del 8/10/2019)»*. La locución «22 de marzo» es ambigua: puede leerse como una fecha (22 de marzo) o como cardinalidad («22 [bloques] de marzo»). Sólo la segunda lectura es correcta y coherente con `REGISTRO_DECISIONES.tsv` D04 («Aplicar los 23 bloques», donde 23 = 22 bloques de marzo de 2020–2021 + E052). **Precisión:** escribir *«22 bloques de marzo de 2020–2021 + bloque de 6 filas de Cerrito del 8/10/2019»*. Sin cambio científico; es una clarificación de trazabilidad interna (la Sección 4 no es prosa del manuscrito).

### C. Limitaciones metodológicas reales (a conservar; la propuesta ya las delimita)

1. **L1 · 2.247 filas indeterminadas sin hora asignada.** Las 36 rachas no reconstruibles de Cerrito quedan en C con `utc_asignada` nula y fuera de la retícula D. Es una limitación real para cualquier análisis que exija continuidad temporal. La propuesta la documenta sin minimizarla (D08–D10, §5.1) y la separa correctamente de las 33 filas asignables (M021/M023/M028/M030).
2. **L2 · Escala de `pres`.** El producto conserva la escala numérica original (~1000) sin reducción al nivel del mar; la nota de la Sección 4 refleja con precisión que la conciliación documental ya se resolvió en §4.2.1 (hPa). Limitación del esquema original, correctamente trasladada, no un defecto de la redacción.
3. **L3 · Huecos heredados del 23/03/2020.** Las 12 posiciones intermedias sin registro por estación (salto +5 min/+13 ID, heredadas de §4.3.1 L3) se manifiestan como huecos de retícula. La propuesta no las re-deriva (correcto, es alcance de §4.3.1) y las cuantifica en §5.4.
4. **L4 · Retícula acotada al tramo con archivos.** D no extrapola antes de la primera ni después de la última marca de cada estación, y Campus UNA (Estacion1) carece de archivo 2019 (210.528 posiciones frente a 284.997–289.716). Por diseño y correctamente declarado («sin extrapolar períodos previos»).
5. **L5 · Igualdad de contenido, no de plausibilidad.** La consolidación opera sobre igualdad decimal exacta y patrón de disponibilidad, no sobre validez física; los extremos y las inversiones granulométricas se conservan intactos para §4.3.3. La propuesta lo deslinda explícitamente (D03, D12, párrafo de apertura).

### D. Sugerencias editoriales opcionales

1. **S1 · Prefiltro de `consolidate` (nota técnica §6, no prosa).** La prosa del manuscrito es correcta: define la equivalencia por «igual marca asignada» o «misma racha indeterminada con igual marca candidata». En la nota técnica §1 convendría explicitar que el prefiltro opera sobre `f.utc_candidata.duplicated(keep=False)` mientras la clave de agrupación de los asignables opera sobre `utc_asignada`; la diferencia es inocua por la ausencia de colisiones verificada en `apply_runs` y `grid`. Es el punto ya registrado por Antigravity como «mejora no esencial» (iii); no exige cambio en el manuscrito.
2. **S2 · «Dos filas no vacías» (§2).** La condición `\sum_j a_{i,j}\ge 1` de la Ecuación (4.5) ya hace matemáticamente precisa la frase; opcionalmente escribir «dos filas con contenido y al menos una variable presente» para evitar la lectura de «no vacía» como «no terminal».
3. **S3 · Límite superior de la retícula (4.6).** El cociente `(t_{\max,s}^{\mathrm a}-t_{\min,s}^{\mathrm a})/\delta` es entero porque ambos extremos son múltiplos de `\delta` (verificado en prosa y en `grid`). Opcionalmente denotar `N_s = (t_{\max,s}^{\mathrm a}-t_{\min,s}^{\mathrm a})/\delta \in \mathbb{N}`.
4. **S4 · Nota al pie de la Tabla A–E.** «Aritmética decimal exacta» es correcto; opcionalmente fijar el tipo literal `decimal128(18,6)` (la prosa ya dice «punto fijo» y `validar_independiente.py` lo comprueba).

---

## 3. Continuidad notacional y conceptual con §4.3.1 (punto 1)

**Conforme.** El bloque de §4.3.2 se inserta inmediatamente después del último párrafo de §4.3.1 y respeta los símbolos ya fijados: `i`, `r_i`, `I_i`, `\delta=5\,\mathrm{min}`, `t_i^{\mathrm c}`, `t_{i,a}`, `t_{i,b}` y `s(i)` (ecuaciones 4.1–4.4 de §4.3.1). Introduce únicamente símbolos nuevos, todos declarados en la nota de continuidad: `t_i^{\mathrm a}` (marca asignada), `\mathbf{v}_i` (vector decimal), `\mathbf{a}_i` (patrón de disponibilidad), `B_s`, `\mathcal{G}_s` y las cardinalidades `N_{\mathrm{vac}}`, `N_B`, `N_{B,\mathrm{vinc}}`, `N_C`.

- La definición de `t_i^{\mathrm a}` (igual a `t_i^{\mathrm c}` en ordinarios; igual a `t_{i,a}=t_{i,b}` en rachas reconstruibles; `\varnothing` en indeterminadas y en terminales vacías) es exactamente la que cierra §4.3.1 («conserva la marca original, la UTC candidata y la marca temporal asignada…») y la que implementa `add_clock`/`apply_runs`.
- La numeración propuesta (4.5)–(4.7) tras (4.1)–(4.4) es correcta: §4.2.2 (MADES) permanece aplazada y no interpone ecuaciones.
- Los deslindes conceptuales con §4.3.3 y §4.3.5, y la reutilización de `t_i^{\mathrm c}` sin re-derivar D04–D05, son coherentes con `CONSOLIDACION_4_3_1.md` (decisiones 3, 5 y 8).

---

## 4. Correspondencia exacta de las tres ecuaciones con `construir_producto.py` (punto 2)

### Ecuación (4.5) — `eq:equivalencia_exacta_fiuna` — `consolidate` (ll. 180–210)

| Componente de la ecuación | Implementación | Veredicto |
|---|---|---|
| Igual estación `s(i)=s(i')` | `consolidate` se ejecuta por archivo `(estacion, anio)`; la equivalencia por estación histórica se argumenta en la nota §6.1 | **Correcta** |
| Dominio temporal: `t_i^{\mathrm a}=t_{i'}^{\mathrm a}` (asignables) | `domain = None`, `time = utc_asignada` (ll. 191–192) | **Correcta** |
| Dominio temporal: misma racha indeterminada con `t_i^{\mathrm c}=t_{i'}^{\mathrm c}` | `domain = grupo_racha`, `time = utc_candidata` (ll. 191–192) | **Correcta** |
| `\sum_j a_{i,j}\ge 1` (al menos un campo) | `if not any(v is not None for v in vals): continue` (l. 188) | **Correcta** |
| `\mathbf{a}_i=\mathbf{a}_{i'}` y `v_{i,j}=v_{i',j}` para `a_{i,j}=1` | igualdad de la tupla `vals` (`numeric` usa `Decimal` exacto, ll. 185–186, 193) | **Correcta** |
| Completa (7 campos) vs parcial (`1\le\sum a_{i,j}<7`) | `target = partial if None in vals else complete` (l. 204) | **Correcta** |
| Representante = primera aparición; copias vinculadas | `first, *others`; `representante_uid = lookup[first.linea]` (ll. 201–208) | **Correcta** |

**Comprobado.** `numeric` (en `estudiar_duplicados.py`, ll. 25–30) usa `Decimal(str(text))`, es decir, igualdad decimal exacta sin redondeo binario, tal como afirma la prosa. La clasificación completa/parcial y el vínculo al representante coinciden con la ejecución. El prefiltro `utc_candidata.duplicated(keep=False)` (l. 183) no altera la equivalencia de la ecuación (véase S1).

### Ecuación (4.6) — `eq:reticula_cinco_minutos_fiuna` — `grid` (ll. 327–342)

| Componente | Implementación | Veredicto |
|---|---|---|
| Bordes `t_{\min,s}^{\mathrm a}`, `t_{\max,s}^{\mathrm a}` | `observed[0]`, `observed[-1]` sobre B ordenado (l. 328, 330) | **Correcta** |
| Paso `\delta=5\,\mathrm{min}`, extremos múltiplos de `\delta` | `STEP=5 min`; `assert observed % STEP.value == 0` (l. 329) | **Correcta** |
| Retícula cerrada `\{t_{\min}+m\delta\}_{m=0}^{\ldots}` | `np.arange(observed[0], observed[-1]+STEP, STEP)` (l. 330) | **Correcta** |
| Proyección por correspondencia exacta, sin bins/interpolación | `np.searchsorted` + `pc.take` + `hay_observacion` (ll. 331–338) | **Correcta** |
| Posiciones vacías con campos nulos vs observadas con nulos por variable | `hay_observacion = ptr >= 0`; `assert null_count >= len(marks)-len(observed)` (ll. 337, 341) | **Correcta** |

### Ecuación (4.7) — `eq:balance_conservacion_fiuna` — `process_file` (l. 316)

| Componente | Implementación | Veredicto |
|---|---|---|
| `N_{\mathrm{fís}} = N_{\mathrm{vac}} + N_B + N_{B,\mathrm{vinc}} + N_C` | `assert counts["filas_fisicas"]==counts["vacias"]+counts["B"]+counts["B_vinculadas"]+counts["C_fisicas"]` (l. 316) | **Correcta** |
| `N_{\mathrm{vac}}` = terminales vacías | `destino="vacia"` para `missing` (ll. 294–300) | **Correcta** |
| `N_B` = representantes asignables | `b = f[regular & keep]` (ll. 282–285) | **Correcta** |
| `N_{B,\mathrm{vinc}}` = copias vinculadas | `destino="B_vinculada"` (l. 284) | **Correcta** |
| `N_C` = filas de rachas indeterminadas | `c = f[~regular]` (l. 286) | **Correcta** |

**Nota sobre el «no reordenamiento»:** la afirmación de que B se verifica en orden físico de adquisición (dentro de archivo y entre años) corresponde a `assert b.utc_asignada.is_monotonic_increasing` (l. 288, orden físico) y a `assert np.all(np.diff(observed)>0)` en `grid` (l. 329, concatenación anual por estación), sin `sort` cronológico previo. Correcta.

---

## 5. Fidelidad de la Tabla A–E (punto 3)

La Tabla `tab:componentes_intermedio_fiuna` es un resumen de alto nivel, no un volcado de columnas; cotejada contra `ESQUEMA_DATOS.md`, `A_TYPES`/`B_TYPES`/`C_TYPES`/`E_TYPES` de `construir_producto.py` y las comprobaciones de `validar_independiente.py`:

| Comp. | Clave lógica en la propuesta | Clave real | Columnas y tipos esenciales | Fidelidad |
|---|---|---|---|---|
| A | Archivo y fila física | `fila_uid` (global) = `1_000_000·fuente_id+linea`; `fuente_id`+`linea`; inventario `A/fuentes.parquet` (clave `fuente_id`) | `byte_inicio` (int64, base 0), `longitud_bytes` (int32), `id`, `marca_original` (naive), `utc_candidata`/`utc_asignada` (UTC), `destino`, `representante_uid`, `tipo_consolidacion`, `pm10_normalizado`, `bloque_compensatorio`, `utc_menos_reloj_min`, `grupo_racha`, `mascara_disponibilidad` (uint8); SHA-256 en `A/fuentes` | **Fiel** |
| B | Estación y `t_i^{\mathrm a}` | `fila_uid`; estación + `utc_asignada` | tres marcas, `mascara_disponibilidad`, 7 variables `decimal128(18,6)` | **Fiel** |
| C | Fila física en racha sin hora asignada | `fila_uid` | columnas de B + `representante_uid`, `tipo_consolidacion`, `utc_ancla_anterior/posterior`; `utc_asignada` nula | **Fiel** |
| D | Estación y `\tau\in\mathcal{G}_s` cada 5 min | estación + `utc` | `utc`, `hay_observacion` (bool), `fila_uid`, `mascara_disponibilidad`, 7 variables; vacías con los 9 campos nulos | **Fiel** |
| E | Fila afectada y regla aplicada | `fila_uid`+`decision` | `decision`, `referencia`, `texto_anterior/posterior`, `utc_revision/candidata/asignada`, `representante_uid`; tablas rectoras `bloques/eventos/e052/rachas/m032` | **Fiel** |

- **Tipo decimal exacto:** `NUMERIC = {k: pa.decimal128(18,6)}` (construir_producto.py, l. 19) y verificado por `validar_independiente.py` (ll. 62, 65, 74). La prosa («punto fijo») y la nota al pie («aritmética decimal exacta») lo describen correctamente.
- **Manejo de nulos:** cadenas vacías y `N/A` se tratan como nulos sin invalidar las demás variables (`verificar_producto.py` l. 96, `.replace({"":None,"N/A":None})`); en D los huecos tienen nulos los 9 campos de observación y las posiciones observadas conservan nulos por variable. Coincide con la prosa y con `ESQUEMA_DATOS.md`.
- **Máscara:** `\mathbf{a}_i\in\{0,1\}^7` conceptual, persistida como `uint8` (bits 0–6 en orden pm1…bat); la propuesta lo declara explícitamente como detalle de implementación y omite con acierto la fórmula del octeto.

**Veredicto:** la Tabla A–E es fiel al esquema real v1; no omite ninguna clave ni columna estructural relevante y no atribuye tipos erróneos.

---

## 6. Verificación de resultados cuantitativos (punto 4)

Recomputación independiente (suma directa de `BALANCE_REGISTROS.tsv` y `LIMITES_RETICULA.tsv`), contrastada con `VERIFICACION.json`, `VERIFICACION_INDEPENDIENTE.json` y los expedientes:

| Magnitud (Sección 5) | Valor propuesto | Valor recomputado | Fuente cruzada | Veredicto |
|---|---|---|---|---|
| Filas físicas | 2.901.003 | 772.771+972.287+1.155.945 = 2.901.003 | `VERIFICACION.json` | **Coincide** |
| Vacías (2019/2020/2021) | 72 (0/34/38) | 0+34+38 = 72 | `VERIFICACION_INDEPENDIENTE.json` | **Coincide** |
| Filas con contenido | 2.900.931 | 2.901.003−72 | — | **Coincide** |
| `N_B` (representantes) | 2.897.064 | suma col. `B` = 2.897.064 | `VERIFICACION.json` | **Coincide** |
| `N_{B,\mathrm{vinc}}` | 1.620 (1.432+188) | suma = 1.620 | — | **Coincide** |
| Completas | 1.432 | suma col. `completas` = 1.432 | `RESULTADOS_VERIFICACION.md` | **Coincide** |
| Parciales B (Cerrito 80/65/43) | 188 | 80+65+43 = 188 | `DUPLICADOS_RESIDUALES` (188 = 194−6 E052) | **Coincide** |
| `N_C` (2020/2021) | 2.247 (2.179+68) | suma = 2.247 | — | **Coincide** |
| Representantes de C | 2.244 (2.247−3) | — | `VERIFICACION_INDEPENDIENTE.json` | **Coincide** |
| Cierre | 72+2.897.064+1.620+2.247 | 2.901.003 | — | **Coincide** |
| Posiciones D | 3.090.138 | suma col. `posiciones` = 3.090.138 | `VERIFICACION.json` | **Coincide** |
| Observadas D (93,75 %) | 2.897.064 | suma col. `observadas` = 2.897.064 | — | **Coincide** |
| Vacías D | 193.074 | suma col. `vacias` = 193.074 | — | **Coincide** |
| Obs. con algún campo nulo | 271.272 (271.271+1) | suma col. = 271.272 | — | **Coincide** |
| Celdas nulas B | 813.816 (271.271×3+1×3) | 813.813+3 | `VERIFICACION.json` | **Coincide** |
| Rango posiciones/estación | 284.997–289.716; 210.528 Campus UNA | min 284.997 (E2), máx 289.716 (E4/E9/E10); E1 = 210.528 | `LIMITES_RETICULA.tsv` | **Coincide** |
| PM₁₀ normalizados | 94 (54+40) | 54+40 | — | **Coincide** |
| Compensadas / bloques | 534 / 23 | 6+264+264 / 1+11+11 | — | **Coincide** |
| Rachas / asignadas | 40 / 4 (33 filas) | 39+1 / `ASSIGN`=4 | — | **Coincide** |
| Retrocesos 39→38→3→0 | — | — | `RETROCESOS_RESIDUALES/README.md` l. 14 | **Coincide** |

**Verificación de «no mezclar etapas» (S4 de `DICTAMEN_4_3_1.md`).** La advertencia de la Sección 5.1 es correcta y está bien aplicada:
- Los 3.866 excedentes por marca de la UTC *candidata* (1.432 completas + 2.240 de rachas + 188 parciales + 6 de E052) pertenecen a una etapa anterior a la separación en B/C.
- Los 1.620 excedentes *asignables* tras E052 y la separación B/C (1.432 completas + 188 parciales) son una etapa posterior.
- Los 194 excedentes residuales de `DUPLICADOS_RESIDUALES` (188 parciales + 6 E052) se desglosan sin confusión: la propuesta reporta 188 parciales y atribuye E052 a compensación horaria (no a consolidación), y sus desgloses por año (80/65/43) excluyen correctamente los 6 de E052 de 2019.
- Los 2.240 excedentes de rachas se calculan como (2.247 indeterminadas + 33 asignables) − 40 grupos, cifra coherente con `MARCAS_TEMPORALES_REPETIDAS`.

**Contraste con el producto publicado (Sección 5.5).** Los valores 3.090.138 filas, 2.896.048 retenidas, 194.090 vacías, 627 perdidas por localización, 93 PM₁₀ anulados y 4.256 duplicados (2.005 grupos, 436 con cambio) coinciden exactamente con `PROCESAMIENTO_INTERMEDIO/README.md` (ll. 55–69). La identidad aritmética 2.897.064+193.074 = 2.896.048+194.090 = 3.090.138 es consistente.

**Única salvedad documental (no un error):** la afirmación puntual de §5.1 sobre las anclas frontera 2020→2021 («distan exactamente 5 min y ΔI = +1») no es re-verificable en este dictamen sin releer los CSV crudos (cluster suspendido). Es **consistente** con la comprobación de continuidad interanual de `grid` (`np.diff(observed)>0` sobre la concatenación anual) y con los límites continuos de `LIMITES_RETICULA.tsv`; se consigna como cotejo diferido, no como discrepancia.

---

## 7. Suficiencia bibliográfica y localizadores (punto 5)

**Suficiente.** La única cita es `\cite{recalde2026eadatos}`, ya consolidada en el manuscrito, empleada sin localizadores nuevos en la prosa de §2. Los localizadores que la Sección 1 menciona con fines de contraste (Tabla 1 p. 5, §7.3 p. 8, §7.4 p. 9) coinciden con los verificados en `PROCESAMIENTO_INTERMEDIO/README.md` (l. 7). Las operaciones formales (equivalencia decimal, partición reversible, reindexación exacta) son diseño de datos propio y, como en §4.3.1, no requieren referencias nuevas.

**Ausencia de localizadores no cotejados:** la prosa de §2 cita únicamente `\cite{recalde2026eadatos}` sin número de paso; el localizador «§7.4, paso 1, p. 9» (heredado de P3 de §4.3.1) se mantiene confinado al expediente y **no** se introduce en el manuscrito. La Sección 7.1 lo declara correctamente.

---

## 8. Separación entre secciones (punto 6)

**Correcta.** La propuesta delimita con precisión:
- **§4.3.2 (estructural):** integridad léxica, organización temporal y trazabilidad física; sin filtros metrológicos ni correcciones por humedad ni exclusión de extremos ni inversiones granulométricas (deslinde explícito a §4.3.3).
- **§4.3.3 (evaluación instrumental):** se reservan picos de PM₁₀, humedad y figuras empíricas (VALORES_AMBIGUOS_PM10, DUPLICADOS_* como ejemplos).
- **§4.3.5 (agregación horaria):** se reservan reglas de agregación y umbrales de cobertura por hora; la retícula de 5 min queda como soporte muestral, no como agregación.
- **Resultados:** todos los recuentos empíricos (§5) se reservan al capítulo de resultados; §4.3.2 queda libre de cifras diagnósticas adelantadas (coherente con la pregunta editorial §7.4).

No hay contaminación de alcance entre unidades.

---

## 9. Cierre

La propuesta puede someterse a la decisión del investigador. Las tres ecuaciones y la Tabla A–E son científicamente correctas y reproducen el producto v1 verificado; los resultados cuantitativos reservados son exactos y no mezclan etapas. Recomendaciones para antes de consolidar:
- Atender **P1** (reescribir «22 de marzo» como «22 bloques de marzo de 2020–2021»).
- Opcionalmente, aplicar S1–S4 (editoriales, sin impacto científico).
- Conservar la salvedad documental sobre las anclas frontera 2020→2021 como cotejo diferido (ya coherente con las comprobaciones de `grid`).

No se modificó la propuesta original ni el manuscrito; no se realizaron commits ni pushes; no se inició §4.3.3.

*Dictamen detenido para discusión con el investigador.*
