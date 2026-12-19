# Redacción revisada de §4.5.1. Diseño de simulaciones, dominios y períodos

19 de diciembre de 2026. Revisión para aprobación editorial y cartográfica. Se preserva [PROPUESTA_4_5_1.md](PROPUESTA_4_5_1.md), SHA-256 `aceb40aba0899348d7696fa118c9ce1162d2a2e19934e02f011fa4ab67bced17`, con la trazabilidad y comprobaciones pendientes.

## Precisiones del investigador

Se registra como información aportada por el investigador la identificación de los episodios históricos mediante la mediana de PM₂,₅ de la red LME–FIUNA y la persistencia de concentraciones elevadas. Se identificaron más episodios que los ejecutados; la capacidad de almacenamiento condicionó la selección. Septiembre de 2024 corresponde al mismo interés científico, con especial relevancia ambiental y social. La recuperación del procedimiento y de eventuales umbrales o criterios cuantitativos se reserva a §4.4.1. Estas precisiones actualizan el alcance de la información disponible en la propuesta original.

## Redacción revisada

### 4.5.1. Diseño de simulaciones, dominios y períodos

Las simulaciones atmosféricas mediante WRF–CHIMERE se orientaron al estudio de la evolución meteorológica y de la composición atmosférica durante episodios de contaminación en Paraguay y su región circundante. Se realizaron reconstrucciones de quince episodios de 2019–2020 y una reconstrucción mensual correspondiente a septiembre de 2024, período caracterizado por una intensa actividad regional de incendios. Las simulaciones proporcionan campos tridimensionales para examinar los procesos de transporte y transformación de contaminantes y su correspondencia con las observaciones disponibles.

Los episodios de 2019–2020 se identificaron examinando la evolución de la mediana de las concentraciones de PM₂,₅ registradas por las estaciones del LME–FIUNA y la persistencia de concentraciones elevadas. Se identificaron más episodios de los que pudieron simularse. La capacidad de almacenamiento disponible condicionó la selección final. La identificación de los episodios se desarrolla en la Sección 4.4.1.

En la campaña de 2019–2020 se utilizaron WRF, versión 4.3.3, y CHIMERE, versión v2023r3, en un dominio regional único que comprende Paraguay y áreas vecinas de Sudamérica. Se empleó una proyección cónica conforme de Lambert, con centro de referencia en 23,5° S y 58,5° O, y paralelos estándar de 15° S y 30° S. La extensión del dominio permite representar los procesos atmosféricos de escala regional y el transporte a través de las fronteras nacionales.

La malla meteorológica presenta un espaciamiento horizontal de 9 km, con 220 × 200 puntos en la definición escalonada de WRF, correspondientes a 219 × 199 celdas de masa. Se utilizaron 44 capas atmosféricas, definidas por 45 interfaces, en una coordenada vertical híbrida con límite superior de 50 hPa. CHIMERE comparte la malla horizontal de masa de WRF y utiliza 15 capas en coordenada híbrida sigma-presión, con la primera interfaz definida mediante el parámetro de 998 hPa y un límite superior de 300 hPa. Los campos meteorológicos de WRF se emplearon para forzar las simulaciones químicas fuera de línea.

Los episodios se distribuyen entre julio de 2019 y noviembre de 2020 (Tabla propuesta). Las simulaciones originales comprenden ventanas de siete a treinta y tres días. Dos episodios, E03 y E04, incluyen el 12 de septiembre de 2019. El período de análisis de E03 se limitó a seis días, finalizando a las 00:00 UTC de dicha fecha, para evitar contar dos veces el intervalo común. Las reconstrucciones de los quince episodios abarcan así 144 días cronológicos distintos.

La integración meteorológica se realizó por ventanas episódicas, obteniendo campos horarios de WRF. Las salidas principales de CHIMERE se organizaron en bloques diarios de 24 registros horarios. Se utilizaron condiciones iniciales y estados de reinicio según la configuración de cada episodio. Los procedimientos de inicialización meteorológica y química se describen en los apartados siguientes.

La campaña de septiembre de 2024 respondió al mismo interés científico, dada la especial relevancia ambiental y social del episodio de contaminación asociado a incendios regionales. Se emplearon WRF 4.3.3 y CHIMERE v2023r3, con un dominio regional de 9 km de espaciamiento horizontal que comprende Paraguay y las áreas circundantes. La configuración descrita por Báez y Rincón (2026) en el trabajo presentado en ARGENCON establece una malla WRF de 220 × 200 puntos y 45 niveles verticales hasta 50 hPa, y una configuración CHIMERE de 15 capas, con los parámetros de presión de primera capa y límite superior de 998 y 300 hPa. La simulación química abarcó el mes de septiembre, con inicialización a las 00:00 UTC del día 1 y forzamiento meteorológico horario de WRF fuera de línea.

La correspondencia temporal entre los productos simulados y las observaciones se establece posteriormente según el soporte de cada variable y los períodos de evaluación disponibles para cada campaña.

## Tabla propuesta

**Períodos de las reconstrucciones atmosféricas WRF–CHIMERE.**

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

Fuente: catálogo experimental de episodios, informe de avance, inventario del 9 de diciembre de 2026 y artículo ARGENCON 2026. Elaboración propia.

## Figuras candidatas existentes

**A. Dominio regional histórico.** [PNG original](/home/dbaez/Descargas/mapa_dominio_paraguay_wrf.png). SHA-256 `2eb6d9d402450789358d43b1e911e1a2691e1624e1b212bfac372db95cc8dacb`.

**B. Dominio y malla de ARGENCON 2026.** [PNG original](/home/dbaez/argencon/fig01_wrf_domain_grid_admin.png), [PDF vectorial existente](/home/dbaez/argencon/fig01_wrf_domain_grid_admin.pdf). SHA-256 PNG `f576cf07675ddaac0c21b095634a808c32c07ef65b837f7e6225fd3f042a40b8`; SHA-256 PDF `a1121f1e6690c20bd301f1799c8dde99a9a3739fa278a71dcc4c4f0389e07426`.

La primera figura muestra el dominio regional y Asunción. La segunda representa el perímetro y la malla, con recuadros de los emplazamientos MADES utilizados en la evaluación de 2024. La semejanza de sus contornos no acredita identidad geométrica; la comprobación de las coordenadas y atributos WRF permanece pendiente. Se presentan las imágenes sin modificar y se difiere la decisión cartográfica. No se genera una figura nueva.

## Referencia del trabajo propio y comprobaciones pendientes

Báez, D. y Rincón, Á. (2026). *Satellite and In Situ Assessment of a CHIMERE Simulation During the September 2024 Fire Episode in Paraguay*. IEEE ARGENCON 2026. Ejemplar local `/home/dbaez/Descargas/ARGENCON_2026/argencon_2026_final.pdf`, §III.A y Fig. 1, y `/home/dbaez/argencon/argencon_camera_ready_english.pdf`. Se propone incorporar la referencia numérica mediante BibLaTeX cuando se apruebe la redacción. Los metadatos editoriales finales y DOI, si corresponde, deberán cotejarse antes de incorporarla; no se les asigna un valor no comprobado.

Los 45 niveles publicados de WRF para 2024 se conservan con la nomenclatura original del artículo, pendiente de distinguir interfaces y capas mediante las cabeceras. Se conservan asimismo las reservas del expediente sobre arranque y eventual calentamiento, fecha de cierre de 2024, procedencia del archivo común E03/E04 y geometría efectiva. El criterio cuantitativo de selección de episodios queda reservado a §4.4.1. §4.2.5 y MADES permanecen aplazadas.

No se modificó el manuscrito ni se realizaron commits.
