# E02 · PM₂,₅ en Asunción

**19–28 de agosto de 2019, hora local (UTC−4).** Ventana del índice de humo. El núcleo es la mediana de las medias horarias de las estaciones 2 a 10. Cerrito es la estación 11. Las medias por estación usan al menos seis lecturas válidas por hora.

## Historia física

**Origen y transporte.** El 22/08 a las 11:00 y 12:00, Silvio Pettirossi informó humo (FU) y 5 km de visibilidad, con viento del sector sur. Para la primera hora, la trayectoria a 100 m se remonta al sur y al este, y la de 500 m pasa por el este de Paraguay. Para el 23/08 de madrugada, las llegadas a 100 y 500 m se remontan al sector sur. El 26/08 a las 11:00, la trayectoria a 100 m pasa por el este. La llegada a 500 m se remonta al norte y noreste, y la de 1000 m pasa al noroeste de Asunción. El cruce archivado de esas rutas con FIRMS registra detecciones en varios tramos.

**Acumulación.** El 23/08 a las 03:00, el núcleo registró 51 µg/m³ y Cerrito 152,72. A las 06:00 el núcleo había bajado a 21 y Cerrito registró 299,98. El sondeo de las 12 UTC del mismo día registró una inversión de +5,4 °C entre 235 y 774 m. El 26/08, el viento en el aeropuerto pasó de 060° a 210° entre las 04:00 y las 05:00. Durante el episodio de lluvia de esa mañana, el núcleo pasó de 4 µg/m³ a las 03:00 a 40 a las 08:00 y a 94 a las 11:00. En esa última hora Cerrito registró 186,99 y la visibilidad en SGAS fue de 5 km. El sondeo del 26/08 de las 12 UTC registró una inversión de +2,8 °C entre 250 y 525 m.

**Descenso.** El 26/08 el núcleo bajó a 24 µg/m³ a las 14:00 y a 19 a las 16:00. La visibilidad llegó a 10 km o más a las 16:00. CMORPH estimó 49,00 mm en la celda de Asunción ese día. El 27/08 a las 04:00 Cerrito registró un nuevo pico de 160,53 con 19 en el núcleo. A las 14:00 se registraron 4,40 y 6, respectivamente. El 27/08, el acumulado diario de CMORPH en la celda fue 0,00 mm.

## Picos y descensos

Momentos ya seleccionados en el archivo de trayectorias. PM₂,₅ en µg/m³. El registro archivado del núcleo está redondeado a unidades.

| Hora local | Núcleo | Cerrito | Índice de humo |
|---|---:|---:|---:|
| 22/08 11:00, pico | 23 | 12,69 | 0,3163 |
| 23/08 03:00, pico | 51 | 152,72 | 0,1371 |
| 23/08 06:00, pico de Cerrito | 21 | 299,98 | 0,1428 |
| 23/08 20:00, pico | 46 | 11,13 | 0,1989 |
| 25/08 04:00, mínimo | 5 | 11,20 | 0,4433 |
| 26/08 03:00, mínimo | 4 | 5,97 | 0,5632 |
| 26/08 08:00, pico | 40 | 55,33 | 0,5057 |
| 26/08 11:00, pico | 94 | 186,99 | 0,5864 |
| 27/08 04:00, pico de Cerrito | 19 | 160,53 | 0,4409 |
| 27/08 14:00, mínimo | 6 | 4,40 | 0,3672 |

## Pruebas y fuentes

Los cruces archivados buscan focos a 50 km o menos de cada trayectoria, desde 6 h antes hasta 3 h después del paso modelado.

| Evidencia | Qué sostiene | Fuente archivada |
|---|---|---|
| Observación de superficie | Humo en el aeropuerto el 22/08. Picos de Cerrito y del núcleo a horas distintas. Giro y lluvia el 26/08. | [Núcleo y estaciones](salidas/01.log) · [Cerrito y demás estaciones](salidas/pm25_horario_estacion_E02.csv) · [METAR](salidas/metar_SGAS_leido.csv) |
| Perfil observado y teledetección | Inversiones, focos FIRMS y estimación satelital de lluvia. El AOD a 550 nm fue 0,780 el 25/08 a las 09:20. El 26/08 no figura una pasada válida y el RGB de ese día muestra nubosidad sobre Asunción. | [IGRA](salidas/sondeos_resumen.csv) · [FIRMS](salidas/fuegos_region.csv) · [CMORPH](salidas/06.log) · [AOD MODIS](salidas/aod_50km.csv) · [VIIRS](salidas/imagenes_viirs_22a27.png) |
| Solo modelo | Rutas de 72 h e índice adimensional GFAS × HYSPLIT de 120 h. El índice llegó a 1 el 19/08 a las 00:00, cuando el núcleo registró 4 µg/m³. | [Trayectorias](salidas/retrotrayectorias.csv) · [Cruce con focos](salidas/fuegos_en_trayectorias.csv) · [Índice](../historia_humo_indice_E01_E04_20261231/salidas/indice_humo.csv) |
| Sin prueba | Fuente de los picos de Cerrito, origen del PM₂,₅ durante la tormenta y contribución del lavado al descenso. | El METAR documenta tiempo presente y CMORPH estima lluvia por celda. |

**Lo no conseguido.** Falta una medida local de la altura del humo y una atribución química de los picos. No consta AOD válido para el 26/08.

[Epígrafes y figuras archivadas](epigrafes.md)
