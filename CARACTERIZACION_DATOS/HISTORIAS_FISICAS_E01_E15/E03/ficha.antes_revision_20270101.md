# E03 · PM₂,₅ en Asunción

**5–12 de septiembre de 2019, hora local (UTC−4).** Ventana del índice de humo. El núcleo es la mediana de las medias horarias de las estaciones 2 a 10. Cerrito es la estación 11. Las medias por estación usan al menos seis lecturas válidas por hora.

## Historia física

**Origen y transporte.** Las trayectorias de los picos del 07/09 a las 22:00 y del 08/09 a las 19:00 se remontan hacia el norte. El cruce archivado incluye focos FIRMS próximos a esas rutas. La trayectoria con llegada a 500 m el 08/09 a las 19:00 presenta 266 detecciones próximas en las 12 h anteriores. El núcleo registró 31 y 26 µg/m³ en los dos picos. En SGAS había calma en el primero y viento de 040° a 2,1 m/s en el segundo.

**Cuña fría del 09/09.** A las 18:00, SGAS informó humo (FU), viento variable a 1,0 m/s y 5 km de visibilidad. A las 18:08 registró 200° a 8,2 m/s, y a las 19:00, 180° a 7,7 m/s. La mediana de temperatura de los sensores bajó de 32,4 °C a las 17:30 a 27,2 °C a las 18:40. El sondeo de las 12 UTC del 10/09 registró viento de 180° en el primer nivel, de 310° cerca de 891 m y una inversión de +7,0 °C entre 245 y 658 m. El giro, el enfriamiento y el perfil posterior confirman la entrada de la cuña fría. La altura del humo quedó sin medir.

**Acumulación y descenso.** El 09/09 a las 18:00, Cerrito registró 52,80 µg/m³ y el núcleo 12. La madrugada siguiente, CHIMERE archivó un pico superficial de **51,1 µg/m³ a las 02:00**. FIUNA no reprodujo ese pico. El núcleo registró 8, 14 y 16 µg/m³ a la 01:00, 02:00 y 03:00. Cerrito registró 34,09, 35,72 y 19,00. A las 09:20 del 10/09, MODIS registró AOD de 1,241, una medida de la columna. El 12/09 a las 14:00, el núcleo bajó a 2 µg/m³, con viento de 210° a 7,2 m/s y visibilidad de al menos 10 km. CMORPH registró cero en la celda el 09 y el 10/09, y acumulados de 1,92 y 0,44 mm el 11 y 12/09.

## Picos y descensos

Momentos ya seleccionados en el archivo de trayectorias. PM₂,₅ en µg/m³. El registro archivado del núcleo está redondeado a unidades.

| Hora local | Núcleo | Cerrito | Índice de humo |
|---|---:|---:|---:|
| 05/09 18:00, pico | 28 | 38,46 | 0,0178 |
| 07/09 03:00, mínimo | 3 | 4,72 | 0,1656 |
| 07/09 22:00, pico | 31 | 18,78 | 0,3699 |
| 08/09 19:00, pico | 26 | 22,31 | 0,4497 |
| 09/09 14:00, mínimo | 8 | 9,65 | 0,5455 |
| 09/09 18:00, pico de Cerrito | 12 | 52,80 | 0,5695 |
| 10/09 02:00, hora del pico simulado | 14 | 35,72 | 0,5106 |
| 10/09 21:00, pico observado | 19 | 8,10 | 0,2321 |
| 12/09 14:00, mínimo | 2 | 2,85 | 0,0128 |

## Pruebas y fuentes

Los cruces archivados buscan focos a 50 km o menos de cada trayectoria, desde 6 h antes hasta 3 h después del paso modelado.

| Evidencia | Qué sostiene | Fuente archivada |
|---|---|---|
| Observación de superficie y perfil | Giro al sur, enfriamiento, humo antes del giro y vientos de diferente dirección según la altura. FIUNA muestra la diferencia entre Cerrito y el núcleo. | [Núcleo y estaciones](salidas/01.log) · [PM₂,₅ por estación](salidas/pm25_horario_estacion_E03.csv) · [Meteorología y cronología](salidas/09.log) · [METAR](salidas/metar_SGAS_leido.csv) · [IGRA](salidas/sondeos_resumen.csv) |
| Teledetección | Focos térmicos, lluvia estimada y señal de aerosol en columna. El 09/09, la pasada de las 13:00 dio AOD de 0,761. | [FIRMS](salidas/fuegos_region.csv) · [CMORPH](salidas/06.log) · [AOD MODIS](salidas/aod_50km.csv) · [OMPS](salidas/indice_aerosol_omps_09a11.png) |
| Solo modelo | Pico de CHIMERE a las 02:00 del 10/09. En esa hora, HYSPLIT sitúa aproximaciones desde el sur a 100 y 500 m en las horas previas, y desde el norte a 1000 m. El índice adimensional GFAS × HYSPLIT llegó a 1 el 09/09 a las 08:00. | [Cronología con CHIMERE](salidas/cronologia_horaria.csv) · [Trayectorias](salidas/retrotrayectorias.csv) · [Cruce con focos](salidas/fuegos_en_trayectorias.csv) · [Índice](../historia_humo_indice_E01_E04_20261231/salidas/indice_humo.csv) |
| Sin prueba | Altura del humo, llegada de esa capa a los sensores, causa del pico de Cerrito y contribución del lavado al descenso. | Existe una [recuperación regional TROPOMI de altura media de aerosol](salidas/altura_aerosol_region.csv.gz). La altura del humo sobre los sensores durante el giro sigue sin observación directa. |

**Lo no conseguido.** Falta un perfil vertical de aerosol durante el giro que identifique la altura del humo y su posible contacto con la superficie. El pico simulado del 10/09 se documenta como salida de CHIMERE.

[Epígrafes y figuras archivadas](epigrafes.md)
