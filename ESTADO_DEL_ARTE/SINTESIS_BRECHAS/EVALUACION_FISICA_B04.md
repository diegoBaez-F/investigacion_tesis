# Evaluación física de B04 · Anticipación espacial de cambios de PM₂,₅

17 de diciembre de 2026. Punto de partida: `TERCERA_RONDA_BRECHAS.md`, recuperado de `~/Descargas/` tras la pérdida de la copia de trabajo temporal. Se utilizan los expedientes del commit de investigación `c4ef7d3a4793c1e507aa72c84ad115f4fe583a9d` y la memoria `0c056455b0bbbd415f8de9e48c98229bac565658`.

**Dictamen.** Recomiendo subordinar B04 a la caracterización y evaluación de la predictibilidad, sin conservarla como brecha autónoma. La objeción del investigador está físicamente fundada para gran parte de los pares metropolitanos. El radio de la red, sin embargo, admite separaciones de hasta 14,4 km y tiempos superiores a una hora con vientos moderados. Cerrito introduce una escala diferente. Hay margen para estudiar información espacial, pero la expectativa de aprovechar sistemáticamente una secuencia de llegadas mediante pronósticos horarios carece todavía de respaldo empírico.

## 1. Geometría observacional

Se calcularon distancias de círculo máximo (Haversine, radio terrestre 6371 km) a partir de las coordenadas archivadas en grados decimales. Son distancias horizontales rectas entre ubicaciones, independientes de la trayectoria real del flujo.

### FIUNA

| ID | Nombre registrado | Latitud | Longitud |
|---|---|---:|---:|
| 1 | Campus UNA | -25.333601 | -57.513937 |
| 2 | Multiplaza | -25.320145 | -57.560500 |
| 3 | Acceso Sur | -25.340240 | -57.584315 |
| 4 | Primero de Marzo y Perón | -25.328370 | -57.627069 |
| 5 | Villa Morra | -25.295113 | -57.577086 |
| 6 | Barrio Jara | -25.288335 | -57.603299 |
| 7 | San Roque | -25.289367 | -57.625160 |
| 8 | Centro de Asunción | -25.286404 | -57.647011 |
| 9 | Ñu Guasu | -25.264585 | -57.547935 |
| 10 | Botánico | -25.246474 | -57.549285 |
| 11 | Chaco'i (Cerrito, fondo rural) | -24.954630 | -57.544753 |

Fuente: [referencia temporal, tabla de estaciones](https://github.com/diegoBaez-F/investigacion_tesis/blob/c4ef7d3a4793c1e507aa72c84ad115f4fe583a9d/CARACTERIZACION_DATOS/FIUNA/CODEX/REFERENCIA_TEMPORAL/tablas/altitud_barometrica_estaciones.tsv). El nombre Chaco'i procede de los metadatos y la identificación de Cerrito de U01.

Matriz triangular de distancias en km, redondeadas a una décima.

| ID | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 |4,9|7,1|11,4|7,7|10,3|12,2|14,4|8,4|10,3|42,3|
| 2 | |3,3|6,7|3,2|5,6|7,4|9,5|6,3|8,3|40,7|
| 3 | | |4,5|5,1|6,1|7,0|8,7|9,2|11,0|43,1|
| 4 | | | |6,2|5,0|4,3|5,1|10,7|12,0|42,4|
| 5 | | | | |2,7|4,9|7,1|4,5|6,1|38,0|
| 6 | | | | | |2,2|4,4|6,2|7,2|37,6|
| 7 | | | | | | |2,2|8,2|9,0|38,1|
| 8 | | | | | | | |10,3|10,8|38,3|
| 9 | | | | | | | | |2,0|34,5|
| 10| | | | | | | | | |32,5|

Las estaciones 1–10 quedan a menos de 7,98 km del centro de sus coordenadas medias (−25,2992634°, −57,5835597°). Sus 45 pares tienen distancias de 2,02 a 14,37 km, con mediana de 6,99 km. El diámetro supera el radio y constituye una escala distinta. Cerrito, al norte, se encuentra entre 32,45 y 43,06 km de las diez estaciones metropolitanas.

### MADES

Coordenadas del catálogo consultado y archivado en el expediente de reconocimiento API. Se conserva el carácter histórico de ese catálogo, sin inferir que su contenido siga vigente al día de hoy.

| ID | Emplazamiento | Latitud | Longitud | FIUNA metropolitana más próxima (km) | Distancia a Cerrito (km) |
|---|---|---:|---:|---|---:|
| 1 | Referencia Parque Guasú | -25.26504434 | -57.54655860 | 9 (0,148) |34,5|
| 2 | Costanera | -25.2727704 | -57.6110113 | 6 (1,896) |36,0|
| 3 | Villa Elisa | -25.37689873 | -57.58475205 | 3 (4,077) |47,1|
| 8 | Facultad de Ingeniería | -25.333739 | -57.514110 | 1 (0,023) |42,3|
| 9 | Av. Costanera José Asunción López | -25.277254 | -57.622174 | 7 (1,380) |36,7|
| 10 | Sensor Parque Guasú | -25.264727 | -57.545960 | 9 (0,199) |34,5|
| 5 | Itaipú Km 3,5 | -25.510050 | -54.632652 | 1 (290,0) |299,4|
| 6 | Itaipú Piscicultura | -25.442667 | -54.628304 | 1 (290,1) |298,4|
| 7 | Itaipú Tati Yupi | -25.367102 | -54.579906 | 1 (294,9) |301,9|

Los seis nodos del área metropolitana MADES presentan separaciones de 0,07 a 13,07 km. Los tres de Itaipú distan entre 7,51 y 16,75 km entre sí y entre 290 y 308 km de FIUNA metropolitana. La presencia de nodos casi coincidentes (UNA y Parque Guasú) ofrece potencial de contraste instrumental sujeto a simultaneidad y comparabilidad.

El ID 4 histórico Campus UNA carece de coordenadas verificadas en los catálogos empleados. Los ID 8 y 9 figuraban antes en Parque Guasú (−25,264746°, −57,545956° y −25,264790°, −57,546010° respectivamente). Se desconoce aquí la fecha efectiva de traslado. Tampoco está establecida la estación instrumental del XLS MADES de 2021. El catálogo sitúa el inicio de las fracciones de la referencia ID 1 en diciembre de 2025. Por ello estas distancias describen geometrías documentadas, sin acreditar una red FIUNA–MADES simultánea de 2019–2021. [Estaciones del catálogo](https://github.com/diegoBaez-F/investigacion_tesis/blob/c4ef7d3a4793c1e507aa72c84ad115f4fe583a9d/ADQUISICION_DATOS/MADES/CODEX/RECONOCIMIENTO_API/tablas/estaciones_actuales.tsv) · [Catálogo archivado](https://github.com/diegoBaez-F/investigacion_tesis/blob/c4ef7d3a4793c1e507aa72c84ad115f4fe583a9d/ADQUISICION_DATOS/MADES/CODEX/RECONOCIMIENTO_API/tablas/estaciones_archivadas.tsv) · [Reconocimiento API](https://github.com/diegoBaez-F/investigacion_tesis/blob/c4ef7d3a4793c1e507aa72c84ad115f4fe583a9d/ADQUISICION_DATOS/MADES/CODEX/RECONOCIMIENTO_API/README.md).

## 2. Escalas de advección y resolución

A velocidad constante U y con el receptor exactamente a sotavento a una distancia L, el tiempo cinemático es t = L/U. En horas, t = L(km)/(3,6 U(m/s)). Estos escenarios ilustran órdenes de magnitud. Falta recuperar la distribución de velocidades y direcciones efectivas durante los episodios. La calma, la variabilidad y el recorrido en altura pueden invalidar el modelo rectilíneo.

| L (km) | 0,5 m/s | 1 m/s | 2 m/s | 3 m/s | 5 m/s | 10 m/s |
|---:|---:|---:|---:|---:|---:|---:|
| 2 |1,11|0,56|0,28|0,19|0,11|0,06|
| 7 |3,89|1,94|0,97|0,65|0,39|0,19|
| 9 |5,00|2,50|1,25|0,83|0,50|0,25|
| 14,37 |7,98|3,99|2,00|1,33|0,80|0,40|
| 32,45 |18,03|9,01|4,51|3,00|1,80|0,90|
| 43,06 |23,92|11,96|5,98|3,99|2,39|1,20|
| 290 |161,11|80,56|40,28|26,85|16,11|8,06|

Todos los tiempos están en horas. A 3 m/s el par urbano mediano da 39 min y el máximo 80 min. A 5 m/s incluso el recorrido máximo dura 48 min. Para disponer de una hora geométrica de adelanto se necesitan 3,6U km de separación alineada: 7,2 km a 2 m/s, 10,8 km a 3 m/s y 18 km a 5 m/s. Para seis horas a 2 m/s serían 43,2 km. Los pares locales están lejos de justificar adelantos advectivos típicos de 6–24 horas. Los vientos muy débiles dan tiempos largos en la tabla, pero la dispersión, las fuentes locales y la variabilidad de dirección reducen la posibilidad de interpretar el trayecto como traslado coherente.

FIUNA adquirió cada cinco minutos y transmitió cada treinta. A 2–5 m/s el desplazamiento en cinco minutos es 0,6–1,5 km, en treinta minutos 3,6–9 km y en una hora 7,2–18 km. Una transición urbana podría ser resoluble en los registros crudos de cinco minutos y perder su orden al promediar por hora. La transmisión programada añade una espera de hasta aproximadamente media hora bajo funcionamiento ideal y podría demorarse durante interrupciones. Un adelanto físico de veinte minutos puede haberse consumido cuando se recibe el dato. El soporte y etiquetado de la media horaria importan además para determinar cuándo está formada. Las medias centradas de 24 h extienden el soporte hacia tiempos posteriores y no sirven para medir el orden horario de llegada.

En MADES las muestras documentadas tienen modas de cinco minutos (Oizom), diez (Kunak ID 8) y sesenta (PM₂,₅ de ID 1). Las fechas de operación simultánea y la fase de sus relojes quedaron pendientes. [U01](https://github.com/diegoBaez-F/investigacion_tesis/blob/c4ef7d3a4793c1e507aa72c84ad115f4fe583a9d/ESTADO_DEL_ARTE/REDACCION/SECCION_01/CONSOLIDACION_U01.md) · [Reconocimiento MADES](https://github.com/diegoBaez-F/investigacion_tesis/blob/c4ef7d3a4793c1e507aa72c84ad115f4fe583a9d/ADQUISICION_DATOS/MADES/CODEX/RECONOCIMIENTO_API/README.md).

La orientación es decisiva. Cerrito puede quedar a barlovento con flujo septentrional y a sotavento con flujo meridional. Para una perturbación plana advectada uniformemente, la diferencia temporal entre receptores depende de la proyección de su separación sobre la dirección del viento. Para una pluma estrecha importa además la separación transversal y su anchura. Dos estaciones alejadas en dirección transversal pueden recibir una pluma ancha simultáneamente o una sola puede quedar dentro de ella. Las distancias al este hacia Itaipú no justifican por sí solas una conexión con Asunción.

## 3. Antecedentes ya investigados

| Estudio | Escala espacial documentada | Escala temporal y plazo | Uso de información espacial y alcance |
|---|---|---|---|
| Recalde 2021 | 11 estaciones FIUNA, geometría calculada arriba | Observación 5 min, episodios publicados diarios | Extensión de superaciones y mapas de medias. No establecen orden de llegada. |
| Carlés 2023 y 2024 | Red FIUNA | 5 o 30 min, +6/12/24 h (2023); horario, +6/12 h (2024) | Ajustes por estación y modelos generalizados respectivamente, con predictores meteorológicos en configuraciones documentadas. Compartir ajuste entre sitios no prueba propagación. |
| Peralta 2022, Santiago | Grupos de 7 estaciones cercanas y 11; separación numérica entre pares no recuperada en U05 | 24 h previas, +1 h y secuencia +1 a +24 h | Coordenadas e historias de otros sitios con enmascaramiento del receptor. R² 0,741 frente a 0,657 en poblaciones distintas a +1 h. Mide reconstrucción/predicción espacial y admite información contemporánea compartida. |
| Montalvo 2022, Lima | 7 estaciones nuevas en prueba; distancias no documentadas en el resumen consultado | +1 a +6 h | LSTM y persistencia; ventaja mayor desde +4 h. El contraste no identifica advección entre estaciones. |
| AirPhyNet, Hettige 2024 | 35 estaciones Pekín, 11 Shenzhen; distancias numéricas por par no recuperadas | Paso 3 h, historia 72 h, +24/48/72 h | Grafo de difusión ponderado por distancia y grafo dirigido por viento histórico. Cambios bruscos evaluados, pero su beneficio predictivo puede surgir de múltiples relaciones espaciales. Añadir viento a los comparadores empeoró casi todos. |
| PM2.5-GNN, Wang 2020 | 184 ciudades chinas; escala interurbana, sin distribución de distancias recuperada | Reanálisis ERA5 en ablación retrospectiva, GFS en despliegue | Término de exportación por viento y altura de capa límite; ablaciones apoyan su utilidad en el ensayo. No extrapolan el efecto a la geometría FIUNA. |

Fuentes: consolidaciones [U03](https://github.com/diegoBaez-F/investigacion_tesis/blob/c4ef7d3a4793c1e507aa72c84ad115f4fe583a9d/ESTADO_DEL_ARTE/REDACCION/SECCION_03/CONSOLIDACION_U03.md), [U05](https://github.com/diegoBaez-F/investigacion_tesis/blob/c4ef7d3a4793c1e507aa72c84ad115f4fe583a9d/ESTADO_DEL_ARTE/REDACCION/SECCION_03/CONSOLIDACION_U05.md), [U06](https://github.com/diegoBaez-F/investigacion_tesis/blob/c4ef7d3a4793c1e507aa72c84ad115f4fe583a9d/ESTADO_DEL_ARTE/REDACCION/SECCION_04/CONSOLIDACION_U06.md) y §§3.3–3.4 de la memoria. Peralta, tablas 7–10, pp. 14–18; Montalvo, tabla 1 y figura 12; Hettige, §§3–4 y apéndice A.5; Wang, tabla 5. Queda pendiente la comparación cuantitativa de geometrías internacionales. El tamaño de las ciudades o los plazos de sus modelos carecen de precisión suficiente para reconstruir sus distancias reales.

## 4. Interpretación física y estadística

- **Correlación espacial.** Dos estaciones pueden responder a la misma concentración de fondo regional, cambios de mezcla, lluvia o ciclos de actividad. Una correlación alta puede aparecer sin un desfase aprovechable.
- **Anticipación estadística.** La historia disponible de un sitio puede aportar información sobre valores futuros de otro condicionada a la historia del receptor y el calendario. Puede reflejar un forzamiento compartido que afecta de manera diferente a cada lugar. Importa que la señal exista antes de la transición local y que su recepción sea oportuna.
- **Advección física.** La secuencia requiere compatibilidad con dirección, velocidad, alcance transversal, continuidad temporal y conexión vertical. Un máximo de correlación desplazada puede surgir también de ciclos diarios con distintas fases.
- **Otros mecanismos.** La mezcla turbulenta cambia coherencia y amplitud. La profundización de la capa límite puede diluir acumulación superficial o incorporar aerosol en altura. Un frente o una banda de precipitación cambia simultáneamente dispersión y remoción en una región. Su velocidad de propagación puede diferir del viento superficial. Las emisiones urbanas sincronizadas por el horario generan estructura espacial repetitiva. La humedad modifica la respuesta óptica del OPC–N2, y cambios del instrumento pueden producir desfases aparentes. La información espacial puede mejorar la estimación de un estado común al reducir ruido local, incluso con cambios simultáneos. Una autocorrelación temporal persistente de ese estado permitiría pronosticarlo.

Una mejora de error a doce horas puede proceder de aprender el ciclo de acumulación y dispersión o estimar mejor el estado inicial regional. Un mecanismo de advección directa a doce horas entre estaciones metropolitanas necesitaría un flujo muy débil y persistente, cuya coherencia tendría que demostrarse. La literatura reunida respalda la existencia de dependencias espaciales y el uso predictivo de otras estaciones. Los resultados publicados admiten varios mecanismos y no ofrecen una escala universal de anticipación.

## 5. Decisión y relación con las demás candidatas

La cuarta candidata debe perder por ahora su condición de brecha independiente. Su formulación anterior concedía demasiado peso a la posibilidad de advertir cambios de un receptor a partir de otro. La geometría limita ese mecanismo a plazos cortos bajo muchos escenarios razonables. Las expectativas para pronósticos horarios de varias horas necesitarían un fundamento diferente. La incertidumbre sobre la estabilidad instrumental y el escaso número de estaciones de fondo agravan la dificultad de interpretar una secuencia.

Conservaría como pregunta subordinada **¿qué parte de la evolución horaria de los registros es compartida entre estaciones y qué información adicional ofrece esa estructura espacial para el plazo de interés?** La caracterización de la representatividad puede establecer primero qué señales son coherentes. La investigación del transporte regional puede examinar casos físicamente compatibles entre Cerrito y la ciudad. La evaluación predictiva puede estudiar si la información de la red aporta valor frente a historia local. El caso particular de anticipar transiciones a partir de otro receptor tendría sentido si emergiera un adelanto reproducible de duración suficiente en datos con soporte temporal adecuado.

Las condiciones que devolverían interés autónomo a B04 serían evidencia de transiciones desfasadas reproducibles, plazos mayores que la incertidumbre de las marcas y el retardo de acceso, y un resultado que supere el ciclo local esperado. Si el orden desaparece al agregar a horas o la respuesta espacial es casi simultánea, la caracterización seguirá aportando conocimiento y la hipótesis de advertencia entre estaciones perderá relevancia. Un resultado de correlación o ganancia predictiva agregada sería insuficiente por sí solo para cambiar este dictamen.

Esta evaluación conserva abierta la discusión sobre información meteorológica y sobre el transporte regional. Sus resultados no establecen frecuencias reales de viento, trayectorias ni tiempos observados de llegada. Los cálculos son estimaciones geométricas y cinemáticas, sin experimentos sobre las series.
