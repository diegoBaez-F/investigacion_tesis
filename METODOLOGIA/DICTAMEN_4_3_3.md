# Dictamen científico, matemático y documental independiente — Propuesta de §4.3.3 (Estabilidad instrumental y representatividad de los registros)

**19 de diciembre de 2026 · Para discusión con el investigador.**

**Objeto evaluado:** `METODOLOGIA/PROPUESTA_4_3_3.md` (sin modificaciones; no se alteró la propuesta ni el manuscrito).

**Base comprobada:** `tesis_maestria` en `15a5dd4`, con §§4.3.1–4.3.2 y las ecuaciones (4.1)–(4.7) incorporadas en `capitulos/03_metodologia.tex`.

**Fuentes cotejadas (modo lectura, sin reejecutar experimentos):** `COBERTURA_RAW` (`analizar_cobertura.py`, tablas), `ESTABILIDAD_INSTRUMENTAL_RAW` (`analizar_estabilidad.py`, `verificar_estabilidad.py`, `foco_estacion3.py`, `ANTECEDENTES_INSTRUMENTALES.md`, tablas), `TRANSICIONES_GRANULOMETRICAS_RAW` (`analizar_transiciones.py`, `contrastar_ventanas.py`, `ventanas.tsv`, tablas), `PROCESAMIENTO_FINAL` (`README.md`, `VERIFICACION.txt`, `granulometria_anual.tsv`), `VALORES_AMBIGUOS_PM10/REGISTROS_AMBIGUOS.tsv`, `referencias.bib` del manuscrito y los ejemplares locales de Recalde et al. (2026) y Crilley et al. (2018) para los localizadores.

**Restricciones respetadas:** no se modificó la propuesta ni el manuscrito; no se realizaron commits ni pushes; no se inició §4.3.4; no se recalcularon diagnósticos ni se releyeron los CSV crudos. Los totales de este dictamen se obtuvieron sumando columnas de las tablas archivadas.

---

## 1. Valoración general

La propuesta es **fiel, con una excepción puntual, a los procedimientos archivados**. Las ecuaciones (4.8)–(4.10) reproducen las fórmulas efectivamente programadas, los criterios descriptivos (144 marcas, 30 pares o tripletas, 4 días, ventanas de 7 y 14 días, control del 95 %, estratos ≤80 % / >80 %) coinciden con los umbrales de los scripts, y las cifras reservadas en la Sección 4 coinciden con las tablas y los README.

Hay **un error documental comprobado**: la prosa atribuye al diagnóstico de humedad la comparación de «las tres fracciones», pero el procedimiento ejecutado y la tabla `estratos_hr.tsv` sólo contienen PM₂,₅ y el cociente PM₂,₅/PM₁₀. La corrección es de una frase y no afecta a ninguna otra parte.

El resto son precisiones de notación y deslinde, limitaciones que la propuesta ya reconoce, y sugerencias editoriales.

---

## 2. Clasificación de hallazgos

### A. Errores científicos o matemáticos comprobados

**Matemáticos: ninguno.** Las tres ecuaciones son correctas y corresponden al código (Sección 4).

**Documental: uno.**

- **E1 · Estratos de humedad: «las tres fracciones» (§2, párrafo de humedad).** La redacción dice que «se compararon las distribuciones mensuales de las tres fracciones en los estratos de humedad relativa». La función `humidity` (`analizar_estabilidad.py`, ll. 136–145) calcula sólo `('PM25','PM25_PM10')`, y `estratos_hr.tsv` tiene 2.124 filas, todas con esas dos variables (1.062 cada una). La figura `04_contexto_humedad.pdf` se titula «PM₂,₅ crudo · medianas por estrato de humedad». No existe en el expediente un estrato de PM₁ o PM₁₀ por HR.
  **Corrección:** «se compararon las distribuciones mensuales de PM₂,₅ y del cociente PM₂,₅/PM₁₀ en los estratos…». Si el investigador desea las tres fracciones, se trata de un cálculo nuevo, pendiente de recuperación de capacidades, no de una redacción.

### B. Precisiones necesarias

1. **P1 · Enlace entre $x_{i,d}$ y $\mathbf v_i$ (nota de §3).** La nota afirma que $x_{i,d}$ «representa las lecturas de partículas contenidas en el vector de valores $\mathbf v_i$ de §4.3.2». Es inexacto por dos motivos: (i) $\mathbf v_i$ contiene los 94 valores de PM₁₀ ya normalizados, que no entraron en estos diagnósticos (para ellos $x_{i,10}$ no está definido); (ii) $\mathbf v_i$ se indexa con $j=1,\dots,7$ y no por diámetro. La prosa del manuscrito («Sea $x_{i,d}$ la concentración… en el registro $i$») es correcta; sólo debe corregirse la nota.
2. **P2 · Ambigüedad frente a $x_i$ de la Ecuación (4.3) y a $d_i$ de la (4.1).** El manuscrito ya usa $x_i$ para la lectura FIUNA de temperatura o presión (Ec. 4.3) y $d_i$ para la discrepancia temporal en minutos (Ec. 4.1). La propuesta reutiliza $x$ como base y $d$ como índice de fracción, además del par $(d_l,d_u)$. Tipográficamente son distinguibles por el doble subíndice, pero conviene una frase que declare que $x_{i,d}$ y $d$ no se refieren a los objetos de (4.1) y (4.3). Alternativa: renombrar a $c_{i,d}$.
3. **P3 · Deslinde de la comparación entre estaciones.** El uso de las estaciones 1, 5, 7, 8, 9 y 10 como referencia contextual forma parte del diagnóstico archivado y pertenece a §4.3.3. Como la estructura aprobada asigna a §4.3.4 la «coherencia espacial», conviene una cláusula que indique que esta comparación sólo contextualiza el cambio de cada estación y no constituye el contraste entre registros de §4.3.4.
4. **P4 · Reserva sobre los denominadores.** La propuesta advierte que no deben trasladarse las cifras de los crudos al producto propio. Los totales archivados lo confirman: la suma de $N_{\mathrm{esp}}$ por archivo es 3.090.258, frente a 3.090.138 posiciones de la retícula D, y las marcas únicas crudas son 2.896.675, frente a 2.897.064 observaciones asignadas. Conviene retener ambos pares de cifras junto a la advertencia para cuando se redacten los Resultados.

### C. Limitaciones metodológicas reales (ya reconocidas en la propuesta; conservar)

1. **L1 · Evaluación indirecta.** Sin colocación contemporánea con referencia ni bitácoras por instrumento, los diagnósticos caracterizan lecturas y cadena de adquisición; no determinan error metrológico, deriva ni su signo.
2. **L2 · Población previa a la reconstrucción y a la normalización.** Los diagnósticos usan marcas escritas y excluyen los 94 textos ambiguos de PM₁₀. La cronología del repositorio lo confirma: los tres expedientes de diagnóstico se incorporaron el 6 de diciembre de 2026; la reconstrucción temporal y el expediente de PM₁₀ ambiguo, el 8. No son intercambiables con el producto v1.
3. **L3 · Anclas por inspección.** Los diez puntos se fijaron tras revisar la cronología; no estiman un punto de cambio con incertidumbre.
4. **L4 · Umbrales descriptivos.** 144 marcas, 30 pares o tripletas, 4 días, 50 % / 90 %, 10 % / 25 % / 50 % y el control del 95 % son convenciones para localizar períodos y resúmenes de sensibilidad. No son criterios de admisión ni de aceptación metrológica.
5. **L5 · Cola relativa.** El P99,9 es relativo a la propia distribución de cada estación y fracción; no establece plausibilidad física.
6. **L6 · Humedad.** El contraste por estratos es observacional, abarca PM₂,₅ y un cociente, y Cerrito carece de HR cruda.
7. **L7 · Producto externo.** La corrección publicada se apoya en HR y temperatura suplementarias para Cerrito desde un punto a unos 290 km, con reconstrucción independiente sólo parcial. Afecta a la interpretación de las columnas corregidas, no a las lecturas originales.

### D. Sugerencias editoriales opcionales

1. **S1 · Entorno de ecuación.** La propuesta usa `$$…\tag{4.8}$$` con numeración fija. Las secciones anteriores usan `\begin{equation}` con `\label{eq:…}`. Conviene mantener ese formato para que la numeración sea automática y las ecuaciones puedan cruzarse.
2. **S2 · Coma decimal en subíndices.** La nota de §3 dispone coma decimal en español, pero (4.9) y (4.10) escriben `2.5`. Escribir `2{,}5`.
3. **S3 · Citas.** «Crilley et al., 2018» y «Recalde et al. (2026)» deben convertirse en `\cite` o `\textcite`. Ambas claves existen en `referencias.bib` (`crilley2018eaopc`, `recalde2026eadatos`).
4. **S4 · Pruebas de redondeo y franjas.** La tabla de la Sección 4 no indica que se aplicaron sólo a las ventanas de 14 días (`contrastar_ventanas.py`, l. 121). Añadirlo evita atribuirlas también a las de 7 días.
5. **S5 · Otras letras reutilizadas.** $k$ (posiciones de una secuencia) coincide con $k_i$ de la Ec. (4.2); $\Delta_{i,\cdot}$ con $\Delta r$, $\Delta I$ de la Tabla 4.2; $C_{\mathrm{reg}}$, $C_{\mathrm{num}}$ con el componente C y $N_C$ de la Ec. (4.7). Son distinguibles por los subíndices; sólo se señala por si el investigador prefiere evitarlas.

---

## 3. Continuidad notacional y conceptual con §§4.3.1–4.3.2 (punto 1)

**Conforme, con las precisiones P1 y P2.**

- Se conservan $i$, $\delta=5\,\mathrm{min}$, $s(i)$ y la distinción entre marca escrita, candidata y asignada. La numeración (4.8)–(4.10) sigue correctamente a (4.7).
- La propuesta declara que los diagnósticos usan las marcas tal como se exportaron, y remite el producto intermedio a «la sección anterior». Es coherente con el cierre de §4.3.2, que reservaba «las relaciones entre fracciones granulométricas, cuya evaluación corresponde a las unidades siguientes».
- El índice $i$ de §4.3.3 recorre los registros fechados de cada estación, no las filas físicas globales de §§4.3.1–4.3.2. Es aceptable, pero justifica la frase de P2.

---

## 4. Correspondencia de las ecuaciones y los criterios con los scripts (punto 2)

### Ecuación (4.8) — `analizar_cobertura.py`, `coverage()` (ll. 151–159)

| Elemento | Implementación | Veredicto |
|---|---|---|
| $N_{\mathrm{esp}}$ | posiciones de 5 min desde la primera marca de retícula hasta la última de cada archivo (ll. 182–186); para el mes, intersección con el calendario (ll. 249–255) | **Correcta** |
| $N_{\mathrm{reg}}$ | posiciones con al menos una marca fechada (`state > ABSENT`) | **Correcta** |
| $N_{\mathrm{num}}$ | posiciones con al menos un PM₂,₅ numérico finito (`state == HAS_PM`) | **Correcta** |
| $C_{\mathrm{reg}}$, $C_{\mathrm{num}}$ | `cobertura_temporal_pct`, `cobertura_pm25_numerico_pct` | **Correcta** |
| Hueco de $k$ posiciones = $k\delta$ minutos | `duracion_nominal_min = n*STEP` (l. 218) | **Correcta** |

Ninguna marca queda fuera de la retícula en los 32 archivos (`marcas_unicas_fuera_reticula = 0`), por lo que «entre la primera y la última marca» es exacto. Las coberturas quedan vacías cuando $N_{\mathrm{esp}}=0$ (42 meses sin archivo), como indica la propuesta.

### Ecuación (4.9) — `analizar_transiciones.py`, `PAIRS`, `pair_counts()` (ll. 71–99)

$\Delta_{i,2.5}=$ `PM25 − PM1` y $\Delta_{i,10}=$ `PM10 − PM25`, en enteros de milésimas de µg/m³ (`parse_milli`, ll. 26–29). Coincide con la precisión de los registros. **Correcta.**

### Ecuación (4.10) — `pair_counts()`

Numerador `iguales_positivas` ($a=b$, ambos $>0$); denominador `ambas_positivas`; resultado `iguales_pct_entre_positivas`. Coincide con $f_{d_l,d_u}\times 100$. El denominador cero deja la tasa indefinida (`rate`, l. 22). **Correcta.**

### Criterios descriptivos

| Criterio de la propuesta | Valor en el script | Veredicto |
|---|---|---|
| 144 marcas registradas por día | `marcas_presentes >= 144` (`contrastar_ventanas.py`, l. 27) | **Coincide** |
| 30 pares positivos o tripletas completas | `g[n] >= 30`, con `n` según el indicador (l. 27) | **Coincide** |
| Al menos 4 días consecutivos | `b - a >= 4` (l. 32) | **Coincide** |
| Igualdad positiva al 50 % o 90 % | `METRICS`, umbrales `(50, 90)` para D25 y D10 (ll. 17–18) | **Coincide** |
| Tripletas en cero al 10 %, 25 % o 50 % | `(10, 25, 50)` (l. 19) | **Coincide** |
| Ventanas de 7 y 14 días a ambos lados | `[a−L, a)`, `[a, a+L)`, `L = 7, 14` (`contiguous_window`, ll. 48–52) | **Coincide** |
| Control mensual con cobertura ≥ 95 % | `mes_completo` y coberturas de ambos meses (`analizar_estabilidad.py`, l. 263; README) | **Coincide** |
| Estratos HR ≤80 %, >80 %, ausente | `humidity`, ll. 138–139 | **Coincide** |
| Comparadores 1, 5, 7, 8, 9 y 10; banda con ≥3 y 144 marcas | `OTHERS`, `reference_band` (ll. 14, 41–45) | **Coincide** |
| Franjas de concentración y redondeo a 0,01 y 0,1 | `BIN_ENDS`, `resolution` (ll. 15–16, 66–95) | **Coincide** |

Los criterios se aplicaron tal como se describe: `rachas_diarias.tsv` contiene 73 rachas, todas de 4 días o más, en las estaciones 2, 3, 4, 6 y 11, con mínimo de 30 en el denominador.

---

## 5. Fidelidad temporal y poblacional (punto 3)

**Conforme.** La propuesta distingue con claridad dos poblaciones y no las mezcla:

- **Diagnósticos:** marcas escritas, sin huso; filas fechadas como unidades, con las repeticiones conservadas; campos numéricos interpretables. Los 94 textos ambiguos de PM₁₀ y la tripleta `N/A` quedaron fuera de los cálculos que los requerían (`VERIFICACION.txt`: 95 campos PM₁₀ no numéricos).
- **Producto v1:** marcas asignadas, PM₁₀ normalizado, sin filtrado físico.

La afirmación de que los diagnósticos preceden a la reconstrucción y a la normalización es correcta según el historial del repositorio (L2).

Una precisión de alcance para Resultados: los umbrales P99,9 y las colas de PM₁₀ se estimaron sin los 94 registros ambiguos. El máximo, en cambio, no cambiaría al normalizar, porque el mayor candidato archivado es 3.795,76 µg/m³, por debajo de 7.349,199. Esta comprobación se hizo sobre `REGISTROS_AMBIGUOS.tsv`, no sobre el producto.

---

## 6. Verificación de los resultados reservados (punto 4)

| Afirmación de la Sección 4 | Valor recomputado a partir de tablas | Fuente | Veredicto |
|---|---|---|---|
| Cobertura 2019 | 99,6607 % | `estacion_anio.tsv` | **Coincide** |
| Cobertura 2020 | 83,6182 % | ídem | **Coincide** |
| Cobertura 2021 | 99,9127 % | ídem | **Coincide** |
| 2019 con diez archivos parciales | 10 archivos, desde el 1 o 17 de abril y el 13 de abril | ídem | **Coincide** |
| Tripletas comparables | 2.900.836 | `orden_mensual.tsv`, `anual.tsv` | **Coincide** |
| Tripletas que respetan el orden | 2.900.836; 0 inversiones en los tres pares | ídem | **Coincide** |
| Máximo de PM₁₀ | 7.349,199 µg/m³, Estacion4, 18/06/2019 03:35, HR 97,4 % | `extremos_por_estacion.tsv` | **Coincide** |
| Textos ambiguos excluidos | 94 | `campos_pm_no_numericos.tsv` | **Coincide** |
| Valores negativos | 0 en las tres fracciones | `concentraciones_mensuales.tsv` | **Coincide** |
| Estaciones con transiciones | 2, 3, 4, 6 y 11; diez anclas | `ventanas.tsv`, `rachas_diarias.tsv` | **Coincide** |
| Igualdades positivas (fina / gruesa) | 97.643 / 250.070 | `anual.tsv` | **Coincide** |
| Tripletas en cero | 34.689 | ídem | **Coincide** |
| Contraste por HR: 228 / 81 / 11 de 320 | 228 mayores, 81 menores, 11 iguales; diferencia mediana +0,6405 | `estratos_hr.tsv` | **Coincide** |
| Inversiones PM₂,₅–PM₁₀ tras interpolar | 7 (se conservan tras corregir) | `granulometria_anual.tsv` | **Coincide** |
| PM₁ original > PM₂,₅ corregido | 898.076 | ídem | **Coincide** |
| Factor ejecutado / descrito | $P\exp[-0{,}25(r-40)]$ / $P/[1+0{,}014(r-40)]$ | `PROCESAMIENTO_FINAL/README.md` | **Coincide** |
| Distancia del punto meteorológico externo | ≈290 km; reconstrucción parcial | ídem | **Coincide** |

Las igualdades y tripletas del expediente de transiciones son coherentes con §4.3.2: 2.900.836 tripletas = 2.900.931 filas fechadas − 94 − 1.

---

## 7. Bibliografía y extrapolaciones metrológicas (punto 5)

**Pertinente y suficiente.** Las dos claves existen en `referencias.bib`. Los localizadores cotejados en los ejemplares locales son correctos:

| Localizador propuesto | Cotejo en el PDF |
|---|---|
| Crilley et al., §3.3, pp. 715–717 / PDF 7–9 | §3.3 comienza en PDF 7; ec. (4) en PDF 8; ec. (5) en PDF 9 |
| Crilley et al., Fig. 9 y discusión, pp. 717–719 / PDF 9–11 | Fig. 9 en PDF 10, con su discusión |
| Recalde et al., Tabla 1, p. 5 | Ya verificado en el expediente de procesamiento intermedio |
| Recalde et al., §§7.1–7.3, pp. 7–8 | §7.1 y §7.2 en PDF 7; §7.3 en PDF 8 |
| Recalde et al., §7.4, p. 9 | El encabezado de §7.4 aparece al pie de la p. 8; el umbral del 80 % y la fórmula están en la p. 9 |
| Recalde et al., Limitations, p. 15 | Calibración de fábrica, validación previa, precisión variable y falta de certificación del INTN |

**Extrapolaciones:** no se detectan. La prosa atribuye a Crilley sólo la posibilidad de que la humedad modifique la respuesta del contador, adopta el 80 % como umbral descriptivo ajeno, y evita coeficientes, diagnósticos de deriva y resolución mínima resoluble. La propuesta excluye correctamente la cita de Hojaiji et al. (2017) y la nota AAN 003, y no atribuye la calibración remota de AMARU a los CSV.

---

## 8. Separación entre unidades (punto 6)

**Correcta.**

- **§4.3.3:** cobertura, distribuciones, extremos, ceros, orden, transiciones, humedad y examen separado del producto publicado. La prosa no contiene cifras empíricas; todas quedan en la Sección 4, reservadas a Resultados.
- **§4.3.4:** no se inicia. El contraste FIUNA–MADES queda fuera. Sólo requiere la cláusula de P3.
- **§4.3.5:** no se anticipate reglas horarias. La propuesta declara que los resúmenes horarios de las ventanas fueron exploratorios y que los criterios diarios no son admisibilidad horaria.
- **Resultados:** figuras y cifras quedan reservadas; la propuesta pide distinguir los resultados por marca escrita de los futuros por marca asignada.

---

## 9. Cierre

La propuesta puede incorporarse tras corregir **E1** (estratos de humedad: PM₂,₅ y cociente, no tres fracciones) y atender **P1–P2** (nota sobre $\mathbf v_i$ y aclaración de $x_{i,d}$ frente a $x_i$ y $d_i$). P3 y P4 son una cláusula y una anotación respectivamente. Las sugerencias S1–S5 quedan a criterio del investigador.

No se modificó la propuesta original ni el manuscrito; no se realizaron commits ni pushes; no se inició §4.3.4.

*Dictamen detenido para discusión con el investigador.*
