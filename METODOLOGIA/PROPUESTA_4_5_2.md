# Propuesta de §4.5.2. Configuración meteorológica e interfaz con el transporte químico

**19 de diciembre de 2026.** Propuesta para revisión conjunta con el investigador. Se basa en la configuración común de los dieciséis períodos confirmada por el investigador en §4.5.1, los registros de ejecución recuperados y la documentación del trabajo presentado en ARGENCON 2026. La validación independiente queda pendiente.

## 1. Alcance científico y organización

La subsección debe permitir comprender cómo se generaron los campos meteorológicos que gobiernan el transporte, la dispersión y la remoción de contaminantes, desde el análisis atmosférico de entrada hasta su representación en CHIMERE. Se propone organizarla en cuatro párrafos y una tabla breve de parametrizaciones físicas. Las versiones, la extensión del dominio y las dimensiones de las mallas ya se establecieron en §4.5.1. Los inventarios de emisiones y las condiciones iniciales y de contorno químicas corresponden a §4.5.3.

## 2. Propuesta de redacción

### Configuración meteorológica e interfaz con el transporte químico

WRF se inicializó y forzó mediante los campos de análisis meteorológico NCEP GDAS/FNL, con resolución espacial de 0,25° y temporal de seis horas [ncep2015gdasfnl]. Estos campos proporcionan información tridimensional de la atmósfera y del estado de la superficie terrestre. El sistema de preprocesamiento WPS preparó las características geográficas del dominio, decodificó los campos meteorológicos e interpoló las variables sobre la malla de WRF. A partir de estos campos, REAL generó el estado inicial atmosférico y del suelo y las condiciones de contorno laterales dependientes del tiempo.

La tabla siguiente resume las parametrizaciones físicas de WRF empleadas en las reconstrucciones y descritas en el trabajo de ARGENCON [baezrincon2026argencon]. WRF integró la evolución atmosférica mediante su núcleo dinámico no hidrostático y generó campos meteorológicos horarios.

La interfaz meteorológica de CHIMERE leyó directamente las salidas de WRF y ordenó los campos según sus marcas temporales. Entre las variables transferidas se encuentran los componentes del viento, la temperatura, la presión, la humedad, los hidrometeoros, la precipitación, la radiación y las variables de intercambio con la superficie. La interfaz reconstruyó las presiones atmosféricas a partir de las coordenadas verticales y la presión superficial, obtuvo las alturas a partir del geopotencial y transformó la temperatura potencial en temperatura del aire. Los componentes horizontales del viento se adaptaron a la malla de masa y se rotaron a componentes geográficas. La precipitación se obtuvo por diferencias temporales de las acumulaciones.

La correspondencia de las mallas horizontales permitió transferir los campos sin remapeo horizontal adicional. La adaptación vertical comprendió la interpolación en presión de las alturas y velocidades verticales en las interfaces y el promedio de las variables de capa según los espesores de las capas de WRF intersectadas. Los campos se expresaron en las unidades internas de CHIMERE. La interfaz utilizó la altura de la capa límite, la velocidad de fricción y los flujos superficiales procedentes de WRF, mientras que CHIMERE calculó los coeficientes de difusión turbulenta empleados en el transporte químico.

**Tabla propuesta. Parametrizaciones físicas de WRF empleadas en las simulaciones.**

| Proceso | Esquema |
|---|---|
| Microfísica de nubes | Thompson |
| Convección | Tiedtke modificado |
| Radiación de onda corta y larga | RRTMG |
| Capa límite planetaria | Mellor–Yamada–Janjic (MYJ) |
| Capa superficial | Monin–Obukhov, formulación de Janjic (Eta Similarity) |
| Superficie terrestre | Noah (unified Noah LSM) |

Configuración de las simulaciones propias. Véase también [baezrincon2026argencon]. Las claves entre corchetes corresponden a referencias ya existentes en la bibliografía de la memoria y se compondrán mediante `\cite` durante la eventual incorporación. La numeración de la tabla será automática.

## 3. Decisiones editoriales propuestas

- Incorporar la tabla de seis filas por su valor para reproducir la configuración física y comprender procesos meteorológicos que intervienen en la investigación. La redacción propuesta remite directamente a la tabla, donde se presentan los nombres de los esquemas. Los identificadores del *namelist* se conservan en este expediente.
- Mantener la exposición de inicialización atmosférica mediante REAL. La documentación recuperada acredita este procedimiento, pero todavía no permite fijar un intervalo común de calentamiento ni una regla general de exclusión de las horas iniciales.
- Los valores numéricos de integración recuperados para la campaña histórica se conservan como trazabilidad. Su cotejo con los registros de septiembre de 2024 permitirá decidir si conviene añadir una única frase sobre el paso adaptativo.
- La descripción del tratamiento vertical permite comprender la transferencia meteorológica. No se propone una nueva ecuación ni figura. Una formulación matemática de la coordenada o de la conversión termodinámica repetiría fundamentos o exigiría introducir detalles de implementación que aquí no son necesarios.

## 4. Trazabilidad de la configuración ejecutada

### 4.1. Forzamientos, WPS e inicialización

**Fuente rectora:** `/home/dbaez/chimere-analysys/PIPELINE_CIENTIFICO_WRF_CHIMERE.md`, §§3–5, 6.1 y 19. Este expediente distingue configuración, scripts, registros y artefactos preservados. Complemento: `paraguay/informe_avance_wrf_chimere_2019_2020.pdf` y ARGENCON 2026, §III.A.

| Elemento | Evidencia recuperada y alcance |
|---|---|
| Producto meteorológico | GDEX, ds083.3 (d083003), rama Analysis. Archivo GRIB2 `gdas1.fnl0p25.YYYYMMDDHH.f00.grib2`, 00/06/12/18 UTC, 0,25°. La adquisición histórica está documentada en `05_scripts/meteorology/download_fnl_gdex_2019_2020.py` y sus registros. Se validaron 2924 ciclos correspondientes a 2019–2020 y se documentó por separado el ciclo de cierre del 1/1/2021. ARGENCON confirma GDAS/FNL de 0,25° y condiciones de contorno de seis horas. La identificación exacta de los archivos de septiembre de 2024 queda pendiente. |
| WPS | WPS 4.1 documentado para 2019–2020. `namelist.wps`, `prepare_wps_wrf_2019_2020.py`, `prepare_wrf_episode_2019_2020.py` y §§4.1–4.3 del expediente rector. Secuencia geogrid, ungrib con Vtable.GFS, mod_levs y metgrid. Los archivos `met_em` se prepararon cada seis horas, con 32 niveles atmosféricos y cuatro niveles del suelo utilizados por REAL. El archivo de ARGENCON confirma geogrid, ungrib y metgrid. Los campos meteorológicos preprocesados de 2019–2020 constituyen un árbol continuo del que se seleccionaron los intervalos episódicos. |
| Inicialización | `run_wrf_episode_2019_2020.sh`, `namelist.input` y §5. REAL produjo `wrfinput_d01` y `wrfbdy_d01`. Los criterios de ejecución incluían el marcador `SUCCESS COMPLETE REAL` y archivos de salida no vacíos. Los registros históricos de la ejecución principal indican `restart=.false.` y salida de reinicio configurada cada 1440 minutos. Este intervalo de escritura no determina el calentamiento ni prueba reinicios diarios. |
| Integración y salida | §§6.1 y 6.3. Núcleo ARW no hidrostático, coordenada híbrida `hybrid_opt=2`, paso adaptativo inicial 30 s, mínimo 10 s y máximo/nominal 50 s, incremento máximo 5 %, objetivos CFL 1,2 y 0,84, alineación de los pasos al instante de salida. `history_interval=60`, 24 registros por archivo WRF. ARGENCON documenta ARW y salidas horarias. |

La procedencia de estos campos de análisis es coherente con el carácter retrospectivo de las simulaciones de §4.5.1. La cadencia de análisis de seis horas, el paso de integración y la frecuencia horaria de las salidas representan magnitudes diferentes. La procedencia GDAS/FNL se fundamenta en la referencia ya utilizada en §4.2.3. El archivo GDAS1 obtenido para HYSPLIT constituye otro insumo y no interviene en esta cadena según los registros recuperados.

### 4.2. Física

El expediente rector §6.2 recupera los identificadores expandidos de la suite CONUS en `rsl.out.0000` de WRF 4.3.3. ARGENCON 2026, §III.A, confirma las denominaciones de los esquemas físicos en septiembre de 2024. Esta convergencia y la confirmación del investigador en §4.5.1 fundamentan una sola tabla común.

| Opción | Identificador documentado | Esquema |
|---|---:|---|
| `mp_physics` | 8 | Thompson |
| `cu_physics` | 6 | Tiedtke modificado |
| `ra_lw_physics` | 4 | RRTMG LW |
| `ra_sw_physics` | 4 | RRTMG SW |
| `bl_pbl_physics` | 2 | Mellor–Yamada–Janjic |
| `sf_sfclay_physics` | 2 | Janjic Eta Similarity |
| `sf_surface_physics` | 2 | Noah LSM |

Los registros históricos también documentan radiación cada 10 minutos, convección y capa límite a cada paso de integración, interacción nube–radiación, 21 categorías de uso del suelo, física urbana desactivada y tratamiento fraccional de hielo marino. Se mantienen en el expediente, con particular interés de la opción urbana para la interpretación posterior de resultados de superficie. Los registros exactos de 2024 permitirán corroborar estos parámetros secundarios. El material examinado no acredita diferencias entre campañas en las opciones físicas principales.

### 4.3. Transferencia meteorológica

Expediente rector §§7.1–7.3 y tabla de trazabilidad §21. Registros complementarios `/home/dbaez/Descargas/CHIMERE_OPENCODE/UNIDAD_01.md`, `UNIDAD_02.md` y `UNIDAD_04.md`. El manual local `Descargas/CHIMEREdoc_v2023.pdf`, §3.7, p. 26, documenta el modo fuera de línea y las opciones de diagnóstico meteorológico.

- `meteo-interf-WRF.sh` y `wrf_dates.py` seleccionan los `wrfout` y consultan la variable interna `Times`. El archivo `prepwrf.nml` identifica 25 estados horarios para un intervalo completo de 24 horas, incluidos sus dos extremos. El preprocesamiento WRF está integrado en el ejecutable CHIMERE v2023r3. La rama documentada trabaja directamente con los archivos de WRF.
- Código fuente local `chimere_v2023r3.tar.gz`, `meteo-prepwrf.F90`, subrutinas `calc_pres_plim` y `convert_wrf_fields` (líneas 1100–1265 del archivo extraído). La interfaz implementa p = ZNU(PSFC − P_TOP) + P_TOP en niveles de masa y emplea ZNW en interfaces. Calcula alturas a partir de PH + PHB, temperatura del aire a partir de T + 300 y presión reconstruida, y rotación de componentes horizontales. Se trata de la formulación implementada por la interfaz. Dada la coordenada híbrida de WRF, queda por cotejar su equivalencia con la presión diagnóstica P + PB del modelo. La propuesta evita atribuir identidad entre ambas representaciones. Esto es distinto del cálculo de variables diagnósticas WRF documentado en `paraguay/analisis_E01_E15/ARQUITECTURA_PIPELINES.md`.
- El expediente §7.3 documenta el marcador `WRF and CHIMERE are using same horizontal grid`, la adaptación vertical mediante `calc_hlay_w` y `layave`, y las conversiones de unidades mediante `met2chim`. Se utilizan los espesores de intersección de capas, no una mera extracción de niveles.
- `idiagblh=0` e `idiagflux=0` documentados en la configuración histórica emplean PBLH, USTAR y los flujos de WRF. `accurmet=low` se traduce a `iwmet=1` y limita las variables meteorológicas disponibles en la salida, aunque la integración requiere más campos. Los detalles de los productos conservados y el tratamiento de sus marcas horarias se reservan para las secciones siguientes.

### 4.4. Referencias y alcance de la evidencia

- `ncep2015gdasfnl`: referencia del producto NCEP GDAS/FNL ya verificada en `METODOLOGIA/PROPUESTA_4_2_3.md` y empleada en §4.2.3. La constatación de su uso efectivo procede de los archivos y scripts de adquisición y del trabajo propio.
- `baezrincon2026argencon`: Báez y Rincón, ARGENCON 2026, `/home/dbaez/Descargas/ARGENCON_2026/argencon_2026_final.pdf`, §III.A, descripción de WRF y su configuración meteorológica. Las referencias [4], [6]–[10] de ese artículo identifican la documentación técnica ARW y los antecedentes de las parametrizaciones de Thompson, Tiedtke modificado, RRTMG, Janjic y Noah. No se propone trasladar automáticamente dichas referencias al capítulo 4. La tabla identifica la configuración propia y conserva la referencia al artículo que la documenta.
- `/home/dbaez/Descargas/WRF_TechNote_Jan2019.pdf` (Skamarock et al., 2019, NCAR/TN-556+STR, DOI 10.5065/1dfh-6p97) y `CHIMEREdoc_v2023.pdf` constituyen documentación técnica disponible. Se preservan los localizadores ya trabajados en C7, especialmente WRF §1.2, p. 3 (PDF 20), y CHIMERE §3.7. La descripción de la interfaz específica se apoya adicionalmente en su código y en la cadena ejecutada. No se introducen nuevas claves ni se presupone un cotejo íntegro de los artículos originales de parametrización.
- `IA/C7/CODEX/consolidacion/INVENTARIO_EXPERIMENTAL_C7.md` y `METODOLOGIA/INCORPORACION_4_5_1.md` contienen la identificación del patrimonio experimental y la decisión de configuración común. Las fechas y los criterios de selección de los períodos permanecen en §4.5.1.

## 5. Comprobaciones pendientes y continuación

| Comprobación | Evidencia necesaria al recuperar acceso a cluster |
|---|---|
| Archivos originales de análisis y WPS de septiembre de 2024 | Manifiesto de adquisición, nombres y tiempos GRIB2, versión WPS y `namelist.wps` usados. Confirmar su correspondencia con los ciclos de seis horas publicados. |
| Parámetros complementarios de ejecución | Namelists expandidos y `rsl.out.0000` de los dieciséis períodos para cotejar paso adaptativo, intervalos de parametrizaciones y opciones secundarias. Revisar los registros mediante metadatos y muestras ya disponibles. |
| Inicialización y calentamiento | Contrastar fechas de REAL y WRF, reinicios y criterios de inclusión de horas en el análisis. Los registros parciales anteriores a E01 y E10 y la diferencia entre período simulado y analizado de E03 no establecen por sí solos un calentamiento uniforme. Recuperar la documentación de selección y las marcas efectivas. Distinguir el calentamiento meteorológico de la inicialización química, reservada a §4.5.3. |
| Interfaz aplicada | Cotejar `prepwrf.nml`, parfiles, revisión del código compilado y registros de los períodos para confirmar la continuidad de los estados horarios y los indicadores de diagnóstico. Examinar documentalmente el cálculo de presión de la interfaz con la coordenada híbrida de WRF. |

Las comprobaciones pendientes se refieren a la trazabilidad y al alcance de los detalles operativos de la configuración común. La exposición propuesta puede someterse a revisión científica y editorial con la evidencia disponible. No se ejecutaron experimentos ni se modificó el manuscrito. Se reserva la continuación en §4.5.3 hasta la aprobación del investigador.
