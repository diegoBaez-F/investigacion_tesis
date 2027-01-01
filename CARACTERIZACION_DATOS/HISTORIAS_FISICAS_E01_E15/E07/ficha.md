# E07 · PM₂,₅ en Asunción

**16/12/2019 21:00 a 23/12/2019 20:00, hora oficial local (UTC−3).** Las 168 horas empiezan entre el 17/12 a las 00:00 y el 23/12 a las 23:00 UTC. El núcleo es la mediana de las medias horarias de las estaciones 2 a 10, con al menos cinco estaciones y seis lecturas por estación. Cerrito es la estación 11. En HYSPLIT la llegada UTC marca el fin de la hora observada, cuatro horas después de su marca de inicio local. Las llegadas van del 17/12 a la 01:00 al 24/12 a las 00:00 UTC.

## Historia física

**Origen y transporte.** FIRMS registró 3.844 detecciones VIIRS y 1.109 MODIS en el dominio regional. En el pico del núcleo del 18/12 a las 23:00, casi toda la residencia modelada bajo 2 km y a más de 100 km quedó al sur de la latitud de Asunción. En el pico del 20/12 a las 22:00, esa residencia quedó al norte. En ambos picos, el paso por celdas con fuego fue inferior a una hora equivalente.

**Acumulación y descenso.** El núcleo alcanzó 13,51 µg/m³ el 18/12 a las 23:00, con calma en el METAR, y registró 1,62 µg/m³ el 19/12 a las 15:00. CMORPH estimó cero en la celda de Asunción durante ese descenso. El 20/12 a las 20:00, Cerrito registró su máximo de 34,83 µg/m³ y el núcleo registró 4,92. A las 23:35 SGAS informó humo y tormenta, con 4 km de visibilidad. CMORPH estimó 14,91 mm el 20/12 y 46,75 mm el 21/12. Cerrito bajó a 0,27 µg/m³ el 21/12 a las 13:00. El sondeo local del 20/12 a las 12 UTC registró una inversión de +1,0 °C entre 389 y 602 m.

**Giro del 21/12 (hora local UTC−3).**

| Serie | Hora | Punto y definición |
|---|---|---|
| Observada | **10:30** | METAR de Silvio Pettirossi (SGAS). Primer parte de la secuencia de al menos seis horas con dirección nominal estrictamente entre 90° y 270°. |
| Simulada | **08:00** | Viento a 10 m en la celda de Asunción del diagnóstico WRF archivado. Inicio de seis horas consecutivas con componente meridional de sur, tras una hora con componente de norte, y con mayor presión superficial y menor temperatura a 2 m que 24 h antes en cada una de las seis horas. |

## Picos y descensos

Máximos locales con prominencia ≥8 µg/m³ y separación ≥12 h por serie. Los mínimos se toman entre los picos seleccionados o hasta el borde de la ventana. El índice adimensional de 0 a 1 está normalizado por su máximo en E07. El paso por fuegos se expresa en horas equivalentes bajo 2 km, a más de 100 km, sobre celdas de 0,5° con al menos cinco detecciones a ±12 h.

### Núcleo

| Pico, hora local | Núcleo, mínimo previo → pico → mínimo posterior (µg/m³) | Índice | Paso por fuegos (h equivalentes) | Capa límite WRF / ERA5 (m) |
|---|---|---:|---:|---:|
| 18/12 23:00 | 1,50 (17/12 03:00) → **13,51** → 1,62 (19/12 15:00) | 0,04 | 0,1581 | 245,77 / 45,20 |
| 20/12 22:00 | 1,62 (19/12 15:00) → **9,90** → 1,51 (21/12 14:00) | 0,13 | 0,6777 | 250,30 / 265,46 |

### Cerrito

| Pico, hora local | Cerrito, mínimo previo → pico → mínimo posterior (µg/m³) | Índice | Paso por fuegos (h equivalentes) | Capa límite WRF / ERA5 (m) |
|---|---|---:|---:|---:|
| 17/12 03:00 | 1,90 (16/12 22:00) → **12,68** → 1,34 (17/12 13:00) | 0,11 | 1,0332 | 51,62 / 257,75 |
| 17/12 20:00 | 1,34 (17/12 13:00) → **17,31** → 0,43 (19/12 15:00) | 0,08 | 0,2507 | 321,58 / 143,00 |
| 19/12 20:00 | 0,43 (19/12 15:00) → **10,56** → 1,09 (19/12 22:00) | 0,22 | 0,7252 | 415,22 / 128,64 |
| 20/12 20:00 | 1,09 (19/12 22:00) → **34,83** → 0,27 (21/12 13:00) | 0,13 | 0,5735 | 416,98 / 346,81 |
| 22/12 05:00 | 0,27 (21/12 13:00) → **26,16** → 0,97 (22/12 16:00) | 0,09 | 0,2885 | 397,85 / 144,87 |
| 23/12 05:00 | 0,97 (22/12 16:00) → **20,05** → 1,41 (23/12 13:00) | 0,09 | 0,0854 | 239,03 / 112,69 |

### Extremos por estación

| Estación | Horas | Mínimo (µg/m³) | Máximo (µg/m³) |
|---|---:|---|---|
| 1 | 0 | — | — |
| 2 | 168 | 1,55 (22/12 15:00) | 17,34 (21/12 07:00) |
| 3 | 168 | 2,16 (20/12 03:00) | 30,51 (23/12 20:00) |
| 4 | 168 | 0,80 (21/12 13:00) | 17,00 (23/12 08:00) |
| 5 | 168 | 1,08 (21/12 17:00) | 27,02 (19/12 18:00) |
| 6 | 168 | 1,11 (21/12 14:00) | 37,86 (18/12 22:00) |
| 7 | 168 | 0,98 (21/12 15:00) | 10,13 (20/12 23:00) |
| 8 | 168 | 1,31 (21/12 11:00) | 13,73 (19/12 21:00) |
| 9 | 168 | 0,32 (21/12 15:00) | 39,70 (19/12 20:00) |
| 10 | 168 | 1,08 (17/12 03:00) | 12,28 (18/12 21:00) |
| 11, Cerrito | 168 | 0,27 (21/12 13:00) | 34,83 (20/12 20:00) |

## Pruebas y fuentes

| Evidencia | Qué sostiene | Fuente |
|---|---|---|
| Observaciones de superficie | Concentraciones por estación, viento nominal, visibilidad, humo y tormenta registrados en el aeropuerto. | [FIUNA](salidas/pm25_horario_estacion_E07.csv) · [METAR](salidas/metar_leido.csv) |
| Perfil y teledetección | Estratificación y viento por alturas, precipitación estimada, detecciones térmicas y cuatro pasadas válidas de AOD. | [IGRA](salidas/sondeos_resumen.csv) · [CMORPH](salidas/lluvia_cmorph_asuncion.csv) · [FIRMS](salidas/fuegos_region.csv) · [MODIS](salidas/aod_50km.csv) |
| Solo modelo o reanálisis | Residencia retrospectiva, paso por fuegos, índice y altura de capa límite. En las 168 llegadas hubo 150 con menos de 2 h equivalentes, 18 intermedias y ninguna con al menos 6 h. | [HYSPLIT y GFAS](salidas/procedencia_humo_horaria.csv) · [Cronología horaria](salidas/cronologia_horaria.csv) · [Diagnóstico WRF](../estructura_3d_E01_E15_20261228/salidas/E07/eventos_asuncion.tsv) |
| Sin prueba | Origen del PM₂,₅ en los sensores, altura del humo y contribución del lavado al descenso. | Los perfiles IGRA miden viento y temperatura. CMORPH estima precipitación en una celda. |

**Lo no conseguido.** No hay precipitación horaria en la serie de Meteostat 86218 para E07. No hubo AOD que alcanzara el requisito de diez píxeles válidos del 19 al 22/12. Faltan composición y perfiles de aerosol para atribuir los picos.

[Figuras y explicaciones](salidas/README.md)
