# Propuesta para §4.2.2 — Red de monitoreo de la calidad del aire del MADES

23 de diciembre de 2026. Propuesta científica y editorial para discusión del investigador. Base documental de caracterización: expedientes consolidados hasta el 9 de diciembre de 2026 (commit `87efea5` de investigación); respaldo de ARGENCON del 19 de noviembre y registros metodológicos del 20–21 de diciembre. Se consultaron los productos y código históricos disponibles en cluster, sin recalcular las caracterizaciones ni consultar la adquisición P1.

## 1. Propósito y estructura

La sección debe identificar el origen y alcance de las observaciones del MADES, su diversidad instrumental y temporal y su pertinencia para la investigación. Se propone seguir la progresión de §4.2.1: organización y emplazamientos de la red, instrumentos y variables, formato temporal y procedencia de los registros, y alcance de su utilización.

La evidencia disponible distingue la estación de referencia de Parque Guasú, las estaciones indicativas y los libros históricos de identificación incompleta. Las fechas del catálogo, la cadencia de las marcas y el intervalo físico de integración constituyen propiedades diferentes. La cobertura y los procedimientos de preparación de las observaciones se desarrollarán en §4.3 y los operadores empleados en las comparaciones de WRF–CHIMERE ya se exponen en §4.5.

## 2. Propuesta de redacción para discusión

### Red de monitoreo de la calidad del aire del MADES

El Ministerio del Ambiente y Desarrollo Sostenible (MADES) dispone de una red de monitoreo de la calidad del aire que comprende estaciones de referencia e indicativas. En marzo de 2021 se instaló la primera estación de referencia del país en el Parque Guasú Metropolitano, en las inmediaciones de la avenida Madame Lynch, en Asunción. El informe MADES–PNUMA de 2023 documenta su capacidad de monitoreo continuo de material particulado, contaminantes gaseosos y variables meteorológicas [madespnuma2023]. La proximidad a una avenida de tránsito intenso es una característica del emplazamiento que debe tenerse en cuenta al interpretar sus observaciones.

El catálogo del MADES consultado en diciembre de 2026 comprende nueve estaciones distribuidas entre Asunción, Villa Elisa, Ciudad del Este y Hernandarias. La estación de referencia de Parque Guasú está identificada como Thermo Fisher. Las estaciones indicativas comprenden cinco equipos Oizom, situados en la Costanera de Asunción, Villa Elisa y tres emplazamientos de Itaipú Binacional, y tres equipos Kunak AirPro en Asunción. Los archivos históricos incluyen también una estación en el campus de la Universidad Nacional de Asunción [madesportal2026]. La identificación y localización de los emplazamientos varían a lo largo del período documentado, por lo que se consideran los metadatos correspondientes a cada conjunto de observaciones.

Las variables disponibles dependen de la estación. En Parque Guasú se documentan las concentraciones de PM₂,₅ y PM₁₀, ozono, monóxido de carbono, dióxido de nitrógeno y dióxido de azufre, además de la temperatura del aire, humedad relativa, presión atmosférica, precipitación, rapidez y dirección del viento y radiación ultravioleta [madespnuma2023]. Las estaciones indicativas proporcionan series de material particulado y otras variables ambientales, con una disponibilidad que depende de los equipos y canales de registro. El catálogo permite identificar las familias instrumentales, aunque la información recuperada es insuficiente para establecer el modelo y método de todos los analizadores o su historial de calibración. En particular, las concentraciones de PM₂,₅ empleadas en las comparaciones de septiembre de 2024 se expresan en µg m⁻³; para el viento de las estaciones indicativas utilizado en esas comparaciones, la rapidez se obtuvo en km h⁻¹ y se convirtió a m s⁻¹.

Se dispone de dos tipos de registros históricos. Los libros anuales de 2021, 2022 y 2023 contienen series horarias identificadas con el rótulo MADES_PARAGUAY, que comprenden material particulado y contaminantes gaseosos. La documentación institucional y la estructura de estas exportaciones permiten asociarlas provisionalmente con la estación de referencia de Parque Guasú. La identificación instrumental, el huso de las marcas y el intervalo de integración de las mediciones requieren confirmación. En las series de 2021 y 2022 existe cobertura incompleta de material particulado, y los archivos horarios de 2021 coinciden parcialmente en fechas con las observaciones del LME–FIUNA.

La información de la red automática se obtuvo mediante el servicio de acceso a datos del MADES, cuyos registros se organizan por estación, variable y marca temporal [madesapi2026]. Los archivos locales de las estaciones indicativas de Asunción, Central y Alto Paraná contienen series regulares desde fines de 2023; para 2025 y 2026 se dispone además de registros de la estación de referencia y de los equipos Kunak. La separación más frecuente entre marcas es de cinco minutos en las muestras de estaciones Oizom, diez minutos en las muestras de PM₂,₅ de Kunak y una hora en las de PM₂,₅ de la estación de referencia. Estas cadencias describen los registros recuperados. La documentación del servicio no precisa el intervalo de integración de cada variable ni la latencia de publicación de las mediciones. La cobertura temporal y la disponibilidad de variables varían entre estaciones.

Para la evaluación de la reconstrucción atmosférica de septiembre de 2024 se emplearon observaciones de PM₂,₅ de siete emplazamientos, correspondientes a Asunción y Central y al este del Paraguay, y observaciones de viento de seis estaciones indicativas [baezrincon2026argencon]. Las comparaciones de PM₂,₅ utilizan un producto horario de cobertura variable en el período comprendido entre el 1 y el 16 de septiembre. Los conjuntos de observaciones de esta red complementan los de FIUNA en la caracterización de los contaminantes atmosféricos y en la evaluación de las simulaciones regionales. La cobertura de los registros y los procedimientos de preparación y comparación se desarrollan en las Secciones 4.3 y 4.5.

## 3. Fundamento documental y trazabilidad

### 3.1. Red, emplazamientos e instrumentos

- Fuente rectora institucional: `/home/dbaez/biblioteca_tesis/medicion_atmosferica/MADES_PNUMA2023_InformeFinalSNAP.docx`. Portada: mayo de 2023, PNUMA y MADES, proyecto SNAP, consultor Dr. Angel Rincón. Se consultaron directamente el final de §3.1 (índice: p. 10), §3.2 (p. 13, Figura 2, descripción de emplazamiento y Tabla 3) y los pasajes de §3.3 (p. 17 y siguientes) que identifican variables y unidades. Las páginas provienen del índice del DOCX; localizadores de sección estables. El informe describe las mediciones de seis meses de 2022 en Parque Guasú. La posible clasificación suburbana de tráfico corresponde a la interpretación del informe, no a una clasificación formal de toda la red.
- Fuente específica de la red heterogénea: `ADQUISICION_DATOS/MADES/CODEX/RECONOCIMIENTO_API/tablas/instrumentos_documentados.tsv`, `estaciones_actuales.tsv`, `estaciones_archivadas.tsv`, `comparacion_estaciones.tsv`, además de las fichas archivadas en `visor_publico/fichas.json`. Consulta fechada 6/12/2026. Las fichas identifican Thermo Fisher (ID 1), Oizom (2, 3, 5–7) y Kunak AirPro 2, 3 y 4 (8–10). ID 4, Campus UNA, no figura en el catálogo de diciembre, pero existe evidencia histórica de sus mediciones y exportaciones Oizom. La correspondencia del catálogo histórico y el vigente documenta cambios de nombre y coordenadas en ID 8 y 9 manteniendo código de dispositivo. Fechas exactas de traslado abiertas.
- `CARACTERIZACION_DATOS/MADES/OPENCODE/UNIDAD_02.md`, §2, consolida esta identificación. Se evita declarar que las nueve estaciones estuvieron operativas simultáneamente en 2024 o que las coordenadas actuales son representativas de todo el período.

| ID | Emplazamiento documentado (catálogo diciembre de 2026, salvo ID 4) | Familia / condición | Comparación PM₂,₅ 2024 |
|---|---|---|---|
| 1 | Parque Guasú, Asunción | Thermo Fisher, referencia | Sí |
| 2 | Costanera de Asunción | Oizom, indicativa | Sí |
| 3 | Villa Elisa | Oizom, indicativa | Sí |
| 4 | Campus UNA, histórico | Exportación histórica Oizom; fuera del catálogo vigente | Sí |
| 5 | Itaipú Km 3,5, Ciudad del Este | Oizom, indicativa | Sí |
| 6 | Itaipú Piscicultura, Hernandarias | Oizom, indicativa | Sí |
| 7 | Itaipú Tati Yupi, Hernandarias | Oizom, indicativa | Sí |
| 8 | Facultad de Ingeniería, UNA | Kunak AirPro 2, indicativa | — |
| 9 | Av. Costanera José Asunción López | Kunak AirPro 3, indicativa | — |
| 10 | Parque Guasú, Asunción | Kunak AirPro 4, indicativa | — |

Tabla de trabajo para revisión, con información suficiente para una eventual tabla breve si el investigador decide que debe aparecer en §4.2.2. Las coordenadas efectivamente usadas en la evaluación de 2024 constan en `05_work/climategraph/mades_stations_1_7.csv`, consultado en cluster: ID 1–3 oficiales según el archivo, ID 4–7 representativas de campus, oficina, complejo y refugio. Las coordenadas oficiales recuperadas posteriormente para Itaipú no coinciden exactamente con las utilizadas en el trabajo. §4.5 ya contiene esta salvedad y el mapa de los siete receptores; se propone evitar un segundo mapa.

### 3.2. Variables, unidades y soporte temporal

| Evidencia | Alcance admisible |
|---|---|
| Informe MADES–PNUMA, §3.2 y §3.3 (tabla de estadísticos con encabezados PM₂,₅ y PM₁₀ en µg/m³) | Concentraciones de PM en Parque Guasú en µg/m³. Lista meteorológica del informe: dirección (°), rapidez (m/s), temperatura (°C), HR (%), precipitación (mm), presión (bar), UV (W/m²). Estas unidades son las declaradas en ese informe y no se trasladan automáticamente a mediciones API. |
| Portal archivado y `RECONOCIMIENTO_API/README.md`, «Identificación, unidades y relojes» | El visor presenta temperatura en °C y rapidez del viento en km/h. El catálogo y las filas API carecen de campos explícitos de unidad y período de muestreo. Las muestras permiten identificar la cadencia modal por canal, sin fijar el intervalo de integración. |
| `/opt/apps/chimere/projects/paraguay_fire_2024/05_work/climategraph/mades_chimere_202409.yaml` (bloque MADES.vars) | PM25 en ug/m**3. Configuración para conversión de NO2 y CO a ppb, sin acreditar por sí sola observaciones válidas de esos gases en la comparación del artículo. |
| `10_scripts/chimere/validation/validate_wind_mades_wrf.py`, constantes y función `prepare_mades_dataframe` | Velocidad observada tratada en km/h y convertida a m/s, dirección meteorológica, origen en Parquet de ID 2–7. El código corrige la etiqueta UTC−03 de esos Parquet a UTC−04 para septiembre de 2024 según la procedencia documentada. |
| `RECONOCIMIENTO_API/tablas/muestras_conteos.tsv` y `parametros_actuales_por_estacion.tsv` | Muestras Oizom ID 2–4 con moda 5 min, PM₂,₅ de ID 8 con moda 10 min y PM₂,₅ de ID 1 con moda 60 min. Hay además canales derivados e índices de diferente soporte físico. |

El informe de 2023 no identifica suficientemente los analizadores de PM para atribuirles un método gravimétrico, beta, óptico u otro. Tampoco se dispone de documentación específica de configuración o calibración de los Oizom y Kunak efectivamente utilizados. El marco teórico de medición atmosférica sirve para interpretar las diferencias de principio instrumental una vez identificados los modelos; no se propone deducirlo a partir de la marca comercial. No se propone una tabla general de valores normativos ni de especificaciones de fabricantes.

### 3.3. Registros históricos y adquisición automática

Fuentes: `CARACTERIZACION_DATOS/MADES/CODEX/INVENTARIO_HISTORICO/README.md` (archivo legado separado), `CARACTERIZACION_XLS_2021/README.md` (libro, variables y marcas; asociación con Parque Guasu), `ADQUISICION_DATOS/MADES/CODEX/RECUPERACION_ANTECEDENTES/libros_legados.tsv`, `OPENCODE/UNIDAD_02.md` y `UNIDAD_04.md`. Se confirmó la presencia de los tres libros XLS y de las exportaciones de Parque Guasú y Oizom de 2024 en `/home/dbaez/tesis/data/mades/raw/`.

| Año | Posiciones horarias | PM₂,₅ numérico | PM₁₀ numérico |
|---|---:|---:|---:|
| 2021 | 8.760 | 7.182 | 7.201 |
| 2022 | 8.760 | 8.283 | 8.283 |
| 2023 | 8.760 | 8.737 | 8.737 |

Los libros son copias del ZIP histórico cotejadas mediante SHA-256. El libro de 2021 contiene encabezados CO, NO2, OZONE, PM10, PM25, SO2 y un SO2 adicional vacío; solo un encabezado declara UG/M3. La asociación de los libros con Parque Guasú se infiere a partir del rótulo común con la exportación de 2024, la estructura del libro y la fecha de instalación institucional. La procedencia del archivo local está establecida; queda abierta la entrega original, instrumento, unidad por canal, huso y convención horaria. En 2021 hay 304 fechas comunes con FIUNA según las marcas escritas, sin sincronización horaria. No hay observaciones locales MADES de 2019–2020 en los acervos caracterizados. Las primeras series regulares API aparecen a fines de noviembre de 2023; el registro aislado de 2004 de Costanera carece de continuidad verificable. La coexistencia del XLS de 2023 con los Parquet a fines de ese año no autoriza una fusión por estación o tiempo.

El procedimiento de adquisición consta en `ADQUISICION_DATOS/MADES/CODEX/RECONOCIMIENTO_API/README.md` y `RECUPERACION_ANTECEDENTES/README.md`. La API v1 permite seleccionar estación, parámetro y período y devuelve lecturas paginadas con valores y fecha/hora. El mecanismo controlado posterior conserva páginas originales, estado de ventana y Parquet con marca original. La cadencia de transmisión del equipo a la plataforma y la disponibilidad a una hora de emisión permanecen indeterminadas. Los totales de tareas, solicitudes, velocidades de descarga y detalles informáticos pertenecen al expediente, sin función necesaria en la exposición científica.

### 3.4. Disponibilidad efectiva en septiembre de 2024

Fuente primaria de la utilización: artículo ARGENCON [baezrincon2026argencon], §§III.D–F y Figuras 6–7, según el expediente `METODOLOGIA/PROPUESTA_4_5_5.md`. Evidencia producida por la investigación: `METODOLOGIA/RESPALDO_WRF_CHIMERE/ARGENCON_2026/INVENTARIO.csv`, `VERIFICACIONES.json` (station_diagnostics y regional_diagnostics); copia verificada el 19/11/2026. Se confirmó la presencia del consolidado horario `05_work/climategraph/mades_202409_hourly_mean_utc_stations_1_7.csv`, su YAML y metadatos de receptores en el proyecto cluster `/opt/apps/chimere/projects/paraguay_fire_2024`. La cabecera del consolidado contiene local_date, code, PM25, NO2 y CO. El inventario identifica PM25 como el campo evaluado en esta exportación.

La ventana formal de PM₂,₅ es [2024-09-01 00:00, 2024-09-17 00:00) UTC (384 horas). La cobertura de pares observación–modelo previamente verificada es:

| ID | Pares horarios PM₂,₅ en la ventana | Primera marca UTC | Última marca UTC |
|---|---:|---|---|
| 1 | 122 | 01/09 04:00 | 09/09 18:00 |
| 2 | 98 | 12/09 22:00 | 16/09 23:00 |
| 3 | 299 | 01/09 04:00 | 16/09 23:00 |
| 4 | 299 | 01/09 04:00 | 16/09 23:00 |
| 5 | 299 | 01/09 04:00 | 16/09 23:00 |
| 6 | 299 | 01/09 04:00 | 16/09 23:00 |
| 7 | 299 | 01/09 04:00 | 16/09 23:00 |

El inventario acredita 3.469 filas del consolidado horario del mes y 2.378 dentro de la ventana. Los pares son un subconjunto con disponibilidad simultánea de ambas fuentes. Las dos series regionales poseen 299 horas emparejadas de 384; la primera combina dos o tres estaciones por hora y la segunda tres. Los valores observados en los pares coinciden con la fuente horaria según la verificación previa. La existencia de datos de Parque Guasú en el producto de 2024 es directa aunque su Parquet API histórico comienza en diciembre de 2025. Los libros separados de 2024 constituyen un antecedente disponible; queda por recuperar la traza exacta que vincula sus registros con el consolidado horario de la estación 1. No se atribuye retrospectivamente esa serie a la API.

Para viento, el código y los CSV de `04_data_processed/validation/meteorology/` acreditan seis estaciones (2–7), agregación horaria de componentes y umbral de seis observaciones coincidentes. El inventario registra 224, 397, 507, 471, 472 y 507 filas de pares, respectivamente, con extremos dentro del 1–22 de septiembre, y 505 filas en la serie media de red. La ventana nominal de extracción de viento se extiende del 1 de septiembre local al 1 de octubre local (UTC 01/09 04:00–01/10 04:00). Los resultados de PM₂,₅ y viento tienen por tanto soportes distintos. §4.5 contiene los operadores y criterios de evaluación; las cifras de cobertura y resultados se reservan para el análisis correspondiente.

### 3.5. Limitaciones e interpretación

- Diferencias instrumentales y espaciales entre estaciones; no se dispone de certificación metrológica por analizador, historial de calibración ni fechas completas de reubicación.
- Cobertura heterogénea por estación y variable; la existencia de un archivo, sus extremos y una retícula temporal no aseguran observaciones completas.
- La caracterización previa registra 756 marcas duplicadas en el histórico de 2024 de seis estaciones, valores negativos y, en el XLS de 2021, inversiones de las fracciones de PM. Los 134 negativos de PM₂,₅, 28 de PM₁₀ y 145 inversiones entre 7.182 pares son propiedades del libro, no criterios de descarte adoptados. El tratamiento se reserva para §4.3.
- La coincidencia de fechas entre FIUNA y el legado de MADES permite contrastes descriptivos si se resuelve el soporte temporal. No se ha establecido una equivalencia instrumental o una referencia de calibración para FIUNA.
- La caracterización consolidada del 9/12 documenta la adquisición controlada de 2026 en cuatro estaciones y los vacíos anteriores a P1. La cobertura posterior sigue abierta y deberá incorporarse únicamente después de su verificación.

## 4. Referencias candidatas y decisiones editoriales

- `madespnuma2023` (nueva, candidata): informe institucional PNUMA–MADES, proyecto «Apoyo a la planificación nacional de acción sobre los contaminantes climáticos de corta vida (SNAP)», mayo de 2023, consultor Dr. Angel Rincón. Confirmar título bibliográfico y responsabilidad editorial con la portada y el investigador antes de incorporarlo a BibLaTeX. Documento local consultado en los apartados señalados, sin presumir revisión integral.
- `madesportal2026` (nueva, candidata): MADES, portal de calidad del aire y fichas de estaciones, https://calidadaire.mades.gov.py/ (instantáneas del 6/12/2026, localizadores por ID en tablas archivadas). La fecha permite distinguir la configuración consultada de la red de 2024.
- `madesapi2026` (nueva, candidata): MADES, documentación del acceso API, https://calidadaire.mades.gov.py/acceso-api/documentacion; consultada y registrada el 6/12/2026 en el expediente de reconocimiento. No se volvió a consultar el servicio.
- `baezrincon2026argencon` (clave existente): trabajo propio de evaluación WRF–CHIMERE. Localizadores y respaldo en propuestas §§4.5.4–4.5.5; los archivos originales y el inventario permiten comprobar los antecedentes del artículo. La presente propuesta reutiliza ese cotejo.

Se propone emplear citas numéricas simples en el manuscrito. Los localizadores específicos permanecen en este expediente. La descripción de MADES no necesita reproducir el mapa de estaciones de §4.5. Se propone inicialmente una exposición en prosa sin tabla ni figura nueva; la tabla de identificación de la sección 3.1 puede incorporarse si el investigador considera que aporta una referencia necesaria para el conjunto de estaciones de 2023–2026.

## 5. Discusión pendiente

1. Confirmar si se adopta la asociación provisional de los libros de 2021–2023 con Parque Guasú en la exposición o se conserva únicamente el rótulo de origen hasta disponer del comprobante de entrega.
2. Considerar la obtención de metadatos instrumentales específicos y unidades de los canales API, incluida la historia de los emplazamientos. La descripción propuesta se apoya en lo acreditado hasta el momento.
3. Recuperar la traza original de la construcción del consolidado de PM₂,₅ de 2024, en especial del ID 1, si está disponible. Los pares y sus coberturas ya están acreditados por el expediente de ARGENCON.
4. Decidir la inclusión de una tabla breve de identificación de estaciones y confirmar las referencias candidatas antes de incorporar la sección.

La propuesta queda para discusión y revisión del investigador. No se modifica el manuscrito ni se incorporan resultados de P1.
