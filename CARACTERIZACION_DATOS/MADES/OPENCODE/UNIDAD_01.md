# UNIDAD 01 — Antecedentes, fuentes y método de verificación

**Corte:** 9 de diciembre de 2026.
**Objeto:** consolidar la disponibilidad observacional del MADES integrando las adquisiciones históricas y la adquisición controlada concluida.
**Carácter:** solo lectura. No se hicieron descargas nuevas, no se modificaron datos originales, no se transfirieron datos de simulación y no se hizo commit.

**Etiquetas:** **[V]** verificado en esta unidad; **[D]** recuperado de documentación previa; **[I]** inferencia explícita.

---

## 1. Resumen ejecutivo

1. **Existen dos cuerpos de evidencia complementarios.** `ADQUISICION_DATOS/MADES/` documenta el reconocimiento de la API, la recuperación de antecedentes y la herramienta de adquisición. `CARACTERIZACION_DATOS/MADES/` contiene el inventario histórico y la caracterización del XLS de 2021.
2. **La herramienta `mades_download.py` es la fuente de verificación operativa.** Sus subcomandos `status` y `verify` leen el estado de las 1.295 tareas y la integridad de los Parquet sin tocar la API ni reescribir datos.
3. **La adquisición controlada ya terminó:** 1.295 tareas `completed`, 1.295 Parquet, 1.295 `state.json`, 4.080.736 filas y 254 MiB en disco. **[V]**
4. **El total local consolidado es 1.495 Parquet y 14.139.436 filas**, sumando 200 archivos históricos. **[V]**
5. **No se repitió ninguna investigación:** se reutilizaron los inventarios, tablas y lecturas ya producidas, y solo se ejecutaron las verificaciones previstas por la propia herramienta.
6. **La conclusión de disponibilidad no depende de la API:** se apoya en archivos locales y en metadatos ya archivados. La API solo se usó antes, durante la adquisición, no en esta caracterización.

---

## 2. Fuentes consultadas

### 2.1 `ADQUISICION_DATOS/MADES/`

| Fuente | Qué aporta | Uso en esta consolidación |
|---|---|---|
| `CODEX/RECUPERACION_ANTECEDENTES/` | Cruce de pares, inventario por archivo, libros legados, conteos PM por estación-mes | Punto de partida de cobertura histórica |
| `CODEX/RECONOCIMIENTO_API/` | Catálogo actual (9 estaciones, 53 parámetros, 263 pares), tablas de disponibilidad del visor, comparación histórica, fichas | Marco de referencia de lo que el proveedor declara |
| `ANTIGRAVITY/HYDROGEN/` | `mades_download.py`, pruebas, README operativo | Herramienta de verificación y definición de estados |

### 2.2 `CARACTERIZACION_DATOS/MADES/`

| Fuente | Qué aporta | Uso |
|---|---|---|
| `CODEX/INVENTARIO_HISTORICO/` | 194 Parquet anuales + 6 mensuales de PM10, filas, extremos, cobertura 2019–2021, días comunes con FIUNA | Base del inventario histórico |
| `CODEX/CARACTERIZACION_XLS_2021/` | Caracterización del libro `2021 completo.xls`: 8.760 horas, 7.182 PM2,5, 7.201 PM10 | Evidencia del canal legado |

### 2.3 Datos locales verificados

| Ruta | Contenido | Estado |
|---|---|---|
| `/home/dbaez/tesis/data/mades/raw/` | 194 Parquet anuales, estaciones 1–10 | Solo lectura |
| `/home/dbaez/pm25_ml_experiment/01_data_raw/mades/pm10/` | 6 Parquet mensuales de PM10 (dic-2024) | Solo lectura |
| `/home/dbaez/tesis/data/mades/adquisicion_controlada/` | 1.295 Parquet, páginas crudas y `state.json` | Solo lectura |

> Los Parquet derivados de `03_data_curated` y `04_features` **no** se suman al inventario crudo: son productos de transformación y pueden duplicar filas. **[V]**

---

## 3. Herramientas de verificación utilizadas

### 3.1 `status`

```bash
python mades_download.py status --include-historical --json
```

- Lee los `state.json` de las 1.295 tareas controladas.
- Inspecciona en modo solo lectura los 200 Parquet históricos de los dos árboles por defecto.
- Devuelve tareas, estados, filas, páginas, cobertura y clasificación (`cubierto_local_completo` / `cubierto_local_parcial_o_incierto`).

### 3.2 `verify`

```bash
python mades_download.py verify --json
python mades_download.py verify --include-historical --json
```

Comprueba, por archivo:

- que el Parquet abra y tenga las columnas esperadas;
- que `date_time` no sea nulo;
- que no haya marcas duplicadas;
- el orden temporal (`asc`/`desc`);
- que las filas del Parquet coincidan con las filas de las páginas crudas (`pages_match`);
- los extremos `min_ts`/`max_ts`.

### 3.3 Lectura selectiva de Parquet

Para los cruces de solapamiento se leyeron solo las columnas `date_time` y `parameter_value` de pares concretos, sin cargar los 14 millones de filas completos. Se compararon marcas, valores y rangos. **[V]**

### 3.4 Contraste con tablas previas

Se usaron `disponibilidad_visor.tsv`, `parametros_actuales_por_estacion.tsv`, `inventario_parquet.tsv`, `CRUCE_PARES_MADES.tsv` y `libros_legados.tsv` como anclas de conteo. Las diferencias se documentan, no se corrigen. **[D]**

---

## 4. Criterios de conteo y definiciones

| Término | Definición |
|---|---|
| **Tarea** | Una ventana estación–parámetro–fechas descargada por `mades_download.py`. Cada tarea completada produce un Parquet y un `state.json`. |
| **Par** | Combinación estación–parámetro. Un par puede tener varias tareas (una por mes). |
| **Archivo histórico** | Parquet anual (`raw/{id}/{param}_{year}.parquet`) o mensual de PM10 (`pm10_{year}_{month}.parquet`). |
| **Cobertura nueva** | Registros locales que antes no existían en ningún árbol local. |
| **Solapamiento** | Mismo par y mismas marcas presentes en dos fuentes locales. |
| **Vacío** | Par del catálogo sin ninguna copia local, o periodo sin ninguna estación. |
| **MiB** | 1 MiB = 2²⁰ bytes. El «254 MiB» del enunciado es uso de disco (`du`), no tamaño aparente. |

### 4.1 Sobre el tamaño

- Tamaño aparente de la adquisición controlada: **≈117,7 MiB** (71,9 MiB de Parquet + 33,3 MiB de páginas `.json.gz` + 0,9 MiB de estados).
- Uso de disco: **254 MiB**, por el sobredimensionamiento de bloque de 41.555 archivos de página pequeños (~4 KiB cada uno). **[V]**
- El histórico ocupa **≈106 MiB** en disco y **≈98,8 MiB** aparentes.

---

## 5. Límites

- No se consultó la API en vivo; la verificación es sobre archivos locales.
- No se auditaron los valores físicos (rangos, negativos, coherencia PM10 ≥ PM2,5) de la adquisición controlada; solo su integridad estructural.
- No se releyeron los 14 millones de filas; los conteos provienen de `status`, `verify` y metadatos Parquet.
- No se resolvió la identidad instrumental del canal legado `MADES_PARAGUAY`.
- No se estudiaron las causas de los 756 duplicados de marca del histórico.
- No se generaron figuras, no se descargó nada, no se modificó nada y no se hizo commit.
