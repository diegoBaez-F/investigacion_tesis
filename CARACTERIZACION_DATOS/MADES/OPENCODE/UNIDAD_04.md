# UNIDAD 04 — Vacíos de información, limitaciones y prioridades

**Corte:** 9 de diciembre de 2026.
**Objeto:** declarar con precisión qué información sigue faltando después de consolidar el histórico y la adquisición controlada, y qué límites tiene la evidencia disponible.
**Carácter:** solo lectura. No se descargó nada, no se modificó ningún dato original y no se hizo commit.

**Etiquetas:** **[V]** verificado; **[D]** documentación previa; **[I]** inferencia.

---

## 1. Resumen ejecutivo

1. **El faltante principal es geográfico y temporal a la vez:** 2026 solo existe en cuatro estaciones de Asunción (1, 8, 9 y 10). Las estaciones 2, 3, 5, 6 y 7 quedan congeladas en diciembre de 2025. **[V]**
2. **114 pares del catálogo no tienen ninguna copia local**, todos en las estaciones 2, 3, 5, 6 y 7. **[V]**
3. **19 parámetros del catálogo no existen localmente en ninguna estación**; son, en su mayoría, canales de interiores, ruido, gases secundarios y fracciones de PM que el proveedor declara pero nunca se descargaron. **[V]**
4. **La serie temporal regular empieza en noviembre de 2023.** No hay Parquet de 2019, 2020 ni 2022; 2021 y 2022 solo existen como libros XLS legados de un canal genérico, y 2023 es mixto (XLS anual + Parquet desde fines de noviembre). **[V]/[D]**
5. **La estación 4 (Campus UNA) está fuera del catálogo actual**, no tiene 2026 y su detalle devuelve 404; aun así conserva 11 parámetros hasta el 26 de diciembre de 2025. **[V]**
6. **PM10 histórico es casi inexistente en las estaciones 2–7:** solo diciembre de 2024. Para 2023 y 2025 no hay PM10 local en esas estaciones. **[V]**
7. **Los metadatos siguen siendo el vacío transversal:** unidades, periodo de muestreo, identidad instrumental y reglas de agregación no están documentados por el proveedor. **[V]/[D]**
8. **El histórico arrastra 756 marcas duplicadas de 2024** y valores negativos sin política de tratamiento. La adquisición controlada no corrige eso porque empieza en diciembre de 2025. **[V]**

---

## 2. Vacíos temporales

### 2.1 Matriz de años sin datos

| Periodo | Estado local | Detalle |
|---|---|---|
| 2019 | Sin datos | No hay libro, Parquet ni fila. **[D]** |
| 2020 | Sin datos | No hay libro, Parquet ni fila. **[D]** |
| 2021 | Solo XLS legado | `2021 completo.xls`, canal genérico `MADES_PARAGUAY`, 8.760 horas, 7.182 PM2,5 y 7.201 PM10. **[D]** |
| 2022 | Solo XLS legado | `2022 completo.xls`, 8.760 horas, 8.283 PM2,5 y PM10. Sin Parquet. **[D]** |
| 2023 | XLS + Parquet desde nov–dic | `2023 completo.xls` y series Parquet que arrancan el 23/11/2023 (estación 2) y el 28–30/11/2023 (estaciones 3 y 4). **[V]** |
| 2024 | Parquet anual en 2–7 | 2024 completo en las estaciones 2–7; PM10 solo diciembre. Estaciones 1, 8, 9 y 10 sin 2024. **[V]** |
| 2025 | Parquet anual en 2–10 | 2025 completo en 2–7; diciembre en 1, 8, 9 y 10. Estación 4 termina el 26/12/2025. **[V]** |
| 2026 | Solo 1, 8, 9 y 10 | 1 de enero a 5 de diciembre. Estaciones 2, 3, 4, 5, 6 y 7 sin ningún registro. **[V]** |

### 2.2 Brechas dentro de lo adquirido

- **Estación 1:** `temperature`, `relative_humidity`, `barometic_pressure`, `rainfall` y `uv_index` terminan el 16/11/2026; el resto llega al 5/12/2026. **[V]**
- **Estación 9:** en junio de 2026, PM y meteorología llegan hasta el día 17; los derivados horarios hasta el 26. Faltan los últimos 13 días en las series de 10 y 5 minutos y los últimos 4 en los derivados. No se determinó si el hueco es de la fuente o de la adquisición. **[V]/[I]**
- **Estaciones 8 y 10:** junio de 2026 está completo (30 días) en las series revisadas. **[V]**
- **Cierre de 2026:** la adquisición termina el 5/12/2026; el visor declara datos hasta el 6/12/2026. Faltan, como máximo, un día y fracción. **[V]/[D]**

> Los huecos anteriores se detectaron con una lectura de una ventana mensual, no con un barrido de los 1.295 archivos. Son indicios, no un inventario exhaustivo de huecos. **[I]**

---

## 3. Vacíos geográficos

### 3.1 Cobertura 2026

| Estación | Ciudad | 2026 local | Motivo |
|---|---|---:|---|
| 1 | Asunción | Sí | Adquisición controlada |
| 8 | Asunción | Sí | Adquisición controlada |
| 9 | Asunción | Sí | Adquisición controlada |
| 10 | Asunción | Sí | Adquisición controlada |
| 2 | Asunción (Costanera) | No | Fuera del alcance de la adquisición |
| 3 | Villa Elisa | No | Fuera del alcance |
| 5 | Ciudad del Este | No | Fuera del alcance |
| 6 | Hernandarias | No | Fuera del alcance |
| 7 | Hernandarias | No | Fuera del alcance |
| 4 | Asunción (Campus UNA) | No | Archivada / fuera de catálogo |

**Lectura [V]:** la red 2026 es exclusivamente asuncena y, dentro de Asunción, no incluye la Costanera (estación 2) ni el Campus UNA (estación 4).

### 3.2 Estación 4

- No figura en `estaciones_actuales.tsv`. **[V]**
- Su detalle en la API devuelve 404. **[D]**
- Tiene 29 archivos históricos, 1.369.057 filas y 11 parámetros hasta el 26/12/2025. **[V]**
- No puede actualizarse por la vía normal sin una decisión explícita sobre su identidad y coordenadas. **[I]**

---

## 4. Vacíos de parámetros

### 4.1 Pares del catálogo sin copia local

| Estación | Pares de catálogo | Con copia local | Faltantes |
|---:|---:|---:|---:|
| 2 | 43 | 10 | 33 |
| 3 | 34 | 10 | 24 |
| 5 | 29 | 10 | 19 |
| 6 | 29 | 10 | 19 |
| 7 | 29 | 10 | 19 |
| **Total** | **164** | **50** | **114** |

Las estaciones 1, 8, 9 y 10 no tienen faltantes: sus 99 pares de catálogo están cubiertos por la adquisición controlada. **[V]**

### 4.2 Los 19 parámetros que no existen en ninguna estación

| Parámetro | Estaciones que lo declaran | Naturaleza |
|---|---|---|
| `battery_voltage` | 2, 3 | Telemetría |
| `ch20` | 2 | Canal químico |
| `ch3hs` | 2 | Canal químico |
| `ch4` | 2 | Canal químico |
| `cl2` | 2 | Canal químico |
| `co2` | 2, 3, 5, 6, 7 | Gas |
| `h2s` | 2 | Gas |
| `leq` | 2, 3, 5, 6, 7 | Ruido |
| `light` | 2, 3, 5, 6, 7 | Radiometría |
| `lmax` | 2, 3, 5, 6, 7 | Ruido |
| `lmin` | 2, 3, 5, 6, 7 | Ruido |
| `nh3` | 2 | Gas |
| `o2` | 2 | Gas |
| `pm` | 2, 3, 5, 6, 7 | PM genérico |
| `pm100` | 2, 3 | PM |
| `pressure_inside` | 2, 3 | Interior |
| `relative_humidity_inside` | 2, 3 | Interior |
| `temperature_inside` | 2, 3 | Interior |
| `tvoc` | 2 | COV totales |

**Lectura [V]:** estos 19 nombres aparecen en el catálogo pero no en ningún Parquet histórico ni controlado. No son un problema de ventana: nunca se descargaron.

### 4.3 Los 14 nombres que el catálogo declara en las Oizom y no se adquirieron allí

Además de los 19 anteriores, hay 14 nombres que el catálogo declara para alguna estación Oizom (2, 3, 5, 6 o 7) y que no tienen copia local en esa estación, pero que sí existen localmente en otra estación:

`aqi`, `aqi_pm`, `battery`, `co_8h`, `no`, `no2_1h`, `o3_8h`, `pm1`, `pm10_24h`, `pm25_24h`, `rain`, `so2`, `so2_24h`, `uv_index`.

- 13 de ellos existen en las estaciones 1, 8, 9 o 10 (adquisición controlada). **[V]**
- `rain` solo se declara en la estación 2 y existe únicamente en el histórico de la estación 4. **[V]**

**Lectura [V]:** no son vacíos absolutos, sino **vacíos por estación**: el proveedor los declara para las Oizom pero no se adquirieron allí.

### 4.4 PM10

| Estación | PM10 histórico | PM10 2026 |
|---|---|---|
| 1 | No | Sí (controlada) |
| 2 | Solo dic-2024 | No |
| 3 | Solo dic-2024 | No |
| 4 | Solo dic-2024 | No |
| 5 | Solo dic-2024 | No |
| 6 | Solo dic-2024 | No |
| 7 | Solo dic-2024 | No |
| 8 | No | Sí (controlada) |
| 9 | No | Sí (controlada) |
| 10 | No | Sí (controlada) |

**Lectura [V]:** para las estaciones 2–7, PM10 existe únicamente en diciembre de 2024. No hay PM10 anual de 2023 ni de 2025 en esas estaciones, aunque sí hay PM2,5.

---

## 5. Vacíos de metadatos y calidad

| Vacío | Estado | Consecuencia |
|---|---|---|
| Unidades | No documentadas por la API | No se puede comparar con normas sin supuestos |
| Periodo de muestreo | No declarado | La cadencia se infiere de los datos |
| Identidad instrumental | Parcial | El XLS legado no tiene estación ni instrumento plenos |
| Coordenadas históricas de 8 y 9 | Cambiaron | No asignar la coordenada actual a 2024–2025 |
| Regla de agregación de derivados | No documentada | No se sabe si 8 h/24 h son medias móviles, bloques o filtros |
| Negativos | Presentes | No hay política de tratamiento; el XLS 2021 tiene 134 PM2,5 negativos |
| Duplicados históricos | 756 marcas en 54 archivos de 2024 | Requieren regla de deduplicación |
| Ceros | Presentes | No se distingue cero real de fallo |
| Cobertura de huecos | Parcial | Solo se revisaron ventanas mensuales, no los 1.295 archivos |

**Lectura [V]/[D]:** la integridad estructural está verificada, pero la **calidad física** y la **semántica** de los valores no lo están. Es el vacío más importante para usar los datos en modelado o evaluación normativa.

---

## 6. Prioridades de recuperación

| Prioridad | Acción | Justificación |
|---:|---|---|
| 1 | Decidir si se adquiere 2026 para 2, 3, 5, 6 y 7 | Es el mayor vacío geográfico-temporal; hoy 2026 es solo asunceno |
| 2 | Resolver la estación 4 | Tiene datos hasta 2025-12-26 y está fuera del catálogo; sin decisión no se puede actualizar |
| 3 | Recuperar PM10 2023 y 2025 en 2–7 | Solo existe dic-2024; el PM2,5 sí está completo |
| 4 | Documentar unidades y periodo de muestreo | Sin esto no se puede validar contra normas ni comparar estaciones |
| 5 | Definir regla de deduplicación 2024 | 756 marcas duplicadas afectan a 54 archivos |
| 6 | Decidir política de negativos y ceros | Afecta a PM2,5/PM10 y a la comparación con el XLS 2021 |
| 7 | Completar 2019–2020 | No hay ninguna fuente local; requeriría gestión externa |
| 8 | Adquirir los 114 pares faltantes de 2, 3, 5, 6 y 7 | Incluye gases, fracciones de PM, ruido e interiores |
| 9 | Verificar huecos en los 1.295 archivos | Solo se revisaron ventanas mensuales |

> Las prioridades 1–3 son las de mayor impacto sobre la cobertura; las 4–6 son condición para usar los datos; las 7–9 son mejoras incrementales. **[I]**

---

## 7. Qué no se hizo y qué no puede afirmarse

- **No se descargó nada nuevo.** Todo el análisis es sobre archivos locales. **[V]**
- **No se modificó ningún dato original.** **[V]**
- **No se auditó la calidad física de los 14 millones de filas.** No puede afirmarse que los valores sean correctos, solo que la estructura es íntegra. **[V]**
- **No se resolvió la identidad del XLS legado.** La asociación a Parque Guasu es provisional. **[D]/[I]**
- **No se determinó si los 756 duplicados históricos son repeticiones exactas o discrepancias.** **[V]**
- **No se verificó la semántica de los derivados** (8 h, 24 h, AQI). **[V]**
- **No se generaron figuras ni productos derivados.** **[V]**
- **No se hizo commit.** **[V]**

---

## 8. Conclusión

La consolidación deja una fotografía clara: **hay una base local sólida y verificada para 2023–2025 en las estaciones 2–7 y para diciembre de 2025–2026 en las estaciones 1, 8, 9 y 10**, con 14.139.436 filas y 1.495 Parquet. Lo que falta no es integridad, sino **cobertura**: 2026 fuera de Asunción, PM10 en 2–7, 2019–2020, la estación 4 y 114 pares del catálogo. El otro faltante es **semántico**: unidades, muestreo y reglas de agregación. Cualquier uso científico debería declarar ambas limitaciones antes de modelar o comparar con normativa.
