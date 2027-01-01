# E15 · PM₂,₅ en Asunción

**19/11/2020 21:00 a 26/11/2020 20:00, hora oficial local (UTC−3).** La ventana tiene 168 horas continuas (20/11 00:00 a 26/11 23:00 UTC), marcadas por su inicio. El núcleo es la mediana de las medias horarias de las estaciones 2 a 10, con al menos cinco estaciones y seis lecturas válidas por estación. Las estaciones 1 a 6, 8 y 9 cubren 168 de 168 horas; la estación 7 cubre 70 horas y la estación 10 cubre 54 horas. En todas las horas hubo entre 7 y 9 estaciones válidas en el núcleo (73 h con 7, 66 h con 8 y 29 h con 9), por lo que hubo **0 horas sin núcleo** (168 de 168 horas válidas). Cerrito es la estación 11 y cubre 163 de 168 horas (faltan 20/11 01:00, 22/11 02:00, 23/11 03:00, 24/11 01:00 y 25/11 04:00). La llegada HYSPLIT se fecha en UTC al final de cada hora de PM₂,₅, 4 horas después de su marca de inicio local. Las llegadas van del 20/11 01:00 al 27/11 00:00 UTC.

## Historia física

**Origen y transporte.** FIRMS registró 25781 detecciones VIIRS y 7294 MODIS dentro del dominio regional. A menos de 25 km de Asunción hubo 9 detecciones VIIRS y 7 MODIS. El índice GFAS × HYSPLIT alcanzó 1 el 23/11 07:00. En el aeropuerto se archivaron 1 parte con código FU y 19 con lluvia o llovizna.

**Máximo del núcleo.** El PM₂,₅ pasó de 2,35 µg/m³ el 20/11 16:00 a **14,53 µg/m³ el 21/11 01:00**. En esa hora, parte SGAS de las 01:00, viento variable a 1,0 m/s, visibilidad 9,0 km. No existen sondeos locales en Asunción (IGRA v2) en la ventana. En la salida HYSPLIT archivada, el 100,0 % de la residencia a más de 100 km y bajo 2 km quedó al sur del receptor (0,0 % al norte). El paso por fuegos fue de 10,574 h equivalentes y el índice de humo de 0,31. El mínimo posterior fue de 2,06 µg/m³ el 21/11 17:00. CMORPH estimó 0,00 mm desde el pico hasta esa hora, ambos extremos incluidos.

**Máximo de Cerrito.** El PM₂,₅ pasó de 0,97 µg/m³ el 26/11 11:00 a **52,75 µg/m³ el 26/11 17:00**. En esa hora, parte SGAS de las 17:00, viento 180° a 3,6 m/s, visibilidad ≥10,0 km, código RETSRA. No existen sondeos locales en Asunción (IGRA v2) en la ventana. En la salida HYSPLIT archivada, el 98,6 % de la residencia a más de 100 km y bajo 2 km quedó al norte del receptor (1,4 % al sur). El paso por fuegos fue de 4,215 h equivalentes y el índice de humo de 0,29. El mínimo posterior fue de 16,78 µg/m³ el 26/11 19:00. CMORPH estimó 0,24 mm desde el pico hasta esa hora, ambos extremos incluidos.

**Lluvia y aerosol en columna.** CMORPH cubre 168 de 168 horas y suma 27,73 mm en esas horas. 8 pasadas MODIS con al menos diez píxeles válidos de calidad 3 dentro de 50 km. Rango −0,050–0,121 a 550 nm. El máximo se registró el 22/11 10:25.

## Picos y descensos

Se aplicó por serie una prominencia ≥8 µg/m³ y una separación ≥12 h (conservando las 5 horas ausentes de Cerrito sin alterar la serie observada). Los mínimos delimitan el cambio observado entre picos o hasta el borde de la ventana. El índice adimensional se normalizó por el máximo del episodio. El paso por fuegos expresa horas equivalentes archivadas bajo 2 km, a más de 100 km de Asunción, en celdas de 0,5° con al menos cinco detecciones en ±12 h. El guion usa los partes de SGAS más próximos dentro de ±30 min. El signo «—» indica un dato ausente.

### Núcleo

| Pico, hora local | Núcleo, mínimo previo → pico → mínimo posterior (µg/m³) | Índice | Paso por fuegos (h equivalentes) | Capa límite WRF / ERA5 (m) |
|---|---|---:|---:|---:|
| 21/11 01:00 | 2,35 (20/11 16:00) → **14,53** → 2,06 (21/11 17:00) | 0,31 | 10,5737 | 241,62 / 216,39 |
| 21/11 20:00 | 2,06 (21/11 17:00) → **13,27** → 1,36 (22/11 14:00) | 0,21 | 6,3882 | 1858,36 / 154,02 |
| 23/11 05:00 | 1,36 (22/11 14:00) → **12,85** → 1,33 (26/11 03:00) | 0,85 | 15,1103 | 710,84 / 92,42 |

### Cerrito

| Pico, hora local | Cerrito, mínimo previo → pico → mínimo posterior (µg/m³) | Índice | Paso por fuegos (h equivalentes) | Capa límite WRF / ERA5 (m) |
|---|---|---:|---:|---:|
| 20/11 04:00 | 4,54 (19/11 21:00) → **16,53** → 0,96 (20/11 13:00) | 0,16 | 9,2230 | 170,66 / 71,66 |
| 20/11 22:00 | 0,96 (20/11 13:00) → **27,54** → 0,92 (21/11 15:00) | 0,21 | 8,5332 | 52,44 / 151,95 |
| 21/11 20:00 | 0,92 (21/11 15:00) → **12,78** → 1,37 (22/11 16:00) | 0,21 | 6,3882 | 1858,36 / 154,02 |
| 23/11 00:00 | 1,37 (22/11 16:00) → **18,76** → 1,05 (23/11 14:00) | 0,62 | 14,1234 | 836,03 / 157,08 |
| 24/11 22:00 | 1,05 (23/11 14:00) → **14,73** → 0,69 (25/11 14:00) | 0,25 | 4,4690 | 412,06 / 323,04 |
| 25/11 21:00 | 0,69 (25/11 14:00) → **10,92** → 0,97 (26/11 11:00) | 0,17 | 4,1012 | 179,50 / 229,79 |
| 26/11 17:00 | 0,97 (26/11 11:00) → **52,75** → 16,78 (26/11 19:00) | 0,29 | 4,2147 | 2341,50 / 557,25 |

### Extremos y cobertura por estación

| Estación | Horas | Mínimo (µg/m³) | Máximo (µg/m³) |
|---|---:|---|---|
| 1 | 168 | 1,51 (25/11 14:00) | 47,88 (23/11 00:00) |
| 2 | 168 | 1,05 (25/11 18:00) | 55,98 (22/11 05:00) |
| 3 | 168 | 1,42 (26/11 03:00) | 22,36 (26/11 15:00) |
| 4 | 168 | 0,83 (26/11 08:00) | 34,48 (23/11 02:00) |
| 5 | 168 | 0,70 (26/11 08:00) | 12,26 (21/11 01:00) |
| 6 | 168 | 1,89 (26/11 08:00) | 50,56 (26/11 18:00) |
| 7 | 70 | 1,22 (22/11 15:00) | 17,46 (23/11 04:00) |
| 8 | 168 | 1,41 (25/11 14:00) | 29,83 (26/11 18:00) |
| 9 | 168 | 0,59 (26/11 09:00) | 21,21 (21/11 00:00) |
| 10 | 54 | 0,83 (26/11 09:00) | 16,62 (23/11 00:00) |
| 11, Cerrito | 163 | 0,69 (25/11 14:00) | 52,75 (26/11 17:00) |

## Pruebas y fuentes

| Evidencia | Qué sostiene | Fuente archivada |
|---|---|---|
| Observación de superficie | Extremos horarios FIUNA, cobertura por estación (estaciones 7 y 10 parciales; 0 h sin núcleo), viento, visibilidad y códigos del tiempo presente en SGAS. | [FIUNA](salidas/pm25_horario_estacion_E15.csv) · [METAR](salidas/metar_leido.csv) |
| Perfiles observados | 0 sondeos locales en Asunción; 34 sondeos regionales (Foz 14, Campo Grande 7, Resistencia 7, Uruguaiana 6) en la ventana. | [IGRA, niveles](salidas/sondeos_niveles.csv) · [IGRA, resumen](salidas/sondeos_resumen.csv) |
| Teledetección | 8 pasadas MODIS válidas, focos detectados por FIRMS, 6 imágenes de reflectancia y 168 horas de lluvia estimada por CMORPH de NOAA/NCEI. | [MODIS](salidas/aod_50km.csv) · [FIRMS](salidas/fuegos_region.csv) · [VIIRS](salidas/fig_E15_viirs.pdf) · [CMORPH](salidas/lluvia_cmorph_asuncion.csv) |
| Solo modelo o reanálisis | Residencia retrospectiva, paso por fuegos, índice de humo y alturas de capa límite archivadas (sin nuevas corridas de WRF, CHIMERE ni HYSPLIT). De 168 llegadas, 0 tuvieron <2 h equivalentes, 77 entre 2 y <6, y 91 al menos 6. | [HYSPLIT y GFAS](salidas/procedencia_humo_horaria.csv) · [ERA5](salidas/capa_limite_era5_asuncion.csv) · [Cronología](salidas/cronologia_horaria.csv) |
| Sin prueba | La fuente y composición del PM₂,₅ en cada pico, la altura del humo, la estructura vertical local y la contribución del lavado o de la dispersión a los descensos. | Las mediciones disponibles caracterizan concentraciones superficiales, el tiempo presente y los sondeos regionales. |

**Capa límite ERA5.** Serie horaria curada de la celda de 25,25° S y 57,50° O, usada también en las entregas anteriores. La altura está disponible para 168 de 168 horas.

**Lo no conseguido.** Faltan sondeos IGRA v2 en Asunción (0 en la ventana), 168 horas de pluviómetro en la estación 86218, 98 horas en la estación 7, 114 horas en la estación 10 y 5 horas en la estación 11 (Cerrito: 20/11 01:00, 22/11 02:00, 23/11 03:00, 24/11 01:00 y 25/11 04:00 UTC−3). Las fuentes consultadas carecen de mediciones de composición y perfiles verticales de aerosol.

[Figuras y explicaciones](salidas/README.md)
