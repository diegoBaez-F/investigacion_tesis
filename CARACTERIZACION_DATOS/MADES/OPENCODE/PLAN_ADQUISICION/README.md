# Plan de culminación de la adquisición MADES

**Corte:** 9 de diciembre de 2026.
**Estado:** plan preparado y validado en seco. **No se ha ejecutado ninguna descarga.**
**Base:** inventario consolidado de `CARACTERIZACION_DATOS/MADES/OPENCODE/` y catálogo archivado de `ADQUISICION_DATOS/MADES/CODEX/RECONOCIMIENTO_API/`.

**Etiquetas:** **[V]** verificado en este plan; **[D]** recuperado del catálogo/visor archivado; **[I]** estimación o supuesto explícito.

---

## 1. Resultado en una tabla

| Concepto | Valor |
|---|---:|
| Pares del catálogo | 263 |
| Pares con datos locales | 160 |
| Pares con adquisición pendiente | **257** |
| Pares del catálogo sin ningún pendiente | 6 |
| Tareas mensuales pendientes | **3.397** |
| Filas estimadas | **18.287.224** |
| Páginas/solicitudes estimadas | **184.422** |
| Parquet estimado | ≈322 MiB |
| Páginas HTTP estimadas | ≈148 MiB |
| Tamaño aparente | ≈472 MiB |
| Uso de disco estimado | ≈1,0 GiB |
| Duración estimada (ritmo observado) | **≈8,4 días** |

> La estimación de duración usa el ritmo real de la adquisición controlada: 41.555 páginas en 45,5 h ≈ **15,2 páginas/min**. No es una promesa: depende de la latencia de la API y de los límites de frecuencia.

---

## 2. Método

1. **Catálogo archivado.** Se usó `parametros_actuales_por_estacion.tsv` (263 pares, con `inicio` y `fin`) y `disponibilidad_visor.tsv` (rangos y conteos públicos).
2. **Cobertura local.** Se cruzaron los 194 Parquet anuales, los 6 Parquet mensuales de PM10 y las 1.295 tareas controladas verificadas.
3. **Periodo pendiente.** Para cada par se calculó el rango de catálogo menos la cobertura local:
   - pares nunca adquiridos: periodo completo del catálogo;
   - pares ya cubiertos: cola posterior al último dato local y, cuando corresponde, cabeza anterior al primer dato local;
   - se excluyeron los solapamientos ya verificados de diciembre de 2025 y el duplicado del 2026-10-15.
4. **Generación del plan.** Se ejecutó el subcomando `plan` de `mades_download.py` por estación, con granularidad mensual, y se intersectaron las ventanas con los periodos pendientes.
5. **Recorte de fronteras.** Las tareas de borde se reetiquetaron con la convención canónica de la herramienta (`YYYY_MM_DD_DD`) y se les asignó su `task_dir` correspondiente.
6. **Validación.** `download --dry-run` reconoce las 3.397 tareas; ninguna se solapa con cobertura local; no hay `task_id` duplicados ni `state.json` previos en sus directorios. **[V]**

### 2.1 Decisiones de periodo

- **Centinela 2004-12-31.** El catálogo declara ese inicio para muchos pares de las estaciones 2–7, pero corresponde a una o pocas filas aisladas. La serie regular empieza en **2023-11-23**. El plan masivo arranca allí y no en 2004. Un `2004-12` aislado solo tendría sentido como sonda exploratoria. **[V]/[I]**
- **Fin efectivo.** Se usó el `fin` del catálogo como objetivo. Cuando el visor publica conteo, su `fin_publico` se conservó como **cota inferior confirmada**: los meses entre ese fin y el fin de catálogo pueden devolver vacío, pero se incluyen para no dejar fuera datos que la API sí tenga. **[D]**
- **Colas de cierre.** Para las estaciones 1, 8, 9 y 10, que ya están al día hasta el 5 de diciembre de 2026, se incluyó la cola de 1–2 días hasta el fin de catálogo. **[V]**
- **Estación 4.** No está en el catálogo actual y su detalle devuelve 404. Tiene 11 pares históricos hasta el 2025-12-26, pero **no se incluyó** en el plan porque no tiene periodo de catálogo vigente. Requiere una decisión aparte. **[V]/[D]**

---

## 3. Pendientes por estación

| Estación | Pares | Tareas | Filas est. | Páginas | Periodo pendiente | Olas |
|---:|---:|---:|---:|---:|---|---|
| 1 | 18 | 22 | 2.155 | 37 | 2025-09-02 → 2026-12-06 | P1 |
| 2 | 43 | 1.073 | 6.238.795 | 62.836 | 2023-11-23 → 2026-12-06 | P1+P2+P3 |
| 3 | 34 | 702 | 3.745.229 | 37.774 | 2023-11-30 → 2026-12-06 | P1+P2+P3 |
| 5 | 29 | 507 | 2.765.357 | 27.897 | 2023-12-19 → 2026-12-06 | P1+P2+P3 |
| 6 | 29 | 511 | 2.761.192 | 27.855 | 2023-12-19 → 2026-12-06 | P1+P2+P3 |
| 7 | 29 | 507 | 2.758.279 | 27.823 | 2023-12-19 → 2026-12-06 | P1+P2+P3 |
| 8 | 24 | 24 | 5.668 | 66 | 2026-12-06 → 2026-12-07 | P1 |
| 9 | 23 | 23 | 3.362 | 48 | 2026-12-06 | P1 |
| 10 | 28 | 28 | 7.187 | 86 | 2026-12-06 → 2026-12-07 | P1 |
| **Total** | **257** | **3.397** | **18.287.224** | **184.422** | | |

### 3.1 Qué falta en cada estación

| Estación | Contenido pendiente |
|---|---|
| **1** | Hueco de `aqi` del 2025-09-02 al 2025-12-21 y cola de un día (2026-12-06) en 18 pares. Los otros 5 pares ya están completos. |
| **2** | 33 pares nunca adquiridos (gases, CO₂, CH₄, NH₃, ruido, luz, interiores, PM1/PM100, derivados), con fin de catálogo entre 2026-05-29 y 2026-12-06; y 10 pares con 2026 pendiente: crudos y meteorología hasta 2026-09-15, presión hasta 2026-05-29. PM10 tiene dos huecos: 2023-11-23→2024-11-30 y 2025-01-01→2026-09-15. |
| **3** | 24 pares nunca adquiridos y 10 pares con todo 2026 pendiente hasta el 2026-12-06. PM10 con huecos 2023-11-30→2024-11-30 y 2025-01-01→2026-12-06. |
| **5, 6 y 7** | 19 pares nunca adquiridos por estación, incluidos los derivados que declaran diciembre de 2026 aunque el visor solo confirma hasta marzo; y 10 pares con 2026 pendiente hasta el 2026-03-06 en crudos. PM10 con huecos desde 2023-12-19 hasta 2024-11-30 y desde 2025-01-01 hasta 2026-03-06. `uv_index` termina antes (2025-11-13 en la 5; 2026-03-06 en la 6; 2025-11-27 en la 7). |
| **8, 9 y 10** | Solo la cola de cierre del 2026-12-06 (y 12-07 en 8 y 10). No hay huecos anteriores. |

### 3.2 Pares sin pendiente

Seis pares ya están completos: `(1, barometic_pressure)`, `(1, rainfall)`, `(1, relative_humidity)`, `(1, temperature)`, `(1, uv_index)` y `(9, aqi_epa)`. **[V]**

---

## 4. Plan por olas

Las olas separan lo confirmado de lo exploratorio para poder parar o corregir sin repetir trabajo.

| Ola | Criterio | Pares | Tareas | Filas est. | Páginas | Tamaño aparente | Disco est. | Duración est. |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **P1** | Completar series ya existentes: colas 2026, hueco de `aqi`, PM10 faltante y colas de cierre | 143 | 515 | 2.636.601 | 26.654 | ≈68 MiB | ≈153 MiB | ≈1,2 días |
| **P2** | Pares nunca adquiridos **con conteo público** en el visor | 62 | 1.384 | 4.996.192 | 50.809 | ≈129 MiB | ≈292 MiB | ≈2,3 días |
| **P3** | Pares nunca adquiridos **sin conteo público** (exploratorio) | 52 | 1.498 | 10.654.430 | 106.959 | ≈275 MiB | ≈611 MiB | ≈4,9 días* |
| **Total** | | **257** | **3.397** | **18.287.224** | **184.422** | **≈472 MiB** | **≈1,0 GiB** | **≈8,4 días** |

\* P3 es una **cota superior** basada en cadencia de 5 minutos. Al no tener conteo público, el volumen real puede ser menor. Por eso se separa una sonda.

- **P1 + P2:** 1.899 tareas, 7.632.793 filas, 77.463 páginas, ≈3,5 días. Es la parte con evidencia fuerte.
- **P3 sonda:** 52 tareas (un mes por par), 130.478 filas, 1.324 páginas, ≈1,5 h. Permite comprobar si el par tiene datos antes de descargar 2–3 años.
- **P3 bulk:** 1.446 tareas, 10.523.952 filas, 105.635 páginas. Se ejecuta solo después de revisar la sonda.

### 4.1 Composición por familia

| Familia | Tareas | Filas est. | Páginas |
|---|---:|---:|---:|
| Gases | 851 | 5.877.630 | 59.215 |
| Material particulado | 536 | 3.360.492 | 33.884 |
| Meteorología | 500 | 3.188.802 | 32.069 |
| Ruido | 409 | 2.895.739 | 29.071 |
| Interiores/telemetría | 356 | 2.505.991 | 25.160 |
| Promedios (1 h/8 h/24 h) | 288 | 158.943 | 1.752 |
| Índices AQI | 211 | 126.597 | 1.379 |

La mayor parte del volumen exploratorio está en gases, PM, meteorología, ruido e interiores de las estaciones 2–7. **[I]**

---

## 5. Archivos del plan

| Archivo | Contenido |
|---|---|
| `plan_pendiente.json` | Plan completo: 3.397 tareas |
| `plan_pendiente_p1.json` | Ola P1: 515 tareas |
| `plan_pendiente_p2.json` | Ola P2: 1.384 tareas |
| `plan_pendiente_p3.json` | Ola P3 completa: 1.498 tareas |
| `plan_pendiente_p3_sonda.json` | 52 sondas, una por par exploratorio |
| `plan_pendiente_p3_bulk.json` | 1.446 tareas restantes de P3 (sin las sondas) |
| `pendientes_por_par.tsv` | Detalle de los 257 pares: periodo, tipo, ola, confianza, tareas, filas, páginas, rango de catálogo y de visor |
| `resumen_por_estacion.tsv` | Resumen de las 9 estaciones |

Cada tarea del JSON respeta el formato de `mades_download.py`: `task_id`, `station_id`, `parameter`, `date_from`, `date_to`, `window_label`, `task_dir`, `local_status`, `recommended_action`, `historical_matches` y `detail`, más campos de estimación (`wave`, `confidence`, `rows_est`, `pages_est`). **[V]**

> La columna `filas_est` de `pendientes_por_par.tsv` está redondeada por par; su suma puede diferir en unas pocas filas del total exacto del JSON (18.287.224).

---

## 6. Cómo se ejecutaría (no ejecutado)

```bash
export MADES_API_KEY="..."
PY=/home/dbaez/env/miniconda3/envs/env_asu/bin/python
CLI=/home/dbaez/investigacion_tesis/ADQUISICION_DATOS/MADES/ANTIGRAVITY/HYDROGEN/mades_download.py
PLAN=/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/MADES/OPENCODE/PLAN_ADQUISICION

# 1. Verificación en seco
$PY $CLI download --plan-file $PLAN/plan_pendiente_p1.json --dry-run

# 2. Ola P1
$PY $CLI download --plan-file $PLAN/plan_pendiente_p1.json

# 3. Estado e integridad
$PY $CLI status --include-historical
$PY $CLI verify

# 4. Ola P2
$PY $CLI download --plan-file $PLAN/plan_pendiente_p2.json

# 5. Sonda P3 y revisión
$PY $CLI download --plan-file $PLAN/plan_pendiente_p3_sonda.json
# comparar filas obtenidas contra rows_est; si el par está vacío, no ejecutar su bulk

# 6. P3 bulk
$PY $CLI download --plan-file $PLAN/plan_pendiente_p3_bulk.json
```

**Reglas de seguridad:**

- No usar `--force`: re-descargaría tareas ya completadas.
- No usar `--include-covered` ni `--include-partial` con estos planes: las tareas ya están recortadas a lo pendiente.
- Si se interrumpe, volver a lanzar el mismo plan o usar `resume`; las tareas completadas se omiten por su `state.json`.
- El plan P3 bulk es estático. Si una sonda revela que un par está vacío, conviene quitar sus tareas del bulk antes de ejecutarlo. **[I]**

---

## 7. Validación realizada

| Comprobación | Resultado |
|---|---|
| `download --dry-run` del plan completo | 3.397 tareas reconocidas **[V]** |
| P1 / P2 / P3 / sonda / bulk | 515 / 1.384 / 1.498 / 52 / 1.446 **[V]** |
| Tareas que se solapan con cobertura local | **0** **[V]** |
| `task_id` duplicados | **0** **[V]** |
| Tareas con `state.json` previo | **0** **[V]** |
| Tareas solapadas entre sí | **0** **[V]** |
| Estimación P2 vs conteo público agregado | 4.996.192 vs 4.817.096 (+3,7 %) **[V]/[I]** |

---

## 8. Límites de la estimación

1. **Periodos de catálogo.** Los extremos son instantáneas y no certifican cobertura continua. El plan llega hasta el `fin` del catálogo; el `fin_publico` del visor se conserva como cota inferior confirmada, así que los meses posteriores a ese fin pueden devolver vacío. **[D]**
2. **P3 sin anclaje.** Los 52 pares exploratorios no tienen conteo público. Se estimaron con 5 minutos y 85 % de ocupación; el volumen real puede ser muy inferior. La sonda existe para acotarlo. **[I]**
3. **Densidad.** En pares con visor se usó su densidad media; en pares cubiertos, la densidad local; en el resto, 5 min o 1 h según el tipo. En P2, los derivados con cola de catálogo posterior al visor pueden sobreestimar su volumen, pero el agregado P2 queda solo +3,7 % sobre el conteo público. En P3 no hay anclaje y la variación puede ser mayor. **[I]**
4. **Páginas.** Se estimó 100 filas por página y 840 bytes por página comprimida. La adquisición controlada dio 98,2 filas/página y 840 B/página. **[V]/[I]**
5. **Disco.** El cálculo usa bloques de 4 KiB por página; es la causa de que el disco estimado (~1,0 GiB) duplique el tamaño aparente (~472 MiB). **[V]**
6. **Estación 4.** Excluida por no tener catálogo vigente. Sus 11 pares históricos llegan al 2025-12-26. **[V]**
7. **Calidad.** Este plan no valida unidades, negativos, ceros ni coherencia física; solo planifica la adquisición. **[V]**

---

## 9. Prioridad recomendada

1. **P1** (1,2 días): cierra 2026 en las series que ya existen y completa PM10; es el mayor valor por solicitud.
2. **P2** (2,2 días): incorpora 62 pares nuevos con evidencia pública de volumen.
3. **P3 sonda** (1,5 h): mide los 52 pares sin conteo público.
4. **P3 bulk** (4,9 días como cota superior): solo para los pares que la sonda confirme.

Con P1 + P2 se cubre el **41,7 % de las filas estimadas** (7,63 de 18,29 millones) y el **42,0 % de las páginas** (77.463 de 184.422), en ≈3,5 días. **[V]/[I]**
