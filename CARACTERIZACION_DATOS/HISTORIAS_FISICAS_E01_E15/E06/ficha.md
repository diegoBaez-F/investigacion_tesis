# E06 · PM₂,₅ en Asunción

**29/10/2019 21:00 a 05/11/2019 20:00, hora oficial local (UTC−3).** Son 168 horas de observación, de 30/10 00:00 a 05/11 23:00 UTC. Cada marca indica el inicio del intervalo. El núcleo es la mediana de las medias horarias de las estaciones 2 a 10, con al menos cinco estaciones por hora. Cada media requiere seis lecturas válidas. Cerrito es la estación 11.

La llegada de HYSPLIT corresponde al **fin** de la hora observada. A la hora local de inicio se suman cuatro horas para obtener la llegada UTC. La primera llegada es el 30/10 a las 01:00 UTC y la última el 06/11 a las 00:00 UTC.

## Historia física

**Origen y transporte.** FIRMS registró focos térmicos en el dominio regional, incluidos 45 de VIIRS y 12 de MODIS a menos de 25 km de Asunción. En las salidas HYSPLIT, la residencia a más de 100 km y bajo 2 km fue mayormente al norte de Asunción en ambos picos del núcleo. El 02/11 a las 21:00, 37,72 de esas 41,01 h equivalentes correspondieron a celdas al norte de la latitud del receptor. En esa hora, el METAR de superficie registró viento de 160° a 8 kt. El transporte integrado del modelo y el viento observado describen escalas temporales distintas.

**Giro al sector sur del 31/10.** SGAS registró 060° a 3 kt a las 00:00, calma a la 01:00 y 240° a 14 kt a la 01:20 (04:20 UTC). A las 02:00 registró 220° a 12 kt y a las 04:00, 200° a 13 kt. De las 00:00 a las 04:00 la temperatura pasó de 32 a 27 °C. El sondeo de las 08:32 registró viento de 210° en el primer nivel, de 330° a unos 841 m y una inversión de +7,0 °C entre 542 y 684 m. El núcleo bajó de 11,62 µg/m³ a las 00:00 a 4,57 a las 02:00, con 0,00 mm/h en la celda CMORPH en ambas horas. A las 04:00 la visibilidad llegó a ≥10 km.

**Acumulación y descenso.** El 30/10, MODIS registró AOD de 0,627 a las 11:45 y 0,541 a las 14:30. El índice de humo alcanzó 1,00 a las 09:00, con 10,91 µg/m³ en el núcleo. El 02/11, el núcleo subió de 12,25 µg/m³ a las 19:00 a su máximo de **47,15 µg/m³ a las 21:00**. SGAS informó humo a las 21:15 y 22:00, con 3 y 5 km de visibilidad. El núcleo bajó a 5,97 µg/m³ a las 23:00. Cerrito alcanzó **75,36 µg/m³ a las 00:00 del 03/11**, con 4,72 µg/m³ en el núcleo. La celda CMORPH marcó cero entre las 21:00 y las 00:00 y registró lluvia a partir de la 01:00, con un acumulado de 16,28 mm el 03/11. El mínimo del núcleo fue 2,40 µg/m³ el 04/11 a las 15:00, y el de Cerrito fue 1,54 µg/m³ ese día a las 17:00.

## Picos y descensos

Picos locales con prominencia ≥8 µg/m³ y separación ≥12 h, seleccionados por separado para el núcleo y Cerrito. Los mínimos se toman entre los picos seleccionados o hasta el borde de la ventana. Las concentraciones están en µg/m³. El paso por fuegos son horas equivalentes de residencia bajo 2 km y fuera de 100 km en celdas de 0,5° con al menos cinco detecciones a ±12 h. El índice adimensional de 0 a 1 usa el máximo del episodio.

### Núcleo

| Pico, hora local | Núcleo, mínimo previo → pico → mínimo posterior | Índice de humo | Paso por fuegos (h equivalentes) | Capa límite WRF / ERA5 (m) |
|---|---|---:|---:|---:|
| 30/10 21:00 | 4,23 (30/10 14:00) → **19,95** → 2,74 (01/11 12:00) | 0,67 | 11,4594 | 180,30 / 175,55 |
| 02/11 21:00 | 2,74 (01/11 12:00) → **47,15** → 2,40 (04/11 15:00) | 0,30 | 5,3568 | 179,89 / 95,31 |

### Cerrito

| Pico, hora local | Cerrito, mínimo previo → pico → mínimo posterior | Índice de humo | Paso por fuegos (h equivalentes) | Capa límite WRF / ERA5 (m) |
|---|---|---:|---:|---:|
| 29/10 23:00 | 34,27 (29/10 21:00) → **43,89** → 4,67 (30/10 15:00) | 0,33 | 9,4095 | 248,95 / 245,78 |
| 30/10 23:00 | 4,67 (30/10 15:00) → **34,26** → 2,20 (31/10 17:00) | 0,71 | 12,3091 | 179,91 / 117,19 |
| 01/11 00:00 | 2,20 (31/10 17:00) → **41,03** → 2,09 (01/11 09:00) | 0,43 | 8,8643 | 1891,98 / 252,60 |
| 01/11 21:00 | 2,09 (01/11 09:00) → **18,07** → 4,66 (02/11 09:00) | 0,20 | 8,1213 | 416,78 / 117,33 |
| 03/11 00:00 | 4,66 (02/11 09:00) → **75,36** → 4,92 (03/11 15:00) | 0,14 | 5,2852 | 1299,79 / 448,47 |
| 04/11 03:00 | 4,92 (03/11 15:00) → **20,91** → 1,54 (04/11 17:00) | 0,51 | 10,8208 | 1125,89 / 316,46 |
| 04/11 19:00 | 1,54 (04/11 17:00) → **19,04** → 5,02 (04/11 21:00) | 0,21 | 4,9713 | 512,99 / 430,92 |
| 05/11 07:00 | 5,02 (04/11 21:00) → **23,11** → 2,42 (05/11 18:00) | 0,17 | 7,3447 | 491,76 / 175,46 |

### Extremos por estación

Concentraciones horarias en µg/m³. [Tabla archivada](salidas/pm25_extremos_estaciones.csv)

| Estación | Horas | Mínimo, fecha y hora | Máximo, fecha y hora |
|---|---:|---|---|
| 1 | 0 | — | — |
| 2 | 168 | 2,10 (04/11 20:00) | 30,27 (02/11 21:00) |
| 3 | 168 | 2,73 (04/11 15:00) | 81,93 (02/11 21:00) |
| 4 | 168 | 1,59 (04/11 16:00) | 47,15 (02/11 21:00) |
| 5 | 168 | 1,30 (04/11 16:00) | 42,96 (02/11 21:00) |
| 6 | 168 | 2,08 (04/11 17:00) | 97,97 (02/11 21:00) |
| 7 | 168 | 1,77 (31/10 17:00) | 49,75 (02/11 21:00) |
| 8 | 168 | 2,06 (04/11 15:00) | 48,89 (02/11 21:00) |
| 9 | 168 | 1,46 (05/11 15:00) | 46,70 (02/11 21:00) |
| 10 | 168 | 1,92 (05/11 16:00) | 45,49 (02/11 21:00) |
| 11, Cerrito | 168 | 1,54 (04/11 17:00) | 75,36 (03/11 00:00) |

## Pruebas y fuentes

| Evidencia | Resultado | Fuente |
|---|---|---|
| Observación de superficie | Picos a distintas horas en el núcleo y en Cerrito, giro al sur y dos partes de humo. | [FIUNA por estación](salidas/pm25_horario_estacion_E06.csv) · [METAR con partes originales](salidas/metar_leido.csv) |
| Perfil observado | Inversión y diferencia de dirección con la altura la mañana posterior al giro. | [IGRA, niveles](salidas/sondeos_niveles.csv) · [IGRA, resumen](salidas/sondeos_resumen.csv) |
| Teledetección | Siete pasadas con AOD válido a 550 nm. Las dos del 31/10 tuvieron cero píxeles válidos de calidad 3 en el radio de 50 km. Se documentan focos, imágenes RGB y precipitación estimada por celda. | [MODIS](salidas/aod_50km.csv) · [FIRMS](salidas/fuegos_region.csv) · [CMORPH](salidas/lluvia_cmorph_asuncion.csv) · [VIIRS](salidas/fig_E06_viirs.pdf) |
| Solo modelo o reanálisis | Procedencia retrospectiva, paso por fuegos, índice de humo y alturas de capa límite de WRF y ERA5. En las 168 llegadas archivadas hubo 135 con ≥6 h equivalentes, 33 intermedias y ninguna con <2 h. | [Procedencia e índice](salidas/procedencia_humo_horaria.csv) · [Cronología](salidas/cronologia_horaria.csv) |
| Sin prueba | Origen del PM₂,₅ de cada sitio, altura del aerosol y contribución de la mezcla o la deposición al descenso. | El METAR registra tiempo presente en SGAS. El sondeo caracteriza viento y temperatura y CMORPH estima lluvia por celda. |

**Lo no conseguido.** No hay precipitación horaria en la serie de Meteostat 86218 para la ventana. Falta una imagen VIIRS archivada para el 29/10, fecha del primer pico de Cerrito, y una medición de composición o perfil de aerosol para atribuir los picos.

[Explicaciones de las figuras](salidas/README.md)
