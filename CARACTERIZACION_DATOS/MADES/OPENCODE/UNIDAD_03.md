# UNIDAD 03 — Cobertura nueva, solapamientos e integridad verificada

**Corte:** 9 de diciembre de 2026.
**Objeto:** determinar qué aporta realmente la adquisición controlada sobre el acervo histórico, qué se solapa y con qué calidad.
**Carácter:** solo lectura y verificación con las herramientas existentes.

**Etiquetas:** **[V]** verificado; **[D]** documentación previa; **[I]** inferencia.

---

## 1. Resumen ejecutivo

1. **La cobertura nueva es el año 2026:** 1 de enero a 5 de diciembre de 2026, continuo y mensual, para las estaciones 1, 8, 9 y 10. **[V]**
2. **Son 3.964.677 registros de 2026** (97,2 % de la adquisición controlada), más 74.500 registros de diciembre de 2025 que amplían parámetros no presentes en el histórico. **[V]**
3. **El solapamiento con el histórico es exacto y no problemático:** 32 pares y 41.559 filas de diciembre de 2025 se reproducen con las mismas marcas y los mismos valores. **[V]**
4. **Hay un solapamiento interno deliberado:** 8 tareas de un solo día (2026-10-15) duplican 192 filas del mes de octubre, con valores idénticos. **[V]**
5. **La integridad está verificada:** 1.295/1.295 Parquet controlados `ok`, 0 errores, 0 marcas nulas, 0 duplicados, y coincidencia exacta entre filas y páginas. Los 200 históricos también abren sin error, aunque 54 archivos contienen 756 marcas duplicadas. **[V]**
6. **La adquisición controlada supera en varios derivados el conteo público del visor** (por ejemplo, `pm25_24h` de la estación 8: 8.880 filas locales frente a 4.721 públicas), porque el visor anuncia un inicio posterior. **[V]/[D]**

---

## 2. Qué cobertura nueva se consiguió

### 2.1 Antes y después por estación

| ID | Antes (histórico local) | Después (con adquisición controlada) | Salto |
|---:|---|---|---|
| 1 | Dic 22–31 de 2025, 8 parámetros; XLS 2021–2023 genérico | Dic 2025 con 23 parámetros + 2026-01-01 → 2026-12-05 | +23 parámetros, +~11 meses |
| 8 | Dic 2025, 7 parámetros | Dic 2025 con 24 parámetros + 2026-01-01 → 2026-12-05 | +17 parámetros, +~11 meses |
| 9 | Dic 2025, 7 parámetros | Dic 2025 con 24 parámetros + 2026-01-01 → 2026-12-05 | +17 parámetros, +~11 meses |
| 10 | Dic 2025, 10 parámetros | Dic 2025 con 28 parámetros + 2026-01-01 → 2026-12-05 | +18 parámetros, +~11 meses |
| 2 | Nov 2023 → Dic 2025 (10 parámetros) | Sin cambio | 0 |
| 3 | Nov 2023 → Dic 2025 (10 parámetros) | Sin cambio | 0 |
| 4 | Nov 2023 → Dic 26 de 2025 (11 parámetros) | Sin cambio; fuera de catálogo | 0 |
| 5 | Dic 2023 → Dic 2025 (10 parámetros) | Sin cambio | 0 |
| 6 | Dic 2023 → Dic 2025 (10 parámetros) | Sin cambio | 0 |
| 7 | Dic 2023 → Dic 2025 (10 parámetros) | Sin cambio | 0 |

**Lectura [V]:** la adquisición no amplió la red geográfica. Amplió el tiempo (2026) y la densidad de parámetros en cuatro estaciones de Asunción.

### 2.2 Cuantificación de lo nuevo

| Categoría | Filas | Comentario |
|---|---:|---|
| Total controlada | 4.080.736 | Todas las tareas |
| Reproduce histórico dic-2025 | 41.559 | Idénticas al Parquet histórico |
| Duplicado interno 2026-10-15 | 192 | Idénticas al mes de octubre |
| **Nuevas distintas** | **4.038.985** | 98,98 % de la controlada |
| De ellas, de 2026 | 3.964.677 | 98,2 % de lo nuevo |
| De ellas, dic-2025 con parámetros nuevos | 74.500 | Ampliación de parámetros |

**Cálculo [V]:** 4.080.736 − 41.559 − 192 = **4.038.985** filas nuevas distintas.

### 2.3 Parámetros nuevos por estación

| Estación | Parámetros que no existían localmente antes |
|---|---|
| 1 | aqi, aqi_pm, barometic_pressure, co_8h, no, no2_1h, nox, o3_8h, pm10, pm10_24h, pm25_24h, rainfall, so2, so2_24h, uv_index |
| 8 | aqi, aqi_epa, aqi_pm, battery, co_8h, heat_index, no2_1h, o3_8h, pm1, pm10, pm10_24h, pm25_24h, pm4, so2_24h, tpc, tsp, wind_speed_max |
| 9 | igual que la 8 |
| 10 | aqi, aqi_epa, aqi_pm, battery, co_8h, heat_index, no2_1h, o3_8h, pm1, pm10, pm10_24h, pm25_24h, pm4, so2, so2_24h, tpc, tsp, wind_speed_max |

**Lectura [V]:** lo nuevo no es solo «más horas»; es también **más especies y diagnósticos**: PM1, PM4, TSP, PM10, gases crudos, promedios de 8 h y 24 h, AQI y variables meteorológicas.

---

## 3. Solapamientos

### 3.1 Histórico vs adquisición controlada (diciembre de 2025)

Hay **32 pares** presentes en ambos cuerpos. Se compararon filas, marcas y valores:

| Estación | Pares solapados | Filas históricas | Filas controladas | ¿Idénticas? |
|---:|---:|---:|---:|---|
| 1 | 8 | 1.904 | 1.904 | Sí |
| 8 | 7 | 12.493 | 12.493 | Sí |
| 9 | 7 | 12.493 | 12.493 | Sí |
| 10 | 10 | 14.669 | 14.669 | Sí |
| **Total** | **32** | **41.559** | **41.559** | **Sí** |

**Verificación puntual de valores [V]:** se compararon `st1/co`, `st8/pm25`, `st9/temperature` y `st10/co`. En los cuatro casos: mismo número de filas, mismas marcas y `maxdiff = 0.0`. La re-descarga controlada reconstruye el histórico de diciembre de 2025 sin pérdida ni cambio.

**Implicación:** el solapamiento no es un conflicto de fuentes; es una **validación de la tubería**. Para el análisis debe contarse una sola vez. El histórico y la controlada pueden usarse indistintamente para esas 41.559 filas; se recomienda la controlada por su trazabilidad de páginas.

### 3.2 Solapamiento interno: 2026-10-15

Ocho tareas de un solo día (`co`, `no`, `no2`, `nox`, `o3`, `pm10`, `pm25`, `so2` de la estación 1) cubren solo el 2026-10-15, que ya está dentro de la ventana mensual `2026_10`.

| Aspecto | Valor |
|---|---|
| Tareas | 8 |
| Filas | 192 (24 por tarea) |
| Marcas | Idénticas al subconjunto del 2026-10-15 del mes |
| Valores | Idénticos (verificado en los 8 pares) |
| Causa | Re-descarga de control |
| Acción | Deduplicar por `date_time` al consolidar |

**Lectura [V]:** es un duplicado exacto, no una revisión. No aporta información nueva y no debe sumarse.

### 3.3 Duplicados dentro del histórico

| Aspecto | Valor |
|---|---|
| Archivos con duplicados | 54 |
| Marcas duplicadas | 756 |
| Periodo | 2024 |
| Estaciones | 2, 3, 4, 5, 6, 7 |
| Máximo por archivo | 24 (estación 7) |

**Lectura [V]:** los duplicados son de marca, no necesariamente de valor. Afectan sobre todo a 2024 y a las estaciones Oizom. No invalidan el archivo, pero obligan a definir una regla de deduplicación (conservar la primera, la última o marcar discrepancia). El histórico no trae ID de fila, así que no puede resolverse por identidad.

### 3.4 Solapamientos de otra naturaleza

| Caso | Descripción | Consecuencia |
|---|---|---|
| Copia ZIP `mades.zip` | 9 miembros idénticos por SHA-256 a archivos ya extraídos | No debe sumarse al inventario |
| Parquet derivados | `03_data_curated` y `04_features` | Duplican filas transformadas; excluidos |
| Cambio de identidad 8 y 9 | Mismo `station_code`, nombre y coordenadas distintos | No asignar la coordenada actual a 2025 |
| Estación 4 | Archivada, fuera del catálogo, con datos hasta 2025-12-26 | No se puede actualizar por API sin decisión explícita |

---

## 4. Verificación de integridad

### 4.1 Adquisición controlada

Comando: `mades_download.py verify --json`.

| Comprobación | Resultado |
|---|---|
| Archivos verificados | 1.295 |
| Errores | 0 |
| `ok` | 1.295/1.295 |
| Marcas nulas | 0 |
| Marcas duplicadas | 0 |
| `pages_match` | 1.295/1.295 |
| Filas verificadas | 4.080.736 |
| Orden temporal | 1.283 descendente, 12 ascendente |
| Extremo mínimo | 2025-12-01 00:00 (−03:00) |
| Extremo máximo | 2026-12-05 23:59:30 (−03:00) |

**Lectura [V]:** no hay archivos truncados ni páginas perdidas. La diferencia de orden (`asc`/`desc`) es una propiedad de la API, no un error: la herramienta conserva el orden recibido y el análisis debe ordenar por marca.

### 4.2 Estado de las tareas

| Comprobación | Resultado |
|---|---|
| `status = completed` | 1.295/1.295 |
| `last_error` no nulo | 0 |
| `next_cursor` no nulo | 0 |
| Inicio de ejecución | 2026-12-06 22:32 (−03:00) |
| Fin de ejecución | 2026-12-08 20:01 (−03:00) |

### 4.3 Histórico

Comando: `mades_download.py verify --include-historical --json`.

| Comprobación | Resultado |
|---|---|
| Archivos verificados (controlada + histórico) | 1.495 |
| Errores | 0 |
| Históricos `ok` | 200/200 |
| Filas históricas | 10.058.700 |
| Marcas nulas | 0 |
| Marcas duplicadas | 756 (54 archivos) |

**Lectura [V]:** la integridad estructural del histórico es buena, pero la duplicación de marcas de 2024 es una limitación real que la adquisición controlada no toca porque su ventana empieza en diciembre de 2025.

### 4.4 Contraste con el visor público

El visor publica conteos por par. La comparación con lo adquirido sirve de ancla de completitud:

| Estación/parámetro | Público (visor) | Local controlado | Diferencia |
|---|---:|---:|---:|
| 1 / co | 7.764 | 7.767 | +3 (+0,04 %) |
| 1 / pm25 | 7.894 | 7.897 | +3 (+0,04 %) |
| 1 / temperature | 6.161 | 6.161 | 0 |
| 8 / pm25 | 35.651 | 35.513 | −138 (−0,4 %) |
| 8 / pm25_24h | 4.721 | 8.880 | +4.159 |
| 9 / pm25 | 36.271 | 36.133 | −138 (−0,4 %) |
| 10 / co | 73.420 | 73.281 | −139 (−0,2 %) |
| 10 / pm25_24h | 4.095 | 8.880 | +4.785 |

**Lectura [V]/[D]:** en los parámetros crudos las diferencias son pequeñas (±0,4 %, decenas de filas o menos) y no se atribuyen a una sola causa: el visor y la API no comparten exactamente la misma ventana ni el mismo criterio de conteo. Las diferencias grandes y positivas en `pm25_24h` indican que la API devolvió el derivado para fechas anteriores al «inicio público» del visor; no son un error de adquisición, pero obligan a documentar que el visor y la API no comparten la misma fecha de inicio para derivados.

---

## 5. Qué significa «cobertura nueva» en términos científicos

### 5.1 Lo que se gana

- **Serie mensual de 2026** en cuatro estaciones de Asunción, con resolución subhoraria en las Kunak y huecos puntuales (por ejemplo, estación 9 en junio).
- **PM1, PM4, TSP y PM10**, no solo PM2,5.
- **Gases crudos** en la estación de referencia y en la Kunak 10 (CO, NO, NO2, NOx, O3, SO2).
- **Derivados** de 8 h y 24 h, y AQI, útiles para contraste con normativa.
- **Meteorología local** (temperatura, humedad, presión, viento, punto de rocío, índice de calor).
- **Trazabilidad de páginas**: cada fila puede auditarse contra la respuesta cruda.

### 5.2 Lo que no se gana

- **Cobertura regional:** 2026 solo existe en Asunción. Villa Elisa e Itaipú quedan congeladas en 2025.
- **Estación 4:** no se recupera.
- **PM10 histórico de 2023–2025 en estaciones 2–7:** sigue ausente salvo diciembre de 2024.
- **2019–2020:** sigue sin datos.
- **Unidades certificadas:** siguen sin documentación.

---

## 6. Síntesis de hallazgos

1. **Nuevo = 2026 en cuatro estaciones de Asunción**, con 33 parámetros y 3.964.677 registros.
2. **4.038.985 filas nuevas distintas** tras descontar el solapamiento histórico y el duplicado interno.
3. **Solapamiento histórico exacto:** 32 pares y 41.559 filas idénticas en diciembre de 2025.
4. **Duplicado interno exacto:** 8 tareas de un día y 192 filas del 2026-10-15.
5. **Integridad controlada perfecta:** 1.295/1.295, 0 errores, 0 nulos, 0 duplicados.
6. **Integridad histórica buena pero con 756 marcas duplicadas de 2024.**
7. **El visor público no es un límite superior:** la API entregó más derivados de los que el visor anuncia.

---

## 7. Limitaciones

- La comparación de valores se hizo en cuatro pares de diciembre de 2025 y en los ocho pares del 2026-10-15, no en los 32 pares completos.
- No se auditó la calidad física (negativos, ceros, coherencia PM10 ≥ PM2,5) de la adquisición controlada.
- No se resolvió si los 756 duplicados históricos son repeticiones exactas o valores discrepantes.
- No se verificó la fecha de inicio real de cada derivado en la API más allá de los conteos.
- No se generaron figuras, no se descargó nada y no se modificó nada.
