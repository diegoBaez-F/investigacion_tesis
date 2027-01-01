# E04 · PM₂,₅ en Asunción

**11–19 de septiembre de 2019, hora local (UTC−4).** Ventana del índice de humo. El núcleo es la mediana de las medias horarias de las estaciones 2 a 10. Cerrito es la estación 11. Las medias por estación usan al menos seis lecturas válidas por hora.

## Historia física

**Origen y transporte.** En los picos del 15/09 a las 18:00 y del 16/09 a las 13:00, las trayectorias que llegan a 100 y 500 m se remontan al norte. En la llegada de las 13:00 del 16/09, el cruce de la trayectoria de 500 m con FIRMS registra 846 detecciones próximas en el tramo de 12 a 24 h previas. El sondeo del 16/09 de las 12 UTC registró viento de 320° a 18,5 m/s a unos 507 m y una inversión de +5,8 °C entre el primer nivel y 299 m.

**Acumulación y paso frontal.** Cerrito registró 156,54 µg/m³ el 15/09 a las 18:00. El núcleo registró 24 y SGAS informó humo (FU) y 5 km de visibilidad. El 16/09, el AOD fue 1,369 a las 10:20 y 1,339 a las 13:05. El índice de humo alcanzó 1 a las 10:00. Entre las 17:00 y las 17:20, el viento de SGAS pasó de 060° a 2,6 m/s a 220° a 7,7 m/s. En los sensores, la mediana de temperatura bajó de 36,6 °C a las 16:30 a 27,5 °C a las 18:30. El núcleo pasó de 23 µg/m³ a las 16:00 a 5 a las 22:00. En esa hora SGAS registró 200° a 10,3 m/s y visibilidad de al menos 10 km. La celda CMORPH registró 0,00 mm el 16/09.

**Repunte del 17/09 y descenso.** A las 20:00, el núcleo registró 43 µg/m³ y Cerrito 63,61. En SGAS el viento era de 170° a 2,1 m/s, con visibilidad de al menos 10 km y sin código FU. En HYSPLIT, el aire que llegaba a 100 m venía del sur. La trayectoria con llegada a 500 m había pasado por el Chaco. El cruce a 500 m registra 455 detecciones próximas en el tramo de 24 a 48 h. La causa del repunte queda abierta. El 18/09 a las 14:00, el núcleo volvió a 5 µg/m³ y Cerrito registró 4,85, con viento de 200° a 6,2 m/s. CMORPH registró 0,00 mm en la celda los días 17 y 18/09.

## Picos y descensos

Momentos ya seleccionados en el archivo de trayectorias. PM₂,₅ en µg/m³. El registro archivado del núcleo está redondeado a unidades.

| Hora local | Núcleo | Cerrito | Índice de humo |
|---|---:|---:|---:|
| 13/09 21:00, pico | 45 | 17,99 | 0,0386 |
| 14/09 20:00, pico | 37 | 19,79 | 0,2678 |
| 15/09 18:00, pico de Cerrito | 24 | 156,54 | 0,4305 |
| 16/09 13:00, pico | 24 | 24,38 | 0,8594 |
| 16/09 22:00, mínimo | 5 | 9,46 | 0,5233 |
| 17/09 20:00, pico | 43 | 63,61 | 0,3608 |
| 18/09 14:00, mínimo | 5 | 4,85 | 0,1647 |
| 19/09 12:00, pico | 19 | 12,85 | 0,2822 |

## Pruebas y fuentes

Los cruces archivados buscan focos a 50 km o menos de cada trayectoria, desde 6 h antes hasta 3 h después del paso modelado.

| Evidencia | Qué sostiene | Fuente archivada |
|---|---|---|
| Observación de superficie | Humo el 15 y 16/09, giro al suroeste, enfriamiento y caída de PM₂,₅ el 16/09. Repunte en las estaciones el 17/09. | [Núcleo y estaciones](salidas/01.log) · [PM₂,₅ por estación](salidas/pm25_horario_estacion_E04.csv) · [Meteorología y cronología](salidas/09.log) · [METAR](salidas/metar_SGAS_leido.csv) |
| Perfil observado y teledetección | Inversión y vientos por niveles, detecciones de fuego, AOD de columna y lluvia estimada. El 17/09 no figura una pasada válida de AOD. El 18/09 se registró AOD de 0,393 a las 10:10. | [IGRA](salidas/sondeos_resumen.csv) · [FIRMS](salidas/fuegos_region.csv) · [AOD MODIS](salidas/aod_50km.csv) · [VIIRS](salidas/fig_E04_viirs.pdf) · [CMORPH](salidas/06.log) |
| Solo modelo | Procedencia según altura de llegada y proximidad temporal y espacial a focos. Índice adimensional GFAS × HYSPLIT de 120 h, normalizado por el máximo de E04. | [Trayectorias](salidas/retrotrayectorias.csv) · [Cruce con focos](salidas/fuegos_en_trayectorias.csv) · [Índice](../historia_humo_indice_E01_E04_20261231/salidas/indice_humo.csv) |
| Sin prueba | Causa del repunte del 17/09, procedencia del PM₂,₅ medido en cada sitio y transferencia de aerosol desde el aire que pasó por el Chaco hasta los sensores. | Las trayectorias describen el recorrido del aire a distintas alturas de llegada. |

**Lo no conseguido.** Falta AOD válido para el 17/09 y un perfil de aerosol que ubique el humo respecto de la superficie durante el repunte. La contribución de la ventilación y la deposición a los descensos queda sin cuantificar.

[Epígrafes y figuras archivadas](epigrafes.md)
