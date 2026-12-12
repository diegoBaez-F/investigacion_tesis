# U05 · Consolidación científica y editorial

El investigador concluyó la revisión personal y aceptó la propuesta editorial con las precisiones de esta consolidación. La aceptación es provisional hasta la siguiente revisión manual de la memoria. El expediente responde las seis entradas agrupadas de la p. 176 impresa/PDF 177 del registro histórico. Ambas auditorías estudiaron el manuscrito `d5742911452c14ce4fee131a2f1444f8816a38e6`. La memoria parte de `bd82fb494dc4033db95aa967191a55d7455867e7` y el repositorio de investigación de `7d326e7224077fb50fc117bedee5864885c68db7`.

## Correspondencia de las dos auditorías

Los [22 registros de Codex](CODEX/U05/AFIRMACIONES_AUDITADAS.tsv) se contrastaron con los [27 de OpenCode](OPENCODE/U05/AFIRMACIONES_AUDITADAS.tsv). En la columna Codex se omite el prefijo `U05-`. Los rangos agrupan pruebas de distinto nivel de detalle. Una correspondencia contextual indica que el otro registro discute la misma evidencia sin auditar un fragmento literal equivalente.

| Tema | Codex | OpenCode | Resolución |
| --- | --- | --- | --- |
| Transición y distinción de tareas | 01 | P02–P03, M01 y B09 (contexto) | Se conserva la transición. Los diseños tienen distinto alcance espacial y temporal. |
| Ajuste, validación y prueba en Peralta | 03 | P01 | Se distinguen el ajuste de 2012 y la validación y prueba de 2013. |
| Enmascaramiento, exclusión y alcance espacial | 02, 04 | P02–P03, P09 | El notebook respalda una exclusión en el ejemplo documentado. Sus resultados y configuración quedan separados de la descripción de las tablas. |
| Desempeño de Peralta a una hora y distancia | 05–06 | P04–P05, P07 | Coinciden las cifras. La distancia sigue siendo una explicación sugerida al cambiar el conjunto de estaciones. |
| Secuencia de las 24 horas siguientes | 07 | P06 | Se atribuye cada promedio al modelo y al grupo correctos. |
| Comparadores espaciales | 08 | P08 | Se describen por las observaciones de entrada que promedian. |
| Tarea local y ensamble de Mamani-Suclla | 09–10 | M01–M02, M09 | Cifras a un paso de 10 min. El ensayo local de 60 min se documenta aparte. |
| Prueba externa en México | 11–13, 21 | M03–M07 | Cifras y atribución del procedimiento preservadas. Se explicita que el plazo físico externo queda indeterminado. La fila de Tabla 3.1 conserva su texto. |
| Recuentos locales y límites de reproducibilidad | 10, 13, 21 (contexto) | M08–M09 | Los recuentos, la discrepancia de L4 y la disponibilidad de materiales quedan en el expediente. |
| Redes, resultados y contexto de AQA-Bench | 14–16, 18 | B01–B03, B06, B09 | Se conserva la clasificación publicada y los valores de CPCB. Se distingue la historia que entra a cada inferencia de la actualización de pesos. |
| MASE, agregación y población de evaluación | 17 | B04–B05 | Se cotejaron la fórmula, los pasos de normalización y la máscara común de MASE y CRPS en la revisión citada del código. |
| Coincidencias en corpus públicos | 19–20 | B07–B08 | La frase aprobada refiere el resultado observado y el alcance de los archivos examinados. |
| Heterogeneidad citada en §3.5 | 22 | B01, B06 (contexto) | Se conserva su respaldo localizado para la revisión integral de la síntesis. |

Las decisiones literales sobre las seis observaciones constan en el [registro de la revisión personal](CODEX/U05/DISCREPANCIAS_Y_PENDIENTES.md). Se mantienen las correcciones ya aplicadas de `stacking`, `TimeSeriesSplit`, `Stacking Ridge K-Fold`, `zero-shot` y `Seasonal Naive`. La frase sobre Kairos conserva el valor 1,0121 y la comparación con el modelo de referencia.

## Peralta · Enmascaramiento, exclusión y resultado multihorario

*Space-Time Prediction of PM2.5 Concentrations in Santiago de Chile Using LSTM Networks*, Billy Peralta, Tomás Sepúlveda, Orietta Nicolis y Luis Caro, *Applied Sciences* 12(22), 11317, DOI `10.3390/app122211317`. El [artículo](https://www.mdpi.com/2076-3417/12/22/11317) describe en §4.4.1 y tabla 6, p. 11, historias del receptor marcadas con −1 por ejemplo, coordenadas conservadas y PM₂,₅ futuro del receptor como etiqueta. Al final de §4.4.1 afirma también que los resultados mejoraron al volver a considerar información de la estación durante el entrenamiento. La rotación de la máscara, el filtrado de una estación del ajuste final y su participación en validación son operaciones distintas. Sigue pendiente la correspondencia exacta del procedimiento ejecutado con cada tabla.

Se comprobó que los dos archivos descargados por los agentes son idénticos byte por byte. En el repositorio enlazado en §5, p. 13, el nombre exacto es [LSTM_Espacio_Temporal_BP_v3.ipynb](https://github.com/sagagk/ExperimentosPM25/blob/8e144fc405cb72b3f425d17ffa36aefba433b34a/LSTM_Espacio_Temporal_BP_v3.ipynb), revisión `8e144fc405cb72b3f425d17ffa36aefba433b34a`, SHA-256 `13577e441e8efc0733f097ad391a6edcfad83c4b021f1286836e5ce680e0bb66`. La primera lectura de OpenCode lo denomina `space_time.ipynb` y su copia local es `peralta_notebook.ipynb`. La coincidencia de huellas identifica el contenido. El ejemplo configura El Bosque y una salida de una hora. Filtra del ajuste de 2012 las columnas de El Bosque y las filas en que es objetivo (celdas 2, 12, 14 y 19, numeradas desde 1). Utiliza observaciones de 2013 de ese sitio para validación y prueba. La división del ejemplo usa mezcla y la selección de pesos y detención temprana pasan por la validación (celdas 21, 32 y 34). El ejemplo permite describir esa ruta y deja abierta la configuración exacta de cada red tabulada.

Las tablas 7–8, pp. 14–15, sostienen el R² medio de 0,741 y RMSE de 9,85 µg/m³ de LSTM-4 con siete estaciones a una hora y R² de 0,657 con once. Los conjuntos de receptores difieren. En la secuencia simultánea de (t+1) a (t+24) el texto de §5.2 redondea el mejor promedio a 0,38 en ambas configuraciones. Las tablas 9–10, pp. 17–18, precisan **0,380 para LSTM-4 con siete estaciones** y **0,378 para GRU con once**. LSTM-4 con once figura con 0,366. Esto precisa tanto la atribución como el soporte del R² de las primeras auditorías. El promedio incluye los 24 plazos. Las referencias espaciales se construyen con los últimos valores de PM₂,₅ de las otras estaciones a una hora y con las últimas 24 observaciones de esas estaciones para el pronóstico multihorario (§§5.1–5.2, pp. 13–17).

## Mamani-Suclla · Identidad, cadencias y límites del contraste externo

La portada y ficha editorial confirman a **Pedro Mamani-Suclla, Sharon Villavicencio-Siu y Antonio Arroyo-Paz**, *PM2.5/PM10 Forecasting System with Benchmarking of 44 Machine Learning Algorithms and Ensemble Learning Approaches*, *Sensors* 26(13), 4315, DOI `10.3390/s26134315`, clave `mamani2026eaarequipa`. El título y los coautores anotados en la primera lectura de OpenCode difieren de la portada. Se conserva su archivo íntegro y se usa la identificación verificada, que ya consta en la bibliografía de la memoria. [Original editorial](https://www.mdpi.com/1424-8220/26/13/4315)

El estudio local usa cuatro nodos con cadencia de diez minutos. §4.2 p. 28 confirma para PM₂,₅ a un paso el R² de **0,9019** y RMSE de **1,98 µg/m³** de *Stacking Ridge K-Fold*. La tabla 10, p. 33, confirma **0,5535** para ese ensamble y **−0,1119** para *Stacking Ridge* en el conjunto horario mexicano. §3.5 p. 16 describe el mismo esquema de preparación y partición y §4.5 p. 35 declara ausencia de reentrenamiento y adaptación durante la validación. La primera afirmación no especifica qué componentes pudieron estimarse sobre cada conjunto; ambas dejan incompleta la reconstrucción del flujo ejecutado. Las figuras 17–18 y la tabla 10 no fijan el horizonte físico externo. El ensayo local (t+6) representa 60 min a la cadencia de Arequipa, según §4.4 y tabla 9 p. 32, y las figuras 15–16 lo rotulan así. La limitación L4 (p. 39) dice que no se evaluó una hora o más. Esta tensión y la diferencia de cadencia permanecen en el expediente.

El protocolo declara 25.920 registros, 144 por nodo y día durante unos 180 días. La cuenta daría 103.680 si las cuatro series se contabilizaran completas por separado. El 70 % de 25.920 serían 18.144 y el 15 %, 3.888, frente a los 18.172 iniciales y a los 5.192 de evaluación que menciona p. 22. La conclusión cita 25.964. Se desconoce la unidad efectiva del recuento y las máscaras o cortes que generaron la tabla. El artículo pone los datos locales a disposición por solicitud (p. 37) y el CSV público citado corresponde a México. No se identificaron materiales públicos suficientes para reproducir el protocolo completo.

OpenCode reportó para el [CSV mexicano v2](https://data.mendeley.com/datasets/gjvrn32zbm/2) **11.263 marcas únicas**, sin duplicados, del 31 de enero de 2022 a las 12:00 al 30 de mayo de 2023 a las 23:00, con **365 horas ausentes**. Se comprobó que las fechas extremas dan 11.628 posiciones horarias inclusivas y que la diferencia es 365. Los recuentos de filas se preservan como inspección independiente comunicada por OpenCode. Su alcance es la estructura del registro de origen, no la muestra usada por la tabla 10.

## Bharadwaj, Gupta y Arjunan · Población y métrica verificadas

El [preprint arXiv:2607.19381v1](https://arxiv.org/abs/2607.19381v1), clave `bharadwaj2026eatsfm`, describe seis redes y siete conjuntos, con EEA Alemania y Francia separados. Los modelos fundacionales se evalúan con pesos congelados, con **168 horas** de la propia serie como contexto y un horizonte de 24 h (§4 p. 3, apéndice B p. 8). La observación de preentrenamiento se incorpora tal como se aprobó. El conjunto de corpus públicos inspeccionados fija el alcance de lo reportado sobre CNEMC y AURN. En la cita de resultados se corrige el localizador de la tabla 48, apéndice **F**, p. 20. Las cifras y el resto de la exposición de resultados conservan su redacción.

Cotejo estático de la revisión `40bbb168c6d25d1135f733e853349371cb9e2cc0` de *Air-Quality-Arena*, identificada en la primera lectura de OpenCode:

| Elemento | Comportamiento verificado | Archivo y líneas |
| --- | --- | --- |
| MASE por ventana | Error absoluto medio de la mediana predictiva sobre objetivos válidos, dividido por la media de diferencias absolutas a rezago 24 dentro del contexto nominal de 168 h, conforme al apéndice C. La función descarta relleno NaN del contexto y deja MASE indefinido si falta historia suficiente o la escala no es positiva. | [metrics.py, 64–67, 83–114 y 131–140](https://github.com/Rishi-Bharadwaj/Air-Quality-Arena/blob/40bbb168c6d25d1135f733e853349371cb9e2cc0/benchmark/src/timebench/evaluation/metrics.py#L83-L140) |
| Exclusión entre métricas | Para cada clave (conjunto, horizonte, identificador de serie), reduce primero las ventanas y usa el promedio de los modelos con valor disponible. Basta que el promedio de **MASE o CRPS** sea estrictamente mayor que **50**. La unión de exclusiones se vuelve una máscara común de **ambas métricas para todos los modelos**. MAE y RMSE conservan las series que esa máscara excluye, sujetos a sus propios valores disponibles. | [compute_local_leaderboard.py, 84–101, 116–124 y 137–163](https://github.com/Rishi-Bharadwaj/Air-Quality-Arena/blob/40bbb168c6d25d1135f733e853349371cb9e2cc0/benchmark/compute_local_leaderboard.py#L84-L163) |
| Clasificación global | Promedia ventanas por serie, series por contaminante y medias de contaminantes con el mismo peso. Divide por *Seasonal Naive* balanceado dentro de cada par conjunto–horizonte y calcula después la media geométrica entre pares disponibles. La revisión del informe describe correctamente ese orden. En la evaluación publicada de 24 h hay siete conjuntos; 1,0000 es el valor normalizado de la referencia y no exige MASE bruto de uno. | [compute_local_leaderboard.py, 150–157, 308–344](https://github.com/Rishi-Bharadwaj/Air-Quality-Arena/blob/40bbb168c6d25d1135f733e853349371cb9e2cc0/benchmark/compute_local_leaderboard.py#L308-L344) · [leaderboard_helpers.py, 45–76](https://github.com/Rishi-Bharadwaj/Air-Quality-Arena/blob/40bbb168c6d25d1135f733e853349371cb9e2cc0/benchmark/leaderboard_helpers.py#L45-L76) |

Se distingue la regla verificada en esa revisión de una reproducción de los resultados publicados. Los recuentos de exclusiones publicados están en tabla 4, p. 8. No se repitió el benchmark ni se auditó el contenido completo de los corpus de preentrenamiento.

## Incorporación y originales

Se adoptó la [propuesta de Codex](CODEX/U05/PROPUESTA_EXPOSICION.md) con las precisiones del investigador. En Peralta se usa «En el notebook de demostración publicado», se atribuye la exclusión y la validación al ejemplo y se describe la secuencia simultánea y sus referencias espaciales. En Mamani-Suclla se consignan las cifras local y externa y el procedimiento según la descripción de los autores. En Bharadwaj se sustituye el pasaje de preentrenamiento por las dos frases aprobadas, con cita a §3.1 p. 3. Las claves bibliográficas y la numeración automática siguen siendo [104], [105] y [106]. Los pasajes adyacentes y las tablas 3.1 y 3.2 se preservan. La evaluación estructural de las tablas y §3.5 sigue reservada.

| Original independiente incorporado | SHA-256 idéntico en el origen y la copia |
| --- | --- |
| [FASE1_INVESTIGACION_ORIGINAL.md](OPENCODE/U05/FASE1_INVESTIGACION_ORIGINAL.md) | `2050aebda025a38393fde6a0565f53fafa2362072d0810660d317033f2039129` |
| [INFORME_INVESTIGACION.md](OPENCODE/U05/INFORME_INVESTIGACION.md) | `29a7b0fe85ee8824ab565f3186b9114079a4d24358e59b87a4c6ca4f58404699` |
| [AFIRMACIONES_AUDITADAS.tsv](OPENCODE/U05/AFIRMACIONES_AUDITADAS.tsv) | `cbab218f70f1754b039b34b5c5ed6ad1b6c0cd17e424588e5c38256079f7d069` |
| [DISCREPANCIAS_Y_PENDIENTES.md](OPENCODE/U05/DISCREPANCIAS_Y_PENDIENTES.md) | `5f248bb5694ae06328f1cb7fc601cd1ea263532c7e28d5e86accbf47a86154d5` |

Los [originales de Codex](CODEX/U05/INFORME_INVESTIGACION.md) conservan su contenido publicado en `7d326e7224077fb50fc117bedee5864885c68db7`. Los registros de fuentes e identificadores se conservan en ese expediente.

## Verificación editorial

Se compiló una copia aislada mediante `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex` con XeLaTeX y Biber. Base y versión final mantienen 202 páginas y 125 entradas en el mismo orden. Las citas están resueltas en el pase final. Se conservan los avisos de cajas ya presentes (5 Overfull y 69 Underfull) y el aviso del conversor sobre `@page.1`. Se revisaron las páginas PDF 176–186 por los cambios de texto y repaginación, y PDF 199–200 para el entorno bibliográfico. El PDF resultante tiene SHA-256 `1bbb4f877a733049201a7430132a0eb44d642af9c135528dddc0fad449f2733f`. Se comprobó la integridad del texto externo a los pasajes autorizados, de la bibliografía y de los PDF originales y anotados. La sincronización con `cluster` está pendiente.
