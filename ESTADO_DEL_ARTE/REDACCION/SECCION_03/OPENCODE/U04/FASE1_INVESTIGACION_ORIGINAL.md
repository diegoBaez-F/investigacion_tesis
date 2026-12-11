# FASE 1 — Investigación independiente de las fuentes primarias (U04)

**Unidad:** U04 — Peña-Ancavil et al. (2026) y Musa Milli (2026)
**Agente:** OpenCode, modelo `glm-5.4` (proveedor `opencode-go`)
**Fecha:** 2026-12-11
**Carácter del documento:** lectura independiente de las fuentes primarias, redactada **antes** de consultar el manuscrito, la bibliografía, las notas de revisión personal y cualquier producto de CODEX/U04. Este documento no se modificará después de la auditoría del manuscrito.

## 0. Alcance, método y limitaciones de la primera lectura

### 0.1. Qué se hizo

| Actividad | Peña-Ancavil et al. (2026) | Milli (2026) |
|---|---|---|
| Lectura textual íntegra | Sí, 9 páginas (extracción `pdftotext -layout`, las 9 páginas) | Sí, 23 páginas (extracción `pdftotext -layout`, las 23 páginas) |
| Inspección visual de figuras | Sí: Fig. 1, 2, 3 y 4 (páginas renderizadas a 110–300 ppp) | Sí: Fig. 1 a 9 (páginas renderizadas a 100–260 ppp) |
| Inspección visual de tablas | Sí: Tablas 1 a 4 | Sí: Tablas 1 a 7 |
| Código | No hay código ni declaración de disponibilidad en la publicación | Sí: script de 1085 líneas leído íntegramente; cuaderno comparado con el script |
| Verificación de huellas | SHA-256 local = SHA-256 del PDF oficial de LACCEI | SHA-256 local = SHA-256 del PDF editorial de Dergipark |
| Comprobaciones numéricas propias | Consistencia interna RMSE/R²; diferencias entre modelos | Recálculo de porcentajes y medianas desde Tabla 5; recuento de cifras documentales en el CSV de UCI |

### 0.2. Limitaciones declaradas

1. **SINCA (estación 262).** El sitio `https://sinca.mma.gob.cl/index.php/estacion/index/id/262` respondió HTTP 403 con dos mecanismos distintos de descarga. No se intentó eludir el bloqueo. Los datos de la estación (acreditación, técnica de medición, rango, inicio de operación) se consignan como **evidencia textual de la publicación**, no como dato verificado en la fuente operacional.
2. **Peña-Ancavil et al.: ausencia de materiales complementarios.** La publicación no declara código, datos procesados ni resultados por origen. Todo lo relativo a su implementación efectiva se apoya en el texto y en huellas numéricas de las tablas; nada pudo comprobarse en código.
3. **Milli: resultados no archivados.** El archivo de Zenodo contiene seis archivos de código y documentación, sin tablas de resultados ni pronósticos. El cuaderno archivado no conserva salidas. Los valores de las Tablas 4 a 7 no se contrastaron con productos archivados; se verificó su consistencia interna y se recalcularon los porcentajes y medianas.
4. **Sin ejecución.** No se ejecutó el script de Milli ni ningún entrenamiento. Las únicas computaciones propias fueron: (i) recuento de cifras ya publicadas sobre el CSV de UCI; (ii) cálculo de los coeficientes del filtro de Savitzky–Golay; (iii) operaciones aritméticas sobre valores publicados.
5. **Lectura de valores en figuras.** La transcripción de la Fig. 5 de Milli (mapa de calor con asteriscos) se hizo sobre un recorte a 260 ppp. Los valores coinciden con el recálculo desde la Tabla 5 dentro del redondeo, salvo donde se indica.

### 0.3. Convención de marcas de evidencia

- **[T]** evidencia textual (cita o paráfrasis de la publicación, con página impresa y página PDF).
- **[V]** evidencia visual (figura o tabla inspeccionada como imagen).
- **[C]** evidencia de código (archivo y líneas del archivo archivado en Zenodo).
- **[R]** reconstrucción matemática o aritmética propia.
- **[I]** interpretación propia.
- **[U]** incertidumbre: no determinable con la evidencia disponible.

En Peña-Ancavil et al. la página impresa coincide con la página PDF (1–9). En Milli la página PDF 1 es la impresa 523; página impresa = página PDF + 522.

---

## 1. Identificación y huellas

### 1.1. Peña-Ancavil et al. (2026)

| Campo | Valor | Marca |
|---|---|---|
| Título | PM2.5 Forecasting in an Urban Environment: A Multi-Horizon Comparison of Statistical and Deep Learning Models in Santiago, Chile | [T] p. 1 |
| Autores | Eliecer Peña-Ancavil, Carla Angulo, Patricio Puebla, Cristopher Contreras, Valentina Da-Costa-Vellozo | [T] p. 1 |
| Filiación | Universidad Bernardo O'Higgins, Chile (todas las firmas) | [T] p. 1 |
| Acta | 24th LACCEI International Multi-Conference for Engineering, Education, and Technology, Santiago-Chile, 15–17 de julio de 2026 | [T] pie de página |
| ISBN / ISSN | 978-628-96613-3-0 / 2414-6390 | [T] p. 1 |
| DOI | 10.18687/LACCEI2026.1.1.2736 | [T] p. 1 |
| Extensión | 9 páginas, 22 referencias | [T] |
| SHA-256 ejemplar local | `24955486ff6c7a3578574f43ce68537fc0668b81fab4fd0c9d08e5a1cebe85ba` | verificado |
| SHA-256 PDF oficial LACCEI | idéntico al local (descargado el 2026-12-11 de `laccei.org/LACCEI2026-Chile/full-papers/Contribution_2736_final_a.pdf`) | verificado |
| Metadatos PDF | Título «IEEE Conference Paper Template», autor «Max», creado 2026-05-04 (Word) | residual de plantilla; sin relevancia científica |

### 1.2. Milli (2026)

| Campo | Valor | Marca |
|---|---|---|
| Título (PDF y ficha) | Data Preprocessing and Evaluation Pitfalls in Multivariate Time Series Forecasting | [T] p. 523 |
| Autor único | Musa Milli, National Defence University, Turkish Naval Academy, Department of Computer Engineering, Estambul | [T] p. 523 |
| Revista | Journal of Naval Sciences and Engineering, vol. 22, n.º 2, pp. 523–545, ISSN 1304-2025 | ficha Dergipark |
| DOI | 10.56850/jnse.2053286 | [T] y ficha |
| Fechas | Recibido 02.10.2026; revisado 16.10.2026; aceptado 01.11.2026; publicación 2026-12-03 (ficha) | [T] p. 523; ficha |
| Declaración de IA generativa | El autor declara el uso de Claude (Anthropic) para el código, la redacción y la revisión de referencias | [T] p. 542 |
| SHA-256 ejemplar local | `75998c3ea8b0fc81e9d7fa2a5de15ad4360a235303fc27c8b5ef77269dedd0df` | verificado |
| SHA-256 PDF editorial | idéntico al local (descargado de `dergipark.org.tr/en/download/article-file/6509358`) | verificado |

**Discrepancia de título entre publicación y materiales complementarios.** El archivo de Zenodo, el archivo `CITATION.cff`, el `README.md` y la cabecera del script titulan el trabajo «Data Preprocessing and **Data Leakage** in Multivariate Time Series Forecasting». El título publicado es «Data Preprocessing and **Evaluation Pitfalls** in Multivariate Time Series Forecasting». El nombre del repositorio GitHub es `Data-Preprocessing-and-Data-Leakage`. La fecha de publicación del registro Zenodo (2026-10-02) coincide con la fecha de recepción del manuscrito, lo que sugiere que el archivo se depositó con el envío y no se actualizó tras la revisión; esta es una inferencia [I].

### 1.3. Código de Milli: versiones examinadas

| Fuente | Identificador | Contenido |
|---|---|---|
| Zenodo, versión | DOI 10.5281/zenodo.23096834, `v1.0.0`, publicado 2026-10-02, licencia MIT | archivo zip de 41 414 bytes, MD5 `8390157fdaf83bf25fb9cd2d17553cd8` (coincide con el registrado) |
| Zenodo, relación | `isSupplementTo` → `github.com/millimusa/Data-Preprocessing-and-Data-Leakage/tree/v1.0.0` | confirmado |
| GitHub, etiqueta | `v1.0.0` → commit `95343e9b4d51609c1653f9a550e1496f9b8a6f58` | seis archivos, SHA-256 idénticos archivo por archivo al zip de Zenodo |
| GitHub, `main` | commit `7b0291420127a9bf4b0c3a74c5f81aab1468269c` (2026-10-02T06:55Z) | difiere de la etiqueta **solo** en `README.md` (se añade la insignia del DOI de Zenodo) |

Contenido del archivo archivado: `CITATION.cff`, `LICENSE`, `PM25_preprocessing_study.ipynb` (65 601 bytes), `pm25_preprocessing_study.py` (53 059 bytes), `README.md`, `requirements.txt`. El cuaderno tiene dos celdas (una de texto y una de código); el código de la celda es idéntico al script y no conserva salidas. Huellas SHA-256: script `3d7d68c8…8b380f`; cuaderno `01afcff6…2810c`.

El `README.md` de la rama `main` enlaza la insignia al DOI `10.5281/zenodo.23096833` (identificador distinto del citado en la publicación, `…96834`); no se comprobó si corresponde al DOI de concepto [U].

### 1.4. Datos de Milli

Conjunto «Beijing PM2.5» del UCI Machine Learning Repository (DOI 10.24432/C5JS49, CC BY 4.0), presentado por Liang et al. (2015). Archivo `PRSA_data_2010.1.1-2014.12.31.csv`, SHA-256 `4127f868775e31b3956522adc0ec75af8937dde6a3896e8beed3a376c6d27f1c`. Contiene 43 824 registros horarios regulares del 01-01-2010 00:00 al 31-12-2014 23:00, con las columnas `No, year, month, day, hour, pm2.5, DEWP, TEMP, PRES, cbwd, Iws, Is, Ir`.

---

## 2. Peña-Ancavil et al. (2026)

### 2.1. Objetivos y observaciones

| Elemento | Contenido | Marca / localizador |
|---|---|---|
| Problema | Comparar familias de modelos para el pronóstico univariado de PM₂,₅ diario en una estación urbana de Santiago de Chile, en varios horizontes, bajo condiciones homogéneas | [T] p. 1–2 |
| Aporte declarado | No propone una arquitectura nueva; aporta un *benchmark* controlado y cronológicamente consistente | [T] p. 1 |
| Variable objetivo | Promedio por día calendario de las concentraciones horarias (ecuación 1: `y_d = (1/n_d) Σ_{t∈D_d} x_t`) | [T] p. 2, ec. (1) |
| Estación | La Florida (Acreditada), comuna de La Florida, Región Metropolitana; operada por el Ministerio del Medio Ambiente | [T] p. 2, ref. [10] |
| Instrumentación | Atenuación de radiación beta; rango 4 a 1000 µg/m³ | [T] p. 2 |
| Historia de la estación | Acreditada desde el 27-09-2024; transmisión en línea; inicio de operación 24-03-1997; registros horarios de MP2,5 desde el 01-01-2000 | [T] p. 2 |
| Período analizado | 01-01-2010 a 31-12-2025 | [T] p. 2 |
| Frecuencia original | Horaria | [T] p. 2 |
| Agregación | Diaria, por día calendario | [T] p. 2 |
| Predictores | Ninguno externo: solo el historial de la propia serie diaria | [T] p. 3, §II.D |
| Horizontes | 1, 7, 14, 21 y 28 días | [T] p. 2–3 |
| Modelos | Seasonal Naive semanal, ARIMA, SARIMA, LSTM | [T] p. 1 |
| Métricas | RMSE y R² | [T] p. 5, ec. (15) y (16) |

**Concentraciones horarias y promedios diarios.** La publicación distingue de manera explícita tres magnitudes: la observación horaria `x_t`, el promedio por día calendario `y_d` (variable modelizada) y el promedio móvil de 24 horas sobre el que se definen los umbrales regulatorios. Los autores señalan que los umbrales operativos (alerta 80–109, preemergencia 110–169, emergencia ≥ 170 µg/m³) se usan solo como marco interpretativo y no como variable de entrenamiento ni criterio de clasificación [T] p. 2.

**Representatividad de los promedios.** La ecuación (1) divide por `n_d`, el número de horas disponibles en el día. No se documenta un mínimo de horas válidas para que el día se considere representativo, ni se informa la distribución de `n_d` [U].

### 2.2. Preprocesamiento (procedimiento declarado)

Pasos declarados [T] p. 2, §II.B:

1. Carga desde archivos separados para entrenamiento, validación y prueba; se conservan las columnas comunes.
2. Comprobación de índice temporal tipo `DatetimeIndex`; eliminación de registros con fechas inválidas; ordenamiento; conversión a numérico.
3. Agregación a promedios diarios.
4. Reindexación a frecuencia diaria y tratamiento de faltantes «dentro de cada bloque temporal»: interpolación temporal, seguida de *forward fill* y *backward fill*, hasta obtener una serie continua «apropiada para la construcción de ventanas deslizantes en el LSTM».
5. Se conservan la versión original y la versión rellenada.

Lo que **no** se documenta: método exacto de interpolación, límite de longitud de hueco interpolable, tratamiento del primer y el último día de cada bloque, número de días faltantes por bloque, si las métricas se calculan contra la serie original o contra la rellenada, y qué series (original o rellenada) recibieron ARIMA y SARIMA. El texto atribuye la serie regularizada explícitamente al LSTM y dice que los modelos directos se entrenaron «sobre la serie diaria regularizada» [T] p. 5; para ARIMA y SARIMA no hay mención explícita [U].

### 2.3. Disponibilidad temporal del relleno

**Reconstrucción matemática [R].** Sean `a < t < b` fechas con observación que delimitan un hueco.

- Interpolación lineal temporal: `ŷ_t = y_a + (y_b − y_a)·(t − a)/(b − a)`. Depende de `y_b`, observada después de `t`. La fecha de disponibilidad efectiva de `ŷ_t` es `b`.
- *Forward fill*: `ŷ_t = y_a`; disponible desde `a`. No incorpora información posterior.
- *Backward fill*: `ŷ_t = y_b`; disponible desde `b`.

**Análisis por bloque [I].**

- Bloque de entrenamiento (2010–2023): el relleno usa observaciones del mismo bloque, todas anteriores a 2024. Ninguna de estas fechas de disponibilidad es posterior a los orígenes de validación (2024) o de prueba (2025). Para la validación y la prueba no hay incorporación de información futura por este motivo.
- Bloque de validación (2024): rellenado por separado. El relleno puede usar observaciones posteriores dentro de 2024. Si los orígenes predictivos se sitúan en 2024, una entrada rellenada en la fecha `t` sería aprovechable en un origen `T` solo si `b ≤ T`.
- Bloque de prueba (2025): misma situación. El relleno «por bloques» garantiza que no entran observaciones de 2025 en el ajuste de 2010–2024, pero **no** garantiza que cada valor rellenado estuviera disponible en cada origen.

**Qué puede comprobarse y qué no.**

| Cuestión | Estado |
|---|---|
| El relleno se aplicó de forma independiente en cada bloque | Declarado [T] p. 2 |
| El relleno usa observaciones posteriores al instante del dato faltante (interpolación, *backward fill*) | Declarado [T] p. 2 |
| En el origen `T`, las entradas rellenadas se construyeron solo con observaciones ≤ `T` | No documentado [U] |
| Los valores de evaluación son observaciones originales o promedios rellenados | No documentado [U] |
| Longitud máxima de hueco rellenada | No documentado [U] |
| Número de días faltantes por bloque | No documentado [U] |

**Criterio aplicado.** Utilizar una observación posterior al dato faltante no constituye fuga por sí mismo. Hay fuga solo si el valor resultante se emplea como entrada o como parámetro en un origen anterior a su fecha de disponibilidad. Cuando el valor rellenado se usa como referencia de evaluación, el fenómeno es distinto: se modifica la variable de verificación, no el predictor. La publicación no permite decidir cuál de estas situaciones ocurre en el bloque de prueba.

### 2.4. Protocolo predictivo

| Elemento | Contenido | Marca |
|---|---|---|
| Partición | Cronológica: entrenamiento 2010–2023; validación 2024; prueba 2025 | [T] p. 3 |
| Selección | Por horizonte, sobre el conjunto de validación | [T] p. 4 |
| ARIMA / SARIMA | Búsqueda sobre combinaciones discretas de órdenes, «complementada» con AIC; configuración distinta por horizonte | [T] p. 4, Tabla 1 |
| LSTM | Búsqueda sobre longitud de ventana, unidades, *dropout*, tamaño de lote y tasa de aprendizaje; *early stopping* | [T] p. 4, Tabla 2 |
| ARIMA / SARIMA en prueba | Reajuste con ventana expansiva: el modelo se reestima en cada origen con todo el historial disponible y luego emite el pronóstico del horizonte | [T] p. 4–5 |
| Seasonal Naive en prueba | Mismos orígenes y horizontes; se reutiliza el patrón semanal observado más reciente; sin ajuste paramétrico | [T] p. 4–5 |
| LSTM en prueba | Red entrenada una vez por horizonte y configuración; evaluación secuencial sobre ventanas deslizantes construidas con el historial disponible en cada origen, sin reentrenamiento completo | [T] p. 4–5 |
| Reconocimiento de los autores | «La comparación no corresponde a una replicación operativa idéntica entre modelos» | [T] p. 5 |

**Actualización de entradas y reajuste de parámetros.** Los tres procedimientos actualizan las entradas en cada origen. Difieren en los parámetros: ARIMA y SARIMA los reestiman en cada origen; LSTM conserva los pesos fijos durante todo 2025; Seasonal Naive no tiene parámetros.

**Predicción directa por horizonte.** Existe una configuración (y, en LSTM, una red) por cada horizonte; no hay recursión del modelo sobre sus propios pronósticos [T] p. 4–5.

**Configuraciones seleccionadas [V].**

Tabla 1 (p. 4):

| Horizonte | ARIMA (p,d,q) | SARIMA (p,d,q)×(P,D,Q,s) |
|---|---|---|
| 1 | (1,0,2) | (1,0,2)×(1,0,0,7) |
| 7 | (2,0,2) | (2,0,2)×(1,1,1,7) |
| 14 | (2,0,2) | (1,0,2)×(1,1,1,7) |
| 21 | (2,0,2) | (2,0,2)×(1,1,0,7) |
| 28 | (2,0,2) | (2,0,2)×(0,1,1,7) |

Tabla 2 (p. 4):

| Horizonte | Retardo (*lookback*) | Unidades | *Dropout* | Lote | Tasa de aprend. |
|---|---|---|---|---|---|
| 1 | 28 | 32 | 0,2 | 32 | 0,001 |
| 7 | 28 | 64 | 0,0 | 32 | 0,001 |
| 14 | 28 | 64 | 0,2 | 32 | 0,001 |
| 21 | 14 | 64 | 0,2 | 32 | 0,001 |
| 28 | 28 | 32 | 0,0 | 32 | 0,001 |

**No documentado [U]:** extensión de la grilla de búsqueda; peso relativo del criterio de validación y del AIC; si ARIMA y SARIMA se ajustaron con datos de validación durante la prueba; si LSTM se reentrenó con entrenamiento más validación; semillas y número de repeticiones; escalado de la entrada de la LSTM; prueba de raíz unitaria que justifique `d = 0` (no se menciona).

### 2.5. Referencia Seasonal Naive

**Ecuación publicada [T] p. 3, ec. (3):** `ŷ_{t+h} = y_{t+h−s}`, con `s = 7`.

**Descripción publicada [T] p. 3 y p. 5:** «asume que el patrón semanal más reciente se repetirá»; «en cada origen, se reutilizó el patrón semanal observado más reciente hasta ese punto»; «no hay estimación paramétrica, pero sí una actualización dinámica del bloque observado usado como plantilla».

**Comprobación de correspondencia [R].** Sea `T = t + h` la fecha objetivo.

| Horizonte | Ecuación (3), lectura literal (`y` = observación) | Descripción (patrón semanal más reciente; recursión) |
|---|---|---|
| 1 | `y_{t−6}` = `y_{T−7}`; observada antes del origen | `y_{T−7}` |
| 7 | `y_t` = `y_{T−7}` | `y_{T−7}` |
| 14 | `y_{t+7}` = `y_{T−7}`; **posterior al origen** | `y_t` = `y_{T−14}` |
| 21 | `y_{t+14}` = `y_{T−7}`; posterior al origen | `y_t` = `y_{T−21}` |
| 28 | `y_{t+21}` = `y_{T−7}`; posterior al origen | `y_t` = `y_{T−28}` |

Para `h ≤ s` ambas lecturas coinciden y la observación empleada es anterior al origen. Para `h > s` divergen. La lectura literal de la ecuación exigiría observaciones posteriores al origen, que no estarían disponibles al emitir el pronóstico; si `y` se interpreta como el pronóstico recursivo, la ecuación equivale a la descripción. **Hay una discrepancia entre ecuación y descripción para `h > s`**; la publicación no resuelve cuál se implementó.

**Huella numérica en las Tablas 3 y 4 [V][R].** El RMSE del modelo de referencia es idéntico en `h = 1` y `h = 7` (14,24 en ambos) y también su R² (0,138 en ambos). Con un mismo conjunto de fechas objetivo, la formulación recursiva produce exactamente el mismo pronóstico en ambos horizontes (`y_{T−7}`), lo que explica la igualdad. La lectura literal producirría en cambio tres valores iguales (`h = 7`, 14 y 21), patrón que no se observa (14,24; 14,01; 14,80). Los datos publicados son compatibles con la descripción y no con la lectura literal de la ecuación. Esta compatibilidad es una inferencia: no identifica la implementación efectiva y podría deberse a otra construcción equivalente [I][U].

**Persistencia simple y persistencia estacional.** Con `s = 7`, el pronóstico a un día usa `y_{T−7}`, es decir, el valor de la semana anterior, y no la última observación. No es persistencia simple. La publicación no incluye una referencia de persistencia simple, por lo que no puede saberse cuánto del error del modelo de referencia se debe a prescindir de los seis días más recientes [I].

### 2.6. Resultados

**Tabla 3 [V] p. 6 — RMSE (µg/m³), conjunto de prueba.**

| Modelo | 1 d | 7 d | 14 d | 21 d | 28 d |
|---|---|---|---|---|---|
| LSTM | 7,61 | 11,09 | 11,39 | 12,17 | 12,98 |
| ARIMA | 7,78 | 11,39 | 11,86 | 12,59 | 13,33 |
| SARIMA | 7,82 | 11,49 | 11,99 | 13,37 | 13,37 |
| Seasonal Naive | 14,24 | 14,24 | 14,01 | 14,80 | 16,13 |

**Tabla 4 [V] p. 6 — R².**

| Modelo | 1 d | 7 d | 14 d | 21 d | 28 d |
|---|---|---|---|---|---|
| LSTM | 0,754 | 0,477 | 0,449 | 0,371 | 0,284 |
| ARIMA | 0,743 | 0,449 | 0,402 | 0,327 | 0,245 |
| SARIMA | 0,740 | 0,439 | 0,390 | 0,241 | 0,240 |
| Seasonal Naive | 0,138 | 0,138 | 0,167 | 0,070 | −0,106 |

**Verificaciones [R].**

1. *Consistencia interna.* Si R² = 1 − SSE/SST, entonces MSE/(1 − R²) = SST/n. Con las cifras publicadas ese cociente vale entre 235,2 y 235,7 en las 20 celdas (media 235,3; desviación típica ≈ 15,3 µg/m³). Las dos tablas son mutuamente consistentes, y el R² se calcula con la media de los valores observados del conjunto evaluado. La dispersión es la misma en los cinco horizontes, lo que es compatible con un conjunto de fechas objetivo común a todos los modelos y horizontes; no lo demuestra, porque conjuntos distintos podrían tener varianzas parecidas.
2. *Orden de desempeño.* LSTM < ARIMA < SARIMA en RMSE en los cinco horizontes; el modelo de referencia es el peor en todos. En R² el orden es el mismo.
3. *Diferencias LSTM frente a ARIMA.* 0,17; 0,30; 0,47; 0,42; 0,35 µg/m³ (2,2 %; 2,6 %; 4,0 %; 3,3 %; 2,6 % del RMSE de ARIMA). Frente a SARIMA: 0,21; 0,40; 0,60; 1,20; 0,39 µg/m³ (2,7 % a 9,0 %). Frente al modelo de referencia: entre 2,62 y 6,63 µg/m³ (18 % a 47 %).
4. *SARIMA frente a ARIMA.* SARIMA no mejora a ARIMA en ningún horizonte; la mayor diferencia es 0,78 µg/m³ en 21 días.
5. *Deterioro con el horizonte.* El RMSE de LSTM pasa de 7,61 a 12,98 entre 1 y 28 días (+71 %). El del modelo de referencia no es monótono (14,24; 14,24; 14,01; 14,80; 16,13).

**Diferencia cuantitativa y significación estadística.** La publicación no informa pruebas de significación, intervalos de confianza ni repeticiones. Las diferencias entre LSTM y ARIMA (0,17 a 0,47 µg/m³) son mejoras cuantitativas; su significación estadística no puede establecerse a partir de la publicación.

**Figuras sobre máximos de concentración [V].**

- Fig. 3 (p. 7): subperíodo de prueba del invierno de 2025, eje temporal aproximado de junio a septiembre de 2025, horizonte de 14 días. Los modelos siguen la evolución general y ninguno reproduce los máximos abruptos (valores observados de hasta cerca de 80–90 µg/m³ en el tramo representado).
- Fig. 4 (p. 7): diagramas de dispersión observado frente a predicho, horizonte de 14 días. Los tres modelos tienden a comprimir el rango dinámico en las concentraciones altas.
- El texto de la página 6 limita expresamente estas apreciaciones al invierno de 2025 y al horizonte de 14 días. No hay evidencia gráfica para otros horizontes ni para otros subperíodos.

**Fig. 1 [V].** Bloques de entrenamiento (2010–2023), validación (2024) y prueba (2025). El análisis de píxeles sobre la imagen sitúa el inicio del bloque naranja en la división 2023/2024 y el bloque verde entre 2025,0 y 2026,0, de acuerdo con el texto.

**Limitaciones declaradas por los autores [T] p. 8.** Una sola estación; formulación estrictamente univariada; objetivo construido con promedios por día calendario frente al criterio regulatorio de 24 horas móviles; pronósticos puntuales sin incertidumbre.

---

## 3. Milli (2026)

### 3.1. Identidad, objetivo y datos

**Problema.** Medir el efecto de cinco etapas de preprocesamiento sobre la exactitud de diez modelos de pronóstico, separándolo del efecto de la familia del modelo, y medir la diferencia entre puntuar contra la serie preprocesada y contra las observaciones originales [T] p. 524.

**Datos [T] p. 526–527, Tabla 1.** PM₂,₅ horario medido en la Embajada de los Estados Unidos en Pekín; meteorología del Aeropuerto Internacional de Beijing Capital. Período del 01-01-2010 al 31-12-2014 (43 824 horas); el análisis comienza el 02-01-2010 (43 800 horas). Variables: PM₂,₅ (objetivo), DEWP (punto de rocío), TEMP, PRES, Iws (velocidad del viento acumulada), Is e Ir (horas acumuladas de nieve y de lluvia), cbwd (dirección combinada del viento: NE, NW, SE, cv).

**Comprobación en el CSV de UCI [R].**

| Cifra publicada | Valor publicado | Recuento propio |
|---|---|---|
| Registros / desde 02-01-2010 | 43 824 / 43 800 | 43 824 / 43 800 |
| PM₂,₅ faltante desde 02-01-2010 | 2 043 (4,7 %) | 2 043 (4,66 %) |
| Huecos | 213 | 213 |
| Huecos de una hora | 112 | 112 |
| Huecos de más de un día | 20 | 20 |
| Hueco más largo | 155 h | 155 h |
| Faltantes anuales | 5,6–8,3 % (2010–2012); 0,9 % (2013); 1,1 % (2014) | 7,38; 8,31; 5,57; 0,94; 1,13 |
| Horas de entrenamiento / prueba | 35 040 / 8 760 | 35 040 / 8 760 |
| Prueba con PM₂,₅ observado | 8 661 | 8 661 |
| Huecos en el período de entrenamiento | 178 | 178 |
| Meteorología completa | sí | 0 faltantes |
| Rango de PM₂,₅ | 0 a 994 | 0 a 994 |
| Media (SD) | 98,6 (92,1) | 98,6 (≈92,1) |
| Entrenamiento: mediana, media, asimetría | 73; 98,8; 1,81 | 73; 98,8; 1,81 |
| Valores > 590 µg/m³ | todos los años | 2010–2014 |
| Prueba: mínimo; horas ≤ 5 µg/m³; ceros | 2; 85; 0 | 2; 85; 0 (dos ceros en entrenamiento) |
| Reparto de cbwd | SE 34,9; NW 32,3; cv 21,4; NE 11,4 | idéntico |
| Autocorrelación (retardos 1, 6, 24) | 0,96; 0,74; 0,39 | 0,96; 0,74; 0,39 |

Todas las cifras documentales se reproducen.

**Tarea.** Pronóstico de PM₂,₅ con una hora de anticipación a partir de las 24 horas previas [T] p. 527.

### 3.2. Diseño de evaluación

| Elemento | Contenido | Marca |
|---|---|---|
| Partición | Entrenamiento: 02-01-2010 a 31-12-2013 (35 040 h). Prueba: 2014 (8 760 h; 8 661 con observación) | [T] p. 527; [C] `TEST_START`, líneas 77, 291 |
| Validación interna | Solo redes profundas: último 10 % de las ventanas de entrenamiento (del 08-08-2013 al 31-12-2013) para *early stopping* | [T] p. 528; [C] `VAL_FRAC`, líneas 78, 383–385 |
| Parámetros de preprocesamiento | Estimados en todo el período de entrenamiento, incluidas las ventanas de validación | [T] p. 528; [C] líneas 302–321 |
| Diseño | Un factor a la vez alrededor de una tubería de referencia; 17 configuraciones | [T] p. 528; [C] `build_configs`, líneas 484–499 |
| Ejecuciones | 17 × 10 − 3 = 167 (ARIMAX no se combina con suavizado de entradas) | [T] p. 528 |
| Hiperparámetros | Fijos en todas las configuraciones | [T] p. 530, Tabla 3 |
| Referencia | Persistencia: último valor observado | [T] p. 527, Tabla 3; [C] línea 538 |
| Métricas | MAE, RMSE, MAPE contra observaciones originales, `n = 8 661` | [T] p. 531–532; [C] `scores`, líneas 460–465 |
| Significación | Diebold–Mariano sobre diferencias de error absoluto; Newey–West con núcleo Bartlett y retardo 10; corrección de Harvey et al.; Holm por modelo | [T] p. 532; [C] líneas 468–511 |

**Configuraciones.** Referencia: interpolación lineal, sin tratamiento de anomalías, *one-hot*, min-max, sin suavizado. Alternativas: imputación (media, KNN), anomalías (z, IQR, Isolation Forest), codificación (etiqueta, objetivo), normalización (ninguna, z, robusta), suavizado de la serie (media móvil, suavizado exponencial, Savitzky–Golay) y suavizado de solo entradas (los mismos tres) [C] líneas 93–102.

**¿Reciben los modelos las mismas variables?** No. Los autores lo declaran como quinta limitación [T] p. 541.

| Familia | Entradas | Localizador |
|---|---|---|
| Modelos tabulares (LR, DT, RF, XGBoost, kNN) | 24 retardos de PM₂,₅ + meteorología y viento en el origen + 4 términos calendario de la hora objetivo (35 o 38 características) | [C] `make_windows`, línea 336 |
| Redes (1D-CNN, LSTM, GRU) | Secuencia de 24 vectores horarios con PM₂,₅, meteorología, viento y calendario de cada hora | [C] líneas 337–338 |
| ARIMAX | Meteorología y viento en el origen + calendario de la hora objetivo, como regresores de un modelo con errores ARMA | [C] `arimax_exog`, líneas 401–405 |
| Prophet | Retardos 1, 2, 3 y 24 h de PM₂,₅ + meteorología y viento en el origen + estacionalidades propia | [C] líneas 438–454 |

Las redes ven 24 horas de historia meteorológica; los tabulares solo los valores en el origen. Las redes no reciben los términos calendario de la hora objetivo; los tabulares sí.

**Hiperparámetros verificados en código [C] líneas 346–379 y Tabla 3 [V] p. 531.** LR por mínimos cuadrados ordinarios; árbol CART con profundidad máxima 12 y mínimo 20 muestras por hoja; RF con 150 árboles, profundidad 20, mínimo 5 por hoja y 33 % de características por división; XGBoost con 500 rondas, tasa 0,05, profundidad 6, submuestreo 0,8 por filas y columnas; kNN con k = 10 y distancia euclídea; 1D-CNN con dos convoluciones de 64 filtros de ancho 3 y capa densa de 64; LSTM y GRU de 64 unidades; salida lineal; Adam con tasa 0,001; lote 512; pérdida cuadrática; máximo 50 épocas; paciencia 5; promedio de tres semillas. ARIMAX(3,0,2) con constante, seleccionado por AIC entre p ∈ {1,2,3} y q ∈ {0,1,2} sobre la configuración de referencia; parámetros estimados en entrenamiento y mantenidos fijos durante la prueba. Pronósticos negativos recortados a cero.

### 3.3. Entradas, etiquetas y verificadores

**Matriz por configuración [C] `preprocess`, líneas 290–327.**

| Configuración | Serie de entrada (24 retardos) | Objetivo de entrenamiento | Escala | Pronóstico | Verificación real | Verificación aparente | Máscara |
|---|---|---|---|---|---|---|---|
| Referencia | z sin suavizar | z(t+1) | min-max de `y_clean` de entrenamiento | inversa + recorte | observación original | igual a la real | 8 661 h observadas |
| Imputación (media, KNN) | idéntica; solo cambia la serie de entrenamiento imputada | idéntico | idéntica | idéntico | observación original | igual a la real | idéntica |
| Anomalías (z, IQR, IF) | valores marcados sustituidos por el último no marcado | idéntico (serie limpiada) | ajustada sobre la serie limpiada de entrenamiento | inversa + recorte | observación original | serie limpiada de prueba | idéntica |
| Codificación | idéntica; cambia la representación del viento | idéntico | idéntica | idéntico | observación original | igual a la real | idéntica |
| Normalización | idéntica en contenido; cambia la escala | idéntico | según opción | inversa + recorte | observación original | igual a la real | idéntica |
| Suavizado de la serie | serie suavizada | valor suavizado (t+1) | idéntica | inversa + recorte | observación original | serie suavizada de prueba | idéntica |
| Suavizado de solo entradas | serie suavizada | valor sin suavizar (t+1) | idéntica | inversa + recorte | observación original | igual a la real | idéntica |

`z` es la serie limpiada escalada; `y_clean` es la serie en unidades físicas tras imputación y sustitución de anomalías.

**Modalidades *series mode* e *input mode* [C] líneas 322–325.** En la modalidad de serie, la serie suavizada aporta las entradas y los objetivos de entrenamiento. En la modalidad de entradas, solo se suavizan los retardos de entrada y el modelo aprende a predecir valores sin suavizar. El suavizado se aplica sobre la serie ya escalada, en una sola pasada sobre entrenamiento y prueba, con lo que el estado del filtro arrastra desde el final del entrenamiento hacia 2014.

**Verificación alternativa [C] líneas 560, 594.** Las puntuaciones reales y aparentes emplean **las mismas predicciones `yhat`** y **la misma máscara** (horas con observación). Solo cambia la serie de referencia: `Y_TEST` (observación original) o `y_app` (serie preprocesada de prueba, devuelta a unidades físicas). Cambiar la variable de verificación no introduce información futura en el predictor.

Para las configuraciones de imputación, codificación y normalización, la serie preprocesada de prueba coincide con la observación original en las horas observadas, de modo que la puntuación aparente iguala a la real. La diferencia aparente–real solo existe para las configuraciones de anomalías y de suavizado de la serie, como afirma la publicación [T] p. 532.

### 3.4. Tratamiento de faltantes

| Método | Definición | Población de ajuste | Localizador |
|---|---|---|---|
| Media | Media de los valores observados de entrenamiento | entrenamiento | [C] línea 211 |
| Lineal | `interpolate(method="linear", limit_direction="both")` sobre la serie de entrenamiento | entrenamiento | [C] línea 213 |
| KNN | `KNNImputer(n_neighbors=5)` sobre una matriz con PM₂,₅ y 14 columnas de contexto (6 meteorológicas, 4 *one-hot* de viento, 4 calendario), estandarizadas con media y desviación calculadas ignorando faltantes | entrenamiento | [C] líneas 214–219 |

- **Donantes del KNN:** horas de entrenamiento con PM₂,₅ presente. La distancia se calcula en el espacio de contexto; no hay restricción temporal entre receptor y donante, pero los donantes pertenecen siempre al período de entrenamiento.
- **Interpolación lineal en entrenamiento:** usa observaciones posteriores al hueco dentro del entrenamiento y rellena hacia atrás los faltantes iniciales. Afecta a las muestras de entrenamiento (un retardo interpolado en el origen `t` contiene información de después de `t`), no a la prueba.
- **Prueba:** en todas las configuraciones los huecos de las entradas se completan con *forward fill*, inicializado con el último valor de entrenamiento [C] línea 303. Las horas sin observación se excluyen de la puntuación, por lo que la población evaluada es la misma en todas las configuraciones.

El nombre del método no implica fuga. Con el código examinado, ningún procedimiento de imputación utiliza observaciones de 2014.

### 3.5. Detección y sustitución de valores atípicos

| Detector | Definición | Población de ajuste | Umbral superior | Marcado |
|---|---|---|---|---|
| z | \|z\| > 3 | serie de entrenamiento **ya imputada** | 369,0 µg/m³ | 1,8 % |
| IQR | fuera de [Q1 − 1,5·IQR, Q3 + 1,5·IQR] | serie de entrenamiento ya imputada | 297,5 µg/m³ | 3,9 % |
| Isolation Forest | 200 árboles; PM₂,₅, DEWP, TEMP, PRES y log(1 + Iws); contaminación 2 % | entrenamiento estandarizado | sin umbral único | 2,0 % |

Localizadores: [C] `detect_anomalies`, líneas 223–243; llamadas en 302–312.

**Orden de aplicación.** (1) Imputación del entrenamiento. (2) Cálculo de umbrales o ajuste del bosque. (3) Marcado. (4) En entrenamiento, los valores marcados se convierten en faltantes y se reimputan con el método de la primera etapa. (5) En prueba, el valor marcado se sustituye por el último valor no marcado. (6) Codificación, (7) normalización ajustada sobre la serie ya limpiada, (8) suavizado.

**Cuartiles antes o después de completar los faltantes.** Después. El código pasa a `detect_anomalies` la serie `y_tr` ya imputada. Comprobación propia sobre el CSV: sobre los 41 756 valores observados de entrenamiento los umbrales serían 301,5 (IQR) y 373,8 µg/m³; sobre la serie interpolada linealmente son 297,5 y 369,0, exactamente los valores de la Tabla 2 [R].

**Entradas y etiquetas.** La sustitución se aplica a la serie completa antes de construir ventanas; por tanto afecta a los retardos de entrada, a los objetivos de entrenamiento y, en prueba, al estado de ARIMAX.

**Referencia de evaluación.** Real: observación original. Aparente: serie limpiada de prueba.

**Extremos estadísticos y fallos instrumentales.** Los autores distinguen ambas cosas: «un valor en la cola de la distribución no es un fallo por sí mismo» y recomiendan dirigir la detección a fallos concretos (sensor bloqueado, lecturas imposibles, saltos bruscos aislados) [T] p. 539.

**Figura 7 [V] p. 536.** Episodio del 6 al 20 de enero de 2013 (entrenamiento). Los detectores z e IQR marcan el núcleo del episodio (valores de hasta cerca de 800 µg/m³) y la sustitución produce tramos planos o lineales a niveles cercanos a los umbrales. La figura ilustra un episodio de contaminación intenso tratado como atípico.

### 3.6. Filtros de suavizado

| Filtro | Definición | Parámetros | Pesos | Localizador |
|---|---|---|---|---|
| Media móvil | `s_t = (x_t + x_{t−1} + x_{t−2})/3` | ventana 3 h, unilateral | 1/3 cada uno | [T] ec. (1); [C] línea 280 |
| Exponencial | `s_t = α x_t + (1 − α) s_{t−1}` | α = 0,5 | α(1 − α)^j | [T] ec. (2); [C] línea 282 |
| Savitzky–Golay | ajuste cuadrático por mínimos cuadrados a las últimas 23 h, evaluado en el punto más reciente | ventana 23, orden 2, `pos = 22` | ver más abajo | [T] ec. (3); [C] línea 272 |

**Alineación.** Los tres filtros son unilaterales (*trailing*): cada valor depende del instante actual y de los anteriores. No se usaron versiones centradas [T] p. 530.

**Savitzky–Golay [R].** Coeficientes `c_j` para el retardo `j` (0 = valor más reciente): 0,3304; 0,2739; 0,2217; 0,1739; 0,1304; 0,0913; 0,0565; 0,0261; 0; −0,0217; −0,0391; −0,0522; −0,0609; −0,0652; −0,0652; −0,0609; −0,0522; −0,0391; −0,0217; 0; 0,0261; 0,0565; 0,0913. Suma 1,000; suma de cuadrados 0,3304 (coincide con el 0,330 publicado). Es una ventana **unilateral evaluada en el extremo**, no centrada. Contiene pesos negativos y su ganancia máxima es 1,62 (para oscilaciones de unas 22 horas), frente a una ganancia ≤ 1 en los otros dos filtros. Los tres filtros reducen igual el ruido blanco, pero no atenúan por igual las oscilaciones propias de la serie.

**Estado inicial y bordes [C].** Media móvil con `min_periods=1` (los dos primeros valores promedian menos de tres términos). Exponencial con `adjust=False` (`s_0 = x_0`). Savitzky–Golay deja sin suavizar los 22 primeros valores.

**Información temporal.** Cada valor suavizado usa solo el presente y el pasado; un filtro causal es reproducible en el instante del pronóstico. La disponibilidad de la serie suavizada es la de su último dato de entrada. Esto no altera la disponibilidad de la serie que recibe.

**Consecuencias sobre amplitud, desfase y episodios [I].**

- El valor suavizado en `t` contiene la observación `x_t` con peso 1/3 (media móvil), 0,5 (exponencial) o 0,33 (Savitzky–Golay). Como la observación más reciente es la entrada más informativa a una hora vista, el modelo entrenado en la modalidad de serie recibe una versión atenuada y con retardo.
- El objetivo aparente en la hora objetivo `t+1` contiene `x_{t+1}` con esos mismos pesos. Parte de la reducción aparente del error es mecánica: se compara el pronóstico con una magnitud que incluye la propia observación.
- El filtro de Savitzky–Golay amplifica algunas bandas y sobrepasa en los puntos de inflexión, como muestra la Fig. 3 [V] p. 530 (10 al 15 de febrero de 2014). En esa figura la línea verde desciende por debajo de la observación hasta valores próximos a cero y sobrepasa los máximos.
- Los autores explician el retardo por la naturaleza causal del filtro y el sobrepaso por la evaluación en el borde de la ventana [T] p. 539. La afirmación de que el suavizado exponencial «puede invertirse exactamente» es correcta: `x_t = (s_t − (1 − α) s_{t−1})/α`.

### 3.7. Normalización y codificación

| Transformación | Aplicación | Población de estimación | Localizador |
|---|---|---|---|
| Min-max, z, robusta, ninguna | A todas las columnas de entrada (meteorología, viento, calendario) y, por separado, a la serie objetivo | todo el período de entrenamiento | [C] líneas 318–321 |
| Dirección del viento: etiqueta | NE = 0, NW = 1, SE = 2, cv = 3 | sin ajuste | [C] línea 248 |
| Dirección del viento: *one-hot* | cuatro indicadores | sin ajuste | [C] línea 250 |
| Dirección del viento: objetivo | media de PM₂,₅ de entrenamiento (imputado y limpiado) por categoría, contraída hacia la media global con peso 20 h | entrenamiento | [C] líneas 251–256 |
| Calendario | seno y coseno de la hora del día y del día del año | sin ajuste; se escalan con el resto | [C] líneas 196–200 |

Los valores de la codificación objetivo publicados son 89,8; 69,5; 112,3 y 125,9 µg/m³ para NE, NW, SE y cv [T] p. 529.

**Recuperación de unidades.** Los pronósticos se devuelven a µg/m³ con la transformación inversa del escalador del objetivo y luego se recortan a cero, antes de calcular las métricas [C] líneas 574–586.

**Interacción con modelos basados en distancias [I].** El escalador min-max se ajusta en la configuración de anomalías sobre una serie de entrenamiento ya recortada por el umbral. Los valores de prueba por encima del umbral se sustituyen, de modo que toda la serie queda dentro del rango de ajuste. Los autores atribuyen a este mecanismo la mejora de kNN bajo los tres detectores [T] p. 540.

### 3.8. Imputador KNN y predictor kNN

| Aspecto | Imputador KNN | Predictor kNN |
|---|---|---|
| Objetivo | Completar PM₂,₅ faltante en el entrenamiento | Predecir PM₂,₅ en `t+1` |
| Vecinos | 5 | 10 |
| Rasgos | 14 columnas de contexto (meteorología, viento, calendario) estandarizadas | 35 o 38 características escaladas (24 retardos incluidos) |
| Población de referencia | horas de entrenamiento con PM₂,₅ observado | ventanas de entrenamiento |
| Distancia | euclídea que ignora las coordenadas faltantes (*nan_euclidean*) | euclídea |
| Salida | media de los vecinos | media de los vecinos |
| Localizador | [C] líneas 214–219 | [C] línea 359 |

Son procedimientos independientes; comparten el apellido sin compartir rasgos, vecinos ni población.

**Experimento de reconstrucción [T] p. 534; [C] líneas 662–708.** Se eliminan además el 10 %, 20 % o 30 % de las horas de entrenamiento, en huecos con longitudes sorteadas de la distribución empírica de los 178 huecos reales y en posiciones aleatorias; la misma máscara se aplica a los tres métodos. Se mide el error de reconstrucción en las horas enmascaradas y se reentrenan LR, RF, XGBoost y una LSTM con una semilla.

| Tasa añadida | Media | Lineal | KNN |
|---|---|---|---|
| 10 % | 74,7 | 55,6 | 52,3 |
| 20 % | 71,6 | 46,8 | ≈47,4 |
| 30 % | 65,9 | 52,7 | 48,4 |

MAE de reconstrucción en µg/m³. Todos los valores son del texto (p. 534), salvo el de la media con un 20 % (≈71,6), leído en la Fig. 6a; la figura coincide con el texto en los otros ocho puntos.

La KNN reconstruye igual o mejor que la lineal, pero produce peores pronósticos: con un 30 % de horas eliminadas, la lineal cambia el MAE de prueba de LR, RF y XGBoost en −1,5 %, +1,0 % y −0,4 %, frente a +8,3 % a +14,5 % (media) y +12,3 % a +15,0 % (KNN). **Error de reconstrucción y error predictivo son objetivos distintos y aquí ordenan los métodos de forma diferente.**

### 3.9. Resultados y porcentajes

**Pipeline de referencia (Tabla 4 [V] p. 533).**

| Modelo | MAE | RMSE | MAPE % | ΔMAE frente a persistencia |
|---|---|---|---|---|
| LR | 11,76 | 21,38 | 22,37 | −1,7 % |
| DT | 13,03 | 23,11 | 22,46 | +9,0 % |
| RF | 11,77 | 21,28 | 22,53 | −1,6 % |
| XGBoost | 11,73 | 21,44 | 21,13 | −1,9 % |
| kNN | 27,81 | 41,43 | 67,48 | +132,6 % |
| 1D-CNN | 12,64 | 21,40 | 26,19 | +5,7 % |
| LSTM | 11,87 | 20,94 | 21,40 | −0,7 % |
| GRU | 11,86 | 21,10 | 21,56 | −0,8 % |
| ARIMAX | 11,90 | 21,45 | 23,77 | −0,5 % |
| Prophet | 11,94 | 21,47 | 24,10 | −0,1 % |
| Persistencia | 11,96 | 22,14 | 20,43 | — |

**Regla de cálculo verificada [C] línea 627.** Todo porcentaje de cambio es `100·(métrica_variante / métrica_referencia − 1)`, con la referencia del **mismo modelo**. Denominador: MAE del modelo en la tubería de referencia. Signo: positivo empeora. Las medianas son medianas de porcentajes por modelo, no de MAE.

**Medianas recalculadas desde la Tabla 5 [R].**

| Etapa: método | Mediana real (10 modelos) | Publicada | Mediana real sin ARIMAX (9) | Publicada en §4.6 |
|---|---|---|---|---|
| Anomalías: z | +8,9 | +8,9 | +8,3 | — |
| Anomalías: IQR | +32,5 | +32,5 | +32,0 | — |
| Anomalías: Isolation Forest | +3,0 | +3,0 | +2,6 | — |
| Serie: media móvil | +14,3 | +14,3 (Fig. 8) | +14,5 | +14,5 |
| Serie: exponencial | +9,7 | +9,7 (Fig. 8) | +9,0 | +8,9 |
| Serie: Savitzky–Golay | +79,9 | +79,9 | +79,9 | +79,9 |
| Entradas: media móvil | +14,7 | — | +14,7 | +14,7 |
| Entradas: exponencial | +4,1 | — | +4,1 | +4,1 |
| Entradas: Savitzky–Golay | +19,6 | — | +19,6 | +19,6 |

Todas las medianas publicadas se reproducen. La Fig. 8 y §4.3 usan diez modelos; §4.6 usa los nueve que corrieron en ambas modalidades (todos menos ARIMAX, con kNN incluido). Las dos cifras de exponencial en serie (9,7 y 8,9) corresponden a poblaciones distintas, no a un error.

**Efectos aparentes [V] Fig. 8, p. 536.** Medianas del cambio aparente: z −6,7 %; IQR −11,1 %; Isolation Forest −4,3 %; media móvil −54,5 %; exponencial −47,1 %; Savitzky–Golay −48,8 %. No están tabuladas; proceden de la lectura de la figura y coinciden con el texto de las páginas 534 y 537.

**Intervalos por modelo [R], comparables con el texto.**

- z: +6,5 % a +12,4 % en nueve modelos; kNN −11,3 % (texto: −11,4 %; diferencia de redondeo).
- IQR: +29,9 % a +35,1 % en nueve modelos; kNN −6,7 %.
- Isolation Forest: −0,4 % a +5,4 %; kNN −8,6 %.
- Media móvil en serie: +6,7 % a +30,2 %. Exponencial: +5,1 % a +19,2 %. Savitzky–Golay: +70,5 % a +92,7 % en nueve modelos (texto 70,4 %; redondeo); kNN +10,9 %.
- Entradas, media móvil y Savitzky–Golay: +4,2 % a +51,2 % (texto 51,1 %; redondeo).

**Dispersión por etapa (Fig. 9 [V] p. 538).** Medianas: suavizado de la serie 79,9; anomalías 32,5; suavizado de entradas 20,2; imputación 2,8; codificación 0,5; normalización 0,5. Reproducidas desde la Tabla 5 [R]. La Fig. 9 incluye la configuración de referencia como «ninguno» dentro de cada etapa.

**Significación [V] Fig. 5, p. 535.** De las 20 comparaciones de imputación, 16 llevan asterisco, como afirma el texto. No son significativos: z para DT, 1D-CNN, LSTM, GRU y Prophet; Isolation Forest para ningún modelo salvo kNN; DT con media y KNN de imputación.

**Redondeo.** Las diferencias de 0,1 puntos entre el texto y el recálculo (70,4/70,5; 51,1/51,2; −11,4/−11,3; 6,4/6,5) son compatibles con porcentajes calculados sobre valores sin redondear. En la Fig. 5 el valor de LR con Savitzky–Golay en serie es +81,3 y el recálculo da +81,2; misma causa probable.

### 3.10. Significado de fuga de información

| Fuente | Expresión |
|---|---|
| PDF, §2.4 [T] p. 526 | «La fuga de datos ocurre cuando información que no estaría disponible en el momento de la predicción entra en un modelo o en su tubería de preprocesamiento». Cita el preprocesamiento del conjunto combinado de entrenamiento y prueba |
| PDF, §2.4 [T] p. 526 | «Una segunda trampa debe distinguirse de la fuga»: modificar los objetivos de prueba redefine la tarea; la evaluación es optimista «incluso cuando ningún paso de preprocesamiento usa información futura» |
| PDF, §3.6 [T] p. 532 | Las puntuaciones aparentes «no implican fuga» |
| PDF, §5.1 [T] p. 540 | «Esta brecha no surgió de la fuga»; refleja un desajuste entre el objetivo de evaluación y la cantidad de interés |
| Ficha editorial | Palabras clave: «Data Leakage» |
| README (Zenodo v1.0.0 y GitHub) | «Esta brecha entre la exactitud aparente y la real es una forma de fuga de datos» |

**Discrepancia terminológica.** El artículo publicado separa con cuidado dos fenómenos; el `README.md` del archivo los identifica. Para citar a Milli debe primar el artículo publicado.

**Fenómenos distintos que el artículo no equipara.**

| Fenómeno | ¿Es fuga según Milli? | Presente en el diseño |
|---|---|---|
| Observaciones futuras en las entradas | sí | no (filtros causales; *forward fill* en prueba) |
| Parámetros ajustados con datos de prueba | sí | no |
| Selección de configuraciones con datos de prueba | sí | no (orden ARIMAX por AIC en la referencia de entrenamiento) |
| Transformación retrospectiva de toda la serie antes de dividir | sí | no |
| Cambio de la variable objetivo de entrenamiento | no | sí (anomalías; suavizado de serie) |
| Cambio del verificador | no; es «desajuste del objetivo» | sí, medido a propósito |

---

## 4. Síntesis independiente

### 4.1. Contribuciones que la exposición debería recoger

**Peña-Ancavil et al.**

1. Comparación univariada y multihorizonte (1 a 28 días) sobre una serie oficial larga (2010–2025) de una estación de Santiago, con partición cronológica y selección por horizonte.
2. LSTM obtiene el menor RMSE y el mayor R² en los cinco horizontes; ARIMA y SARIMA quedan cerca (diferencias de 0,17 a 0,60 µg/m³ con LSTM, salvo 1,20 en SARIMA a 21 días).
3. Aun con un pronóstico promedio mejor, ningún modelo reproduce los máximos abruptos en el invierno de 2025 a 14 días.
4. Advertencia explícita de que los promedios por día calendario no reconstruyen el criterio operativo de 24 horas móviles.

**Milli**

1. Diseño de un factor a la vez que separa el efecto del preprocesamiento del efecto del modelo, con parámetros ajustados solo en entrenamiento y transformaciones causales en prueba.
2. Las operaciones que modifican la serie objetivo (suavizado, eliminación estadística de extremos) dominan: degradan a casi todos los modelos y alcanzan magnitudes muy superiores a las diferencias entre modelos.
3. Distinción entre fuga de información y desajuste del objetivo de evaluación, con medición de ambas puntuaciones para las mismas predicciones.
4. La mejor reconstrucción de faltantes no produce el mejor pronóstico.
5. Los efectos de imputación y normalización dependen de la familia del modelo.

### 4.2. Incertidumbres abiertas tras la primera lectura

1. Peña-Ancavil: implementación efectiva de Seasonal Naive para `h > 7`.
2. Peña-Ancavil: disponibilidad temporal, en cada origen, de los valores rellenados en los bloques de validación y prueba, y naturaleza (original o rellenada) de los valores de evaluación.
3. Peña-Ancavil: ausencia de pruebas de significación y de repeticiones.
4. Milli: valores de las tablas no contrastables con productos archivados.
5. Milli: las cifras aparentes solo son accesibles por lectura de figura.
6. SINCA: datos de estación tomados del texto de la publicación.

### 4.3. Transferible a una futura caracterización de datos (sin iniciarla)

- Separar el tratamiento de faltantes entre entrenamiento (puede ser bidireccional) y operación (debe ser causal).
- Evaluar siempre contra observaciones originales; si se transforma la serie, informar ambas puntuaciones.
- No eliminar concentraciones elevadas por reglas distribucionales sin evidencia independiente de fallo instrumental.
- Elegir el método de escalado por familia de modelos.
- Comparar imputadores por el error del pronóstico que alimentan, no solo por reconstrucción.
- Incluir referencias simples (persistencia y persistencia estacional) y precisar qué observación usa cada una en cada horizonte.
- Considerar el requisito de horas válidas al agregar a promedios diarios y distinguir promedio por día calendario de promedio móvil de 24 h.
- Documentar, para cada modelo, si la actualización en cada origen afecta a las entradas, a los parámetros o a ambas.
