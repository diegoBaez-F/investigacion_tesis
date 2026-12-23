# UNIDAD 02 — Caracterización temporal y espacial de las simulaciones CHIMERE

**Corte:** 2026-12-09.
**Nodos:** `cluster` y `compute-0-0`.
**Ámbito:** los 144 archivos `_out.nc` únicos de los episodios E01–E15 en `08_chimere_runs_2019_2020`, y sus auxiliares.
**Carácter:** solo lectura sobre los datos de simulación. No se generaron figuras, no se ejecutaron simulaciones, no se modificaron datos, no se transfirieron datos de simulación entre nodos (solo configuración de texto y cabeceras a un área temporal local para comparación) y no se hizo commit.
**Antecedente:** continúa `UNIDAD_01.md`. No se repite el inventario físico ni el detalle de configuraciones.

**Etiquetas:** **[V]** verificado directamente; **[D]** recuperado de documentación previa; **[I]** inferencia explícita.

---

## 1. Resumen ejecutivo

1. **Cobertura temporal efectiva completa:** 15/15 episodios, 144 archivos diarios únicos, **3 456 estados horarios únicos**. Cada episodio cubre exactamente su periodo nominal, con el extremo final exclusivo **[V]**.
2. **Convención temporal propia:** cada archivo diario `YYYYMMDD00` contiene 24 estados desde `D 01:00` hasta `D+1 00:00`. No contiene el estado `D 00:00` y no repite el `D+1 00:00` en el archivo siguiente. La serie es horaria continua, pero **desplazada una hora respecto del día calendario** **[V]**.
3. **Frecuencia de salida no uniforme entre familias:** `_out` y las auxiliares horarias (`aem`, `bem`, `dem`, `fem`) tienen 24 registros/día; `_dep` tiene 4 registros/día (cada 6 h); `end.` tiene 5 registros/día (cada 6 h); `_start` es una instantánea sin eje temporal **[V]**.
4. **Dominio único y regular:** malla Lambert conformal de **219 × 199 celdas horizontales × 15 niveles**, con `dx = dy = 9 000 m`. No hay anidamiento ni dominio secundario **[V]**.
5. **Extensión regional:** latitud −31.5458° a −15.1642°, longitud −68.7960° a −48.2040°. Cubre Paraguay, norte de Argentina, sur de Brasil, este de Bolivia y noreste de Uruguay. Es un sistema regional abierto, no una caja centrada en Asunción **[V]**.
6. **Asunción es una celda, no el dominio:** la celda de masa más cercana a Asunción es `(i=119, j=77)`, centro `(−25.2929, −57.5980)`, altitud 101.47 m. Hay 43 581 columnas y 653 715 celdas 3D; Asunción es una de ellas **[V]**.
7. **Correspondencia con WRF:** CHIMERE usa la misma malla horizontal que WRF d01 (219 × 199 celdas de masa, 9 km, Lambert con `ref_lat=−23.5`, `ref_lon=−58.5`, `truelat1=−15`, `truelat2=−30`, `stand_lon=−58.5`) y reduce los 44 niveles WRF a 15 capas sigma-presión **[V]**.
8. **Número de estados por episodio:** 168 para los episodios de 7 días, 192 para E04 (8 días), 240 para E02 (10 días), 408 para E10 (17 días) y 792 para E13 (33 días). La suma atribuida es 3 480; la única real es 3 456 por el archivo compartido E03/E04 **[V]**.
9. **Continuidad interna verificada:** no hay huecos horarios ni duplicados dentro de un episodio, salvo el solapamiento deliberado E03/E04 en `2019-09-12` **[V]**.
10. **La distinción horario/diario es clave:** «archivo diario» no significa «un dato por día»; significa «un archivo por día que contiene 24 datos horarios». El estado diario de 6 h de `end` y la deposición de 6 h son productos distintos y no deben promediarse sin declararlo **[V]**.

---

## 2. Método y límites

### 2.1 Operaciones realizadas

- Lectura de `time_counter`, `Times` y `time_instant` en una muestra de archivos `_out`, `_aem`, `_bem`, `_dem`, `_dep`, `_fem`, `_start` y `end.`.
- Verificación de `time_counter=24` en los 144 `_out.nc` (apertura de cabecera y comprobación de dimensión) **[V]**.
- Comprobación de que el primer `Times` es `D 01:00` y el último `D+1 00:00` en muestras de E01, E04, E08, E10, E13 y E14 **[V]**.
- Concatenación lógica de los nombres de archivo por episodio y verificación de que no hay fechas repetidas dentro de un episodio ni saltos de un día **[V]**.
- Lectura de `nav_lat`, `nav_lon` y `HGT_M` para caracterizar la malla; cálculo de la celda más cercana a Asunción y de las esquinas del dominio.
- Contraste con `namelist.wps` y `namelist.input` de WRF para la proyección y la resolución.
- Lectura del archivo XIOS `file_def_chimere.xml` para la frecuencia de salida.

### 2.2 Criterios

- **Cobertura efectiva:** primer y último `Times` observados, no el periodo nominal.
- **Estado:** registro temporal individual. Un archivo diario de 24 registros aporta 24 estados.
- **Continuidad:** diferencia de 1 h entre registros consecutivos dentro de la serie concatenada, sin repetir el instante de unión.
- **Dominio:** extensión de `nav_lat`/`nav_lon` y número de celdas de masa.
- **Etiquetas:** **[V]**, **[D]**, **[I]**.

### 2.3 Límites

- No se leyeron los 3 456 estados completos; se verificó la estructura temporal y se muestreó el contenido.
- No se evaluó la calidad física de la serie (deriva, spin-up, cierre de masa).
- No se estudió la variabilidad interanual ni la factibilidad de una simulación anual.
- No se generaron figuras ni mapas.

---

## 3. Cobertura temporal efectiva

### 3.1 Tabla por episodio

| Ep. | Periodo nominal (UTC) | Primer `Times` | Último `Times` | Archivos | Estados | Nodo |
|---|---|---|---|---|---:|---:|---|
| E01 | 2019-07-19 → 07-26 | 2019-07-19 01:00 | 2019-07-26 00:00 | 7 | 168 | compute |
| E02 | 2019-08-19 → 08-29 | 2019-08-19 01:00 | 2019-08-29 00:00 | 10 | 240 | compute |
| E03 | 2019-09-06 → 09-13 | 2019-09-06 01:00 | 2019-09-13 00:00 | 7 | 168 | compute |
| E04 | 2019-09-12 → 09-20 | 2019-09-12 01:00 | 2019-09-20 00:00 | 8 | 192 | compute |
| E05 | 2019-09-27 → 10-04 | 2019-09-27 01:00 | 2019-10-04 00:00 | 7 | 168 | compute |
| E06 | 2019-10-30 → 11-06 | 2019-10-30 01:00 | 2019-11-06 00:00 | 7 | 168 | compute |
| E07 | 2019-12-17 → 12-24 | 2019-12-17 01:00 | 2019-12-24 00:00 | 7 | 168 | compute |
| E08 | 2019-12-28 → 2020-01-04 | 2019-12-28 01:00 | 2020-01-04 00:00 | 7 | 168 | cluster |
| E09 | 2020-02-05 → 02-12 | 2020-02-05 01:00 | 2020-02-12 00:00 | 7 | 168 | compute |
| E10 | 2020-03-02 → 03-19 | 2020-03-02 01:00 | 2020-03-19 00:00 | 17 | 408 | cluster |
| E11 | 2020-07-27 → 08-03 | 2020-07-27 01:00 | 2020-08-03 00:00 | 7 | 168 | compute |
| E12 | 2020-08-24 → 08-31 | 2020-08-24 01:00 | 2020-08-31 00:00 | 7 | 168 | cluster |
| E13 | 2020-09-02 → 10-05 | 2020-09-02 01:00 | 2020-10-05 00:00 | 33 | 792 | compute |
| E14 | 2020-10-11 → 10-18 | 2020-10-11 01:00 | 2020-10-18 00:00 | 7 | 168 | compute |
| E15 | 2020-11-20 → 11-27 | 2020-11-20 01:00 | 2020-11-27 00:00 | 7 | 168 | compute |

**Total atribuido [V]:** 145 días, 3 480 estados. **Total real:** 144 archivos, 3 456 estados.

### 3.2 Semántica del archivo diario

Un archivo `chim_paraguay_fnl_cams_gfas_2019090600_24_out.nc` contiene:

```
2019-09-06 01:00
2019-09-06 02:00
...
2019-09-06 23:00
2019-09-07 00:00
```

No contiene `2019-09-06 00:00`. Ese instante pertenece al archivo `2019090500` como su registro 24 (`2019-09-06 00:00`), o al `_start` si es el inicio del episodio **[V]**.

Consecuencias prácticas:

- El día científico `D` tiene 24 estados, pero el primero es `D 01:00` y el último `D+1 00:00`.
- Si se agrupa por «día calendario», el estado `D+1 00:00` cae en el día siguiente. Hay que decidir si se etiqueta por hora de inicio o por hora central.
- El promedio diario de un archivo de 24 estados cubre exactamente 24 h, pero centrado entre `D 00:30` y `D+1 00:30` en términos de intervalos, no el día calendario `00:00–24:00`.
- Para comparar con WRF (que entrega `00:00–23:00`), hay que desplazar una hora o alinear por instante, no por índice.

### 3.3 Continuidad

- `Times` avanza exactamente 1 h entre registros consecutivos **[V]**.
- El último registro de un archivo (`D+1 00:00`) y el primero del siguiente (`D+1 01:00`) están separados 1 h; no hay duplicado ni hueco **[V]**.
- No hay fechas repetidas dentro de un mismo episodio, salvo E03/E04 entre episodios **[V]**.
- El primer estado de cada episodio es `D 01:00`; el estado `D 00:00` no está en `_out` y corresponde a la condición inicial (o al `_start`) **[V]**.

### 3.4 El caso E03/E04

| Aspecto | E03 | E04 |
|---|---|---|
| Periodo nominal | 2019-09-06 → 09-13 | 2019-09-12 → 09-20 |
| Archivos atribuidos | 7 | 8 |
| Archivo compartido | `2019091200` (último) | `2019091200` (primero) |
| Estados atribuidos | 168 | 192 |

El archivo `2019091200` cubre `2019-09-12 01:00 → 2019-09-13 00:00`. Es el mismo intervalo para ambos episodios. Físicamente hay un solo archivo. La serie concatenada de E03 termina en `2019-09-13 00:00`; la de E04 empieza en `2019-09-12 01:00`, es decir, **E04 se solapa 24 h con el final de E03** **[V]**.

Esto no es un error de inventario: es un solapamiento de diseño entre dos episodios que comparten el día 12. Para cualquier análisis que trate los episodios como independientes, hay que declarar la regla: excluir el día 12 de uno de los dos, o tratarlo como periodo de transición.

---

## 4. Frecuencia de salida por familia

| Familia | Registros/día | Intervalo | Instantes (día `D`) | Uso |
|---|---:|---|---|---|
| `_out` | 24 | 1 h | `01 … 24` | Concentraciones y diagnósticos |
| `_aem` | 24 | 1 h | `01 … 24` | Emisiones antropogénicas |
| `_bem` | 24 | 1 h | `01 … 24` | Emisiones biogénicas |
| `_dem` | 24 | 1 h | `01 … 24` | Emisiones de polvo |
| `_fem` | 24 | 1 h | `01 … 24` | Emisiones de fuego |
| `_dep` | 4 | 6 h | `06, 12, 18, 24` | Deposición seca/húmeda |
| `end.` | 5 | 6 h | `00, 06, 12, 18, 24` | Estado interno |
| `_start` | 1 | instantáneo | — | Reinicio |

**Origen [V]:** el archivo XIOS `file_def_chimere.xml` declara `output_freq="1h"` para `_out` y las auxiliares horarias. La deposición no declara `output_freq` y hereda la frecuencia interna `nsdepos=6`. Los `end` los escribe CHIMERE cada 6 h (`nsconcs=6`). Los `start` son instantáneas de reinicio.

**Advertencia [V]:** `nsconcs=6` en el archivo de parámetros **no** significa que `_out` sea cada 6 h. La salida pública es horaria por configuración XIOS. No deben confundirse ambos niveles.

### 4.1 Implicación para promedios

- Un promedio de `_out` sobre 24 registros es un promedio horario de 24 h.
- Un promedio de `_dep` sobre 4 registros es un promedio de 6 h; si se compara con `_out`, hay que remuestrear o declarar la diferencia.
- Un `end` de 5 registros no es una serie horaria; es un diagnóstico cada 6 h.
- Los `_start` no tienen tiempo: no se pueden promediar ni concatenar como serie.

---

## 5. Dominio espacial

### 5.1 Dimensiones y resolución

| Atributo | Valor | Etiqueta |
|---|---|---|
| Celdas horizontales | 219 (x) × 199 (y) | [V] |
| Columnas | 43 581 | [V] |
| Niveles verticales | 15 | [V] |
| Celdas 3D | 653 715 | [V] |
| Resolución horizontal | `dx = dy = 9 000 m` | [V] |
| Resolución efectiva en el centro | ≈9.06 km | [V] |
| Proyección | Lambert conformal | [V] |
| `ref_lat`, `ref_lon` | −23.5, −58.5 | [V] |
| `truelat1`, `truelat2` | −15, −30 | [V] |
| `stand_lon` | −58.5 | [V] |
| Origen de la malla WRF | `e_we=220`, `e_sn=200` (escalonada) | [V] |

### 5.2 Extensión geográfica

| Extremo | Latitud | Longitud |
|---|---:|---:|
| Mínima | −31.5458 | −68.7960 |
| Máxima | −15.1642 | −48.2040 |
| Centro de la malla | −23.5 | −58.5 |

- Extensión aproximada: **≈1 970 km este-oeste** y **≈1 790 km norte-sur**.
- Cubre Paraguay completo, el noreste argentino, el sur de Brasil (Mato Grosso do Sul, Paraná, Santa Catarina, Rio Grande do Sul), el este de Bolivia y el noreste de Uruguay **[V]/[I]**.
- El dominio es **abierto**: las condiciones de borde laterales vienen de LMDz4-INCA3 y GOCART, no de una pared impermeable. Por tanto, Asunción no es un sistema cerrado y la señal puede estar forzada por transporte regional y remoto **[V]**.

### 5.3 La celda de Asunción

| Atributo | Valor |
|---|---|
| Índice `(i, j)` | (119, 77) |
| Latitud del centro | −25.29287° |
| Longitud del centro | −57.59796° |
| Altitud del terreno (`HGT_M`) | 101.47 m |
| Distancia al centro urbano de referencia | ≈3 km |

No se trata de la estación FIUNA ni de un punto de observación: es la celda de masa del modelo que contiene el área metropolitana. Cualquier serie «de Asunción» es, en rigor, la serie de esta celda (o de un promedio de celdas vecinas si se declara) **[V]/[I]**.

### 5.4 Carácter curvilíneo de la malla

- La latitud varía a lo largo de una fila (p. ej., fila `j=0`: −31.5458 a −31.2425) y la longitud varía a lo largo de una columna.
- El meridiano central `i≈109` tiene longitud constante −58.5°.
- Los meridianos convergen hacia el sur y las paralelas son arcos: es una malla cónica Lambert, no una malla lat-lon regular **[V]**.
- Por tanto, **no debe suponerse** que `dx` en grados es constante ni que una fila es un paralelo. Para cálculos de área o distancia hay que usar la proyección.

---

## 6. Correspondencia con WRF

| Aspecto | WRF d01 | CHIMERE | Correspondencia |
|---|---|---|---|
| Malla horizontal escalonada | 220 × 200 | — | [V] |
| Celdas de masa | 219 × 199 | 219 × 199 | Idéntica [V] |
| Resolución | 9 000 m | 9 000 m | Idéntica [V] |
| Proyección | Lambert conformal | Lambert conformal | Idéntica [V] |
| `ref_lat`, `ref_lon` | −23.5, −58.5 | −23.5, −58.5 | Idéntica [V] |
| `truelat1`, `truelat2` | −15, −30 | −15, −30 | Idéntica [V] |
| `stand_lon` | −58.5 | −58.5 | Idéntica [V] |
| Niveles verticales | 44 | 15 | Reducción [V] |
| Acoplamiento | — | `Online=0`, `Cpl_case=1` | Offline unidireccional [V] |

**Lectura [V]:** CHIMERE no crea una malla propia; hereda la malla WRF d01 y la usa como dominio de química y transporte. La reducción vertical de 44 a 15 capas se hace por interpolación a una coordenada sigma-presión con techo en 300 hPa y primera interfaz en 998 hPa (ver `UNIDAD_03.md`).

**Consecuencia temporal [V]:** WRF entrega estados `00:00–23:00`; CHIMERE entrega `01:00–00:00`. La correspondencia correcta es por instante físico, no por índice. Un `wrfout` de `2020-09-02 00:00` se alinea con el `_out` de `2020-09-01` en su registro 24, no con el primero del `_out` de `2020-09-02`.

**Diferencia de conteo [V]:** WRF conserva un `wrfout` adicional del extremo final (p. ej., E02 tiene 11 archivos y E10 tiene 18), porque su último archivo contiene un único estado en el instante de cierre. CHIMERE no necesita ese archivo extra: su último `_out` diario ya termina en `D_fin 00:00`. Por eso CHIMERE tiene un archivo menos que WRF en cada episodio (E02: 10 vs 11; E10: 17 vs 18; E13: 33 vs 34). No es una pérdida de cobertura: es la misma serie, representada con otra convención de archivo.

---

## 7. Distinciones horario / diario / episódico

| Nivel | Unidad | Definición | Ejemplo |
|---|---|---|---|
| Estado | 1 registro | Una hora simulada | `2020-09-02 13:00` |
| Archivo diario | 24 estados | Un día de simulación | `2020090200_24_out.nc` |
| Día nominal | 24 h | Periodo `D 01:00 → D+1 00:00` | Día 2020-09-02 |
| Episodio | N días | Periodo nominal del episodio | E13: 33 días |
| Campaña | 15 episodios | 2019–2020 | E01–E15 |

**Advertencia [V]:** «N días» de un episodio = «N archivos» = «24N estados». No hay un estado diario adicional. El `end` y la `dep` son productos de 6 h y no cambian el conteo horario de `_out`.

---

## 8. Diferencias temporales entre episodios

| Ep. | Días | Estados | Particularidad temporal |
|---|---:|---:|---|
| E01 | 7 | 168 | Semana completa |
| E02 | 10 | 240 | 10 días, no 7 |
| E03 | 7 | 168 | Comparte el día 12 con E04 |
| E04 | 8 | 192 | Solapa 24 h con E03 |
| E05 | 7 | 168 | — |
| E06 | 7 | 168 | — |
| E07 | 7 | 168 | — |
| E08 | 7 | 168 | Cruza el año 2019→2020; tres configuraciones |
| E09 | 7 | 168 | — |
| E10 | 17 | 408 | 17 días; tres reinicios |
| E11 | 7 | 168 | — |
| E12 | 7 | 168 | Reinicio diario |
| E13 | 33 | 792 | 33 días; cadena de reinicio diario; el más largo |
| E14 | 7 | 168 | — |
| E15 | 7 | 168 | Un `_start` el 2020-11-26 |

**Lectura [V]:** la mayoría son semanas de 7 días; E02 (10), E04 (8), E10 (17) y E13 (33) son las excepciones. La duración no es homogénea, lo que afecta a cualquier estadística que agregue episodios sin ponderar.

---

## 9. Síntesis de hallazgos

1. **Cobertura temporal completa y continua:** 3 456 estados horarios únicos en 144 archivos.
2. **Convención `D 01:00 → D+1 00:00`:** no es un detalle menor; cambia el emparejamiento con WRF y con observaciones.
3. **Tres frecuencias distintas:** horaria (`out`, aux), 6-h (`dep`, `end`), instantánea (`start`).
4. **Dominio regional único:** Lambert 219×199×15, 9 km, sin anidamiento.
5. **Asunción es una celda (119, 77), no el sistema:** el dominio cubre el sur de Sudamérica y está forzado por bordes laterales.
6. **Correspondencia horizontal exacta con WRF d01:** misma malla y proyección; solo cambia la vertical.
7. **E03/E04 comparten 24 h físicas:** 145 días atribuidos sobre 144 archivos.
8. **Duración heterogénea:** de 7 a 33 días; no tratar todos los episodios como muestras equivalentes.

---

## 10. Limitaciones

- No se verificó la calidad física de la serie ni el spin-up de cada episodio.
- No se comprobó la alineación temporal contra observaciones; solo la estructura interna.
- No se calcularon áreas de celda ni promedios espaciales; se usó `dx` nominal.
- No se abrieron los 144 archivos completos; la continuidad se verificó en muestras y en la estructura de nombres.
- No se estudiaron los archivos `end`/`start` más allá de su estructura temporal.
- No se evaluó la factibilidad de una simulación anual.
- No se generaron figuras, no se transfirieron datos de simulación, no se modificaron datos y no se hizo commit.
