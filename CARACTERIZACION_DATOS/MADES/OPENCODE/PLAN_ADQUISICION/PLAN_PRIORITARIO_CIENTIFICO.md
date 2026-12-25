# Plan prioritario científico de adquisición MADES

**Corte:** 25 de diciembre de 2026 (`cluster`)  
**Archivo del plan:** `plan_prioritario_cientifico.json` (`506` tareas)  
**Tabla resumen:** `resumen_plan_prioritario.tsv`  
**Preservación:** los planes originales (`plan_pendiente.json`, `plan_pendiente_p1.json`, `plan_pendiente_p2.json`, `plan_pendiente_p3*.json`, `pendientes_por_par.tsv`, `resumen_por_estacion.tsv` y `README.md`) se conservan intactos. No se modificó `mades_download.py` ni se detuvo la adquisición activa.

---

## 1. Estado efectivo en `cluster` al momento del corte

Verificación directa sobre los `state.json` de las `3.397` tareas de `plan_pendiente.json`:

| Ola original | Total | Completadas | En progreso | Pendientes | Observación |
|---|---:|---:|---:|---:|---|
| **P1** | 515 | **515** (100 %) | 0 | 0 | **Terminada** |
| **P2** | 1.384 | 50 | 1 | 1.333 | Proceso activo en `tmux` (`mades_p1`) ejecutando `plan_restante_p2_p3.json` |
| **P3** | 1.498 | 0 | 0 | 1.498 | Sin iniciar |
| **Total** | **3.397** | **565** | **1** | **2.831** | |

---

## 2. Resolución de variables pertinentes, alias y exclusiones

Sobre las **53 variables** del catálogo oficial archivado (`ADQUISICION_DATOS/MADES/CODEX/RECONOCIMIENTO_API/tablas/parametros_actuales_por_estacion.tsv`):

### 2.1. Variables pertinentes incluidas (17 nombres en catálogo)

| Familia científica | Nombres / alias en API MADES | Estaciones en catálogo | Estado al 25/12 | Tareas en plan prioritario |
|---|---|---|---|---:|
| Material particulado | `pm25`, `pm10` | 1, 2, 3, 5, 6, 7, 8, 9, 10 | Completadas (34/34 y 156/156 en P1) | **0** |
| Material particulado | **`pm1`** | 2, 3, 5, 6, 7, 8, 9, 10 | 3/3 completadas en P1 (est. 8–10); 157 pendientes (est. 2, 3, 5, 6, 7) | **157** (P2) |
| Gases criterio | `co`, `no2`, `o3` | 1, 2, 3, 5, 6, 7, 10 | Completadas (32/32 cada una en P1) | **0** |
| Gases criterio | **`no`** | 1, 2, 3, 5, 6, 7 | 1/1 completada en P1 (est. 1); 157 pendientes (est. 2, 3, 5, 6, 7) | **157** (P2) |
| Gases criterio | **`so2`** | 1, 2, 3, 5, 6, 7, 10 | 2/2 completadas en P1 (est. 1, 10); 157 pendientes (est. 2, 3, 5, 6, 7) | **157** (P2) |
| Temperatura | `temperature` | 1, 2, 3, 5, 6, 7, 8, 9, 10 | Completada (33/33 en P1; est. 1 ya completa) | **0** |
| Humedad relativa | `relative_humidity` | 1, 2, 3, 5, 6, 7, 8, 9, 10 | Completada (33/33 en P1; est. 1 ya completa) | **0** |
| **Presión (alias)** | `pressure` (est. 2, 3, 5–10) y **`barometic_pressure`** (est. 1, con error ortográfico en API) | 1, 2, 3, 5, 6, 7, 8, 9, 10 | Completadas (`pressure` 29/29 en P1; `barometic_pressure` ya completa sin pendiente) | **0** |
| **Viento (alias)** | `wind_speed`, `wind_direction`, `wind_speed_max` (est. 8–10) | 1, 2, 3, 5, 6, 7, 8, 9, 10 | Completadas (34/34, 34/34 y 3/3 en P1) | **0** |
| **Precipitación (alias)** | `rainfall` (est. 1) y **`rain`** (est. 2) | 1 (`rainfall`), 2 (`rain`) | `rainfall` ya completa sin pendiente; **`rain`** (est. 2) pendiente en P3 | **35** (P3) |

### 2.2. Variables excluidas explícitamente (36 nombres en catálogo)

- **Canales internos y telemetría:** `temperature_inside`, `relative_humidity_inside`, `pressure_inside`, `battery`, `battery_voltage`.
- **Ruido, luminosidad y UV:** `leq`, `lmax`, `lmin`, `light`, `uv_index`.
- **Índices y promedios derivados:** `aqi`, `aqi_epa`, `aqi_pm`, `co_8h`, `no2_1h`, `o3_8h`, `pm10_24h`, `pm25_24h`, `so2_24h`, `dew_point`, `heat_index`.
- **Otros no prioritarios:** `co2`, `ch4`, `ch20`, `ch3hs`, `cl2`, `h2s`, `nh3`, `o2`, `tvoc`, `pm` (canal genérico sin fracción definida), `pm100`, `pm4`, `tpc`, `tsp`, `nox` (ya completada 1/1 en P1).

---

## 3. Cuantificación de tareas pendientes por variable y estación

Ritmo de referencia observado en `README.md`: **15,2 páginas/min** (`912 páginas/h`).

| Variable | Estación | Ola | Tareas | Filas est. | Solicitudes HTTP est. | Duración est. (h) | Período pendiente |
|---|---:|---|---:|---:|---:|---:|---|
| `pm1` | 2 | P2 | 35 | 199.364 | 2.023 | 2,22 | 2023-11-23 → 2026-09-15 |
| `pm1` | 3 | P2 | 38 | 231.414 | 2.337 | 2,56 | 2023-11-30 → 2026-12-06 |
| `pm1` | 5 | P2 | 28 | 230.748 | 2.322 | 2,55 | 2023-12-19 → 2026-03-06 |
| `pm1` | 6 | P2 | 28 | 224.955 | 2.268 | 2,49 | 2023-12-19 → 2026-03-06 |
| `pm1` | 7 | P2 | 28 | 227.741 | 2.294 | 2,52 | 2023-12-19 → 2026-03-06 |
| `no` | 2 | P2 | 35 | 199.364 | 2.023 | 2,22 | 2023-11-23 → 2026-09-15 |
| `no` | 3 | P2 | 38 | 231.414 | 2.337 | 2,56 | 2023-11-30 → 2026-12-06 |
| `no` | 5 | P2 | 28 | 230.748 | 2.322 | 2,55 | 2023-12-19 → 2026-03-06 |
| `no` | 6 | P2 | 28 | 224.955 | 2.268 | 2,49 | 2023-12-19 → 2026-03-06 |
| `no` | 7 | P2 | 28 | 227.645 | 2.294 | 2,52 | 2023-12-19 → 2026-03-06 |
| `so2` | 2 | P2 | 35 | 199.364 | 2.023 | 2,22 | 2023-11-23 → 2026-09-15 |
| `so2` | 3 | P2 | 38 | 231.414 | 2.337 | 2,56 | 2023-11-30 → 2026-12-06 |
| `so2` | 5 | P2 | 28 | 230.748 | 2.322 | 2,55 | 2023-12-19 → 2026-03-06 |
| `so2` | 6 | P2 | 28 | 224.955 | 2.268 | 2,49 | 2023-12-19 → 2026-03-06 |
| `so2` | 7 | P2 | 28 | 227.741 | 2.294 | 2,52 | 2023-12-19 → 2026-03-06 |
| `rain` | 2 | P3 | 35 | 251.626 | 2.526 | 2,77* | 2023-11-23 → 2026-09-15 |
| **Total** | **5 est. (2, 3, 5, 6, 7)** | **P2+P3** | **506** | **3.594.196** | **36.258** | **39,76 h (≈1,66 d)** | **2023-11-23 → 2026-12-06** |

*\* `rain` pertenece a P3 (sin conteo público en visor); `2.526` solicitudes / `2,77 h` es cota superior a cadencia de 5 min. El núcleo P2 (`pm1` + `no` + `so2`, 471 tareas) suma `33.732` solicitudes (`≈37,0 h` / `≈1,54 d`).*

**Validación `--dry-run`:** ejecutado `mades_download.py download --plan-file .../plan_prioritario_cientifico.json --dry-run` → **`506` tareas reconocidas**, `0` duplicados, `458` tareas pertinentes ya completadas excluidas.

---

## 4. Procedimiento seguro de transición (sin repetir descargas ni perder datos)

`mades_download.py` guarda atómicamente cada página descargada y el estado en `state.json` dentro de cada `task_dir`. Al ejecutar un nuevo plan sin `--force`, `execute_task()` omite automáticamente cualquier tarea con `status == "completed"` y reanuda cualquier tarea interrumpida desde el último `next_cursor`.

1. **Detener limpiamente la adquisición activa en `tmux` (`mades_p1`):**
   ```bash
   tmux send-keys -t mades_p1 C-c
   ```
   Esperar unos segundos y verificar que no quede ningún proceso `mades_download.py` activo antes de iniciar el plan prioritario (no ejecutar dos instancias simultáneas):
   ```bash
   ps -ef | grep mades_download.py | grep -v grep
   ```
2. **Comprobar el progreso acumulado (opcional, solo lectura):**
   ```bash
   /home/dbaez/env/miniconda3/envs/env_asu/bin/python \
     /home/dbaez/investigacion_tesis/ADQUISICION_DATOS/MADES/ANTIGRAVITY/HYDROGEN/mades_download.py \
     download --plan-file /home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/MADES/OPENCODE/PLAN_ADQUISICION/plan_prioritario_cientifico.json --dry-run | head -n 5
   ```
3. **Iniciar el plan prioritario dentro de la misma sesión `tmux` (sin `--force`):**
   ```bash
   /home/dbaez/env/miniconda3/envs/env_asu/bin/python -u \
     /home/dbaez/investigacion_tesis/ADQUISICION_DATOS/MADES/ANTIGRAVITY/HYDROGEN/mades_download.py \
     download --plan-file /home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/MADES/OPENCODE/PLAN_ADQUISICION/plan_prioritario_cientifico.json
   ```
   *(Asegúrese de mantener `MADES_API_KEY` exportada en esa sesión `tmux`.)*
