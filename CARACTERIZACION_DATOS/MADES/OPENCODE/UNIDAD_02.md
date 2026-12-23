# UNIDAD 02 — Inventario consolidado de disponibilidad observacional

**Corte:** 9 de diciembre de 2026.
**Objeto:** describir qué datos MADES existen localmente, en qué estaciones, parámetros, periodos y volúmenes, integrando el histórico y la adquisición controlada.
**Carácter:** solo lectura y verificación.

**Etiquetas:** **[V]** verificado; **[D]** documentación previa; **[I]** inferencia.

---

## 1. Resumen ejecutivo

1. **Red actual:** 9 estaciones en el catálogo (Asunción, Villa Elisa e Itaipú), 53 parámetros y 263 pares estación–parámetro. **[D]**
2. **Histórico local:** 200 Parquet (194 anuales + 6 mensuales de PM10), 10.058.700 filas y 93 pares con datos. **[V]**
3. **Adquisición controlada:** 1.295 tareas completadas, 99 pares, 4 estaciones (1, 8, 9 y 10), 4.080.736 filas y 254 MiB en disco. **[V]**
4. **Consolidado:** 1.495 Parquet, 14.139.436 filas y **160 pares con datos locales**; 274 pares declarados en total (263 del catálogo + 11 de la estación archivada 4). **[V]**
5. **La red histórica no es la red actual:** las estaciones 2–7 aportan 2023–2025; las estaciones 1, 8, 9 y 10 aportan diciembre de 2025 y todo 2026. **[V]**
6. **Las estaciones 1, 8, 9 y 10 tienen el 100 % de sus pares de catálogo con copia local.** Las estaciones 2, 3, 5, 6 y 7 tienen solo 10 pares cada una. **[V]**

---

## 2. Red de estaciones

| ID | Nombre actual | Tipo | Ciudad | Departamento | Lat | Lon | Catálogo actual |
|---:|---|---|---|---|---:|---:|---|
| 1 | Estación de referencia Parque Guasú | Thermo Fisher | Asunción | Capital | −25,26504 | −57,54656 | Sí |
| 2 | Costanera de Asunción | Oizom | Asunción | Capital | −25,27277 | −57,61101 | Sí |
| 3 | Villa Elisa | Oizom | Villa Elisa | Central | −25,37690 | −57,58475 | Sí |
| 4 | Campus UNA | — | Asunción | Capital | — | — | **No** (archivada) |
| 5 | Itaipú Km 3,5 | Oizom | Ciudad del Este | Alto Paraná | −25,51005 | −54,63265 | Sí |
| 6 | Itaipú Piscicultura | Oizom | Hernandarias | Alto Paraná | −25,44267 | −54,62830 | Sí |
| 7 | Itaipú Tati Yupi | Oizom | Hernandarias | Alto Paraná | −25,36710 | −54,57991 | Sí |
| 8 | Av. Mcal. López UNA Facultad de Ingeniería | Kunak | Asunción | Capital | −25,33374 | −57,51411 | Sí |
| 9 | Av. Costanera José Asunción López | Kunak | Asunción | Capital | −25,27725 | −57,62217 | Sí |
| 10 | Asunción Parque guasu Sensor | Kunak | Asunción | Capital | −25,26473 | −57,54596 | Sí |

**Advertencia de identidad [V]:** las estaciones 8 y 9 cambiaron nombre y coordenadas respecto del catálogo archivado. La 8 pasó de `(−25,264746, −57,545956)` a `(−25,333739, −57,514110)`; la 9, de `(−25,26479, −57,54601)` a `(−25,277254, −57,622174)`. La misma coordenada vigente **no** debe asignarse a toda la historia. La 4 no figura en el catálogo actual y su detalle devuelve 404; aun así tiene datos históricos.

---

## 3. Inventario histórico

### 3.1 Volumen y archivos

| Familia | Archivos | Filas | Bytes |
|---|---:|---:|---:|
| Parquet anual (`raw/{id}/{param}_{year}.parquet`) | 194 | 10.007.229 | 103.071.886 |
| Parquet mensual PM10 (`pm10/{year}_{month}.parquet`) | 6 | 51.471 | 563.749 |
| **Total histórico** | **200** | **10.058.700** | **≈103,6 MB** |

- 76 archivos clasificados como `cubierto_local_completo` y 124 como `cubierto_local_parcial_o_incierto`. **[V]**
- 54 archivos contienen **756 marcas duplicadas** en total, todas en archivos de 2024 de las estaciones 2–7. **[V]**
- Existe una fila aislada de PM2,5 del 31/12/2004 en la estación 2; su procedencia sigue abierta y no representa una serie. **[D]**

### 3.2 Cobertura por estación

| ID | Archivos | Filas | Desde | Hasta | Parámetros con datos |
|---:|---:|---:|---|---|---|
| 1 | 8 | 1.904 | 2025-12-22 | 2025-12-31 | 8 |
| 2 | 29 | 1.542.204 | 2004-12-31* | 2025-12-31 | 10 |
| 3 | 28 | 1.616.574 | 2023-11-30 | 2025-12-31 | 10 |
| 4 | 29 | 1.369.057 | 2023-11-28 | 2025-12-26 | 11 |
| 5 | 28 | 1.876.201 | 2023-12-19 | 2025-12-31 | 10 |
| 6 | 26 | 1.757.876 | 2023-12-19 | 2025-12-31 | 10 |
| 7 | 28 | 1.855.229 | 2023-12-19 | 2025-12-31 | 10 |
| 8 | 7 | 12.493 | 2025-12-01 | 2025-12-31 | 7 |
| 9 | 7 | 12.493 | 2025-12-01 | 2025-12-31 | 7 |
| 10 | 10 | 14.669 | 2025-12-01 | 2025-12-31 | 10 |

\* El extremo de 2004 corresponde a la fila aislada; la serie regular de la estación 2 empieza el 23/11/2023. El conteo de archivos y filas incluye el Parquet mensual de PM10 de diciembre de 2024 en las estaciones 2–7. El XLS legado de 2021–2023 se contabiliza aparte.

**Lectura [V]:** el histórico no es uniforme. Las estaciones 2–7 tienen series de dos años (2023-11/12 → 2025-12) con 10–11 parámetros; las estaciones 1, 8, 9 y 10 solo tienen diciembre de 2025.

### 3.3 Parámetros históricos

| Parámetro | Archivos | Filas | Estaciones | Años |
|---|---:|---:|---|---|
| `co` | 20 | 1.128.615 | 1–7, 10 | 2023–2025 |
| `no2` | 20 | 1.130.203 | 1–7, 10 | 2023–2025 |
| `o3` | 20 | 1.130.201 | 1–7, 10 | 2023–2025 |
| `pm25` | 23 | 1.131.345 | 1–10 | 2004, 2023–2025 |
| `pm10` | 6 | 51.471 | 2–7 | 2024 (solo diciembre) |
| `pressure` | 21 | 1.124.314 | 2–10 | 2023–2025 |
| `relative_humidity` | 22 | 1.134.043 | 1–10 | 2023–2025 |
| `temperature` | 22 | 1.134.046 | 1–10 | 2023–2025 |
| `wind_direction` | 21 | 1.043.244 | 1–10 | 2023–2025 |
| `wind_speed` | 21 | 1.045.343 | 1–10 | 2023–2025 |
| `dew_point` | 3 | 5.392 | 8–10 | 2025 |
| `rain` | 1 | 483 | 4 | 2025 |

**Ausencia notable [V]:** no hay PM10 anual para las estaciones 2–7; solo el mes de diciembre de 2024. Tampoco hay gases en las estaciones 8 y 9 (solo derivados), porque el catálogo no los expone.

---

## 4. Adquisición controlada

### 4.1 Volumen

| Concepto | Valor |
|---|---:|
| Tareas completadas | 1.295 |
| Pares estación–parámetro | 99 |
| Estaciones | 4 (1, 8, 9, 10) |
| Parámetros distintos | 33 |
| Filas | 4.080.736 |
| Páginas crudas | 41.555 |
| Espacio en disco | 254 MiB |

### 4.2 Por estación

| ID | Tareas | Pares | Filas | Páginas | Parquet (MiB) |
|---:|---:|---:|---:|---:|---:|
| 1 | 307 | 23 | 175.708 | 1.944 | 4,3 |
| 8 | 312 | 24 | 1.188.529 | 12.063 | 20,3 |
| 9 | 312 | 24 | 1.247.465 | 12.657 | 21,2 |
| 10 | 364 | 28 | 1.469.034 | 14.891 | 26,1 |
| **Total** | **1.295** | **99** | **4.080.736** | **41.555** | **71,9** |

### 4.3 Ventanas temporales

- Estación 1: `2025-12-22` → `2025-12-31`, y mensual de `2026-01` a `2026-11`, más `2026-12-01` → `2026-12-05`.
- Estaciones 8, 9 y 10: `2025-12` completo, mensual de `2026-01` a `2026-11`, más `2026-12-01` → `2026-12-05`.
- 15 etiquetas de ventana en total (13 por estación; 14 en la estación 1 por la ventana de un día).
- Extremos globales: **2025-12-01 00:00** a **2026-12-05 23:59:30** (`−03:00`). **[V]**

### 4.4 Parámetros adquiridos

| Estación | N.º | Parámetros |
|---|---:|---|
| 1 | 23 | aqi, aqi_pm, barometic_pressure, co, co_8h, no, no2, no2_1h, nox, o3, o3_8h, pm10, pm10_24h, pm25, pm25_24h, rainfall, relative_humidity, so2, so2_24h, temperature, uv_index, wind_direction, wind_speed |
| 8 | 24 | aqi, aqi_epa, aqi_pm, battery, co_8h, dew_point, heat_index, no2_1h, o3_8h, pm1, pm10, pm10_24h, pm25, pm25_24h, pm4, pressure, relative_humidity, so2_24h, temperature, tpc, tsp, wind_direction, wind_speed, wind_speed_max |
| 9 | 24 | igual que la 8 |
| 10 | 28 | igual que la 8 más co, no2, o3, so2 crudos |

**Lectura [V]:** la estación 1 (Thermo Fisher) expone gases crudos y AQI/UV, pero no PM1/PM4/TSP ni batería. Las Kunak (8, 9, 10) exponen fracciones de PM y meteorología; solo la 10 expone gases crudos.

---

## 5. Consolidado

### 5.1 Totales

| Fuente | Archivos | Filas | Pares distintos |
|---|---:|---:|---:|
| Histórico anual | 194 | 10.007.229 | 87 |
| Histórico PM10 mensual | 6 | 51.471 | 6 |
| Histórico (unión) | 200 | 10.058.700 | 93 |
| Adquisición controlada | 1.295 | 4.080.736 | 99 |
| **Total local (unión)** | **1.495** | **14.139.436** | **160** |

> Hay 32 pares compartidos entre histórico y controlada (diciembre de 2025): 93 + 99 − 32 = **160 pares con datos locales** (149 del catálogo y 11 de la estación archivada 4). Si se cuenta lo que el proveedor declara, hay **274 pares conocidos**: 263 del catálogo actual más 11 de la estación 4. De los 263 del catálogo, 114 no tienen copia local. **[V]**

### 5.2 Por estación

| ID | Histórico | Controlada | Total |
|---:|---:|---:|---:|
| 1 | 1.904 | 175.708 | 177.612 |
| 2 | 1.542.204 | 0 | 1.542.204 |
| 3 | 1.616.574 | 0 | 1.616.574 |
| 4 | 1.369.057 | 0 | 1.369.057 |
| 5 | 1.876.201 | 0 | 1.876.201 |
| 6 | 1.757.876 | 0 | 1.757.876 |
| 7 | 1.855.229 | 0 | 1.855.229 |
| 8 | 12.493 | 1.188.529 | 1.201.022 |
| 9 | 12.493 | 1.247.465 | 1.259.958 |
| 10 | 14.669 | 1.469.034 | 1.483.703 |

### 5.3 Matriz de cobertura por estación y año

| ID | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| 1 | — | — | XLS* | XLS* | XLS* | — | Dic | Ene–Dic 5 |
| 2 | — | — | — | — | Nov–Dic | Año | Año | — |
| 3 | — | — | — | — | Nov–Dic | Año | Año | — |
| 4 | — | — | — | — | Nov–Dic | Año | Año† | — |
| 5 | — | — | — | — | Dic | Año | Año | — |
| 6 | — | — | — | — | Dic | Año | Año | — |
| 7 | — | — | — | — | Dic | Año | Año | — |
| 8 | — | — | — | — | — | — | Dic | Ene–Dic 5 |
| 9 | — | — | — | — | — | — | Dic | Ene–Dic 5 |
| 10 | — | — | — | — | — | — | Dic | Ene–Dic 5 |

\* XLS genérico `MADES_PARAGUAY`; asociación a Parque Guasu provisional.
† La estación 4 termina el 2025-12-26.

### 5.4 Cobertura de pares del catálogo

| ID | Pares de catálogo | Con copia local | Faltantes |
|---:|---:|---:|---:|
| 1 | 23 | 23 | 0 |
| 2 | 43 | 10 | 33 |
| 3 | 34 | 10 | 24 |
| 5 | 29 | 10 | 19 |
| 6 | 29 | 10 | 19 |
| 7 | 29 | 10 | 19 |
| 8 | 24 | 24 | 0 |
| 9 | 24 | 24 | 0 |
| 10 | 28 | 28 | 0 |
| **Total** | **263** | **149** | **114** |

**Lectura [V]:** las cuatro estaciones asuncenas de la adquisición controlada están completas respecto del catálogo. El déficit de 114 pares se concentra en las estaciones 2, 3 y 5–7.

---

## 6. Cadencia y esquema

### 6.1 Esquema de los Parquet controlados

| Columna | Tipo | Contenido |
|---|---|---|
| `date_time` | timestamp con offset | Marca temporal normalizada |
| `parameter_name` | texto | Nombre del parámetro |
| `parameter_value` | doble | Valor crudo, sin conversión de unidades |
| `date_time_raw` | texto | Marca original tal como la devolvió la API |

- No se eliminan nulos ni duplicados; no se interpola; no se convierten unidades. **[V]**
- Las páginas crudas (`pages/page_XXXXX.json.gz`) y el `state.json` se conservan por tarea. **[V]**

### 6.2 Cadencia observada

| Estación | Tipo de serie | Cadencia típica |
|---|---|---|
| 1 | Gases, PM, meteorología y derivados | 1 h (3.600 s) |
| 8 y 9 | PM (PM1, PM2,5, PM4, PM10, TSP) | 10 min (600 s) |
| 8 y 9 | Meteorología (temperatura, humedad, viento) | 5 min (300 s) |
| 8 y 9 | Derivados (AQI, 8 h, 24 h) | 1 h (3.600 s) |
| 10 | Gases crudos, PM y temperatura/humedad | 10 min (600 s) |
| 10 | Viento | ~5 min (302 s) |
| 10 | Derivados | 1 h (3.600 s) |

**Advertencia [V]:** la API no documenta unidades ni periodo de muestreo. Las cadencias de la tabla son las observadas en los datos, no una declaración del proveedor. No se infirieron unidades a partir de la magnitud.

---

## 7. Síntesis de hallazgos

1. **El inventario local cubre 10 estaciones y 160 pares con datos** (274 pares declarados: 263 del catálogo + 11 de la estación 4).
2. **El histórico aporta 2023–2025 en las estaciones 2–7** y diciembre de 2025 en 1, 8, 9 y 10.
3. **La adquisición controlada aporta 2025-12 a 2026-12-05 en las estaciones 1, 8, 9 y 10**, con 33 parámetros.
4. **Las estaciones 1, 8, 9 y 10 están completas respecto del catálogo; las 2, 3, 5, 6 y 7 no.**
5. **El esquema controlado preserva el dato crudo** y permite auditar cada página.
6. **La cadencia es heterogénea:** horaria en la referencia, 5–10 min en las Kunak, con derivados horarios.

---

## 8. Limitaciones

- Los conteos de filas provienen de `status`/`verify` y de metadatos Parquet, no de un recuento manual fila a fila.
- No se auditó la calidad física de los valores (negativos, ceros, coherencia entre fracciones).
- Las unidades siguen sin documentación oficial.
- La asociación del XLS legado a una estación concreta es provisional.
- No se incluyeron los Parquet derivados para evitar doble conteo.
- No se generaron figuras, no se descargó nada y no se modificó nada.
