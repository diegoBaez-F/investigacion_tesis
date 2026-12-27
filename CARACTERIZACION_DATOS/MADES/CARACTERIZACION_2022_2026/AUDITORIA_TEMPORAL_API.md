# Auditoría de la corrección temporal de la API de MADES

**26 de diciembre de 2026 · Auditoría de Codex para revisión del investigador**

La normalización del offset que contienen las marcas es trazable. La evidencia para los desplazamientos adicionales varía por fuente y tramo. Hay una señal térmica compatible con etiquetas adelantadas en parte del histórico de Oizom y en la etapa de mayor cobertura de Kunak. Los cortes exactos de noviembre de 2025 y enero de 2026 siguen abiertos como cambios físicos de reloj. Los cortes estacionales codificados de 2024 producen colisiones o huecos medibles: en marzo aparecen duplicados que el histórico no tenía, y en octubre quedan duplicados de origen además de un salto nuevo entre lecturas consecutivas. Por tanto, «UTC corregido» designa aquí el resultado del procedimiento archivado, con el grado de evidencia indicado abajo.

## Alcance y criterios

Se leyeron los Parquet históricos, los de PM₁₀ adicional, la adquisición controlada y una muestra de sus respuestas JSON, el reconocimiento previo de la API y los scripts de consolidación y diagnóstico. El cotejo cuantitativo abarcó las estaciones 2–9 y los canales del panel con excepción del grupo precipitación. Para 1 y 10, la tabla registra únicamente lo que hace el código. La auditoría preservó el sello 2A y no usa observaciones FIUNA reservadas. No hubo consultas nuevas a MADES ni escritura de series o productos consolidados. El script compilador existente se importó para utilizar su función temporal, sin ejecutar su función principal.

- **Fundamentada**. Existe documentación primaria aplicable a la operación concreta, o una referencia independiente permite identificar el mismo registro de manera inequívoca y recuperar su instante. Una representación con offset explícito basta para verificar su **conversión matemática**. La coincidencia de secuencias de lecturas entre dos exportaciones fundamenta el **desplazamiento relativo**, aunque ambas carezcan de un reloj físico independiente.
- **Plausible**. Convergen indicios reproducibles compatibles con el desplazamiento o con conservar la etiqueta, con alternativas relevantes todavía abiertas. Un ciclo térmico coherente apoya la plausibilidad, por sí solo no autentica el offset ni determina el corte.
- **No resuelta**. Los pares independientes, los datos próximos al corte o los antecedentes del sistema son insuficientes, o se observa evidencia en tensión con la regla. La implementación exacta puede estar comprobada aunque su interpretación física permanezca abierta.

## Qué representa cada marca

1. **Respuesta de la API.** La adquisición controlada conserva cadenas como «2026-01-01T00:00:00-03:00» en la página JSON y en el campo `date_time_raw`. El descargador conserva ese campo y analiza una copia sin forzar UTC. La cadena tiene un offset numérico explícito, pero de ella sola no se deduce si el texto representa el inicio o fin de una integración, una lectura puntual, la hora de subida o una representación reconstruida en el servidor. Las muestras con offset se distinguen de los extremos publicados por el endpoint de parámetros, que carecen de offset. En las 6.695.323 filas controladas de los canales examinados, la lectura literal del texto y la conversión del campo tipado devuelven el mismo instante. Esta identidad descarta una discrepancia de parseo entre esas dos representaciones y deja abierta la semántica física de la marca. [Reconocimiento local de la API](../../../ADQUISICION_DATOS/MADES/CODEX/RECONOCIMIENTO_API/README.md) · [Descargador controlado](../../../ADQUISICION_DATOS/MADES/ANTIGRAVITY/HYDROGEN/mades_download.py)
2. **Histórico.** El notebook de adquisición aplica `pd.to_datetime`, ordena y guarda el índice `date_time`. Los índices que se muestran en los cortes conservan offset fijo −03:00, incluso en marzo y octubre de 2024. Se conserva el timestamp tipado, por lo que los ejemplos históricos muestran el equivalente ISO de ese valor, mientras que los controlados muestran el texto original. El descargador de PM₁₀ mensual, además, eliminó duplicados por fecha antes de escribir, con preferencia por la última fila. El histórico permanece verificable en Parquet sin que el índice permita recuperar la cadena exacta, filas descartadas o la identidad del registro antes de la exportación. El cotejo con muestras archivadas de la API confirma que el desplazamiento adicional no se origina en el paso de lectura de esos Parquet: Costanera, PM₂,₅ del 21/12/2024, coincide a desplazamiento cero en 24/24 valores y marcas. El mismo día coinciden 12/12 de PM₁₀ en Villa Elisa. También coincide a cero la muestra de Campus UNA del 10/05/2025. Estas concordancias validan la procedencia de las etiquetas de ejemplo, no su exactitud física. [Notebook histórico](/home/dbaez/tesis/projects/anteproyecto/22_mades_download.ipynb) · [Descargador mensual](/home/dbaez/pm25_ml_experiment/09_scripts/acquisition/download/download_mades_pm10.py) · [Muestras archivadas](../../../ADQUISICION_DATOS/MADES/CODEX/RECONOCIMIENTO_API/en_linea/muestras.json)
3. **Dos transformaciones.** Se llama **b** al resultado literal de leer la etiqueta como ISO con offset y convertirla a UTC. Por ejemplo, 04:00−03:00 da b = 07:00Z. Se llama **c** a la salida después de aplicar el desplazamiento adicional, por ejemplo −4 h da c = 03:00Z. La función compara los cortes contra **b**, antes de aplicar el desplazamiento. Para una cadena con −03:00, sumar 3 horas para obtener b y luego restar 3 horas equivale a interpretar la hora escrita como UTC. Restar 4 horas equivale a una hora menos que la cifra de reloj escrita. Esas dos operaciones describen el modelo aplicado y requieren justificaciones distintas.
4. **Horario civil.** La Ley 7115/2023 fija UTC−3 y UTC−4 con cambios estacionales, y la Ley 7354/2024 dispone UTC−3 permanente a partir del primer domingo de octubre de 2024 en su articulado. La base local tzdata 2026f, consultada con `zdump -v -c 2023,2026 America/Asuncion`, da cambios civiles de offset a las 03:00Z en marzo y a las 04:00Z en octubre en 2023 y 2024. Registra además el 15/10/2024 un cambio de indicador DST sin cambio de offset. Las 07:00Z de los cortes del script pertenecen al dominio de **b**. Las leyes establecen el horario civil y no documentan la codificación de MADES, Oizom o Kunak. [Ley 7115/2023](https://www.bacn.gov.py/leyes-paraguayas/11831/ley-n-7115-2023-establece-el-horario-oficial-en-la-rep-blica-del-paraguay) · [Ley 7354/2024, texto original promulgado](https://silpy.congreso.gov.py/web/descarga/ley-144874#page=1)

## Tabla consolidada de reglas, marcas y evidencia

**Cortes de entrada b, con inicio inclusivo y fin exclusivo en las ventanas de invierno.** M23 = 26/03/2023 07:00Z, O23 = 01/10/2023 07:00Z, M24 = 24/03/2024 07:00Z y O24 = 06/10/2024 07:00Z. N25 = 15/11/2025 00:00Z. E26 = 01/01/2026 00:00Z. Para etiquetas −03:00, N25 corresponde al 14/11/2025 a las 21:00 escritas y E26 al 31/12/2025 a las 21:00 escritas.

| Estaciones y fuente | Operación sobre b y marcas de referencia | Evidencia, limitación y dictamen |
|---|---|---|
| Todas, lectura de offset explícito | Interpretación de ISO y paso a b con `pd.to_datetime(..., utc=True)`. | **Fundamentada** para la conversión matemática de cada marca legible, independiente de la validez del reloj que generó la etiqueta. |
| 2–4, históricos anuales | Antes de N25: −4 h en [M23,O23) y [M24,O24), −3 h en el resto. Desde N25: 0 h. En 2024 son contiguos los pares de las 03:55 y 04:00 escritas al borde salvo una brecha del ID 4 en marzo. En PM₂,₅, los IDs 2 y 3 saltan del 18/08 al 15/11/2025 y el ID 4 del 23/07 al 09/12. | Corrimiento previo de orden 3–4 h **plausible** en ventanas con evidencia de fase. La magnitud invernal exacta, los cortes estacionales y el instante N25 quedan **no resueltos**. Desde la reanudación, 0 h es **plausible** para la temperatura y compatible con el cambio de régimen de muestreo. No hay datos de PM₂,₅ inmediatamente antes del supuesto cambio administrativo. |
| 2–4, PM₁₀ histórico adicional | Misma rama que el histórico, aunque la serie adicional observada es diciembre de 2024 y recibe −3 h. Ejemplo ID 3: 01/12 00:00−03:00 → 00:00Z. | **Plausible** por el contexto histórico Oizom. La muestra de diciembre de Villa Elisa confirma etiqueta y valor, y no calibra el reloj. |
| 2–4, controlada | Misma regla programada que para históricos. Para PM₂,₅ de 2 y 3, los primeros registros controlados son 01/01/2026 00:00−03:00 → 03:00Z, y para 4 no hay PM₂,₅ de esta fuente. | **Plausible** conservar b para los tramos actuales con offset explícito, sin transferencia automática del argumento al período anterior a N25. Para los canales antiguos efectivamente existentes, **no resuelta** la necesidad de un corrimiento en esta fuente. En PM₁₀ de 2024 las etiquetas originales cambian de offset en los mismos bordes que en 5–7 y b tiene la misma continuidad antes del corrimiento adicional. |
| 5–7, históricos anuales | −4 h en [M23,O23) y [M24,O24), −3 h en el resto, sin corte N25. Las parejas de PM₂,₅ en marzo y octubre de 2024 muestran las mismas etiquetas escritas a ambos lados que las de 2–3. | Un adelanto del orden propuesto es **plausible** en tramos con evidencia de fase. La magnitud invernal y el tratamiento exacto del borde quedan **no resueltos**. La referencia térmica del diagnóstico archivado es Costanera ya corregida, por lo que comparte una hipótesis de reloj. |
| 5–7, PM₁₀ histórico adicional y controlada | PM₁₀ adicional de diciembre de 2024: −3 h. Controlada: 0 h en todos los períodos. Se comprobó el empalme del histórico mensual de diciembre con las últimas lecturas controladas de noviembre. | −3 h **fundamentada como corrección relativa** en el solapamiento de PM₁₀ de los tres sitios: 36 de 36 mediciones consecutivas coinciden por sitio tras desplazar el histórico y conservar la controlada. La generalización fuera del solapamiento es **plausible**. El anclaje UTC absoluto sigue abierto. Conservar b en la controlada documenta fielmente el offset publicado, pero la afirmación de que ambas fuentes antiguas tienen relojes físicos diferentes queda **no resuelta**. |
| 8–9, histórico y controlada | 0 h antes de E26 y −3 h desde E26. En PM₂,₅ controlado se conservan cadenas a ambos lados con −03:00. Los ejemplos de diciembre y enero se detallan debajo. | −3 h **plausible** en tramos de cobertura amplia. El corte E26 y su extensión al inicio disperso quedan **no resueltos**. Las etiquetas y la ventana de muestreo parcial no muestran un cambio de reloj en Año Nuevo. La coincidencia histórico–controlada en diciembre ancla la procedencia relativa, no UTC físico. |
| 1 y 10, solo lectura del código | ID 1 conserva b. ID 10 entra en la misma rama Kunak que 8–9. | Fuera del cotejo empírico solicitado para este turno. La tabla de reglas no extrapola la clasificación de 8–9 a ese sitio. |

Fuentes de la operación: [consolidador](scripts/02_consolidar_api_y_bloque_b.py), [diagnóstico de reloj](scripts/03_bloques_c_d_e_analisis_api.py), [tabla 05](tablas/05_api_consolidacion_trazabilidad.tsv) y [tabla 15](tablas/15_api_diagnostico_relojes_y_cambios_escala.tsv).

## Evidencia que discrimina entre explicaciones

- **Oizom en 2024.** Con temperatura DINAC/Meteostat y soporte idéntico para los tres desplazamientos, en abril–agosto de 2024, ID 2 da Spearman 0,973, 0,976 y 0,873 para −4, −3 y 0 h, respectivamente (3.250 horas). ID 3 da 0,971, 0,977 y 0,899 (3.585 horas). Una anomalía de fase es plausible. El criterio resulta insuficiente incluso para preferir −4 h sobre −3 h en estos dos ejemplos. Tras el 10 de octubre, en el ID 2 los coeficientes correspondientes son 0,893, 0,954 y 0,822 (1.810 horas). En los IDs 5–7 el uso de la estación externa de Asunción incorpora diferencias de meteorología y fase térmica entre polos. Las comparaciones indican coherencia y no identifican instantes de cada lectura.
- **Noviembre de 2025.** El reinicio de los IDs 2 y 3 el 15/11 a las 00:00−03:00 coincide con una malla de diez minutos en PM₂,₅ (144 marcas por día los días 15–17), frente a cinco minutos en los últimos registros de agosto. La tabla 15 documenta además un salto de escala de CO. En 16/11–15/12, el ID 2 tiene 0,559, 0,699 y 0,960 en soporte común para −4, −3 y 0 h (549 horas), y el ID 3 tiene 0,487, 0,632 y 0,939 (554 horas). Esto favorece conservar b en la nueva serie, y no permite separar un cambio de servidor, de exportación o dispositivo de un cambio de reloj. Los huecos de 88 días y de más de cuatro meses en el ID 4 no permiten identificar el instante del cambio. En las series de 2024, el óptimo residual de +1 h frente a DINAC que aparece en la tabla 15 es compatible con fases meteorológicas o de integración distintas. Esa tabla calcula cada desplazamiento sobre un conjunto de pares que puede cambiar.
- **Kunak.** La temperatura controlada de 8 y 9 ofrece una mediana de cinco horas aceptadas por día en diciembre de 2025 y de cinco a seis horas en el primer tramo de 2026, con una ventana b recurrente aproximadamente entre 06Z y 10Z/11Z. Faltan los extremos del ciclo, de modo que ese tramo no permite inferir su fase térmica diaria. Desde el 20/02 y hasta el 01/04, la mediana pasa a 19,5 horas diarias en el ID 8 y 24 en el 9. Las temperaturas medias por hora tienen máximos a las 20Z en b y mínimos a las 13Z y 12Z, respectivamente. Restar 3 h deja máximos a las 17Z y mínimos a las 10Z y 09Z. Ese patrón es compatible con una fase solar local ordinaria, pero carece de una observación primaria simultánea con sello independiente y no establece el corte de enero. Pueden concurrir una migración del dispositivo, diferencias de emplazamiento, horarios de carga de datos o una etapa de adquisición parcial.
- **Mecanismos alternativos.** Offset fijo añadido a una marca ya UTC, normalización de una hora civil de origen antes de serializar, corrección del proveedor y cambio en la fecha de asignación del promedio pueden dejar patrones parecidos. Paginación y superposición de adquisiciones pueden repetir lecturas sin desfase físico. Duplicados con valores distintos y sincronía de bordes entre estaciones apuntan a un efecto de procesamiento o etiquetado compartido y no permiten identificar qué etapa lo originó. Un patrón diurno de temperatura por sí solo tampoco separa error de reloj de fase térmica real. Para decidir hace falta una exportación primaria con epoch inequívoco o identificador persistente para cotejar las mismas lecturas de ambos lados de los cortes, y documentación sobre timestamp de medición, integración e ingestión. Las muestras archivadas contienen la etiqueta del servicio y los valores, pero no ese vínculo metrológico.

## Diferencia respecto de los CSV del episodio de septiembre de 2024

La evaluación de WRF–CHIMERE desplaza −5 h a la marca **observada del CSV preliminar**, y reconstruye el emparejamiento contra el modelo en UTC. El script de viento atribuye las cinco horas a un adelanto de cuatro horas en el histórico de invierno más una hora introducida al relocalizar −03:00 como `Etc/GMT+4`. El script químico documenta una coincidencia de valores con el histórico después de desplazar ambos productos según sus respectivas reglas. Es una comprobación de correspondencia entre productos y no un anclaje UTC externo de la API. Esta auditoría verifica la rama API directamente y no utiliza el resultado del CSV para validar sus cortes. Las operaciones −4 h sobre b y −5 h sobre el CSV actúan sobre representaciones de entrada diferentes. [Script meteorológico](../../CHIMERE/EVALUACION_WRF_CHIMERE/scripts/01_evaluar_wrf_meteorologia.py) · [Script químico](../../CHIMERE/EVALUACION_WRF_CHIMERE/scripts/02_evaluar_chimere_E01_E10_y_202409.py)

## Registros a ambos lados de los cortes

Los pares se eligen por máximo b estrictamente anterior y mínimo b mayor o igual al corte, entre filas de valor numérico. Los índices de fila son de base cero. Una brecha indica ausencia de registros cercanos, no una localización del cambio físico. Las marcas históricas de esta tabla tienen offset **−03:00**. El signo → separa la marca archivada de la salida c. Salvo indicación expresa, son filas de PM₂,₅ de `/home/dbaez/tesis/data/mades/raw/{ID}/pm25_{año}.parquet`.

| Corte | ID y fuente | Marca inmediatamente anterior disponible | Marca inmediatamente posterior disponible |
|---|---|---|---|
| M23 y O23 | 2, histórico | Solo la fila aislada 2004-12-31 21:10, valor 0, fila 0 del archivo de 2004. Queda a casi dos décadas del corte. | 2023-11-23 19:00 → 19:00Z, 5,60, fila 0. |
| M23 y O23 | 3, 4, 5, 6 y 7, histórico | Sin lectura anterior de PM₂,₅. | 3: 2023-11-30 12:10 (9,30). 4: 2023-11-28 18:30 (4,00). 5–7: 2023-12-19 11:55 (16,50), 12:25 (15,20), 12:15 (14,13), respectivamente. Fila 0 y salida con la hora escrita en UTC en cada caso. |
| M24 | 2, histórico | 24/03 03:55 → 03:55Z, 9,02, fila 20208. | 24/03 04:00 → 03:00Z, 8,78, fila 20209. |
| M24 | 3, histórico | 24/03 03:55 → 03:55Z, 7,75, fila 23931. | 24/03 04:00 → 03:00Z, 8,01, fila 23932. |
| M24 | 4, histórico | 22/03 04:05 → 04:05Z, 2,07, fila 23375. | 25/03 21:05 → 20:05Z, 14,80, fila 23376. |
| M24 | 5, 6 y 7, histórico | 24/03 03:55 → 03:55Z. IDs 5, 6 y 7: 3,84 (23937), 3,80 (21172), 2,89 (23935). | 24/03 04:00 → 03:00Z. IDs 5, 6 y 7: 3,96 (23938), 3,90 (21173), 2,90 (23936). |
| O24 | 2, 3 y 4, histórico | 06/10 03:55 → 02:55Z. IDs 2, 3 y 4: 14,28 (65738), 24,25 (76689), 14,64 (76660). | 06/10 04:00 → 04:00Z. IDs 2, 3 y 4: 13,84 (65739), 24,41 (76690), 14,52 (76661). |
| O24 | 5, 6 y 7, histórico | 06/10 03:55 → 02:55Z. IDs 5, 6 y 7: 31,98 (77826), 31,87 (75059), 6,93 (75707). | 06/10 04:00 → 04:00Z. IDs 5, 6 y 7: 30,79 (77827), 31,70 (75060), 6,85 (75708). |
| N25 | 2 y 3, histórico | 18/08 23:55 → 23:55Z, 15,02 (65853) y 23,58 (66166). | 15/11 00:00 → 03:00Z, 15,09 (65854) y 5,95 (66167). |
| N25 | 4, histórico | 23/07 15:30 → 15:30Z, 12,99 (39025). | 09/12 00:00 → 03:00Z, 1,51 (39026). |
| N25 | 2 y 3, controlada | Sin PM₂,₅ anterior. | 01/01/2026 00:00 → 03:00Z, 4,83 (4450) y 10,07 (4463), en los archivos `2026_01/pm25_2026_01.parquet`. |
| E26 | 8, controlada | 31/12/2025 08:05:17 → 11:05:17Z, 1,08, fila 0. | 01/01/2026 03:05:17 → 03:05:17Z, 12,41, fila 960. |
| E26 | 9, controlada | 31/12/2025 08:03:33 → 11:03:33Z, 1,08, fila 0. | 01/01/2026 03:03:33 → 03:03:33Z, 11,64, fila 960. |

Como comprobación de N25 en la **adquisición controlada**, PM₁ y PM₁₀ de los IDs 2 y 3 también saltan de `2025-08-18T23:55:00-03:00` a `2025-11-15T00:00:00-03:00`, con salida c a las 23:55Z y 03:00Z. Para el ID 2, los pares de valores son 12,75 → 12,07 (PM₁) y 28,89 → 30,03 (PM₁₀). Para el ID 3, 19,40 → 5,07 y 50,19 → 13,55. Las cadenas están en `series/station_{02,03}/{pm1,pm10}/2025_{08,11}/{pm1,pm10}_2025_{08,11}.parquet`. También en la fuente controlada, el corte está dentro de una brecha en estas series.

Para E26, la marca anterior figura también como última fila de PM₂,₅ histórico de 2025 de 8 y 9 (filas 961 y 960). El archivo controlado está bajo `/home/dbaez/tesis/data/mades/adquisicion_controlada/series/station_{08,09}/pm25/` y los dos valores se localizaron también en `2025_12/pages/page_00001.json.gz` (fila 0 de `data`) y en `2026_01/pages/page_00010.json.gz` (fila 60). El paso entre ambos registros es 19 h en b y 16 h en c. La diferencia de tres horas procede de la regla aplicada sobre una brecha existente.

### Anclaje relativo de PM₁₀ al empalmar noviembre y diciembre de 2024

En cada estación oriental, las primeras 36 lecturas del archivo histórico mensual coinciden con las últimas 36 de la adquisición controlada de noviembre tras desplazar −3 h el histórico. Se probaron desplazamientos enteros de −6 a +6 h, con tolerancia absoluta de 10⁻⁶ para los valores. Ningún otro desplazamiento reprodujo la secuencia. A cero no hay marcas simultáneas en ese empalme. La serie de valores consecutivos permite identificar el mismo tramo con el reloj relativo de ambas fuentes. El archivo histórico está en `/home/dbaez/pm25_ml_experiment/01_data_raw/mades/pm10/station_{05,06,07}/pm10_2024_12.parquet`. El controlado está en `/home/dbaez/tesis/data/mades/adquisicion_controlada/series/station_{05,06,07}/pm10/2024_11/pm10_2024_11.parquet`.

| Registros extremos del solapamiento | Etiqueta histórica | Etiqueta controlada | Valor ID 5 / ID 6 / ID 7 |
|---|---|---|---|
| Primero | 2024-12-01T00:00:00−03:00 | 2024-11-30T21:00:00−03:00 | 9,93 / 10,10 / 6,32 |
| Último | 2024-12-01T02:55:00−03:00 | 2024-11-30T23:55:00−03:00 | 17,33 / 15,17 / 6,66 |

La misma prueba aplicada al empalme de PM₂,₅ y temperatura entre históricos y adquisición controlada en enero de 2026 no recuperó una secuencia equivalente. En cambio, para diciembre de 2025, 962/962 lecturas comunes de PM₂,₅ en ID 8, 961/961 en ID 9 y 1.922/1.922 de temperatura por sitio coinciden con b sin desplazamiento **relativo**.

## Discontinuidades, duplicación y eliminación

- **Marzo de 2024.** Para PM₂,₅ de 2, 3 y 5–7, una secuencia de cinco minutos se vuelve no monótona al pasar de c = 03:55Z a c = 03:00Z. Aparecen 12 marcas de colisión por estación, entre 03:00 y 03:55Z, que no estaban duplicadas en b. En Costanera las lecturas escritas a las 03:00−03:00 (10,57) y a las 04:00−03:00 (8,78) terminan ambas en c = 03:00Z. La prioridad de consolidación solo conserva una fila por marca. En el ID 4 el corte cae dentro de una interrupción preexistente de PM₂,₅ y no produce esa superposición en ese canal.
- **Octubre de 2024.** En PM₂,₅, los históricos de 2–6 traen ya 12 duplicados de b por estación y el ID 7 trae 24, desde la 01:00 escrita. Ejemplo, ID 2, a la 01:00−03:00 se registran 22,06 y 23,06. Ambas reciben la misma corrección y el consolidador conserva solo una. Además, a las 03:55 y 04:00 escritas se pasa de c = 02:55Z a c = 04:00Z. Los pares de la tabla demuestran que el salto de 65 minutos en c, con cinco minutos en b, es introducido por el punto de corte. En PM₂,₅ de 2–7 deja vacía la hora 03 UTC en esa vecindad. Hacen falta marcas primarias con identificación inequívoca de cada lectura para rescatar las dos ramas posibles de la hora repetida.
- **Coherencia con un modelo puramente estacional.** Si realmente rigiera b = UTC físico + magnitud del offset civil, un cambio civil de −3 a −4 a las 03Z en marzo produciría un hueco en b antes de las 07Z. Se observa una secuencia continua cerca de esa marca en cinco estaciones. En octubre, un cambio civil de −4 a −3 a las 04Z produciría una zona de b ambigua en 07:00–07:55Z. Los duplicados de PM₂,₅ observados empiezan en b = 04:00Z. Esta incompatibilidad local debilita la explicación de inversión simple del offset, aunque persista plausibilidad de fase lejos del borde. No se seleccionó una reparación alternativa.
- **Pérdida de soporte.** Primero se deduplica por estación y canal sobre c, con prioridad controlada, histórico y PM₁₀ adicional, en ese orden. Después se agrupa por hora izquierda. El umbral se deriva de la cadencia mediana global de ese canal, con mínimos de 1, 3 o 6 lecturas. Un cambio puede eliminar una lectura distinta por colisión, reproducir un solapamiento de exportación o redistribuir observaciones entre horas. Las diferencias de cobertura entre épocas también responden a interrupciones o cadencias del propio origen. La tabla siguiente distingue ambos tipos de colisión y el efecto de la deduplicación sobre el umbral.

| ID | Pares estación–canal | Filas elegibles | Excedentes por marca repetida en b | Excedentes en c | Marcas c que unen b distintos | De ellas, con valores en conflicto |
|---|---:|---:|---:|---:|---:|---:|
| 2 | 13 | 2.571.666 | 156 | 312 | 156 | 142 |
| 3 | 13 | 2.965.769 | 156 | 288 | 132 | 131 |
| 4 | 10 | 1.368.574 | 108 | 108 | 0 | 0 |
| 5 | 13 | 2.964.906 | 108 | 252 | 144 | 106 |
| 6 | 13 | 2.823.180 | 108 | 252 | 144 | 102 |
| 7 | 13 | 2.931.849 | 216 | 336 | 120 | 83 |
| 8 | 9 | 538.685 | 10.571 | 10.571 | 0 | 0 |
| 9 | 9 | 568.494 | 10.571 | 10.571 | 0 | 0 |

Se define excedente como número de filas menos número de marcas únicas, por estación y canal. Una marca creada es una marca de c ocupada por dos o más valores de b distintos. Un conflicto requiere rango mayor que 10⁻⁶ en los valores concurrentes. En los 93 pares, se reproducen los duplicados y los conteos de filas únicas de la tabla 05. La corrección agrega **696** colisiones de marcas, **564** con valores en conflicto. No se detectaron marcas b segregadas en varios c. Los 108 pares coincidentes de PM₁₀ de Alto Paraná forman parte del total como alineación de copias de una misma lectura y no como pérdida de mediciones físicas. En los demás conflictos, el conteo describe qué se sobrescribe, sin decidir cuál lectura representaba el instante físico.

En ventanas de ±8 h alrededor de los cortes de 2024, en 49 combinaciones estación–canal–fuente con filas a ambos lados de M24, la separación de las dos adyacentes cambia de +300 a −3.300 s. En 62 combinaciones alrededor de O24 cambia de +300 a +3.900 s. El único caso en que el conteo por hora **dentro de c** pasa de elegible a insuficiente por retirar duplicados se observa en el ID 8 (umbral de tabla 05). Esa comparación es distinta de la hora vaciada por la transformación b → c en octubre y de la pérdida de valores concurrentes en marzo. Tampoco certifica que la media horaria se conserve donde el mínimo sigue cumpliéndose.

### Cotejo de etiquetas en los bordes para la adquisición controlada

En PM₁₀, las cadenas siguientes se observan en **los cinco IDs 2, 3, 5, 6 y 7** bajo `series/station_{ID}/pm10/2024_{03,10}/pm10_2024_{03,10}.parquet`. La columna b conserva el resultado de analizar literalmente el offset. En 2–3 la publicación aplica un segundo desplazamiento a b. En 5–7 conserva b.

| Borde | Cadenas originales consecutivas de la API | Resultado b | Resultado c en 2–3 |
|---|---|---|---|
| Cambio de offset en marzo | 2024-03-23T23:55:00−03:00 / 2024-03-24T00:00:00−04:00 | 02:55Z / 04:00Z | 23/03 23:55Z / 24/03 01:00Z |
| M24, corte del código | 2024-03-24T02:55:00−04:00 / 2024-03-24T03:00:00−04:00 | 06:55Z / 07:00Z | 03:55Z / 03:00Z |
| Cambio de offset en octubre | 2024-10-05T23:55:00−04:00 / 2024-10-06T01:00:00−03:00 | 03:55Z / 04:00Z | 05/10 23:55Z / 06/10 00:00Z |
| O24, corte del código | 2024-10-06T03:55:00−03:00 / 2024-10-06T04:00:00−03:00 | 06:55Z / 07:00Z | 02:55Z / 04:00Z |

La marca cruda controlada **sí** usa offsets variables durante 2024. Para los cinco sitios, b ya presenta en marzo una discontinuidad de 65 minutos al cambiar el offset, y continuidad en octubre. Conservar b y sumar otro cambio de tres a cuatro horas a las 07Z son decisiones distintas. El offset publicado y la alineación oriental de PM₁₀ favorecen el tratamiento de la controlada como un flujo distinto del histórico. Todavía falta un anclaje absoluto para evaluar el PM₁₀ controlado de 2–3 con una corrección diferente de la oriental.

## Reproducción en lectura

El apéndice contiene los programas usados. Pueden extraerse a un directorio temporal y ejecutarse con el entorno local `/home/dbaez/env/miniconda3/envs/env_asu/bin/python -B`. Se usaron pandas 2.3.3, pyarrow 18.1.0 y tzdata 2026f. El primer programa invoca la función del expediente para recrear c y emite cortes, coincidencias por desplazamiento y conteos. El segundo compara fase térmica sobre el mismo conjunto de horas para −4, −3 y 0 h. El tercero localiza los pares de marcas de la adquisición controlada y compara el texto ISO con el timestamp tipado por tiempo físico, con independencia de si el Parquet usa precisión de microsegundos o nanosegundos. El cuarto da los casos de transiciones y cobertura horaria temprana Kunak. Los datos cuantitativos del informe corresponden a estos insumos locales y a la función de la versión `e02a1cb`. La huella del consolidador es `7a9eb579bf202bcb8e805f326bfd3f8545275e747ba0be3c99529d01e9a107b2`. Los cuatro programas solo imprimen resultados. La salida completa del primero incluye filas alejadas de un corte cuando son las más próximas disponibles.

```bash
informe=/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/MADES/CARACTERIZACION_2022_2026/AUDITORIA_TEMPORAL_API.md
directorio_auditoria=$(mktemp -d)
motor_python=/home/dbaez/env/miniconda3/envs/env_asu/bin/python
for numero in 1 2 3 4; do
  awk -v ref="AUDITORIA-PY-$numero" '
    index($0, "<!-- " ref " -->") { mark=1; next }
    mark && /^\x60\x60\x60python$/ { emit=1; next }
    emit && /^\x60\x60\x60$/ { exit }
    emit { print }
  ' "$informe" > "$directorio_auditoria/paso_$numero.py"
  "$motor_python" -B "$directorio_auditoria/paso_$numero.py"
done
```

<details>
<summary>Programa 1</summary>

<!-- AUDITORIA-PY-1 -->
```python
from pathlib import Path
from collections import defaultdict, Counter
import gzip
import hashlib
import importlib.util
import json

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

repo = Path('/home/dbaez/investigacion_tesis')
root = repo / 'CARACTERIZACION_DATOS/MADES/CARACTERIZACION_2022_2026'
script = root / 'scripts/02_consolidar_api_y_bloque_b.py'
spec = importlib.util.spec_from_file_location('consolidacion', script)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
trace = pd.read_csv(root / 'tablas/05_api_consolidacion_trazabilidad.tsv', sep='\t').set_index(['station_id', 'variable'])
cuts = dict(zip(('M23', 'O23', 'M24', 'O24', 'N25', 'E26'), pd.to_datetime([
    '2023-03-26 07:00', '2023-10-01 07:00', '2024-03-24 07:00',
    '2024-10-06 07:00', '2025-11-15 00:00', '2026-01-01 00:00'], utc=True)))
priority = {'ctrl': 0, 'hist': 1, 'hist_pm10': 2}
cols = ['base', 'out', 'val', 'src', 'file', 'row']
sample_file = repo / 'ADQUISICION_DATOS/MADES/CODEX/RECONOCIMIENTO_API/en_linea/muestras.json'
samples = json.loads(sample_file.read_text())
stats = defaultdict(Counter)
cut_stats = defaultdict(Counter)
coverage = defaultdict(Counter)
wires = defaultdict(Counter)
threshold = pd.Timedelta(hours=8)

def files(s, alias):
    srcs = [('hist', (m.HIST_RAW_DIR / str(s)).glob(f'{alias}_*.parquet')),
            ('ctrl', (m.CTRL_DIR / f'station_{s:02d}' / alias).glob('*/*.parquet'))]
    if alias == 'pm10':
        srcs.append(('hist_pm10', (m.HIST_PM10_DIR / f'station_{s:02d}').glob('*.parquet')))
    for src, paths in srcs:
        for f in sorted(paths):
            yield src, f

def load(s, canonical):
    frames = []
    for alias, cv in m.VAR_CANON.items():
        if cv != canonical:
            continue
        for src, f in files(s, alias):
            d = pd.read_parquet(f)
            if d.empty:
                continue
            t = d['date_time'] if 'date_time' in d else d.index
            val = d['parameter_value'] if 'parameter_value' in d else d.iloc[:, 0]
            index = pd.DatetimeIndex(pd.to_datetime(t, utc=True))
            if src == 'ctrl':
                orig = d['date_time_raw']
                old = pd.DatetimeIndex(pd.to_datetime(orig, utc=True, errors='coerce', format='mixed'))
                w = wires[s]
                w['rows'] += len(d)
                w['different'] += int(np.sum((old.as_unit("ns").asi8 != index.as_unit("ns").asi8)))
                for offset, cnt in orig.str.extract(r'(Z|[+-]\d\d:\d\d)$', expand=False).value_counts(dropna=False).items():
                    w[str(offset)] += cnt
            frames.append(pd.DataFrame(dict(base=index, out=m.apply_clock_restoration(index, s, src),
                val=pd.to_numeric(val, errors='coerce').to_numpy(), src=src, file=str(f), row=np.arange(len(index)))))
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame(columns=cols)

def label(src, path):
    p = Path(path)
    return f'{p.parent.name}/{p.name}' if src == 'ctrl' else p.name

def mark(r, wire=False):
    if r is None:
        return '—'
    p = Path(r.file)
    saved = pd.read_parquet(p).iloc[r.row] if wire else None
    orig = saved.date_time_raw if wire else r.base.tz_convert('Etc/GMT+3').isoformat()
    return f'{orig} → {r.out:%m-%d %H:%M:%S}Z, {r.val:g} [{label(r.src,r.file)}#{r.row}]'

def page_hit(r):
    p = Path(r.file)
    wire = pd.read_parquet(p).iloc[r.row].date_time_raw
    for page in sorted(p.parent.glob('pages/page_*.json.gz')):
        for i, x in enumerate(json.loads(gzip.decompress(page.read_bytes()))['data']):
            if x.get('date_time') == wire and float(x['parameter_value']) == r.val:
                return f'{page.name}#{i}'
    return 'página no localizada'

def closest(g, c):
    left = g[g.base < c]
    right = g[g.base >= c]
    return (None if left.empty else left.loc[left.base.idxmax()],
            None if right.empty else right.loc[right.base.idxmin()])

def time_format(t):
    return t.isoformat()

print('ENTORNO', pd.__version__, pq.__name__, hashlib.sha256(script.read_bytes()).hexdigest())
for s in range(2, 10):
    for cv in sorted(set(m.VAR_CANON.values()) - {'rain'}):
        raw = load(s, cv)
        if raw.empty:
            continue
        for src, g in raw.groupby('src'):
            for sh, n in (g.out - g.base).dt.total_seconds().div(3600).value_counts().items():
                coverage[s, src][int(sh)] += n
        d = raw.dropna(subset=['base', 'out', 'val']).copy()
        d['prio'] = d.src.map(priority)
        assert (s, cv) in trace.index
        for src, g in d.groupby('src'):
            for key, c in cuts.items():
                relevant = (key in ('M23','O23','M24','O24') and (s in (2,3,4) or (s in (5,6,7) and src != 'ctrl'))
                    or key == 'N25' and s in (2,3,4) or key == 'E26' and s in (8,9))
                if not relevant:
                    continue
                a, b = closest(g, c)
                if cv == 'pm25' or (cv == 'pm10' and src == 'hist_pm10'):
                    print('CORTE', key, s, src, cv, '|', mark(a, src == 'ctrl'), '|', mark(b, src == 'ctrl'))
                    if src == 'ctrl' and key == 'E26' and a is not None and b is not None:
                        print('PAGINAS', s, page_hit(a), page_hit(b))
                if a is not None and b is not None and c-a.base < threshold and b.base-c < threshold:
                    cut_stats[key].update(pares=1)
                    cut_stats[key]['paso_base_'+str((b.base-a.base).total_seconds())] += 1
                    cut_stats[key]['paso_out_'+str((b.out-a.out).total_seconds())] += 1
        base = d.sort_values(['base','prio'], kind='stable').drop_duplicates('base')
        out = d.sort_values(['out','prio'], kind='stable').drop_duplicates('out')
        counts = stats[s]
        rec = trace.loc[(s,cv)]
        counts['pares'] += 1
        counts['filas_validas'] += len(d)
        counts['dup_base'] += len(d)-len(base)
        counts['dup_out'] += len(d)-len(out)
        counts['dup_out_ref'] += int(rec.duplicados_ts_eliminados)
        counts['unicas_out_ref'] += int(rec.filas_unicas_validas)
        counts['desajustes_tabla05'] += int(len(out)!=rec.filas_unicas_validas or len(d)-len(out)!=rec.duplicados_ts_eliminados)
        created = d.loc[d.out.duplicated(False)].groupby('out').agg(lo=('base','min'), hi=('base','max'), vmin=('val','min'), vmax=('val','max'))
        created = created[created.lo != created.hi]
        counts['marcas_creadas'] += len(created)
        counts['creadas_conflicto'] += int(((created.vmax-created.vmin)>1e-6).sum())
        dissolved = d.loc[d.base.duplicated(False)].groupby('base').out.nunique().gt(1)
        counts['marcas_separadas'] += int(dissolved.sum())
        nh = int(rec.min_lecturas_hora)
        hour_counts = d.groupby(d.out.dt.floor('h')).size()
        dedup_hour_counts = out.groupby(out.out.dt.floor('h')).size()
        dropped = hour_counts[hour_counts.ge(nh)].index.difference(dedup_hour_counts[dedup_hour_counts.ge(nh)].index)
        counts['horas_bajo_umbral_por_dedup'] += len(dropped)
        if cv == 'pm25':
            for key, c in cuts.items():
                mask = d.base.between(c-threshold, c+threshold)
                near = d[mask]
                if len(near) and ((near.out-near.base).nunique() > 1 or key == 'O24'):
                    conflict = near.groupby('out').filter(lambda x: x.base.nunique()>1)
                    olddups = near[near.base.duplicated(False)]
                    print('LOCAL', key, s, 'n',len(near),'dup_base',len(near)-near.base.nunique(),
                        'dup_out',len(near)-near.out.nunique(), 'n_marcas_creadas',conflict.out.nunique(),
                        'ejemplo_dups',[(time_format(x.base),str(x.val)) for x in olddups.head(4).itertuples()])
        if cv in ('pm25','pm10','temperature','co'):
            for (so, so2) in [('hist','ctrl'),('hist_pm10','ctrl')]:
                a = d[d.src.eq(so)].drop_duplicates('base').set_index('base').val.sort_index()
                b = d[d.src.eq(so2)].drop_duplicates('base').set_index('base').val.sort_index()
                if a.empty or b.empty or a.index[-1]+pd.Timedelta(hours=6)<b.index[0] or b.index[-1]+pd.Timedelta(hours=6)<a.index[0]:
                    continue
                evidence = {}
                for h in range(-6,7):
                    overlap = a.rename('a').set_axis(a.index+pd.Timedelta(hours=h)).to_frame().join(b.rename('b'),how='inner')
                    if len(overlap):
                        evidence[h] = (len(overlap), int(np.isclose(overlap.a,overlap.b,rtol=0,atol=1e-6).sum()))
                print('SOLAPE',s,cv,so,so2,evidence)
        for sample in samples:
            if sample['estacion'] != s or sample['parametro'] != cv or not sample['filas']:
                continue
            b = pd.DataFrame(sample['filas'])
            if not {'date_time','parameter_value'}.issubset(b):
                continue
            probe = pd.Series(pd.to_numeric(b.parameter_value).to_numpy(),index=pd.to_datetime(b.date_time,utc=True))
            for src,g in d.groupby('src'):
                a = g.set_index('base').val
                if probe.index.min()-pd.Timedelta(hours=6) > a.index.max() or probe.index.max()+pd.Timedelta(hours=6) < a.index.min():
                    continue
                e = {}
                for k in range(-6,7):
                    joined = a.rename('a').set_axis(a.index+pd.Timedelta(hours=k)).to_frame().join(probe.rename('b'), how='inner')
                    if len(joined):
                        e[k] = (len(joined),int(np.isclose(joined.a,joined.b,rtol=0,atol=1e-6).sum()))
                print('MUESTRA',s,cv,src,sample['fecha'],e,b.date_time.iloc[0],b.parameter_value.iloc[0])
for s in range(2,10):
    print('TOTAL',s,dict(stats[s]))
    print('RAW',s,dict(wires[s]))
for k,v in sorted(coverage.items()):
    print('REGLA',*k,dict(v))
for k,v in cut_stats.items():
    print('BORDES',k,dict(v))
```

</details>

<details>
<summary>Programa 2</summary>

<!-- AUDITORIA-PY-2 -->
```python
from pathlib import Path
import pandas as pd
import numpy as np

root = Path('/home/dbaez/tesis/data/mades')
p = Path('/home/dbaez/pm25_ml_experiment/03_data_curated/dinac_meteostat_asu_hourly.parquet')
ref = pd.read_parquet(p)
t = ref['datetime_utc'] if 'datetime_utc' in ref else ref.index
ref = pd.Series(pd.to_numeric(ref[[c for c in ref if 'temp' in c.lower()][0]]).to_numpy(),
                index=pd.to_datetime(t,utc=True), name='ref')
ref = ref[~ref.index.duplicated()].dropna()
segments = [('inv24','2024-04-01','2024-09-01'),('ver24','2024-10-10','2025-01-01'),
    ('25_pre','2025-10-15','2025-11-14'),('25_post','2025-11-16','2025-12-15'),
    ('prev26','2025-12-01','2026-01-01'),('early26','2026-01-01','2026-02-20'),
    ('late26','2026-02-20','2026-04-01')]
for s in range(2,10):
    source = 'hist' if s <= 7 else 'ctrl'
    files = sorted((root/'raw'/str(s)).glob('temperature_*.parquet')) if s <= 7 else sorted(
        (root/'adquisicion_controlada'/'series'/f'station_{s:02d}'/'temperature').glob('*/*.parquet'))
    arr=[]
    for f in files:
        d=pd.read_parquet(f)
        if len(d):
            idx=pd.to_datetime(d['date_time'] if 'date_time' in d else d.index,utc=True)
            arr.append(pd.Series(d['parameter_value' if 'parameter_value' in d else 'temperature'].to_numpy(),index=idx))
    a=pd.concat(arr).sort_index()
    a=a[~a.index.duplicated()].dropna()
    for label,beg,end in segments:
        b=a.loc[(a.index>=beg)&(a.index<end)]
        counts=b.groupby(b.index.floor('h')).size()
        h=b.groupby(b.index.floor('h')).mean()
        h=h[counts.ge(3 if s >= 8 else 6)]
        if len(h)<50: continue
        shifts=[-4,-3,0]
        common=pd.concat([ref,*[h.rename(k).set_axis(h.index+pd.Timedelta(hours=k)) for k in shifts]],axis=1).dropna()
        if len(common)<50: continue
        print(s,label,source,len(common),*[round(common['ref'].corr(common[k],method='spearman'),3) for k in shifts],
                'extremos fase base',int(h.groupby(h.index.hour).mean().idxmin()),int(h.groupby(h.index.hour).mean().idxmax()))
```

</details>

<details>
<summary>Programa 3</summary>

<!-- AUDITORIA-PY-3 -->
```python
from pathlib import Path
from collections import Counter
import pandas as pd
import pyarrow.parquet as pq

root = Path('/home/dbaez/tesis/data/mades/adquisicion_controlada/series')
for s in (2,3,5,6,7):
    sums = Counter()
    sd = root/f'station_{s:02d}'
    scope = ('pm1','pm25','pm10','co','no','no2','o3','so2','nox','temperature',
             'relative_humidity','pressure','barometic_pressure','wind_speed',
             'wind_direction','wind_speed_max')
    for f in sorted(sd.glob('*/*/*.parquet')):
        if f.parent.parent.name not in scope:
            continue
        if not pq.read_metadata(f).num_rows:
            continue
        d = pd.read_parquet(f, columns=['date_time','date_time_raw'])
        if d.empty:
            continue
        a = pd.to_datetime(d.date_time, utc=True)
        b = pd.to_datetime(d.date_time_raw, utc=True, format='mixed', errors='coerce')
        diff = a.ne(b) & ~(a.isna() & b.isna())
        sums['filas'] += len(d)
        sums['diferentes'] += int(diff.sum())
        sums['nulos_tipados'] += int(a.isna().sum())
        sums['nulos_originales_parseados'] += int(b.isna().sum())
        if diff.any():
            print('DISCREPANCIA', s, f.relative_to(sd), d.loc[diff].head(2).to_dict('records'))
        if f.parent.parent.name == 'pm10':
            for key,cut in {
               'civil-M24':'2024-03-24T03:00Z','M24':'2024-03-24T07:00Z',
               'civil-O24':'2024-10-06T04:00Z','O24':'2024-10-06T07:00Z',
               'N25':'2025-11-15T00:00Z'}.items():
                t = pd.Timestamp(cut)
                left = a[(a<t)&(a>=t-pd.Timedelta(hours=8))]
                right = a[(a>=t)&(a<=t+pd.Timedelta(hours=8))]
                if not left.empty and not right.empty:
                    ii = [left.idxmax(),right.idxmin()]
                    print('WIRE', s, key, f.relative_to(sd), d.iloc[ii].date_time_raw.to_list(), list(a.iloc[ii]))
    print('TOTALES_WIRE',s,dict(sums))
# Vecinos de N25 entre archivos controlados de meses distintos.
cut = pd.Timestamp('2025-11-15T00:00Z')
for s in (2, 3):
    for cv in ('pm1', 'pm10'):
        paths = (root/f'station_{s:02d}'/cv).glob('2025_*/*.parquet')
        records = [pd.read_parquet(f, columns=['date_time','date_time_raw','parameter_value'])
                   .assign(file=f.name) for f in sorted(paths) if pq.read_metadata(f).num_rows]
        data = pd.concat(records, ignore_index=True)
        data['b'] = pd.to_datetime(data.date_time, utc=True)
        for side, rows in [('antes', data[data.b < cut].nlargest(1, 'b')),
                           ('despues', data[data.b >= cut].nsmallest(1, 'b'))]:
            print('N25_CONTROL', s, cv, side,
                  rows[['date_time_raw','parameter_value','file']].to_dict('records'))

```

</details>

<details>
<summary>Programa 4</summary>

<!-- AUDITORIA-PY-4 -->
```python
from pathlib import Path
import pandas as pd

r=Path('/home/dbaez/tesis/data/mades')
for s in range(2,8):
    f=r/'raw'/str(s)/'pm25_2024.parquet'
    d=pd.read_parquet(f)
    for date in ['2024-03-24','2024-10-06']:
        a=d.loc[date].between_time('00:00','06:00').copy()
        t=a.index.tz_convert('UTC')
        unique=t.drop_duplicates().sort_values()
        dt=unique.to_series().diff()
        repeated=a[a.index.duplicated(False)]
        print('TRANSICION',s,date,'duplicadas',len(a)-len(unique),
              'primer duplicado',str(repeated.index.min()),'saltos >5min',
              [(x.isoformat(),z.total_seconds()/60) for x,z in dt[dt.gt(pd.Timedelta(minutes=5))].items()])
for s in range(2,5):
    d=pd.read_parquet(r/'raw'/str(s)/'pm25_2025.parquet')
    g=d.loc['2025-11-14':'2025-11-17']
    print('NOV',s,len(g),str(g.index.min()),str(g.index.max()))
    for lab,x in g.groupby(g.index.date):
        print('DIA',s,lab,len(x),x.index.to_series().diff().dropna().value_counts().head(3).to_dict())
for s in (8,9):
    for cv in ('pm25','temperature'):
        folders=r/'adquisicion_controlada'/'series'/f'station_{s:02d}'/cv
        parts=[pd.read_parquet(p) for month in ('2025_12','2026_01','2026_02','2026_03') for p in sorted((folders/month).glob('*.parquet'))]
        d=pd.concat(parts)
        idx=pd.DatetimeIndex(pd.to_datetime(d.date_time,utc=True))
        d=d.set_index(idx).sort_index()
        for b,e in [('2025-12-01','2026-01-01'),('2026-01-01','2026-02-20'),('2026-02-20','2026-04-01')]:
            g=d[(d.index>=b)&(d.index<e)]
            hr=g.groupby(g.index.floor('h')).parameter_value.agg(['size','mean'])
            hr=hr[hr['size']>=3]
            p=hr.groupby(hr.index.hour)['mean'].mean()
            dd=hr.groupby(hr.index.normalize()).size()
            print('KUNAK',s,cv,b,e,len(hr),len(dd),dd.median(),p.idxmin(),p.idxmax(),
                  'soporte horario',hr.groupby(hr.index.hour)['mean'].size().to_dict() if cv=='temperature' else '')
```

</details>
