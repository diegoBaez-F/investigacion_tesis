# Informe de investigación independiente — U04

**Unidad:** U04 — Peña-Ancavil y col. (2026) y Milli (2026)
**Agente:** OpenCode. **Modelo:** `glm-5.4` (identificador `opencode-go/glm-5.4`).
**Fecha:** 2026-12-11.
**Commit de referencia del manuscrito:** `073031015c8f9ed613bc5e2984ea1300558aeea0` (rama `main`; no se cambió de rama).

## 1. Identificación y huellas de las publicaciones

| Publicación | Ejemplar local | SHA-256 | Cotejo con fuente externa |
|---|---|---|---|
| Peña-Ancavil, E.; Angulo, C.; Puebla, P.; Contreras, C.; Da-Costa-Vellozo, V. (2026). *PM2.5 Forecasting in an Urban Environment: A Multi-Horizon Comparison of Statistical and Deep Learning Models in Santiago, Chile*. 24.ª LACCEI, Santiago de Chile. DOI 10.18687/LACCEI2026.1.1.2736. 9 pp. | `biblioteca_tesis/inteligencia_artificial/08_evaluacion_y_calidad_aire/PenaAncavil2026_PM25_Santiago.pdf` | `24955486ff6c7a3578574f43ce68537fc0668b81fab4fd0c9d08e5a1cebe85ba` | Idéntico byte a byte al PDF del sitio de LACCEI (`Contribution_2736_final_a.pdf`) |
| Milli, M. (2026). *Data Preprocessing and Evaluation Pitfalls in Multivariate Time Series Forecasting*. Journal of Naval Sciences and Engineering, 22(2), 523–545. DOI 10.56850/jnse.2053286. 23 pp. | `…/08_evaluacion_y_calidad_aire/Milli2026_Leakage_TS.pdf` | `75998c3ea8b0fc81e9d7fa2a5de15ad4360a235303fc27c8b5ef77269dedd0df` | Idéntico byte a byte al PDF editorial de Dergipark (`article-file/6509358`) |

Ambas huellas coinciden con las esperadas. La ficha editorial de Dergipark confirma título, autor único, volumen, número, páginas, ISSN 1304-2025 y fecha de publicación 2026-12-03. El artículo declara el uso de Claude (Anthropic) como asistencia declarada por el autor.

Datos de Milli: archivo `PRSA_data_2010.1.1-2014.12.31.csv` del UCI (DOI 10.24432/C5JS49), SHA-256 `4127f868…d27f1c`.

## 2. Alcance de la lectura textual y visual

| | Peña-Ancavil y col. | Milli |
|---|---|---|
| Texto | 9 de 9 páginas leídas | 23 de 23 páginas leídas |
| Figuras inspeccionadas como imagen | 4 de 4 (Fig. 1–4) | 9 de 9 (Fig. 1–9) |
| Tablas inspeccionadas | 4 de 4 | 7 de 7 |
| Ecuaciones examinadas | (1)–(16) | (1)–(6) |

La inspección visual se realizó renderizando páginas a 100–300 ppp y leyendo la imagen; no hubo limitación del entorno para ver imágenes. Dos apreciaciones visuales iniciales quedaron corregidas por análisis de píxeles o por mayor resolución: el bloque de prueba de la Fig. 1 de Peña-Ancavil cubre todo 2025, y la serie de la Fig. 6a de Milli coincide con su texto.

## 3. Código y versiones examinadas

Peña-Ancavil y col. no declaran código ni datos procesados.

Milli: el archivo de Zenodo (DOI 10.5281/zenodo.23096834, v1.0.0, MIT, 2 de octubre de 2026) contiene seis archivos. Su MD5 coincide con el registrado. Los seis archivos son idénticos, por SHA-256, a la etiqueta `v1.0.0` de GitHub (commit `95343e9b…`). La rama `main` (commit `7b029142…`) difiere solo en `README.md`. El script `pm25_preprocessing_study.py` (1085 líneas) se leyó íntegramente; el cuaderno contiene el mismo código y no conserva salidas. El archivo no incluye tablas de resultados ni pronósticos.

## 4. Reconstrucción científica

### 4.1. Peña-Ancavil y col.

- **Diseño:** comparación univariada de Seasonal Naive semanal, ARIMA, SARIMA y LSTM para el promedio por día calendario de PM₂,₅ horario de la estación La Florida (SINCA), 2010–2025; horizontes de 1, 7, 14, 21 y 28 días; entrenamiento 2010–2023, validación 2024, prueba 2025; RMSE y R².
- **Protocolo:** selección por horizonte sobre la validación. En prueba, ARIMA y SARIMA se reestiman en cada origen con ventana expansiva; LSTM se entrena una vez por horizonte y desliza sus entradas; Seasonal Naive no tiene parámetros. Predicción directa por horizonte.
- **Preprocesamiento declarado:** reindexación diaria y relleno por bloques temporales mediante interpolación temporal, *forward fill* y *backward fill*. No se documentan límites de hueco, disponibilidad de los valores rellenados en cada origen ni la serie contra la que se puntuó.
- **Resultados (RMSE, µg/m³):** LSTM 7,61 a 12,98; ARIMA 7,78 a 13,33; SARIMA 7,82 a 13,37; Seasonal Naive 14,01 a 16,13. R²: LSTM 0,754 a 0,284; Seasonal Naive 0,138 a −0,106.

### 4.2. Milli

- **Diseño:** diez modelos, una hora de anticipación, 24 horas de historia, PM₂,₅ horario de Pekín; entrenamiento 2010–2013, prueba 2014; 17 configuraciones (un factor a la vez) y 167 ejecuciones; MAE, RMSE y MAPE contra observaciones originales; Diebold–Mariano con corrección de Holm.
- **Referencia:** persistencia (MAE 11,96 µg/m³). Siete modelos: 11,73–11,94.
- **Configuraciones verificadas en código:** imputación de la serie de entrenamiento (media, lineal, KNN con 5 vecinos); *forward fill* de las entradas en prueba; detección de anomalías sobre la serie ya imputada, con umbrales 369,0 (z) y 297,5 µg/m³ (IQR); Isolation Forest con contaminación 2 %; tres codificaciones del viento; cuatro escalados ajustados en entrenamiento; tres filtros causales aplicados a la serie escalada, en modalidad de serie o de solo entradas.
- **Puntuación aparente:** mismas predicciones y misma máscara que la real; solo cambia la serie de referencia.

## 5. Configuraciones verificadas

| Elemento | Verificación |
|---|---|
| 17 configuraciones y 167 ejecuciones | Confirmados en código y texto |
| Parámetros de preprocesamiento ajustados solo en 2010–2013 | Confirmado en código |
| Filtros unilaterales | Confirmado; los de Savitzky–Golay, evaluados en el extremo de la ventana (peso 0,3304 sobre el valor más reciente; pesos negativos intermedios; suma de cuadrados 0,3304) |
| Umbrales IQR y z calculados después de imputar | Confirmado; sobre valores observados sin imputar serían 301,5 y 373,8 µg/m³ |
| Imputador KNN (5 vecinos, 14 columnas de contexto) y predictor kNN (10 vecinos, 35 o 38 características) | Procedimientos distintos, confirmado |
| Entradas distintas por familia de modelos | Confirmado en código y declarado por el autor como limitación |

## 6. Resultados cuantitativos

**Peña-Ancavil.** Tablas 3 y 4 transcritas y verificadas: MSE/(1 − R²) toma el valor 235,3 ± 0,2 en las 20 celdas, lo que confirma la consistencia entre ambas tablas. Diferencias LSTM–ARIMA: 0,17; 0,30; 0,47; 0,42; 0,35 µg/m³. LSTM–SARIMA: 0,21; 0,40; 0,60; 1,20; 0,39 µg/m³.

**Milli.** Recalculadas desde la Tabla 5 todas las medianas publicadas: anomalías +8,9 %, +32,5 %, +3,0 % (real) y aparentes −6,7 %, −11,1 %, −4,3 %; suavizado de la serie +14,3 %, +9,7 %, +79,9 % (diez modelos) y +14,5 %, +8,9 %, +79,9 % (nueve); solo entradas +14,7 %, +4,1 %, +19,6 %. Las dispersión por etapa (79,9; 32,5; 20,2; 2,8; 0,5; 0,5) también se reproducen. Comprobadas en el CSV de UCI las cifras documentales: 2 043 faltantes, 213 huecos, 112 de una hora, 20 de más de un día, máximo 155 h, 178 huecos en entrenamiento, 8 661 observaciones de prueba, autocorrelaciones 0,96 / 0,74 / 0,39.

## 7. Hallazgos originales

1. **Seasonal Naive en Peña-Ancavil.** La ecuación (3) y la descripción divergen para horizontes mayores que siete días. El RMSE idéntico del modelo de referencia en 1 y 7 días (14,24) y su aumento posterior son compatibles con la formulación recursiva y no con la lectura literal de la ecuación. No permite identificar la implementación ejecutada.
2. **Naturaleza de la referencia en Peña-Ancavil.** Con período semanal, el pronóstico a un día usa el valor de la semana anterior, no la última observación. No se publica una persistencia simple.
3. **Umbrales de Milli tras la imputación.** Los valores 297,5 y 369,0 µg/m³ solo se obtienen sobre la serie de entrenamiento ya interpolada.
4. **Filtro de Savitzky–Golay unilateral.** Reduce el ruido blanco en la misma medida que los otros dos filtros, pero amplifica oscilaciones de unas 22 horas (ganancia máxima 1,62), lo que explica el sobrepaso que los autores observan.
5. **Reducción aparente en el suavizado.** El objetivo aparente contiene la observación de la hora pronosticada con peso 1/3 o 1/2; parte de la mejora aparente es mecánica. Interpretación propia, coherente con la explicación de los autores.
6. **Título y terminología de los materiales complementarios de Milli.** El `README` califica la brecha aparente–real como fuga de datos, contra lo que sostiene el artículo.

## 8. Discrepancias e incertidumbres

Del lado del manuscrito: localizador de las tablas de Peña-Ancavil (están en la p. 6, no en 5–6); localizador de Milli expresado en páginas PDF y no impresas; atribución a Peña-Ancavil de un margen reducido frente a su referencia; párrafo de resultados de Milli sin cita propia; tres términos que requieren precisión («causalidad», «canalización limpia», «fuga de archivo completo»).

Del lado de las fuentes: implementación de Seasonal Naive; disponibilidad temporal de los valores rellenados en Peña-Ancavil; ausencia de pruebas de significación; resultados de Milli no archivados; SINCA no accesible (HTTP 403); paginación del ejemplar anotado distinta de la descrita en la nota de revisión.

Detalle en `DISCREPANCIAS_Y_PENDIENTES.md`.

## 9. Resultados de la auditoría

41 registros en `AFIRMACIONES_AUDITADAS.tsv`: 21 confirmadas; 10 confirmadas con necesidad de precisar su alcance; 5 interpretaciones propias sustentadas; 1 interpretación insuficientemente sostenida (§3.5, atribución a Peña-Ancavil del margen reducido frente a la referencia); 0 errores de atribución o contenido; 4 pendientes por falta de evidencia, todos relativos a las fuentes y no a afirmaciones del manuscrito.

Las observaciones personales de las páginas impresas 175 y 177 que estaban pendientes de auditoría quedan resueltas: la afirmación sobre interpolación y relleno es sostenible con precisión terminológica, y el significado de *series mode* quedó establecido.

## 10. Limitaciones de acceso y capacidades

1. SINCA respondió HTTP 403; no se intentó eludirlo.
2. No se ejecutó código de entrenamiento ni experimentos. Las computaciones propias fueron recuentos sobre el CSV de UCI, coeficientes de filtro y aritmética sobre valores publicados.
3. Los resultados tabulados de Milli no se contrastaron con productos archivados porque no existen en el archivo.
4. El ejemplar anotado actual difiere del descrito en la nota de revisión (huella y paginación); se examinaron por contenido los pasajes correspondientes.
5. No se consultó `ESTADO_TESIS.md`: el commit vigente (`b316048`) registra la investigación de U04 y podría revelar conclusiones de otro agente. Los archivos del manuscrito se recuperaron con `git show` del commit de referencia.

## 11. Independencia y preservación

- **Independencia respecto de Codex:** no se consultó `CODEX/U04` ni ningún informe, matriz, propuesta, síntesis o discrepancia de Codex; tampoco carpetas de otros agentes. La primera lectura se redactó y fijó por huella antes de abrir cualquier archivo del manuscrito.
- **Documento de primera lectura:** `FASE1_INVESTIGACION_ORIGINAL.md`, SHA-256 `33794b35c0dcf0eb2b7bd367b3d26d9a2df71267d4c693e9785c0d71d7067580`, fijado antes de la auditoría y no modificado después.
- **Repositorios:** `/home/dbaez/tesis_maestria` permanece en `main` sin cambios en archivos rastreados y con el mismo archivo sin seguimiento previo; `/home/dbaez/investigacion_tesis` permanece en `infraestructura-colab`, sin commits; los entregables quedan sin seguimiento. No se realizaron commits, envíos ni cambios de rama. No se modificaron el manuscrito, la bibliografía, las tablas, §3.5, `AGENTS.md`, `ESTADO_TESIS.md`, los PDF originales ni el anotado.

## 12. Entregables

- `/home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/REDACCION/SECCION_03/OPENCODE/U04/FASE1_INVESTIGACION_ORIGINAL.md`
- `/home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/REDACCION/SECCION_03/OPENCODE/U04/INFORME_INVESTIGACION.md`
- `/home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/REDACCION/SECCION_03/OPENCODE/U04/AFIRMACIONES_AUDITADAS.tsv`
- `/home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/REDACCION/SECCION_03/OPENCODE/U04/DISCREPANCIAS_Y_PENDIENTES.md`
- Evidencias y huellas: `/home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/REDACCION/SECCION_03/OPENCODE/U04/EVIDENCIAS/`

## 13. Cierre

La investigación se detiene aquí. El contraste entre agentes, la consolidación editorial y la aprobación del investigador corresponden a una fase posterior. No se inició U05, la metodología ni ninguna intervención sobre FIUNA, MADES o WRF–CHIMERE.
