# Registro de decisiones aprobadas sobre el producto horario FIUNA (§4.3.5)

21 de diciembre de 2026. Consolida las decisiones operativas aprobadas sobre el producto horario de la red FIUNA a partir de `CARACTERIZACION_DATOS/FIUNA/PRODUCTO_HORARIO_EXPLORATORIO_V1/`, `EVALUACION_AUSENCIAS_2020/` y `METODOLOGIA/PROPUESTA_PERIODO_EXPERIMENTAL_FIUNA.md`, como base firme para el diseño de particiones temporales (§4.8) y la redacción posterior de §4.3.5. No se modifica el manuscrito LaTeX ni se entrenan modelos.

## 1. Decisiones aprobadas

1. **Base estructural y referencia temporal:** el producto horario se construye directamente a partir de `fiuna_intermedio_propio_v1` sobre una retícula horaria UTC `[inicio_utc, fin_utc)` compatible con la ecuación (4.13) de §4.6.1, conservando `cola_utc_2022` de forma explícita y separada del calendario 2019–2021.
2. **Criterio de cobertura horaria:** se adopta el criterio de **al menos seis observaciones válidas por hora ($\ge 6$ lecturas finitas)**, **sin extensión temporal mínima obligatoria**. Se mantienen calculadas las variantes de sensibilidad (`media_observada`, `media_c6`, `media_c9`, `media_c12`) sin imputar ni interpolar horas ausentes.
3. **Preservación íntegra de indicadores de cobertura, procedencia y calidad contextual:**
   - Cobertura por variable y registro: `n`, `mascara_5min`, `primer_min`, `ultimo_min`, `extension_min`, `racha_valida_max`, `racha_ausente_max`, `cubre_6`, `cubre_9`, `cubre_12`, `estado_intervalo` y `n_posiciones_intervalo_v1`.
   - Procedencia y trazabilidad reversible hacia A–E de `fiuna_intermedio_propio_v1`: `uids_slots_5min`, `copias_vinculadas_n`, `compensacion_horaria_*`, `dos_anclas_*`, `pm10_normalizado_*` y `cola_utc_2022`.
   - Descriptores contextuales sin exclusión automática: ceros, negativos, inversiones granulométricas, igualdades positivas finas y gruesas, ceros triples, pares $\text{PM}_{2{,}5}$–HR y pares con $\text{HR}>80\,\%$.
4. **Delimitación del período experimental principal (Estrategia 3 — período común con tratamiento específico justificado):**
   - **Período principal:** **abril de 2019 a diciembre de 2020 (UTC)**, desde el arranque efectivo de cada nodo en abril de 2019 (`Estacion2`–`Estacion11`, 10 estaciones) e incorporando `Estacion1` desde su inicio el `2020-01-01 03:00 UTC` (11 estaciones en 2020). Total en el período principal: **158.983 estaciones-hora válidas (`cubre_6`)** de 161.122 horas en intervalo (**98,67 %**).
   - **Incidencias específicas dentro de 2019–2020:**
     - `Estacion7` y `Estacion10`: los 8 huecos $\ge 24\text{ h}$ de oct–dic 2020 se reflejan naturalmente mediante `cubre_6 = False`, sin imputación.
     - `Estacion4` (compresión de $D_{10}$ desde 19–21 abr 2020) y `Estacion2` (compresión de $D_{10}$ desde 25–26 jun 2020): conservan su $\text{PM}_{2{,}5}$ en el bloque principal con bandera explícita de seguimiento, y requieren evaluación diferenciada o exclusión acotada de $\text{PM}_{10}$ y cocientes granulométricos en experimentos multifracción.
     - `Estacion11` (Cerrito): conservada como nodo rural de fondo para $\text{PM}_{2{,}5}$, documentando la ausencia nativa de T, HR y presión crudas en configuraciones con meteorología local del sensor.
5. **Reserva condicional de 2021:** el año **2021** queda **fuera del período principal** y se reserva como bloque opcional para experimentos complementarios de estabilidad y generalización (diferenciando explícitamente los 6 nodos del Grupo I sin colapso —`Estacion1`, `5`, `7`, `8`, `9`, `10`— de los 4 nodos con deterioro severo/colapso plausible en 2021 —`Estacion2`, `3`, `6`, `11`—), sin comprometer todavía su utilización.

## 2. Decisiones que permanecen abiertas

- Definición definitiva de las particiones temporales de entrenamiento, validación y prueba (objeto de [PROPUESTA_PARTICIONES_TEMPORALES_FIUNA.md](PROPUESTA_PARTICIONES_TEMPORALES_FIUNA.md)).
- Política final sobre extremos, ceros aislados y tratamiento exacto de $\text{PM}_{10}$ en `Estacion2`/`Estacion4` dentro de configuraciones multifracción.
- Redacción formal e incorporación de §4.3.5 en `capitulos/03_metodologia.tex`.
