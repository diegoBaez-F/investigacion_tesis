# Dictamen científico, matemático y documental independiente — Propuesta de §4.3.1 (Ingestión y reconstrucción de la referencia temporal)

**19 de diciembre de 2026 · Para discusión con el investigador.**

**Objeto evaluado:** `METODOLOGIA/PROPUESTA_4_3_1.md` (sin modificaciones; no se alteró la propuesta ni el manuscrito).

**Fuentes cotejadas (modo lectura, sin reejecutar experimentos):** `CARACTERIZACION_DATOS/FIUNA/CODEX/REFERENCIA_TEMPORAL/` (`README.md`, `INVENTARIO_Y_PROCEDENCIA.md`, `auditar_procedencia_y_relojes.py`, `evaluar_hipotesis_temporales.py`, `tablas/ajustes_estacionales_red.tsv`, `tablas/bloques_compensatorios_22.tsv`, `tablas/contraste_global_hipotesis.tsv`), `REFERENCIA_TEMPORAL/REVISION_CODEX/` (`README.md`, `CONTINUIDAD.md`, `auditar_estructura.py`, `contrastar_subhora.py`, `cotejar_ventanas.py`), `DUPLICADOS_IDENTICOS/estudiar_duplicados.py`, `DUPLICADOS_RESIDUALES/E052/` (`README.md`, `FILAS_E052.tsv`, `COLISIONES_Y_HUECOS_E052.tsv`), `MARCAS_TEMPORALES_REPETIDAS/` (`README.md`, `GRUPOS.tsv`), `FECHAS_AUSENTES/README.md`, `PRODUCTO_INTERMEDIO_PROPIO/` (`construir_producto.py`, `ESPECIFICACION_METODOLOGICA.md`, `ESQUEMA_DATOS.md`, `REGISTRO_DECISIONES.tsv`, `RESULTADOS_VERIFICACION.md`), `ANTIGRAVITY/VALIDACION_PRODUCTO_INTERMEDIO_PROPIO/README.md`, y las fuentes bibliográficas consolidadas (`recalde2026eadatos`, Brockwell–Davis 2016, Shumway–Stoffer) vía los expedientes de `ESTADO_DEL_ARTE` e `IA/C1`.

---

## 1. Valoración general

La propuesta es **fiel a los procedimientos efectivamente ejecutados** y presenta una arquitectura correcta: separa ingestión con procedencia, reconstrucción por tramos, contraste meteorológico (como evidencia de coherencia, no como certificación del reloj), revisión subhoraria y reconstrucción por dos anclas. La decisión de reservar los resultados cuantitativos al capítulo de resultados y los detalles operativos al expediente técnico es metodológicamente acertada y no compromete la trazabilidad, porque la redacción conserva los elementos estructurales imprescindibles (archivo, línea, bytes, marcas, ecuaciones y tabla de cortes).

Tras el cotejo línea a línea contra los scripts, tablas rectoras y conteos verificados, **no se detectan errores científicos ni matemáticos comprobados** en las cuatro ecuaciones, la tabla de cortes ni los recuentos recuperados. Lo que sí se identifica es un conjunto de **precisiones necesarias**, **limitaciones metodológicas reales** que la propuesta en parte ya reconoce y en parte debe hacer más explícitas, y **sugerencias editoriales opcionales**.

---

## 2. Clasificación crítica de hallazgos

### A. Errores científicos o matemáticos comprobados

**Ninguno.** Este resultado es en sí un hallazgo del dictamen: las cuatro ecuaciones reproducen con signo, unidades, índices y supuestos correctos las operaciones de `auditar_procedencia_y_relojes.py`, `estudiar_duplicados.py` (`reconstruct`), `construir_producto.py` (`add_clock`, `apply_runs`) y `evaluar_hipotesis_temporales.py` (`compute_metrics_block`). La tabla de cortes coincide con `SPECS` de `auditar_estructura.py` y con `ajustes_estacionales_red.tsv`. Los conteos de §5 (627, 528, 264, 6, 40, 33, 2.247, 534, 23) coinciden con los expedientes. Detalle en §3 y §4.

### B. Precisiones necesarias

1. **P1 · Distinción entre la «sexta hipótesis» del contraste y la Ecuación (2) del producto v1 (`§2`, ll. 42–49 y 86).**
   La Ecuación (2) se introduce dentro del párrafo de las «seis hipótesis», donde la sexta (`H_Efectiva`) se construyó **sin** E052 (E052 afecta solo a Cerrito, fuera del contraste meteorológico). La propia nota editorial (l. 86) y la prosa (l. 51, «El mismo criterio se aplicó posteriormente…») ya lo resuelven, pero el lector de §2 no debería depender de la nota para entenderlo. **Precisión:** declarar en la prosa principal, junto a la Ecuación (2), que `b_i = 1` cubre los 22 bloques de marzo *y* el bloque transitorio E052, y que la sexta hipótesis del contraste usó la misma regla sin E052 (irrelevante para el contraste porque Cerrito carece de meteorología). Sin cambio científico; es una precisión expositiva.

2. **P2 · Unidad explícita de la discrepancia en la Ecuación (1) (`§2`, l. 35–38).**
   `d_i` se expresa en **minutos** (`d_min − 5·d_id`, con `d_min = total_seconds()/60`). La propuesta fija `δ = 5 min` pero no declara la unidad de `d_i`. **Precisión:** añadir «(en minutos)». La interpretación de signos (positivo = adelanto del reloj frente a la cadencia del ID; negativo = retroceso/enmascarado) ya es correcta en el texto.

3. **P3 · Localizador «§7.4, paso 1, p. 9» para el intermedio publicado (`§2`, l. 20).**
   El corpus local corrobora directamente `§7.3, p. 8` (cadencia de 5 min) y `§7.4, pasos 2 y 4` (interpolación ≤ 3 h y medias centradas 24 h), pero **no** verifica de forma independiente que la descripción del intermedio corresponda al «paso 1». **Precisión:** confirmar el número de paso contra `Recalde2026.pdf` al componer §4.3.1; no es un error comprobado, sino un localizador pendiente de cotejo.

4. **P4 · Alcance del control de identidad de la lectura anterior (`§2`, l. 55; `§6`, l. 167).**
   El control que exige «identidad de la lectura anterior entre hipótesis» pertenece a la revisión (`cotejar_ventanas.py`, ll. 58–62) y solo a las **diferencias puntuales** de las ventanas de 2020; el contraste global no impone esa identidad. La propuesta lo dice en §6 pero en §2 podría leerse como un requisito general. **Precisión:** acotar en §2 que este control es de la revisión de ventanas y no del RMSE global. (Sin error material: los números globales no dependen de él.)

5. **P5 · Naturaleza retrospectiva de la asignación por dos anclas (Ecuación 4) para experimentos predictivos (`§2`, l. 72–80; `§7`, pregunta 1).**
   La Ecuación (4) usa **el ancla posterior** (`t_b^c`, `I_b`), que es un registro *posterior* en el mismo archivo. La asignación de las 33 filas es, por tanto, una operación **retrospectiva**: su UTC no habría estado disponible «al emitir» en un contexto predictivo. Afecta únicamente a 4 rachas de Cerrito (33 filas), pero debe quedar explícito al describir las consecuencias para experimentos futuros (§4, eje 8, y §7). La reconstrucción de hora entera (Ecuación 2) **sí es causal** dentro del archivo (el desfase de cada fila depende solo de cortes con línea ≤ propia y del bloque local); solo la Ecuación (4) introduce información posterior.

6. **P6 · Referencia de la «validación independiente» (`§6`, l. 161).**
   La recomputación independiente de marcas desde textos y tablas rectoras proviene del validador **Antigravity** (`validar_independiente.py`), no de `verificar_producto.py` (que, según la propia validación, no recalcula `utc_*` desde `(fecha, hora)` y solo coteja `B.utc_asignada == A.utc_asignada`). La redacción actual es correcta en sustancia, pero conviene que el manuscrito atribuya explícitamente la recomputación al validador independiente para no sobreacreditar al verificador interno.

### C. Limitaciones metodológicas reales (a conservar y, en parte, a explicitar)

1. **L1 · El contraste meteorológico no certifica el reloj.** Correctamente interpretado como coherencia temporal. La propuesta lo sostiene (l. 14, l. 23, §5, §6). **No cambiar.** Solo vigilar que ninguna frase futura de Resultados convierta el RMSE 0,5643 vs 0,5659 hPa en «demostración del instante UTC».

2. **L2 · Incertidumbre subhoraria heterogénea y no corregida.** La búsqueda de −60 a +80 min cada 5 min fija una **resolución de búsqueda**, no una precisión de reloj; las envolventes por bloques de 7 días (medianas 60/50 min) son análisis de estabilidad, no intervalos calibrados. La propuesta lo respeta (l. 23, l. 70, §6 l. 169). **No cambiar.** La Ecuación (3) y los perfiles son descriptivos.

3. **L3 · El salto +5 min/+13 ID del 23/03/2020 deja 12 posiciones candidatas sin registro por estación, con mecanismo abierto** (sobrescritura vs no almacenamiento). La propuesta lo declara (l. 100, §5, §6). Es una limitación real del producto, no de la redacción. Relevante para §4.3.2 (retícula con huecos) y para Resultados.

4. **L4 · Disponibilidad reducida para Cerrito y para filas indeterminadas.** Estación 11 carece de temperatura, humedad y presión crudas; 2.247 filas (36 rachas) quedan sin UTC asignada y fuera de la retícula D. Esto condiciona cualquier experimento predictivo que pretenda usar Cerrito con covariables meteorológicas o filas con hora. La propuesta lo reconoce (§5, §7). **Conservar** y hacerlo operativo en §7 (eje 8).

5. **L5 · El centrado por estación–período y las referencias ERA5/Meteostat son retrospectivos.** Son legítimos para el contraste descriptivo, pero no deben trasladarse como si fueran insumos disponibles al emitir. La propuesta ya separa «contraste» de «producto». **Conservar** la separación al pasar a §4.6/§4.7.

6. **L6 · Falta de sello de recepción.** La hora real de recepción sigue indocumentada (solo marca de observación e ID). La propuesta lo declara (§7, pregunta 3). Es la limitación de fondo para cualquier afirmación de disponibilidad en tiempo real.

### D. Sugerencias editoriales opcionales

1. **S1 · Notación de la Ecuación (2).** El símbolo `h` aparece como unidad horaria y como subíndice de `h_i` («`h_i h`»). Sugerencia: escribir `t_i^c = r_i + h_i·(1 h) − b_i·(1 h)` o aclarar que `h_i, b_i` están en horas. Puramente tipográfico.

2. **S2 · Localizador de Shumway–Stoffer.** La propuesta cita «Shumway y Stoffer» sin localizador. Dado que ya está consolidado en el capítulo 2, es suficiente; opcionalmente añadir `§1.5–1.6` (asociación por desfase) si se desea cerrar la referencia.

3. **S3 · Reordenar la nota editorial (l. 86).** La nota concentra cuatro aclaraciones importantes. Sugerencia: promover a la prosa la distinción «contraste por hora entera precedió a E052» (ya recogida en P1) y conservar en nota solo los códigos M021/M023/M028/M030.

4. **S4 · Conteos de duplicados para Resultados.** La revisión registra «3.866 duplicados excedentes y 39 retrocesos» por archivo tras la corrección candidata, mientras que el producto consolidó 1.432 excedentes completos + 188 parciales. Son conteos de etapas distintas; no deben mezclarse al redactar Resultados. (Fuera del alcance de §4.3.1, pero conviene dejarlo anotado.)

---

## 3. Verificación de las cuatro ecuaciones frente a la implementación

| Ecuación | Implementación efectiva | Signo / unidad / índice / supuesto | Veredicto |
|---|---|---|---|
| **(1)** `d_i = (r_i − r_{i−1}) − δ(I_i − I_{i−1})`, `δ = 5 min` | `auditar_procedencia_y_relojes.py` ll. 454–456 (`d_min = diff().total_seconds()/60`; `d_id = id_num.diff()`; `disc = d_min − 5·d_id`); idem `auditar_estructura.py` ll. 70–71 | Diferencias consecutivas en **orden físico de archivo** (no reordenado por marca); `d_i` en minutos; `δ = 5` correcto. Valida `+60` (primavera), `−60` (otoño/enmascarado) | **Correcta** |
| **(2)** `t_i^c = r_i + h_i h − b_i h`, `h_i ∈ {3,4}`, `b_i ∈ {0,1}` | `estudiar_duplicados.py` `reconstruct` ll. 33–52 (`offset = 4 si 2019, 3 si no`; `offset[i:] += change` por `SPECS`); compensación `−audit.HOUR` en bloques; E052 (`−1 h`, 6 filas) en `construir_producto.py` `add_clock` ll. 126–133 | `h_i` = desfase por tramo (3/4 h); `b_i = 1` en bloques con adelanto transitorio (22 de marzo + E052). Signo de `change` coincide con la tabla (primavera `−1`, otoño `+1`). Aplicación causal desde `csv_line_nueva` | **Correcta** |
| **(3)** `R_h = [ (1/N) Σ_{i∈S} ((x_i − x̄_{s(i)}) − (y_i^{(h)} − ȳ_{s(i)}^{(h)}))² ]^{1/2}` | `evaluar_hipotesis_temporales.py` `compute_metrics_block` ll. 343–363 (centrado por estación dentro del bloque; `rmse = sqrt(mean(err²))`) | `S` = soporte común de las 6 hipótesis; centrado por estación sobre el soporte; para diferencias horarias se usan los cambios sin centrar. MAE, Pearson y Spearman sobre las mismas anomalías | **Correcta** |
| **(4)** `t_{i,a} = t_a^c + δ(I_i − I_a)`, `t_{i,b} = t_b^c + δ(I_i − I_b)` | `construir_producto.py` `apply_runs` ll. 164–176 (`left = marca_previa + STEP·(id − id_previo)`; `right = marca_posterior + STEP·(id − id_posterior)`; `STEP = 5 min`); con asserts de igualdad, paso de 5 min y ausencia de colisiones | `t_a^c, t_b^c` son las UTC candidatas de las anclas; `δ = 5 min`; asignación solo si `left == right`, sin colisiones externas ni mutuas | **Correcta** |

Las cuatro ecuaciones formalizan sin discrepancia los procedimientos archivados y, como declara la propuesta (l. 25), no son fórmulas atribuidas a una publicación anterior.

**Verificación de la tabla de cortes (Sección 3):** las cinco filas coinciden con `SPECS` de `auditar_estructura.py` (ll. 11–16) y con `ajustes_estacionales_red.tsv` (54 líneas, 10 en 2019 y 11 por evento en los cuatro acontecimientos siguientes). La columna «Cambio de `h_i`» (4→3, 3→4, 4→3, 3→4, 4→3) es exactamente la secuencia de `change` aplicada. La nota sobre el 23/03/2020 como «retroceso enmascarado» (diferencia candidata de 65 min para ΔID = 13, con 12 posiciones intermedias abiertas) es correcta: `(11:55 + 4 h) − (11:50 + 3 h) = +65 min` en Estación 1.

**Verificación de los casos de la figura de dos anclas (Sección 3):** M030 (anclas 22:50 UTC ID 152171 y 23:45 UTC ID 152182 del 03/11/2020; 10 IDs internos; propuestas coincidentes 22:55–23:40; `compatible_dos_anclas_sin_colision = True`) y M005 (anclas 06:10 UTC ID 110089 y 07:10 UTC ID 110201 del 27/04/2020; propuestas discrepantes en 500 min; 100 colisiones por lado) coinciden con `GRUPOS.tsv` filas M030 y M005.

---

## 4. Evaluación de los ocho ejes solicitados

| # | Eje | Estado y ajuste |
|---:|---|---|
| **1** | **Ingestión y trazabilidad de los originales** | **Correcto.** La identificación por archivo + número de línea, la conservación del ID secuencial, la longitud y huella SHA-256, la posición/longitud en bytes por fila y la exclusión de las 72 líneas terminales vacías corresponden a `construir_producto.py` (`original_bytes`, `references`, `process_file`), `ESQUEMA_DATOS.md`, D01–D02 y `FECHAS_AUSENTES`. El lector (delimitador en primera línea; fecha `%d-%m-%Y` en 2019 y `%d/%m/%Y` en 2020–2021) coincide con `read_fiuna_csv` y `auditar_estructura.raw`. **Simplificar la descripción informática es aceptable** porque la trazabilidad esencial queda declarada en una frase. |
| **2** | **Correspondencia de las cuatro ecuaciones** | **Correcta** (ver §3). Signos, unidades, índices y supuestos verificados. Precisions P1, P2, P3 y S1 son de redacción, no matemáticas. |
| **3** | **Reconstrucción UTC (seis hipótesis, regímenes, compensaciones, cortes)** | **Correcto.** `HYPOTHESES` = {UTC+2…+5, Asunción, Efectiva}; regímenes por `SPECS`; 22 bloques de 24 filas (528) compensados `−60 min`; E052 (6 filas) idéntico criterio; cortes en archivo/línea/ID. La tabla propuesta es necesaria y suficiente; las 54 líneas en TSV quedan bien relegadas. |
| **4** | **Contraste meteorológico** | **Correcto en alcance.** Centrado por estación–período para niveles (Ecuación 3), soporte común estricto de las seis hipótesis, diferencias horarias solo con extremos separados exactamente 1 h, referencias ERA5 (celda + bilineal) y DINAC/Meteostat. La interpretación como **coherencia, no certificación**, es la correcta y debe sostenerse (L1). La comparabilidad entre referencias es heterogénea (QFF/QNH, resolución horaria) y la propuesta lo declara (§6 l. 169–170). |
| **5** | **Desplazamientos subhorarios** | **Correcto.** Convención de signo: `idx = anchor − SHIFTS` con `shift_sign = −1` en `contrastar_subhora.py` (`sample`), de modo que un `ℓ > 0` compara la referencia en `u` con FIUNA en `u − ℓ` (FIUNA desplazada hacia una hora UTC posterior); coincide con la redacción (l. 68). Agregación: media de 12 marcas con centro en 27,5 min (etiqueta izquierda) y control centrado en −2,5 min; coincide con `aggregates`/`RANGES`. Estabilidad: bloques de 3/7 y 7/14 días, 399 réplicas, re-centrado por réplica; coincide con `bootstrap`. **Justificación de no corregir**: los óptimos son inestables entre referencias/variables/condiciones; la rejilla de 5 min es resolución de búsqueda, no precisión. Decisión correcta (L2). |
| **6** | **Reconstrucción por dos anclas** | **Correcto.** Compatibilidad (`left == right`), sucesión interna a 5 min (`left.diff() == STEP`), ausencia de colisiones externas y mutuas (`occupied`, `all_proposals` únicos), en `apply_runs`. Los indeterminados conservan orden, marca candidata y ambas propuestas con UTC nula (D09–D10). La figura metodológica de dos anclas es pertinente y conecta Ecuación (4) con el procedimiento. |
| **7** | **Pertinencia y suficiencia de citas** | **Correcto y suficiente.** `recalde2026eadatos` (5 min, §7.3 p. 8; estructura Tablas 1–2 pp. 5–6) verificada en el corpus; Brockwell–Davis (2016) §2.1 pp. 41–42 teorema 2.1.1 y Shumway–Stoffer ya consolidados en el capítulo 2. No se requieren citas nuevas para métricas ni procedimientos propios. Precision P3 (paso 1) y S2 (localizador Shumway). |
| **8** | **Consecuencias para experimentos predictivos** | **Adecuado, con precisiones.** (i) La reconstrucción de hora entera es **causal** (sin fuga); (ii) la asignación por dos anclas es **retrospectiva** (usa el ancla posterior) — P5; (iii) disponibilidad reducida en Cerrito (2.247 filas sin UTC; sin meteorología) — L4; (iv) incertidumbre subhoraria residual que se propaga al emparejar con campos de pronóstico; (v) ERA5/Meteostat son retrospectivos y solo sirven al contraste — L5. Ver §7 para la redacción sugerida. |

---

## 5. Evaluación crítica de las aprobaciones preliminares del investigador

| Decisión preliminar | Valoración independiente |
|---|---|
| Simplificar la descripción informática de la ingestión | **Aprobada.** Correcta siempre que la prosa conserve archivo, línea, bytes, huella y exclusión de las 72 líneas vacías; el detalle completo queda en el expediente. Sin riesgo científico. |
| Conservar las cuatro ecuaciones y la tabla de cortes | **Aprobada.** Verificadas (§3); son el núcleo reproducible y no deben suprimirse. |
| Interpretar el contraste meteorológico como coherencia, no certificación del reloj | **Aprobada, y es la única interpretación que la evidencia admite** (L1). Correcta y más rigurosa que cualquier lectura causal. |
| Conservar la incertidumbre subhoraria | **Aprobada.** La evidencia de inestabilidad entre referencias/variables la hace obligada; no aplicar corrección continua sin nueva evidencia es correcto (L2). |
| Mantener la figura metodológica de las dos anclas | **Aprobada.** Conecta Ecuación (4) con el procedimiento y permite mostrar un caso reconstruible (M030) y otro indeterminado (M005). Recuperar solo los paneles temporales es adecuado. |
| Reservar detalles operativos al expediente y resultados cuantitativos a Resultados | **Aprobada.** Coherente con la estructura del capítulo 4 (4.3.2 para el producto). Vigilar solo que las precisiones P5/P6 y las limitaciones L4/L5 se reflejen en §7 antes de cerrar. |

Ninguna aprobación preliminar contradice la evidencia; no se detecta complacencia metodológica en las decisiones propuestas.

---

## 6. Cuestiones que requieren información adicional (fuera del corpus verificado)

1. **Localizador exacto de `Recalde2026.pdf` §7.4 para el «intermedio publicado»** (P3): confirmar si es el «paso 1» u otro, al recuperar el PDF en una etapa autorizada. No bloquea la redacción.
2. **Bitácoras de sincronización/recepción** (ya declaradas pendientes en §7, pregunta 3): su ausencia es la razón de fondo de L2/L6 y no puede subsanarse desde el corpus actual.
3. **Referencia Meteostat 2021 (banderas y una segunda referencia absoluta de temperatura/presión)** (§7, pregunta 3): pendiente; condiciona la solidez de la revisión subhoraria en 2021, no la redacción del método.

---

## 7. Cierre

La propuesta puede incorporarse al manuscrito tras atender las precisiones P1–P6 (en especial P1 y P5). No se requiere repetir experimentos, reabrir §4.2.1 ni iniciar §4.3.2. Se recomienda, antes de cerrar, ajustar en §2 la distinción «sexta hipótesis vs Ecuación (2)», declarar explícitamente el carácter retrospectivo de la Ecuación (4) para usos predictivos, y atribuir la recomputación independiente al validador Antigravity.

No se modificó la propuesta original ni el manuscrito; no se realizaron commits ni pushes; no se inició §4.3.2.

*Dictamen detenido para discusión con el investigador.*
