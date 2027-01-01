# E01 · PM₂,₅ en Asunción

**18–25 de julio de 2019, hora local (UTC−4).** Ventana de la figura del índice de humo. La serie FIUNA por estación usa medias horarias con al menos seis lecturas. La figura muestra el núcleo como mediana de las estaciones 2 a 10 y Cerrito como estación 11. Para E01 están archivados los valores horarios por estación y, en la cronología, la mediana de las lecturas individuales de las estaciones 2 a 10 agrupadas por hora.

## Historia física

**Origen y transporte.** FIRMS registró focos dentro y fuera de Paraguay. El 22/07, el resumen archivado sitúa 29 detecciones VIIRS y una MODIS entre 50 y 100 km de Asunción. Para las llegadas de las 17:00 y 20:00, las trayectorias HYSPLIT parten hacia el norte al seguirlas hacia atrás. En las 12 h previas, la trayectoria con llegada a 500 m coincidió con 10 y 8 detecciones cercanas, respectivamente. Para la llegada a 100 m, el recuento del mismo tramo fue cero en ambos casos.

**Acumulación.** El 22/07 a las 17:00 y 17:20, Silvio Pettirossi registró calma, humo (FU) y 5 km de visibilidad. A las 18:00 informó viento de 230° a 3,6 m/s. La mediana de las lecturas FIUNA agrupadas por hora subió de 17,63 a las 16:00 a 50,05 µg/m³ a las 20:00. Cerrito registró 53,75 a las 20:00 y 85,91 a las 21:00, cuando la mediana de las lecturas ya había bajado a 19,84. El índice de humo llegó a 1 a las 23:00. En el sondeo del 22/07 de las 12 UTC se registraron una inversión de +3,2 °C entre 220 y 501 m y viento casi del norte a 483 m.

**Descenso.** El 23/07, CMORPH estimó 3,17 y 3,49 mm/h en la celda de Asunción a las 02:00 y 03:00. Cerrito todavía registró 66,31 µg/m³ a las 04:00. A las 06:00 del 24/07 la mediana de las lecturas fue 1,87 y Cerrito registró 2,20. Las trayectorias de ese mínimo con llegada a 100 y 500 m se remontan al sur o suroeste.

## Picos y descensos

Momentos ya seleccionados en el archivo de trayectorias. El núcleo es la mediana de las medias horarias de las estaciones 2 a 10. Las concentraciones de PM₂,₅ están en µg/m³.

| Hora local | Núcleo | Mediana de lecturas agrupadas por hora | Cerrito | Índice de humo |
|---|---:|---:|---:|---:|
| 19/07 06:00, pico | 33,01 | 35,54 | 38,96 | 0,1974 |
| 22/07 03:00, mínimo | 3,06 | 3,07 | 3,34 | 0,2944 |
| 22/07 17:00, pico | 29,28 | 30,22 | 11,23 | 0,7012 |
| 22/07 20:00, pico | 49,82 | 50,05 | 53,75 | 0,9379 |
| 23/07 03:00, pico | 25,82 | 27,00 | 26,11 | 0,7669 |
| 24/07 06:00, mínimo | 2,17 | 1,87 | 2,20 | 0,2717 |
| 25/07 01:00, mínimo | 1,24 | 0,80 | 1,02 | 0,0804 |

## Pruebas y fuentes

Los cruces archivados buscan focos a 50 km o menos de cada trayectoria, desde 6 h antes hasta 3 h después del paso modelado.

| Evidencia | Qué sostiene | Fuente archivada |
|---|---|---|
| Observación de superficie | Diferencias de PM₂,₅ entre sitios, humo en calma y giro posterior al suroeste. | [FIUNA por estación](salidas/pm25_horario_estacion_E01.csv) · [Cronología](salidas/cronologia_horaria.csv) · [METAR](datos/metar_SGAS.csv) |
| Perfil observado y teledetección | Inversión y viento por niveles. Focos térmicos y estimación de lluvia durante la madrugada del 23/07. Productos de columna disponibles en el archivo regional. | [IGRA](salidas/sondeos_resumen.csv) · [FIRMS](salidas/fuegos_region.csv) · [CMORPH](salidas/lluvia_cmorph_asuncion.csv) · [MODIS](salidas/aod_modis_region.csv.gz) · [TROPOMI](salidas/s5p_cajas.csv) |
| Solo modelo | Rutas de 72 h a distintas alturas, coincidencias de focos e índice adimensional GFAS × HYSPLIT de 120 h, normalizado por el máximo de E01. | [Trayectorias](salidas/retrotrayectorias.csv) · [Cruce con focos](salidas/fuegos_en_trayectorias.csv) · [Índice](../historia_humo_indice_E01_E04_20261231/salidas/indice_humo.csv) |
| Sin prueba | Fuente de cada pico en los sensores, altura del humo y contribución de la lluvia a cada descenso. | El perfil IGRA caracteriza viento y temperatura. CMORPH estima lluvia en una celda. |

**Lo no conseguido.** En los archivos consultados falta un resumen local de AOD por pasada.

[Epígrafes y figuras archivadas](epigrafes.md)
