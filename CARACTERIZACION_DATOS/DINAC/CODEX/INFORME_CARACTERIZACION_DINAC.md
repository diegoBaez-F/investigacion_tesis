# DINAC y Meteostat en el clúster

La inspección distingue tres tipos de producto. Las series **Point** son estimaciones históricas de Meteostat para un punto solicitado, con posibilidad de usar valores de modelo. Los **CSV por identificador** preservan series con exclusión de modelo conforme al script y al cotejo de banderas. El **Excel diario** tiene fecha y variables reconocibles, pero carece de identificador verificable de estación y de trazabilidad suficiente para documentar su agregación.

## Acervo y procedencia

| Serie | Forma de obtención | Período y resolución efectiva | Filas |
|---|---|---|---:|
| Asunción 2019–2020 | Point, cinco columnas, CSV | 1 ene 2019 00:00 a 31 dic 2020 23:00 UTC, horaria | 17.544 |
| Asunción 2019–2025 | Point, cinco columnas, CSV | 1 ene 2019 00:00 a 31 dic 2025 23:00 UTC, horaria | 61.368 |
| DINAC_ASU curado | Derivado local del Point largo, Parquet | Mismas marcas y cinco variables de origen | 61.368 |
| 86218 | Identificador, model=False, CSV gzip | 2019–2020, horaria, 135 marcas ausentes dentro del intervalo pedido | 17.409 |
| Red regional | 224 archivos CSV gzip por identificador | 2019–2020, horaria | 2.329.421 |
| export.xlsx, hoja Export | Exportación diaria con metadatos sin identificador de estación | 1 ene 2019 a 31 dic 2020, fecha diaria sin huso documentado | 731 |

Las marcas de los Point vienen sin sufijo de zona. El código de la versión 1.6.8 mantiene UTC si Hourly se invoca con timezone=None, como documentó la revisión temporal. Los gzip regionales expresan UTC explícitamente. Las fechas del Excel no fijan la convención horaria del acumulado. El cuaderno Untitled y su checkpoint están vacíos. Se localizaron asimismo el catálogo SQLite y la caché local de Meteostat, los scripts históricos de adquisición y curado, y dos consumidores experimentales del Parquet. El análisis se detuvo en la identificación de dependencias.

El Parquet conserva la serie larga y añade los componentes meteorológicos del viento, verificados como u=−velocidad·sen(dirección), v=−velocidad·cos(dirección), con el ángulo convertido a radianes. Los 92 nulos de ambas componentes corresponden a dirección ausente. Las banderas señalan 6 vientos mayores de 120 km/h y 1 presión fuera de 950–1050 hPa. Son criterios del curador y los registros siguen presentes. La etiqueta DINAC_ASU y las coordenadas de ese Parquet son asignaciones del script. La fuente numérica archivada es Meteostat.

## Descarga regional y geometría

download_meteostat_dominio.py consulta el catálogo a hasta **1.500 km** del centro **23,3° S, 58,5° O** y pide hasta 5.000 entradas. Retiene las estaciones dentro del polígono formado por los centros de celda periféricos de **WRF d01, episodio E08, 28 dic 2019 00 UTC**, con inventario horario que intersecta 2019–2020. El WRF disponible contiene **219 × 199** puntos, separación nominal de **9 km** y proyección Lambert (MAP_PROJ=1). La envolvente del perímetro va de −68,796° a −48,204° en longitud y de −31,546° a −15,164° en latitud. La selección efectiva se verifica usando el polígono, además de la envolvente.

Los **224 identificadores** del catálogo tienen archivo y coinciden con el resumen histórico. **220 contienen datos**. Sucre (85283), Tinogasta (87211), Gobernador / Chamical (SACT0) y Chepes (87322) solo tienen encabezado. Los 224 puntos de catálogo caen dentro del perímetro. Entre los 220 con datos, el catálogo etiqueta 159 en BR, 28 en AR, 20 en BO, 9 en PY, 3 en UY y 1 en PA. Son rótulos del catálogo. El cotejo geométrico 1:50 m muestra diferencias específicas, como Pozo Colorado 86128 rotulado PA pero situado dentro del polígono de Paraguay. No se imputó país a los puntos sin coincidencia terrestre con la cartografía.

Las once posiciones archivadas de FIUNA están dentro del d01. Por distancia geodésica entre coordenadas declaradas, 86218 es la estación regional con datos más cercana a las once, a **2,58–35,70 km**. La distancia no determina la representatividad meteorológica para cada receptor. El mapa presenta los puntos de catálogo, los archivos vacíos, la cobertura efectiva y las dos coordenadas de Asunción.

## Cobertura y campos

La ventana común contiene **17.544 horas**. Los 224 archivos aportan 2.329.421 filas y faltan 1.600.435 marcas estación–hora respecto de ese denominador común, contando los cuatro archivos vacíos. Todas las filas contienen al menos un valor. Se observaron **201.724 intervalos entre marcas únicas superiores a una hora** dentro de archivos con datos, sin duplicados, retrocesos ni marcas fuera de retícula. El salto máximo es de 8.784 h en 86730. Las medianas entre estaciones de cobertura de filas son 82,07 % en 2019 y 58,37 % en 2020. La caída describe disponibilidad de estos archivos, con causa abierta.

| Campo horario | Unidad o representación | Estaciones con al menos un valor | Valores regionales | Valores de 86218 |
|---|---|---:|---:|---:|
| temp | °C | 220 | 2.327.302 | 17.406 |
| dwpt, punto de rocío | °C | 220 | 2.291.313 | 17.404 |
| rhum | % | 220 | 2.291.313 | 17.404 |
| wspd | km/h | 220 | 2.306.725 | 17.371 |
| wdir | Grados, dirección meteorológica | 220 | 2.249.160 | 15.020 |
| wpgt, ráfaga | km/h | 0 | 0 | 0 |
| prcp | mm | 4 | 19 | 2 |
| pres | hPa, presión a nivel del mar de Meteostat | 218 | 2.273.461 | 17.231 |
| coco | Código de condición meteorológica | 69 | 60.138 | 1.497 |

La presión de Meteostat tiene soporte físico distinto de la presión en el propio sensor. La atribución específica de componentes QFF y QNH se conserva como interpretación de la revisión FIUNA, apoyada por la alternancia de banderas B/D y la resolución decimal. Los códigos meteorológicos se conservan como categorías. Se observó el código cero en 86218, sin asignarle un fenómeno. El Excel contiene además tavg, tmin y tmax, en °C bajo la convención Meteostat. Sus campos de nieve e insolación están completamente nulos y el archivo no declara unidades para ellos. La exportación diaria tiene 258 valores de precipitación. En los Point, humedad, rocío, ráfaga y código de condición quedaron fuera de la selección de columnas.

La aparente completitud del Point es específica de la variable. Ambas exportaciones tienen temperatura, velocidad del viento y presión completas. En el período 2019–2021, el Point largo tiene solo **dos** valores de precipitación, ambos en 2019. Su aumento a partir de 2022 incluye ceros explícitos y queda cuantificado por año. Las celdas vacías no se trataron como ceros. Las series Point y el Excel presentan marcas consecutivas en su frecuencia nominal. Las tablas separan marcas ausentes de nulos dentro de filas presentes.

## Procedencia de observaciones y diferencias entre exportaciones

El script regional usa Hourly por ID con timezone="UTC" y model=False cuando crea el archivo. La rama que reutiliza un archivo ya existente omite esa comprobación; en el resumen archivado los 224 constan como descargados. Se localizaron 430 pares estación-año de datos y banderas en la caché regional. Por comparación de sello, valor y bandera se verificaron **13.799.431 valores regionales** de las nueve columnas, igual al total regional no nulo. De ellos, **13.324.047** llevan B y **475.384** llevan D. Ninguno lleva E, que el código instalado identifica como modelo. El cotejo no asigna un instrumento específico a cada bandera.

Los dos scripts Point permiten modelo por omisión. En el Point largo, el tramo 2019–2020 coincide con todos los valores no nulos de 86218 por ID donde ambos tienen dato, y con la caché de 86218 para todas sus celdas no nulas. Se confirman banderas E en **138** valores de temperatura, **313** de presión, **173** de velocidad y **2.436** de dirección del viento. Esta última cifra corresponde a aproximadamente 14 % de las direcciones disponibles en ese tramo. Faltan datos y banderas de caché local para 2021–2025 de 86218, por lo que la proporción de valores modelados posteriores queda indeterminada.

Entre las dos exportaciones Point en 2019–2020 cambian 3 temperaturas, 186 presiones, 4 velocidades y 920 direcciones con dato en ambos archivos. En 878 direcciones la diferencia angular mínima supera 30°. Hay además 70 direcciones presentes solo en el Point corto. La comparación angular evita interpretar los saltos de 0° a 360° como diferencias físicas grandes. No se identificó la causa de todos los cambios de dirección ni se extrapolaron las banderas de una exportación a la otra.

## Las dos coordenadas de Asunción

Los scripts Point solicitan **(lat −25,2399; lon −57,5191; elevación 101 m)**. El catálogo regional y el SQLite local sitúan **86218** en **(lat −25,2667; lon −57,6333; elevación 101 m)** y la vinculan con WMO 86218, ICAO SGAS e IATA ASU. La separación es **11,88 km** en el elipsoide WGS84. El Parquet conserva las coordenadas solicitadas por Point. La selección de 86218 por Point se apoya en la reproducción local previa y en el cotejo de valores de esta inspección. La coincidencia de la elevación explica la ausencia de corrección térmica por altitud de 86218 al punto solicitado en ese caso.

Las etiquetas de aeropuerto y los identificadores archivados establecen la identidad en Meteostat. La ubicación física histórica del instrumento y el motivo de la discrepancia siguen abiertos. Se conservaron ambas posiciones, sin corregir o promediar coordenadas.

## Alcance y verificación

Se cotejaron los recuentos de cada gzip con el resumen histórico y las dependencias geográficas con archivos cartográficos locales. Para las comparaciones de números entre exportaciones se usó tolerancia absoluta de 10⁻⁸ para el cotejo de representación decimal, sin modificar valores. La revisión fue de solo lectura sobre los insumos. El lector cartográfico emitió un aviso de apertura de la ruta de PROJ del entorno y produjo las geometrías WGS84. Se verificaron el contorno extraído, las pertenencias al polígono WRF y la composición visual de ambas figuras. Permanecen pendientes la identidad y política de fuente del Excel, la procedencia detallada de Point desde 2021 y la ubicación histórica del sensor 86218. Las marcas describen el tiempo archivado de observación y queda pendiente verificar la disponibilidad operacional.
