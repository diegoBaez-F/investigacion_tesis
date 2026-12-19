# Propuesta de §4.5.1. Diseño de simulaciones, dominios y períodos

19 de diciembre de 2026. Propuesta científica y editorial para discusión con el investigador. Base de la memoria: `a114035`. Se mantiene la estructura metodológica aprobada. §4.2.5 queda aplazada hasta completar la caracterización de MADES, que depende del acceso a cluster.

## 1. Planteamiento y decisiones conceptuales

El propósito de esta subsección es describir el diseño de las reconstrucciones WRF–CHIMERE ya realizadas y el soporte espacial y temporal de sus productos. Las simulaciones permiten caracterizar procesos atmosféricos, confrontar su evolución con observaciones y disponer de campos simulados para posteriores estudios de integración con aprendizaje automático.

Se reconocen dos campañas documentadas:

- **2019–2020.** Quince episodios regionales con reconstrucciones meteorológicas y químicas. El inventario de diciembre de 2026 confirma la existencia de los productos horarios de todos los episodios. La selección abarca diferentes épocas del año, incluida una ventana que cruza 2019–2020. Su diseño permite examinar situaciones atmosféricas diferentes dentro de los períodos estudiados. El informe de avance no recuperó un criterio cuantitativo único de selección de episodios.
- **Septiembre de 2024.** Reconstrucción mensual de un episodio regional de incendios y humo, cuya evaluación mediante observaciones superficiales y satelitales fue comunicada en ARGENCON 2026. Se dispone del artículo y póster, así como de las reducciones y documentación del trabajo.

Ambas campañas son retrospectivas. La frecuencia horaria de salida no determina la disponibilidad de los campos a una hora de emisión de un pronóstico genuino. El criterio de disponibilidad se desarrollará en la integración predictiva correspondiente.

La comparación de las configuraciones debe distinguir los puntos escalonados de WRF de las celdas de masa y las interfaces verticales de las capas. Esta precisión resuelve la discrepancia aparente entre 220 × 200 puntos y 219 × 199 celdas, y entre 45 y 44 niveles, en la documentación histórica. Para septiembre de 2024 el artículo expresa los valores de WRF como puntos de malla y niveles; la interpretación como interfaces y su coincidencia exacta con la campaña histórica requieren el cotejo de sus cabeceras y configuración.

## 2. Propuesta de redacción

### 4.5.1. Diseño de simulaciones, dominios y períodos

Las simulaciones atmosféricas mediante WRF–CHIMERE se orientaron al estudio de la evolución meteorológica y de la composición atmosférica durante episodios de contaminación en Paraguay y su región circundante. Se realizaron reconstrucciones de quince episodios de 2019–2020 y una reconstrucción mensual correspondiente a septiembre de 2024, período caracterizado por una intensa actividad regional de incendios. Las simulaciones proporcionan campos tridimensionales para examinar los procesos de transporte y transformación de contaminantes y su correspondencia con las observaciones disponibles.

En la campaña de 2019–2020 se utilizaron WRF, versión 4.3.3, y CHIMERE, versión v2023r3, en un dominio regional único que comprende Paraguay y áreas vecinas de Sudamérica. Se empleó una proyección cónica conforme de Lambert, con centro de referencia en 23,5° S y 58,5° O, y paralelos estándar de 15° S y 30° S. La extensión del dominio permite representar los procesos atmosféricos de escala regional y el transporte a través de las fronteras nacionales.

La malla meteorológica presenta un espaciamiento horizontal de 9 km, con 220 × 200 puntos en la definición escalonada de WRF, correspondientes a 219 × 199 celdas de masa. Se utilizaron 44 capas atmosféricas, definidas por 45 interfaces, en una coordenada vertical híbrida con límite superior de 50 hPa. CHIMERE comparte la malla horizontal de masa de WRF y utiliza 15 capas en coordenada híbrida sigma-presión, con la primera interfaz definida mediante el parámetro de 998 hPa y un límite superior de 300 hPa. Los campos meteorológicos de WRF se emplearon para forzar las simulaciones químicas fuera de línea.

Los episodios se distribuyen entre julio de 2019 y noviembre de 2020 (Tabla propuesta). Las simulaciones originales comprenden ventanas de siete a treinta y tres días. Dos episodios, E03 y E04, incluyen el 12 de septiembre de 2019. El período de análisis de E03 se limitó a seis días, finalizando a las 00:00 UTC de dicha fecha, para evitar contar dos veces el intervalo común. Las reconstrucciones de los quince episodios abarcan así 144 días cronológicos distintos.

La integración meteorológica se realizó por ventanas episódicas, obteniendo campos horarios de WRF. Las salidas principales de CHIMERE se organizaron en bloques diarios de 24 registros horarios. Se conservaron las condiciones iniciales y los productos de reinicio que permiten reconstruir la sucesión de bloques, de acuerdo con las configuraciones de cada episodio. Los procedimientos de inicialización meteorológica y química se describen en los apartados siguientes.

La campaña de septiembre de 2024 se destinó al estudio de un episodio de contaminación asociado a incendios regionales. Se emplearon WRF 4.3.3 y CHIMERE v2023r3, con un dominio regional de 9 km de espaciamiento horizontal que comprende Paraguay y las áreas circundantes. La configuración descrita en el trabajo presentado en ARGENCON 2026 establece una malla WRF de 220 × 200 puntos y 45 niveles verticales hasta 50 hPa, y una configuración CHIMERE de 15 capas, con los parámetros de presión de primera capa y límite superior de 998 y 300 hPa. La simulación química abarcó el mes de septiembre, con inicialización a las 00:00 UTC del día 1 y forzamiento meteorológico horario de WRF fuera de línea.

La correspondencia temporal entre los productos simulados y las observaciones se establece posteriormente según el soporte de cada variable y los períodos de evaluación disponibles para cada campaña.

**Nota editorial.** La frase sobre los productos de reinicio se refiere a la documentación y estados preservados de la campaña, sin afirmar que todos los bloques o todos los episodios se iniciaron mediante reinicio ni que todos los archivos de reinicio se conservan. En la campaña de 2024, los 45 niveles se presentan con el sentido de la especificación publicada. Si la comprobación de `e_vert` y `bottom_top` confirma la equivalencia, adoptar la misma formulación de 45 interfaces y 44 capas de masa que para la campaña histórica. La redacción puede remitirse a una figura de dominio cuando se apruebe y se verifique su procedencia.

## 3. Tabla propuesta de períodos simulados

Se propone una tabla compacta, con identificador, límites temporales de integración de la campaña histórica y duración nominal. Incorporar la campaña mensual de 2024 como fila final o en una nota. El catálogo científico vigente se distingue expresamente de la extensión de los archivos originales en E03.

| Campaña / episodio | Inicio UTC | Fin nominal exclusivo UTC | Días simulados |
|---|---|---|---:|
| E01 | 19/07/2019 | 26/07/2019 | 7 |
| E02 | 19/08/2019 | 29/08/2019 | 10 |
| E03 | 06/09/2019 | 13/09/2019 | 7 |
| E04 | 12/09/2019 | 20/09/2019 | 8 |
| E05 | 27/09/2019 | 04/10/2019 | 7 |
| E06 | 30/10/2019 | 06/11/2019 | 7 |
| E07 | 17/12/2019 | 24/12/2019 | 7 |
| E08 | 28/12/2019 | 04/01/2020 | 7 |
| E09 | 05/02/2020 | 12/02/2020 | 7 |
| E10 | 02/03/2020 | 19/03/2020 | 17 |
| E11 | 27/07/2020 | 03/08/2020 | 7 |
| E12 | 24/08/2020 | 31/08/2020 | 7 |
| E13 | 02/09/2020 | 05/10/2020 | 33 |
| E14 | 11/10/2020 | 18/10/2020 | 7 |
| E15 | 20/11/2020 | 27/11/2020 | 7 |
| Septiembre 2024 | 01/09/2024 | 01/10/2024* | 30* |

Todos los límites de la campaña histórica corresponden a las 00:00 UTC. E03: ventana original de siete días; ventana de análisis aprobada 06–12/09/2019, seis días. La suma nominal de E01–E15 es 145 días-episodio y la cobertura cronológica única 144 días. El asterisco de 2024 representa la expresión del mes completo según el artículo (1–30 de septiembre); la marca efectiva del último archivo y el límite de las series horarias se comprobarán con cluster. No se atribuye por ahora la misma convención de etiquetas horarias a ambas campañas.

**Título sugerido:** «Períodos de las reconstrucciones atmosféricas WRF–CHIMERE». Fuente: catálogo experimental de episodios, informe de avance, inventario del 9 de diciembre de 2026 y artículo ARGENCON 2026. Elaboración propia.

La tabla permite identificar el calendario de los experimentos y la duración de cada reconstrucción. Es preferible a enumerar fechas dentro de la prosa. Las cifras son atributos del diseño ejecutado; los recuentos de estados de cobertura y los detalles de nodos permanecen en el expediente. No se precisa una segunda tabla de configuración en el manuscrito si el texto conserva las dimensiones, versiones, proyección y diferencias de evidencia.

## 4. Evaluación de la figura cartográfica

Se recomienda una figura que delimite el dominio regional y sitúe Paraguay y Asunción, por su función científica para interpretar el transporte que atraviesa fronteras y la escala de 9 km. El dominio computacional no debe representarse como un rectángulo geográfico delimitado por los extremos de latitud y longitud.

Se revisaron visualmente dos gráficos existentes:

- `/home/dbaez/Descargas/mapa_dominio_paraguay_wrf.png`: presenta el perímetro regional, la hidrografía, fronteras y Asunción. Es un antecedente claro para una figura de diseño, pero es raster y no se recuperó su generador exacto. El informe de avance de 2019–2020 contiene una figura de dominio regional (Fig. 1, p. impresa 4 / PDF 5).
- `/home/dbaez/argencon/fig01_wrf_domain_grid_admin.pdf` y su versión PNG: muestran la malla y perímetro de WRF, países vecinos y recuadros de estaciones de MADES en 2024. La figura del artículo de ARGENCON (Fig. 1) y la del póster son coherentes con esta finalidad de evaluación. El generador `/home/dbaez/Descargas/ARGENCON_2026/scripts/01_plot_wrf_domain_grid_admin.py` reconstruye el contorno a partir de la geometría de la malla y conserva atributos del archivo WRF en un registro de metadatos separado. Para §4.5.1 interesa principalmente el panel regional, pues los recuadros de la evaluación superficial se desarrollarán en §4.5.5.

La similitud cartográfica de ambos gráficos apoya la hipótesis de un dominio común, sin demostrar identidad de coordenadas de sus celdas ni de la proyección de 2024. Cuando se recupere la cabecera o el registro de metadatos del gráfico de ARGENCON, cotejar con los atributos y la descripción verificada de 2019–2020. Si se confirma la coincidencia geométrica, resulta suficiente una sola figura cartográfica para las dos campañas. Si se identifican diferencias, mostrarlas mediante contornos diferenciados en el mismo mapa. No se ha generado una figura nueva ni se propone rehacer la cartografía por razones estilísticas.

**Contenido sugerido:** perímetro efectivo de la malla, fronteras nacionales, identificación de Paraguay y Asunción, referencias geográficas y escala espacial. Formato vectorial y generador reproducible. La representación de la malla completa es opcional si compromete la legibilidad; la resolución de 9 km se indica en la leyenda.

## 5. Evidencia y grado de comprobación

| Rasgo | Campaña 2019–2020 | Campaña septiembre 2024 |
|---|---|---|
| Versiones y modalidad | WRF V4.3.3, CHIMERE v2023r3, WPS 4.1, integración fuera de línea. Verificado en reconstrucción del flujo, configuraciones y muestras de salida; respaldado por la comparación de configuraciones de los 15 episodios en diciembre. | WRF v4.3.3/ARW y CHIMERE v2023r3 fuera de línea, descritos en artículo §III.A y póster. La versión de WPS empleada en 2024 no se especifica en el artículo. |
| Dominio y proyección | `max_dom=1`, Lambert conforme, `ref_lat=-23.5`, `ref_lon=-58.5`, `truelat1=-15`, `truelat2=-30`, `stand_lon=-58.5`, confirmados por reconstrucción de configuración WPS y auditoría de malla. Extremos de centros documentados aprox. −31,5458° a −15,1642° lat., −68,7960° a −48,2040° lon. | Dominio regional único de 9 km publicado; Fig. 1 muestra el perímetro. El generador recupera `MAP_PROJ`, `CEN_LAT`, `CEN_LON`, `TRUELAT1/2` y `STAND_LON`, pero el texto de metadatos producido no se recuperó en la copia local consultada. La identidad de parámetros es una inferencia pendiente. |
| Malla | Namelist `e_we=220`, `e_sn=200`, `dx=dy=9000` m; cabeceras y auditoría verifican 219×199 celdas de masa, misma malla horizontal de CHIMERE. Orden explícito x×y; en arrays aparece y×x = 199×219. | 220×200 puntos horizontales de WRF y 9 km, artículo y póster. El artículo no explicita las dimensiones de masa de CHIMERE. La equivalencia 219×199 y la correspondencia exacta horizontal deberán cotejarse con las cabeceras de 2024. |
| Vertical WRF | El pipeline documenta `e_vert=45`, `bottom_top=44` en malla de masa, techo `p_top_requested=5000 Pa`, `hybrid_opt=2` y dinámica no hidrostática. C7 confirma 44 capas en muestra. | Artículo: 45 niveles verticales, techo 50 hPa. Es compatible con las 45 interfaces y 44 capas históricas, pero no se ha cotejado `e_vert`, `bottom_top`, coordenada híbrida ni vector de interfaces de 2024. |
| Vertical CHIMERE | `nlevels=15`, `pres_top1lev=998`, `pres_topdom=300`; coordenada híbrida sigma-presión. Los coeficientes verticales examinados en la auditoría de diciembre son idénticos en la campaña histórica. Alturas físicas variables con la presión superficial. | El artículo documenta 15 capas, presión de primera capa 998 hPa y techo 300 hPa. No se deduce identidad de alturas o coeficientes a partir de esos tres parámetros. |
| Períodos | Configuraciones episódicas, salida WRF horaria diaria más registro de cierre, 144 bloques diarios CHIMERE únicos, inventario verificado. E03 original 7 días y oficial para análisis 6; las dos ventanas conservan su identidad. | Simulación química 1–30 septiembre; artículo explicita inicialización química 01/09 00:00 UTC. Comparaciones superficiales y satelitales emplean subconjuntos de la campaña. No se deduce el tiempo inicial WRF ni la convención exacta del último estado a partir de fechas de evaluación. |

### Inicialización y continuidad temporal

- En 2019–2020 el preprocesamiento meteorológico canónico abarcó 01/01/2019 00 UTC–01/01/2021 00 UTC. Los subconjuntos de esos campos se emplearon para ejecutar las ventanas de la tabla, con `REAL` generando el estado inicial y las condiciones laterales por ejecución. `restart=.false.` consta en la configuración meteorológica principal reconstruida. Los registros de cobertura de WRF documentan el primer día de cada ventana y el archivo de cierre adicional. Esto no demuestra la realización de un calentamiento meteorológico previo uniforme.
- En CHIMERE la reconstrucción de la cadena identifica configuraciones iniciales y laterales, y el uso de estados de cierre cuando se reanuda la integración. El inventario de diciembre documenta reinicios en E10, E12, E13 y parcial en E15. La continuidad de una serie horaria tampoco permite probar por sí sola el modo de arranque de cada bloque. Hay registros adicionales con nombres de fecha previa en E01 (`2019071801`) y E10 (`2020030101`); sus cierres no constan. No se atribuye a esos registros una duración de calentamiento generalizada.
- La auditoría de parámetros CHIMERE de diciembre establece `irs=1 h` y `nsu=3`, asociados a la configuración numérica de la fase inicial del solucionador. Esa hora no prueba que se haya simulado una hora adicional antes de cada episodio ni que se haya excluido de los análisis. No se fija una duración física de equilibrado químico sin los registros efectivos de arranque y selección.
- En 2024, la inicialización química el 1 de septiembre a las 00:00 UTC es explícita. El artículo no documenta una ventana adicional de calentamiento meteorológico o químico ni el esquema de reinicio del mes. No se extrapola el valor histórico de `irs` ni se fija la fecha de arranque WRF.
- Los ejes de CHIMERE deben interpretarse por separado. Las etiquetas `time_counter` de E03 están en el centro de las horas (00:30–23:30 del día); los instantes físicos `time_instant` corresponden a los cierres horarios (01:00–00:00). La auditoría de diciembre reporta estos últimos para la cobertura. WRF conserva estados 00:00–23:00 más el cierre de la ventana. El paso horario y los límites de simulación se describen aquí; la interpretación matemática de las salidas y sus operadores de emparejamiento se desarrolla en §4.5.4.

## 6. Trazabilidad científica

Las siguientes referencias remiten al trabajo existente; no se inspeccionaron nuevamente los grandes NetCDF ni se ejecutaron modelos.

| Fuente recuperada en Debian | Localizador y contribución |
|---|---|
| `/home/dbaez/chimere-analysys/PIPELINE_CIENTIFICO_WRF_CHIMERE.md` (09/09/2026) | §§4.1, 4.3, 5, 6.1, 6.3, 7.3: reconstrucción de WPS/REAL/WRF, configuración `e_vert=45`, techo 5000 Pa, malla escalonada, coordenada híbrida, transformación vertical y configuración química. Incluye rutas de namelists, registros y archivos originales en cluster. §§13–15 documentan la configuración representativa, la ejecución y el reinicio; no extender un ejemplo operativo a la totalidad de una campaña. |
| `/home/dbaez/paraguay/informe_avance_wrf_chimere_2019_2020.pdf` (21/10/2026) | §§2, 3.1, 3.3, 4 y 5.1, Tabla 2 y Fig. 1. Objetivo de la campaña, dominio, niveles, ventanas nominales, cobertura de WRF y CHIMERE, reserva sobre el criterio cuantitativo original de selección. |
| `/home/dbaez/Descargas/CHIMERE_OPENCODE/UNIDAD_01.md` a `UNIDAD_04.md` (09/12/2026) | U01 §§5, 8–9: archivos de los 15 episodios, períodos y configuraciones por episodio. U02 §§3–6: cobertura temporal y horizontal, parámetros de Lambert, correspondencia WRF–CHIMERE. U03 §3: primera interfaz y techo, coordenada híbrida y coeficientes conservados. U04 §§10–12: parámetros numéricos, malla y diferencias interepisódicas, reinicios documentados. Auditoría previa sobre cabeceras, registros y configuraciones de cluster y compute. Se prioriza frente a inventarios anteriores sobre la cobertura final y la presión de techo de CHIMERE. La mención de 200 hPa en `ESTADO_DEL_ARTE/EA5/ANTIGRAVITY/CARBON/INVESTIGACION_EA5.md`, punto 1 de los experimentos propios, debe sustituirse en la descripción metodológica por el parámetro de 300 hPa verificado en la auditoría de diciembre; no se modifica ese expediente previo. |
| `/home/dbaez/paraguay/analisis_E01_E15/config/README.md`, `episodios.json`, `produccion.json` | Ventanas de análisis acordadas; decisión explícita sobre E03, seis días y 144 registros, fecha de cierre WRF/CHIMERE. Describe la diferencia entre período nominal, ventana analítica y extremos. |
| `/home/dbaez/paraguay/analisis_E01_E15/INVENTARIO_VALIDACION_E01_E15.md`, tabla de cobertura por episodio | Disponibilidad observacional y correspondencia con ventanas analíticas. Separar cobertura de simulación de cobertura de observaciones. |
| `/home/dbaez/investigacion_tesis/IA/C7/CODEX/consolidacion/INVENTARIO_EXPERIMENTAL_C7.md` | Primera tabla y apartado «Configuración comprobable por muestras»: inventario del 21/09/2026, muestras WRF V4.3.3, 44 capas, Lambert, CHIMERE v2023r3, 15 niveles, `Online=0`. Originales remotos `wrf_chimere_scientific_products/docs/INVENTORY.md`, `inventory/episodes.csv`, `inventory/netcdf_samples.csv`, `docs/PILOT_ASSESSMENT.md`. El estado anterior de E13 en curso queda superado por los registros posteriores de octubre y diciembre. |
| `/home/dbaez/argencon/argencon_camera_ready_english.pdf` y `/home/dbaez/Descargas/ARGENCON_2026/argencon_2026_final.pdf` | Diego Báez y Ángel Rincón, *Satellite and In Situ Assessment of a CHIMERE Simulation During the September 2024 Fire Episode in Paraguay*, ARGENCON 2026. §II, §III.A (configuración), Fig. 1. Ambas versiones coinciden en versiones de modelos, 9 km, 220×200 puntos, 45 niveles WRF hasta 50 hPa, CHIMERE con 15 capas, 998–300 hPa e inicialización química del 1/9/2024 00 UTC. El intervalo mensual es distinto de los subconjuntos de comparación superficial y satelital. |
| `/home/dbaez/Descargas/ARGENCON_2026_Poster_EN.pdf` | Póster del mismo trabajo, sección de metodología y figuras de dominio/flujo y evaluación. Confirma resolución de 9 km, CHIMERE v2023r3 y forzamiento WRF fuera de línea en septiembre de 2024; no agrega las precisiones de vertical o inicialización que faltan en las cabeceras originales. |
| `/home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/SINTESIS_BRECHAS/R03_INTEGRACION_FISICA_IA/INFORME_R03.md` | Investigación previa de B06: relaciona el patrimonio de campañas y trabajo ARGENCON, separando reconstrucción y pronóstico genuino. |

### Referencias bibliográficas y soporte técnico

La base primaria de las configuraciones es el patrimonio experimental propio, no las configuraciones genéricas de la literatura. Los siguientes localizadores se recuperan de C7 y ARGENCON, sin iniciar nuevas investigaciones bibliográficas:

- Skamarock et al. (2019), *A Description of the Advanced Research WRF Model Version 4*, NCAR/TN-556+STR, DOI [10.5065/1dfh-6p97](https://doi.org/10.5065/1dfh-6p97), §1.2, p. 3 / PDF 20, ya cotejado en C7. Candidato para explicar la convención de malla de WRF. El documento local se conserva en `/home/dbaez/Descargas/WRF_TechNote_Jan2019.pdf`; la versión 4.3.3 se acredita por registros propios y publicación oficial de versión identificada en C7.
- LMD y LISA, *Chemistry-Transport Model v2023r3: Documentation*, 2025, §3.7, p. 26 / PDF 26, ejemplar local `/home/dbaez/Descargas/CHIMEREdoc_v2023.pdf`; referencia [11] del artículo ARGENCON. El expediente C7 cotejó la interpretación del modo fuera de línea. La documentación de la versión no prueba los parámetros de nuestras corridas; estos proceden de las configuraciones.
- Menut et al. (2024), *The CHIMERE chemistry-transport model v2023r1*, Geoscientific Model Development, 17, 5431–5457 (referencia [12] de ARGENCON). Reservar para los fundamentos del modelo y las opciones químicas que correspondan. La entrada existente `menut2021c7` corresponde a v2020r1 y no acredita la configuración v2023r3.

La propuesta puede emplear una referencia breve al trabajo propio de ARGENCON para la campaña de 2024. Sus metadatos definitivos (identificador bibliográfico de publicación, si existe) deberán recuperarse del expediente oficial antes de añadir la entrada. No se introducen nuevas referencias en el manuscrito durante esta etapa.

## 7. Comprobaciones pendientes de acceso a cluster

1. Recuperar los namelists y cabeceras representativas de la campaña de 2024, en particular `e_we/e_sn/e_vert`, dimensiones de masa de WRF y CHIMERE, `MAP_PROJ`, parámetros Lambert, vectores de niveles y coordenadas/contorno. Cotejar los metadatos generados por el script cartográfico de ARGENCON con la configuración histórica. Esta comprobación determina si una sola figura representa exactamente ambos dominios y si puede unificarse la notación de las capas.
2. Recuperar las fechas/hora iniciales efectivas de WRF para cada campaña y los registros de arranque meteorológico y químico, incluidas las ejecuciones previas de E01 y E10 y el modo de reinicio por bloque. Verificar si existió un período adicional de calentamiento o una exclusión inicial en las matrices de análisis. Identificar explícitamente los archivos donde todavía falten registros de ejecución sin inferir pérdida de salidas.
3. Cotejar el inventario final de 2024, las fechas del último archivo WRF/CHIMERE y el reloj de sus salidas. La campaña mensual está documentada en el artículo, pero su límite exacto debe comprobarse en las cabeceras. Conservar la decisión ya acordada de E03; revisar únicamente la procedencia operativa del archivo común de 12/09/2019 si es necesaria para interpretar la continuidad.
4. Recuperar los registros originales de selección de episodios, si existen, para precisar la motivación física de cada ventana. El informe de avance documenta la diversidad de fechas y situaciones, sin acreditar un umbral cuantitativo homogéneo de selección. No formular retrospectivamente un criterio que no se haya aplicado.

La tabla, la figura de dominio y la redacción quedan sometidas al investigador. Las opciones físicas, los insumos meteorológicos y la interfaz de los modelos corresponden a §4.5.2; las emisiones y condiciones químicas, a §4.5.3; los productos y operadores, a §4.5.4; y la evaluación, a §4.5.5.

No se ejecutaron simulaciones ni se descargaron archivos voluminosos. El manuscrito permanece intacto y no se han iniciado otras subsecciones.
