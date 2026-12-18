# §4.2.1. Observaciones superficiales de FIUNA

## 1. Propuesta conceptual

La documentación existente permite redactar esta unidad con un grado elevado de precisión. La exposición puede organizarse en cinco bloques, sin necesidad de introducir subdivisiones adicionales en el manuscrito.

| Bloque | Contenido |
|---|---|
| Origen de la red | Proyecto de investigación, institución responsable y propósito científico. |
| Configuración espacial | Once estaciones, distribución geográfica y características de los emplazamientos. |
| Configuración instrumental | Equipamiento empleado, variables registradas y unidades. |
| Adquisición | Frecuencias nominales de muestreo y transmisión, almacenamiento local y centralizado. |
| Patrimonio observacional | Período disponible, cobertura documentada, procedencia y organización de los archivos originales. |

La distinción entre **configuración nominal y funcionamiento efectivo** resulta especialmente importante para esta sección. La primera se encuentra descrita en las publicaciones de Recalde et al. y la segunda puede caracterizarse mediante los expedientes ya elaborados sobre los archivos originales.

## 2. Propuesta de redacción

Las referencias a Recalde et al. se presentan aquí mediante autor y año para facilitar la revisión. En el manuscrito se utilizarán las citas numéricas correspondientes a las claves bibliográficas existentes.

### Observaciones superficiales de FIUNA

La Facultad de Ingeniería de la Universidad Nacional de Asunción (FIUNA), mediante su Laboratorio de Mecánica y Energía, implementó una red de monitoreo continuo de material particulado atmosférico en el marco del proyecto PINV15-658, financiado por el Consejo Nacional de Ciencia y Tecnología (CONACYT). La red fue concebida para estudiar las concentraciones superficiales de material particulado, su variabilidad espacial y temporal y su relación con las condiciones meteorológicas. Sus primeros resultados comprenden el período de abril de 2019 a abril de 2020, mientras que el conjunto de datos publicado posteriormente abarca hasta diciembre de 2021 (Recalde et al., 2021, 2026).

La red está constituida por once estaciones, diez distribuidas en el área metropolitana de Asunción y una situada en Cerrito, en el distrito de Benjamín Aceval, región Occidental del Paraguay. El diseño original comprende nueve emplazamientos asociados al tránsito vehicular y dos estaciones de fondo, una urbana y otra rural. La separación entre las estaciones metropolitanas se encuentra entre aproximadamente 2 y 14 km, mientras que Cerrito dista entre 32 y 43 km de ellas. Esta distribución permite examinar la variabilidad de las concentraciones dentro del entorno metropolitano y su relación con las observaciones de un receptor situado fuera de este.

Las estaciones fueron equipadas con plataformas Libelium Smart Environment Pro, provistas de contadores ópticos de partículas Alphasense OPC-N2 y sensores ambientales Libelium 9370-P. El contador óptico estima las concentraciones másicas correspondientes a las fracciones PM₁, PM₂,₅ y PM₁₀ a partir de la detección de partículas mediante dispersión de luz. El sensor ambiental registra simultáneamente la temperatura del aire, la humedad relativa y la presión atmosférica. Cada estación dispone además de alimentación mediante energía solar, batería, almacenamiento local y comunicación a través de la red celular (Recalde et al., 2026).

Las mediciones de material particulado se expresan en microgramos por metro cúbico, la temperatura en grados Celsius y la humedad relativa en porcentaje. Los registros incluyen también el nivel de carga de la batería. Los autores documentan la calibración de fábrica de los instrumentos y su validación previa a la puesta en servicio.

El sistema fue configurado para adquirir observaciones cada cinco minutos y transmitirlas al servidor central cada treinta minutos. Durante las interrupciones de conectividad, las mediciones podían conservarse en un almacenamiento local no volátil para su transmisión posterior. Los datos recibidos se almacenaban en una base de datos central MySQL. Por consiguiente, la frecuencia de adquisición y el intervalo programado entre transmisiones corresponden a etapas diferentes del sistema de monitoreo (Recalde et al., 2021, 2026).

El archivo observacional utilizado en esta investigación procede del conjunto de datos publicado por los responsables de la red en Mendeley Data, versión 1, identificado mediante el DOI 10.17632/7zxs93dv42.1. El depósito contiene los registros originales, los productos derivados de su procesamiento, los metadatos de las estaciones y los cuadernos computacionales asociados.

Los registros originales comprenden 32 archivos CSV organizados por estación y año, con marcas temporales comprendidas entre abril de 2019 y diciembre de 2021. Se dispone de archivos correspondientes a diez estaciones en 2019 y a las once estaciones en 2020 y 2021. La cobertura temporal presenta diferencias entre períodos y emplazamientos, particularmente durante 2020. En Cerrito se dispone de registros de material particulado, aunque los archivos originales carecen de observaciones válidas de temperatura y presión atmosférica. La caracterización de la cobertura efectiva y el tratamiento de los registros se desarrollan en la Sección 4.3.

---

He reservado la declaración definitiva de la unidad de presión atmosférica hasta resolver una discrepancia documental que se explica más adelante.

## 3. Tabla propuesta de estaciones

Considero pertinente incorporar una tabla con los identificadores, las denominaciones archivadas, las coordenadas y la clasificación observacional original.

| Estación | Emplazamiento | Latitud (°) | Longitud (°) | Clasificación de 2021 |
|---:|---|---:|---:|---|
| 1 | Campus UNA | −25,333601 | −57,513937 | Tráfico |
| 2 | Zona Multiplaza | −25,320145 | −57,560500 | Tráfico |
| 3 | Acceso Sur | −25,340240 | −57,584315 | Tráfico |
| 4 | Primero de Marzo y Perón | −25,328370 | −57,627069 | Tráfico |
| 5 | Villa Morra | −25,295113 | −57,577086 | Tráfico |
| 6 | Barrio Jara | −25,288335 | −57,603299 | Tráfico |
| 7 | San Roque | −25,289367 | −57,625160 | Tráfico |
| 8 | Centro de Asunción | −25,286404 | −57,647011 | Tráfico |
| 9 | Ñu Guasu, MADES | −25,264585 | −57,547935 | Fondo urbano |
| 10 | Botánico | −25,246474 | −57,549285 | Tráfico |
| 11 | Cerrito | −24,954630 | −57,544753 | Fondo rural |

**Fuente:** metadatos de las estaciones recuperados durante la caracterización observacional y clasificación de Recalde et al. (2021), Figura 1.

El artículo de 2026 emplea adicionalmente una agrupación geográfica en seis estaciones metropolitanas, cuatro de Asunción central y una del Chaco. Ambas clasificaciones responden a criterios diferentes.

Propongo conservar en la tabla la clasificación por influencia del tránsito y condiciones de fondo, porque resulta más informativa para nuestra caracterización atmosférica. Las denominaciones de las estaciones 4 y 11 presentan diferencias entre los documentos y requieren una precisión final.

[Coordenadas documentadas de las estaciones](/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/FIUNA/CODEX/REFERENCIA_TEMPORAL/tablas/altitud_barometrica_estaciones.tsv)

## 4. Cobertura observacional documentada

Los resultados preexistentes del examen de los archivos originales permiten cuantificar la disponibilidad temporal.

| Año | Archivos | Marcas temporales únicas | Cobertura temporal |
|---|---:|---:|---:|
| 2019 | 10 | 771.822 | 99,66 % |
| 2020 | 11 | 969.543 | 83,62 % |
| 2021 | 11 | 1.155.310 | 99,91 % |

Estos porcentajes corresponden a la retícula nominal de cinco minutos comprendida entre la primera y la última marca de cada archivo. Constituyen medidas de disponibilidad de registros, anteriores a la evaluación de su validez instrumental.

Propongo reservar esta tabla cuantitativa para §4.3, donde podrán explicarse adecuadamente su denominador y significado.

[Expediente de cobertura de los datos originales](/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/FIUNA/CODEX/COBERTURA_RAW/README.md)

## 5. Figuras propuestas

### Mapa de estaciones — incorporar

Es la figura de mayor valor científico para esta unidad. Permitiría visualizar la concentración de estaciones metropolitanas y la separación de Cerrito.

He examinado dos mapas existentes.

- [Mapa regional de estaciones y detalle metropolitano](/home/dbaez/paraguay/analisis_E01_E15/productos/documentacion/inventario_estaciones_dominio/mapa_estaciones_dominio.png).
- [Mapa vectorial de cobertura meteorológica y estaciones FIUNA](/home/dbaez/Descargas/MAPA_ESTACIONES.pdf).

Propongo aprovechar sus elementos cartográficos para elaborar posteriormente una figura vectorial específica de FIUNA, con los once emplazamientos identificados y una ampliación del sector metropolitano.

### Tabla de estaciones — incorporar

Complementa el mapa mediante la identificación inequívoca de los receptores y sus coordenadas, necesarias para los posteriores análisis espaciales y las comparaciones con las simulaciones.

### Figura instrumental — prescindir inicialmente

La Figura 2 de Recalde et al. (2026) documenta la configuración física de la estación. Podría incorporarse si el investigador considera importante mostrar la instalación real. Una nueva representación del funcionamiento óptico aportaría escaso contenido adicional después de los fundamentos instrumentales desarrollados en el capítulo 2.

## 6. Trazabilidad documental

| Contenido | Fuente y localizador |
|---|---|
| Origen, propósito y diseño de la red | Recalde et al. (2021), PDF pp. 1–3 y Figura 1. |
| Clasificación y distribución geográfica | Recalde et al. (2026), pp. 4–7, Figura 1 y §7.1. |
| Equipamiento y variables | Recalde et al. (2026), pp. 5–8, Tablas 1–2, §7.2 y Figura 2. |
| Muestreo, transmisión y almacenamiento | Recalde et al. (2026), p. 8, §7.3. |
| Calibración y validación declaradas | Recalde et al. (2026), p. 15, apartado de limitaciones. |
| Procedencia y cobertura de los registros | Expedientes `COBERTURA_RAW` y `REFERENCIA_TEMPORAL`. |
| Organización de los productos | Expedientes `PROCESAMIENTO_INTERMEDIO`, `PROCESAMIENTO_FINAL` y `PRODUCTO_INTERMEDIO_PROPIO`. |

**Fuentes consolidadas:**

- [Consolidación científica U01](/tmp/tesis_u01_investigacion/ESTADO_DEL_ARTE/REDACCION/SECCION_01/CONSOLIDACION_U01.md).
- [Validación bibliográfica independiente de U01](/home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/REDACCION/SECCION_01/ANTIGRAVITY/U01/INFORME_INVESTIGACION.md).
- [Antecedentes instrumentales de FIUNA](/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/FIUNA/CODEX/ESTABILIDAD_INSTRUMENTAL_RAW/ANTECEDENTES_INSTRUMENTALES.md).
- [Inventario y procedencia de fuentes](/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/FIUNA/CODEX/REFERENCIA_TEMPORAL/INVENTARIO_Y_PROCEDENCIA.md).

## 7. Cuestiones pendientes de comprobación

Identifico cuatro cuestiones concretas.

1. **Unidad de presión atmosférica.** El artículo de 2026 declara Pa, mientras que los valores originales, próximos a 1000, son compatibles con hPa. La escala original se encuentra preservada.

2. **Denominación de emplazamientos.** Conciliar las diferentes denominaciones documentales de las estaciones 4 y 11 antes de consolidar la tabla.

3. **Historial instrumental.** Se dispone de la declaración de calibración de fábrica y validación previa. Continúa pendiente recuperar, si existen, las bitácoras individuales de instalación, mantenimiento, sustitución y calibración.

4. **Inicio efectivo de operación.** La documentación histórica sitúa el inicio de funcionamiento de la red el 18 de abril de 2019, aunque algunos archivos contienen marcas desde el 1 de abril. Es necesario distinguir ambas fechas antes de atribuirles un significado operativo.

Ninguna de estas cuestiones impide avanzar con la propuesta de redacción presentada.

La reconstrucción temporal, los duplicados, la estabilidad instrumental, los faltantes y la construcción del producto intermedio quedan reservados para §4.3.

**La propuesta queda sometida a revisión del investigador.** No se modificó el manuscrito, ni se ejecutaron nuevos análisis, commits o pushes.
