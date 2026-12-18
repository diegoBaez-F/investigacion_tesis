# Consolidación de §4.2.1. Observaciones superficiales de FIUNA

18 de diciembre de 2026. Revisión editorial del investigador pendiente.

El investigador acepta preliminarmente la propuesta y las correcciones científicas del dictamen independiente. Se consolidan las decisiones E1–E2 y D1–D7 sin reabrir las investigaciones realizadas. Los documentos de partida se preservan íntegros.

| Documento de partida | SHA-256 |
|---|---|
| [PROPUESTA_4_2_1_FIUNA.md](PROPUESTA_4_2_1_FIUNA.md) | `c1ce00e2251a6154a7a1213b95e340a44098484b81371657d94e7926be1ceb4b` |
| [DICTAMEN_4_2_1_FIUNA.md](DICTAMEN_4_2_1_FIUNA.md) | `0415f4ccbd9c638acc32c04780b6d581b24c469c171257660b356cf36a496ad6` |

## 1. Redacción final propuesta

### Observaciones superficiales de FIUNA

La Facultad de Ingeniería de la Universidad Nacional de Asunción (FIUNA), mediante su Laboratorio de Mecánica y Energía, implementó una red de monitoreo continuo de material particulado atmosférico en el marco del proyecto PINV15-658, financiado por el Consejo Nacional de Ciencia y Tecnología (CONACYT). Su propósito fue estudiar las concentraciones superficiales de material particulado, su variabilidad espacial y temporal y su relación con las condiciones meteorológicas. El inicio operativo de la red se sitúa el 18 de abril de 2019, fecha a partir de la cual se desarrolló el primer estudio anual de las concentraciones de PM₂,₅ y PM₁₀ (Recalde et al., 2021).

La red está constituida por once estaciones, diez distribuidas en el área metropolitana de Asunción y una situada en Cerrito, en el distrito de Benjamín Aceval, región Occidental del Paraguay. El diseño original comprende nueve emplazamientos asociados al tránsito vehicular y dos estaciones de fondo, una urbana y otra rural. La Tabla propuesta y la Figura propuesta presentan su identificación y distribución espacial a partir de las coordenadas asociadas al conjunto de datos publicado en 2026 y la clasificación funcional de Recalde et al. (2021). Las separaciones entre estaciones metropolitanas se encuentran entre aproximadamente 2 y 14 km, mientras que Cerrito dista entre 32 y 43 km de ellas. Las coordenadas de Cerrito publicadas en 2021 corresponden a un punto situado aproximadamente 1,07 km de la ubicación asociada al depósito posterior. Ambas posiciones se conservan en la documentación y se utiliza provisionalmente la segunda para los análisis espaciales.

Las estaciones fueron equipadas con plataformas Libelium Smart Environment Pro, provistas de contadores ópticos de partículas Alphasense OPC-N2 y sensores ambientales Libelium 9370-P. El contador óptico estima las concentraciones másicas de PM₁, PM₂,₅ y PM₁₀ a partir de las partículas detectadas mediante dispersión de luz. Las especificaciones publicadas indican una densidad de partícula de 1,65 g/cm³ para la conversión a masa y un caudal nominal de 1,2 L/min. El sensor ambiental registra la temperatura del aire, la humedad relativa y la presión atmosférica. Las estaciones disponen de alimentación mediante panel solar y batería, almacenamiento local en tarjeta SD y comunicación celular (Recalde et al., 2026).

Las concentraciones de material particulado se expresan en µg/m³, la temperatura en °C y la humedad relativa en porcentaje. La presión corresponde a la presión barométrica local sin reducción al nivel del mar y se interpreta en hPa, de acuerdo con la escala de los valores originales y su contraste con observaciones meteorológicas y reanálisis. También se registra el nivel de carga de la batería en porcentaje. Recalde et al. (2026) declaran que los instrumentos fueron calibrados de fábrica y validados antes de la puesta en servicio. Los autores advierten que su precisión pudo variar durante el período de estudio e indican que el Instituto Nacional de Tecnología, Normalización y Metrología (INTN) no ofrecía certificación de calibración para estos instrumentos al momento del envío del artículo. El artículo no proporciona el protocolo ni los resultados cuantitativos de aquella validación.

El sistema fue configurado para adquirir observaciones cada cinco minutos y efectuar transmisiones al servidor central cada treinta minutos. Según la descripción de Recalde et al. (2026), las mediciones se acumulaban en un búfer no volátil en la tarjeta SD y se conservaban hasta la confirmación de su recepción, lo que permitía su transmisión posterior al restablecerse la conectividad. El servidor almacenaba los datos recibidos en una base MySQL. Los archivos publicados conservan la fecha y la hora del reloj de la estación junto con un identificador secuencial entero. Carecen de marcas temporales de recepción en el servidor, por lo que el momento efectivo de disponibilidad de cada registro no puede determinarse a partir de la hora de observación y del intervalo programado de transmisión.

La fuente primaria de las observaciones FIUNA utilizadas en esta investigación son los 32 archivos CSV originales del conjunto de datos publicado por Recalde et al. (2026) en Mendeley Data, versión 1, con DOI 10.17632/7zxs93dv42.1. Los archivos carecen de encabezado y se encuentran organizados por año y estación en las carpetas Datos 2019, Datos 2020 y Datos 2021 del directorio data/raw. Cada registro contiene diez campos correspondientes al identificador, la fecha, la hora, las tres concentraciones de material particulado, la temperatura, la humedad relativa, la presión y el nivel de batería. La identificación de la estación se recupera del nombre del archivo. Los productos intermedio y final del depósito y los cuadernos computacionales publicados se emplean como antecedentes para el contraste de los procedimientos de tratamiento.

Las primeras marcas escritas en los archivos de 2019 corresponden al 1 de abril y aparecen escalonadamente en los diez emplazamientos con archivos disponibles hasta el 17 de abril. El archivo de Campus UNA correspondiente a 2019 está ausente del depósito y su serie publicada comienza el 1 de enero de 2020. Se dispone de archivos de las once estaciones para 2020 y 2021, con registros hasta el 31 de diciembre de 2021. En Cerrito, los archivos originales contienen mediciones de material particulado y carecen de observaciones válidas de temperatura, humedad relativa y presión atmosférica. El período de las observaciones finalmente utilizables y su cobertura se establecen mediante los procedimientos de reconstrucción temporal y evaluación de los registros descritos en la Sección 4.3.

**Composición editorial.** Las menciones a «Tabla propuesta» y «Figura propuesta» se convertirán en referencias cruzadas automáticas de LaTeX al incorporar el bloque aprobado. Las citas de Recalde et al. emplearán las claves existentes `recalde2021eamono` y `recalde2026eadatos` mediante citas numéricas. La afirmación sobre presión local y escala hPa deriva del contraste observacional propio ya documentado, cuya trazabilidad se conserva abajo.

## 2. Tabla propuesta. Identificación y localización de las estaciones FIUNA

| ID | Emplazamiento | Referencia de Recalde et al. (2021) | Latitud (°) | Longitud (°) | Clasificación | Archivos disponibles |
|---:|---|---|---:|---:|---|---|
| 1 | Campus UNA | Mcal. López y Campus UNA | −25,333601 | −57,513937 | Tráfico | 2020–2021 |
| 2 | Zona Multiplaza | Eusebio Ayala y Defensores del Chaco | −25,320145 | −57,560500 | Tráfico | 2019–2021 |
| 3 | Acceso Sur | Acceso Sur casi Defensores del Chaco | −25,340240 | −57,584315 | Tráfico | 2019–2021 |
| 4 | Perón | Juan Domingo Perón y Luis María Argaña | −25,328370 | −57,627069 | Tráfico | 2019–2021 |
| 5 | Villa Morra | Mcal. López y San Martín | −25,295113 | −57,577086 | Tráfico | 2019–2021 |
| 6 | Barrio Jara | España y San Francisco | −25,288335 | −57,603299 | Tráfico | 2019–2021 |
| 7 | San Roque | Cerro Corá y Brasil | −25,289367 | −57,625160 | Tráfico | 2019–2021 |
| 8 | Centro de Asunción | Colón e Ygatimí | −25,286404 | −57,647011 | Tráfico | 2019–2021 |
| 9 | Ñu Guasu | MADES (fondo urbano) | −25,264585 | −57,547935 | Fondo urbano | 2019–2021 |
| 10 | Botánico | Transchaco y Dr. Semidei | −25,246474 | −57,549285 | Tráfico | 2019–2021 |
| 11 | Cerrito | Cerrito (fondo rural) | −24,954630 | −57,544753 | Fondo rural | 2019–2021 |

**Fuente y notas propuestas.** Coordenadas WGS 84 asociadas al conjunto publicado en 2026, recuperadas de los metadatos archivados. Clasificación y referencias viales de Recalde et al. (2021, Figura 1, PDF p. 3). Los intervalos indican años con CSV disponibles, cuya cobertura efectiva se evalúa en §4.3. Los archivos de Cerrito carecen de observaciones válidas de temperatura, humedad relativa y presión.

La columna de denominaciones cortas facilita la identificación a través de los análisis de la tesis. El identificador numérico es el vínculo estable entre documentos, estaciones en la tabla, mapa y archivos. La fuente de campo para la estación 4 ofrece denominaciones divergentes. «Perón» es la denominación editorial corta basada en la ponencia y los metadatos. Se preservan las demás denominaciones en el registro de trazabilidad. Para la composición LaTeX se recomienda partir las referencias viales en varias líneas y ajustar el ancho de las columnas sin reducir la legibilidad. 

### Coordenadas y denominaciones que se preservan internamente

| ID | Documento | Información |
|---:|---|---|
| 4 | Recalde et al. (2021), Fig. 1, PDF p. 3 | Juan Domingo Perón y Luis María Argaña |
| 4 | Metadatos archivados | Primero de Marzo y Perón |
| 4 | Recalde Acosta (2021), p. impresa 102 | Félix Bogado y Gral. Santos |
| 6 | Recalde et al. (2021), coordenada UTM convertida en el dictamen D1 | Longitud −57,603398° frente a −57,603299° en los metadatos de 2026 |
| 7 | Recalde et al. (2021), coordenada UTM convertida en el dictamen D1 | Longitud −57,625259° frente a −57,625160° en los metadatos de 2026 |
| 11 | Recalde et al. (2021), Figs. 1–2, PDF pp. 3 y 5 | UTM WGS 84 zona 21S, X = 444448,6106 m, Y = 7239054,0989 m. Conversión del dictamen: latitud −24,962842°, longitud −57,550335° |
| 11 | Metadatos asociados al conjunto de 2026 | Latitud −24,954630°, longitud −57,544753°, alias Chaco'i |
| 11 | Recalde et al. (2021, 2026) | Cerrito, Benjamín Aceval, emplazamiento de fondo rural |

Las coordenadas adoptadas son provisionales coincidentes con los metadatos de los registros. La separación de 1,07 km en Cerrito se recupera del dictamen D1. Las diferencias de unos 10 m en longitud de las estaciones 6 y 7 también se registran. Las causas de las diferencias geográficas y de las divergencias nominales quedan indeterminadas.

## 3. Figura propuesta. Distribución espacial de las estaciones de la red FIUNA

[Abrir mapa vectorial de FIUNA](FIUNA_4_2_1/mapa_fiuna.pdf).

**Pie propuesto.** Distribución espacial de las estaciones de FIUNA. (a) Localización de Cerrito y del conjunto metropolitano. El rectángulo delimita la ampliación del panel (b). Se indica además la posición de Cerrito derivada de las coordenadas de Recalde et al. (2021). (b) Distribución e identificación de las estaciones metropolitanas según la clasificación funcional del diseño original. Coordenadas asociadas al conjunto publicado en 2026 y clasificación de Recalde et al. (2021). Elaboración propia a partir de los metadatos archivados y cartografía Natural Earth.

El punto 11 y la cruz de 2021 representan ubicaciones documentales alternativas de un mismo identificador. Las once estaciones se representan en (a) y los diez identificadores metropolitanos se distinguen en (b). La cartografía regional generalizada de Natural Earth a escala 1:50 millones muestra el trazado hidrográfico aproximado. En el detalle se representa únicamente el límite internacional a escala 1:10 millones, pues la geometría hidrográfica regional resulta demasiado generalizada para determinar la posición de una estación respecto de una margen. No se atribuyen a esa cartografía precisión de calles, distancias a vías ni usos de suelo. La escala gráfica es aproximada, referida al paralelo local.

### Reproducción y procedencia

Los archivos se reúnen en `FIUNA_4_2_1/`.

- `estaciones_fiuna.tsv` contiene los once identificadores, los nombres y referencias viales, coordenadas adoptadas, clase y años con archivo. Se transcribieron los metadatos de [altitud_barometrica_estaciones.tsv](../CARACTERIZACION_DATOS/FIUNA/CODEX/REFERENCIA_TEMPORAL/tablas/altitud_barometrica_estaciones.tsv) y las precisiones D1–D6 del dictamen. La localización alternativa de Cerrito procede de D1.
- `cartografia_fiuna.geojson` conserva los segmentos recortados de los shapefiles locales ya disponibles de Natural Earth, WGS 84. Se usó GDAL/ogr2ogr con `-clipsrc -57.85 -25.45 -57.35 -24.85` sobre `ne_50m_rivers_lake_centerlines`, `ne_50m_admin_0_boundary_lines_land` y `ne_10m_admin_0_boundary_lines_land`. Se descartaron geometrías nulas del recorte y se conservaron los atributos de origen. La capa hidrográfica suministrada agrupa el cauce regional del Paraguay bajo el nombre Paraná, por lo que se mantiene el atributo original y se rotula geográficamente el tramo del río Paraguay que pasa por Asunción. No se obtuvieron capas nuevas ni se digitalizaron contornos a mano. La operación fue cartográfica y no implicó análisis observacionales.
- `generar_mapa_fiuna.py` utiliza los dos archivos locales y Matplotlib 3.10.1. Reproduce la figura sin conexión a Internet, sin archivos pesados ni acceso a cluster. La relación de aspecto compensa la contracción zonal a la latitud central de cada panel.

Desde el directorio `FIUNA_4_2_1`:

~~~bash
MPLCONFIGDIR=/tmp/fiuna_421_mpl python3 generar_mapa_fiuna.py --output mapa_fiuna.pdf
~~~

El PDF se reprodujo byte a byte en un segundo destino. Se verificó que el archivo no contiene imágenes rasterizadas (`pdfimages -list`) y se inspeccionó visualmente el PDF renderizado a 1500 píxeles. La figura mide 7 × 4,35 pulgadas.

| Archivo | SHA-256 |
|---|---|
| mapa_fiuna.pdf | a88411370efe7368b83b9ff39fec208db93d62985bf8cdfe1ff404997ad04bfd |
| estaciones_fiuna.tsv | ce5f19acde08325ebf598a8e8a324f5adf123af181240dce1643bc0795cb9ff6 |
| cartografia_fiuna.geojson | 91092a0098a973b1ac8806dd15ab80308885554e12262b9c2069ba17c4a0b1d9 |
| generar_mapa_fiuna.py | e04e99cf08a97d8abf6473a5051c0474fafa14d7d5064ae55b07045c26a6cd52 |

Cartografía original en `/home/dbaez/.local/share/cartopy/shapefiles/natural_earth/`. Huellas de los componentes .shp: `physical/ne_50m_rivers_lake_centerlines.shp` (`219c1817db97faef76ef239111556cfc3288e377336fa26eb463f9d78514a801`), `cultural/ne_50m_admin_0_boundary_lines_land.shp` (`16950c1695e39b2721f0c19ecd3b4be6a13565c6c8cbe61b2b834694984a9c40`) y `cultural/ne_10m_admin_0_boundary_lines_land.shp` (`b6811b9e2f6ed40b31622e6d261210c5e6afded9b7ad71977d3658293f56373f`).

Se prescinde de la figura instrumental, conforme a la decisión del investigador. La Figura 2 del artículo de 2026 permanece como evidencia documental de la configuración.

## 4. Correcciones científicas y trazabilidad

| Dictamen | Resolución |
|---|---|
| E1 | El expediente [ESTABILIDAD_INSTRUMENTAL_RAW](../CARACTERIZACION_DATOS/FIUNA/CODEX/ESTABILIDAD_INSTRUMENTAL_RAW/README.md) y [PROCESAMIENTO_FINAL](../CARACTERIZACION_DATOS/FIUNA/CODEX/PROCESAMIENTO_FINAL/README.md), tabla reconstrucciones_anuales.tsv, documentan ausencia de temperatura, HR y presión válidas en los originales de Cerrito. Se incorpora la precisión completa. |
| E2 | Recalde et al. (2026), p. 15, Limitations. Los autores declaran calibración de fábrica y validación previa, y advierten sobre posible variación de precisión y falta de certificación por INTN. Carecen de detalle cuantitativo de validación. Los [antecedentes instrumentales](../CARACTERIZACION_DATOS/FIUNA/CODEX/ESTABILIDAD_INSTRUMENTAL_RAW/ANTECEDENTES_INSTRUMENTALES.md) preservan la cuestión del historial por nodo. |
| D1 | Coordenadas y nombres según fuentes diferenciadas. Ambas posiciones de Cerrito quedan en la tabla de trazabilidad y el mapa, adoptando la de 2026. Se recuperan distancias de [EVALUACION_FISICA_B04.md](../ESTADO_DEL_ARTE/SINTESIS_BRECHAS/EVALUACION_FISICA_B04.md). |
| D2 | El artículo, §§3–4, pp. 3–5, menciona Station_Metadata.csv. Los inventarios anteriores no acreditan ese archivo. Se conserva la procedencia de las coordenadas desde los metadatos archivados y Map.ipynb y se omite la afirmación de existencia del CSV separado. |
| D3 | Recalde et al. (2026), Tablas 1–2, pp. 5–6, declaran Pa, mientras §7.2, p. 7, indica precisión ±1 hPa. El expediente [REFERENCIA_TEMPORAL](../CARACTERIZACION_DATOS/FIUNA/CODEX/REFERENCIA_TEMPORAL/INVENTARIO_Y_PROCEDENCIA.md), §2 y tabla de estaciones, conserva medianas de 996,0–1002,2 y el contraste con presión superficial ERA5 y presión reducida DINAC. Se adopta la interpretación en hPa de presión barométrica local sin convertir los valores originales. |
| D4 | Se combinan nombres cortos y referencias de la ponencia de 2021; se conserva la ambigüedad específica de estación 4 y el alias de 11. |
| D5 | [estacion_anio.tsv](../CARACTERIZACION_DATOS/FIUNA/CODEX/COBERTURA_RAW/tablas/estacion_anio.tsv) acredita la falta del CSV de estación 1 en 2019 y las primeras marcas en los otros diez archivos. Inicio institucional del 18/04/2019 según Recalde 2021 y tesis Recalde Acosta 2021, §§5.1 y 5.1.1, pp. 61 y 63 / PDF 76 y 78. El período utilizable se determinará en §4.3. |
| D6 | [PROCESAMIENTO_INTERMEDIO](../CARACTERIZACION_DATOS/FIUNA/CODEX/PROCESAMIENTO_INTERMEDIO/README.md), etapa de lectura, manifiestos de fuentes en COBERTURA_RAW y producto propio. Los originales del depósito v1 son 32 CSV sin encabezado en tres carpetas anuales. Se declara su papel como fuente primaria y se reserva el contraste con productos publicados a §4.3. |
| D7 | Recalde et al. (2026), §§7.2–7.3, pp. 7–8. Adquisición de 5 min, transmisión programada de 30 min, almacenamiento local no volátil y confirmación de recepción. El esquema de los registros carece de sello temporal de recepción, según COBERTURA_RAW y PROCESAMIENTO_INTERMEDIO. |
| Cobertura | Las cifras de continuidad ya calculadas y sus denominadores se conservan en [COBERTURA_RAW](../CARACTERIZACION_DATOS/FIUNA/CODEX/COBERTURA_RAW/README.md). Se reserva toda su evaluación cuantitativa para §4.3. |

Las auditorías bibliográficas originales, incluida su validación independiente, se preservan en [U01](../ESTADO_DEL_ARTE/REDACCION/SECCION_01/CONSOLIDACION_U01.md) (ubicación de main; copia accesible en `/tmp/tesis_u01_investigacion/ESTADO_DEL_ARTE/REDACCION/SECCION_01/` al momento de consolidar). Las fuentes publicadas son `recalde2021eamono` (Recalde, Bernal, Colmán y Rincón, 2021, PDF 1–6) y `recalde2026eadatos` (Recalde, Bernal, Rincón y Stalder, 2026, *Data in Brief*, 66, 112752, DOI 10.1016/j.dib.2026.112752, pp. impresas/PDF 1–16). El dictamen también declaró cotejo con el expediente U02 para la tesis de Recalde Acosta. Esta consolidación emplea esas investigaciones ya realizadas.

### Cuestiones documentales pendientes

1. Verificar eventualmente el listado del ZIP original del depósito v1 para establecer la presencia de Station_Metadata.csv y la procedencia exacta de las coordenadas. La consulta a cluster queda diferida.
2. Determinar el significado operativo de las marcas de abril anteriores al 18/04/2019, la razón de la ausencia de Campus UNA en los archivos de 2019 y las fechas y ubicaciones de instalación efectiva por nodo. Se requerirían bitácoras o información de los responsables de la red. Las divergencias de ubicación y denominación se preservan sin explicación causal.
3. Recuperar, si existen, las bitácoras de mantenimiento, limpieza, sustitución y recalibración por instrumento. Se reservan para la evaluación instrumental de §4.3.
4. Establecer el período utilizable, la cobertura y las políticas de selección de observaciones mediante los procedimientos de §4.3. Las cifras de cobertura de los originales ya existen y no se recalcularon.

La unidad de presión queda resuelta para la redacción como hPa con fundamento en el contraste observacional existente. La adopción de coordenadas de 2026 permanece provisional. La reconstrucción de relojes, los duplicados, las discontinuidades instrumentales, el tratamiento de faltantes, las correcciones y la elaboración del producto intermedio pertenecen a §4.3.

Se detiene el desarrollo para revisión editorial del investigador. No se ha modificado el manuscrito, realizado nuevas investigaciones, consultado cluster ni ejecutado nuevos análisis observacionales. No se realizaron commits ni pushes.
