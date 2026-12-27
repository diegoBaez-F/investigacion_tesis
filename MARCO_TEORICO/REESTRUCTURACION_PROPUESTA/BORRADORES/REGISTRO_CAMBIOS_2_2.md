# Registro de la propuesta §2.2 · Meteorología, incendios y transporte regional

Base **3fd95028b3d006fac7286e9d51909afdd378312e**. La [propuesta LaTeX](BORRADOR_2_2_METEOROLOGIA_INCENDIOS_TRANSPORTE.tex) sigue las cuatro subsecciones del [mapa](../MAPA_CORRESPONDENCIA.md) y desarrolla S06–S08. La selección se basa en el papel de cada fundamento para interpretar observaciones, trayectorias y simulaciones. El [archivo de restauración](../preservacion/tesis_3fd9502.tar.gz) conserva las formulaciones, figuras, pruebas y referencias completas. Todos los destinos se someten a revisión.

## Destino de cada desarrollo

Las líneas se refieren a **capitulos/02_marco_teorico.tex** salvo indicación expresa. Las ecuaciones y figuras llevan aquí los números del manuscrito congelado. Las filas M10–M15 cubren íntegramente las líneas 718–1665. El [inventario de elementos](../inventario_elementos.tsv) da páginas, etiquetas y recursos; el [inventario de citas](../inventario_citas.tsv) conserva sus localizadores bibliográficos.

| Origen | Destino propuesto y supuesto que se conserva |
|---|---|
| M10, 718–775, ecs. 2.51–2.55. Hidrostática, primera ley, temperatura potencial y parcela seca. | Anexo termodinámico. §2.2.1 introduce el criterio de densidad a presión común y conserva la aproximación seca en el diagnóstico virtual. |
| M10, 776–815, ecs. 2.56–2.59. Temperatura virtual, hipsometría y estabilidad no saturada. | §2.2.1 conserva la forma habitual de \(N_v^2\) con exponente seco, desplazamientos pequeños y ausencia de condensado. La forma con exponente húmedo, los calores específicos y la hipsometría quedan propuestos para el anexo. |
| M10, 816–872, ecs. 2.60–2.63 y Fig. 2.8. LCL, carga de condensado, gradiente saturado y perfil idealizado. | Anexo termodinámico. Se conserva en §2.2.1 el alcance del criterio seco y el papel de los cambios de fase. Recuperar el perfil si se necesita comparar estabilidad entre parcelas saturadas y no saturadas. |
| M11, 873–923, ecs. 2.64–2.68. Movimiento rotatorio, geostrofía, curvatura y viento gradiente. | Anexo dinámico. Preservar orientación de signos, hipótesis de equilibrio y selección de la rama regular. |
| M11, 924–970, ecs. 2.69–2.72 y Fig. 2.9. Viento térmico, arrastre y cruce de isobaras. | §2.2.2 conserva la relevancia de la cizalladura. Las derivaciones y la figura quedan en anexo dinámico; el balance de arrastre se puede retomar en §2.3.1 si ayuda a explicar la representación del viento superficial. |
| M11, 971–994, ecs. 2.73–2.75. Conversión de velocidad vertical y continuidad en presión. | §2.2.2 conserva la relación cinemática y las dos condiciones de la aproximación hidrostática. Continuidad, frontera inferior y detalles de remapeo se proponen para §2.3.3 o el anexo dinámico. |
| M11, 995–1003. Frentes y chorro de niveles bajos. | §2.2.2 conserva los mecanismos regionales, los perfiles y la dependencia del campo sinóptico. La verificación de cada episodio corresponde al capítulo 5. |
| M12, 1004–1067, ecs. 2.76–2.81. Promedios de Reynolds y Favre, continuidad y flujos de aerosol. | §2.2.1 conserva la razón másica ponderada por densidad. §2.3.2 puede recuperar balances y términos de flujo; demostraciones y compatibilidad con continuidad, en anexo. |
| M12, 1068–1117, ecs. 2.82–2.83 y Fig. 2.10. Momento, calor y cierre. | §2.2.1 conserva la rama de aerosol del cierre local y la condición de separación de escalas. Anexo de turbulencia para los cierres de momento y calor, la comparación con mezcla no local y el diagrama. |
| M12, 1118–1129, ec. 2.84. Filtrado y flujo submalla. | §2.3.1 y §2.3.2 para interpretar cierres efectivos de WRF y CHIMERE. Derivación original en anexo. |
| M13, 1130–1181, ecs. 2.85–2.87. Presupuesto turbulento, Richardson y semejanza. | §2.2.1 conserva producción por flotabilidad y cizalladura. Anexo para presupuesto, escalas y supuestos de Boussinesq. Recuperar \(Ri\) y \(K_z\) en §2.3 si intervienen en una parametrización pertinente y comprobada. |
| M13, 1182–1208, Fig. 2.11 y ecs. 2.88–2.89. Ciclo diurno, cinemática y balance térmico. | §2.2.1 conserva la figura y la cinemática del tope horizontal. Topes inclinados, trazas y balance térmico van al respaldo de capa mezclada. |
| M13, 1209–1224, ec. 2.90. Desacoplamiento nocturno y oscilación inercial. | Anexo dinámico para solución idealizada. §2.2.1 conserva el régimen nocturno y la posibilidad de turbulencia por cizalladura. |
| M13, 1225–1277, ecs. 2.91–2.94. Balance integrado, salto y razón de masas. | Anexo de capa móvil o referencia desde §2.3.2. Preservar términos de frontera, divergencia lateral y ponderación por masa. |
| M13, 1278–1311, ecs. 2.95–2.96 y Fig. 2.12. Caja y solución analítica. | §2.2.1 conserva la forma para la tendencia de concentración y los supuestos de la caja. El balance del contenido, la solución y la figura quedan localizados para un anexo. G04 conserva el desarrollo discreto candidato a §2.4.3. |
| M14, 1312–1357, ecs. 2.97–2.98 y Fig. 2.13. Cinemática y curvas de flujo. | §2.2.2 conserva la definición de trayectoria y añade el vínculo explícito con HYSPLIT. La ecuación de Liouville y el ejemplo de curvas permanecen candidatos a un anexo. |
| M14, 1358–1386, ecs. 2.99–2.100. Advección y difusión euleriana. | §2.3.2 o anexo de transporte. Preservar hipótesis de densidad, cierres y forma conservativa. |
| M14, 1387–1462, ecs. 2.101–2.105 y Fig. 2.14. Dispersión de Taylor y separación de partículas. | Anexo lagrangiano. Preservar la distinción entre covarianza de dos tiempos y simplificación estacionaria, y los límites de corto y largo tiempo. |
| M14, 1463–1488, ecs. 2.106–2.107. Cizalladura, anisotropía y dispersión. | §2.2.2 y §2.2.4 conservan su consecuencia física y el solapamiento; el caso lineal y sus hipótesis quedan en anexo. |
| M14, 1489–1499. Interpretación de trayectorias, caja, columna y campo tridimensional. | §2.2.2 distingue conectividad, dispersión y concentración. Conservar el argumento que permite cancelar advección horizontal en una columna lagrangiana bajo hipótesis de viento común. |
| M15, 1500–1555, ecs. 2.108–2.110 y Fig. 2.15. Contenido, velocidad efectiva y transporte seccional. | §2.2.4 conserva contenido, flujo normal y figura. El promedio ponderado, la covarianza con cizalladura, los flujos no advectivos e integración sobre una sección completa quedan para anexo cuantitativo. |
| M15, 1556–1586, ecs. 2.111–2.112. Inyección e intercambio entre estratos. | §2.2.4 conserva la normalización del perfil y la separación entre emisión superficial y volumétrica. El balance de fronteras móviles y el reparto entre capas quedan en anexo o para la interfaz de §2.3. |
| M15, 1587–1607, ecs. 2.113–2.114. Flujo seco y espesor efectivo. | §2.2.4 conserva condición de frontera y diferencia entre velocidad terminal y de deposición. El caso aislado de columna y el espesor dependiente del perfil quedan en anexo. |
| M15, 1608–1637, ecs. 2.115–2.117. Captura y devolución húmeda. | §2.2.4 conserva la separación entre captación y deposición terminal. El sistema de dos reservorios y la ponderación de tasas por masa quedan en respaldo, con aplicación posible en §2.3.2. |
| M15, 1638–1665, ecs. 2.118–2.119. Supervivencia y trayectorias heterogéneas. | §2.2.4 conserva el factor de supervivencia con sus hipótesis y el promedio por masa. La ecuación diferencial, el ejemplo numérico, la desigualdad de Jensen y sus condiciones quedan en anexo. |
| M02, M04 y M05. Escalas, tipos de fuente y sedimentación. | §2.2 reutiliza su interpretación. Las distribuciones, el factor de Cunningham y la velocidad terminal se desarrollan en la §2.1 ajustada; los casos detallados quedan en [su registro](REGISTRO_CAMBIOS_2_1.md). |
| Puente nuevo, FIRMS/VIIRS–GFAS. | §2.2.3 incorpora tabla y ecuación dimensional de emisión. La reconstrucción del muestreo, filtros, remapeos y resultados permanece en §§4.4.2 y 5.3, y en el expediente de incendios. |

## Cotejo científico y bibliográfico

| Fundamento | Fuente y vinculación con la tesis |
|---|---|
| Capa límite continental, flujo turbulento y caja | Stull (1988), pp. 9–17, 203–204; Wallace y Hobbs (2006), pp. 398–401; Seinfeld y Pandis (2016), pp. 1016–1017, ecs. 25.10–25.14. Se conserva la extensión propia a tope móvil. Una altura de mezcla simulada y una inversión observada caracterizan propiedades relacionadas bajo diferentes operadores. La remoción del término de detrainment explícito en la tendencia depende de la concentración asignada al aire saliente. [Expediente de dispersión, mezcla y remoción](../../../METODOLOGIA/DISPERSION_MEZCLA_REMOCION_4_4_4/INFORME.md). |
| Circulación y trayectorias | Vera et al. (2006), SALLJEX; Wang y Fu (2004) e Insel et al. (2010), organización regional; Stein et al. (2015), pp. 2059–2077, trayectorias y dispersión en HYSPLIT. La configuración y el intervalo GDAS del estudio pertenecen a §4.4.3. Evitar deducciones de lavado o concentración superficial a partir de la trayectoria sola. [Artículo de HYSPLIT](https://repository.library.noaa.gov/view/noaa/54765). |
| Detección y emisiones | Schroeder et al. (2014), pp. 85–96, algoritmo VIIRS 375 m; Kaiser et al. (2012), pp. 527–554, formulación original de GFAS; CAMS, ficha v1.2 de la bibliografía. La comparación espacial de los tres septiembres aporta evidencia de redistribución de fuentes. El contraste de §5.3.2 requiere soportes, períodos, celdas y magnitudes definidos. [Algoritmo VIIRS](https://www.earthdata.nasa.gov/s3fs-public/2022-02/Schroeder_et_al_2014b_RSE.pdf). [Artículo GFAS](https://bg.copernicus.org/articles/9/527/2012/). [Expediente de §5.3.1](../../../RESULTADOS/REVISION_5_3_1/PROPUESTA.md). |
| Inyección y modelización | Freitas et al. (2007), formulación física de ascenso; Rémy et al. (2017), productos de altura de inyección; Menut et al. (2021), §8.4.3, representación de emisión vertical en CHIMERE, y Menut et al. (2024), §§3.1 y 5, transporte y diagnósticos. Los artículos documentan fundamentos y versiones previas. Para la ejecución efectiva de v2023r3 y WRF v4.3.3 se conserva el [cotejo local](../FUNDAMENTOS_WRF_CHIMERE.md). El caso de la interfaz híbrida y las condiciones de contorno siguen en validación; la propuesta no les atribuye una discrepancia observada. [Alturas de GFAS](https://acp.copernicus.org/articles/17/2921/2017/). [CHIMERE v2023r1](https://gmd.copernicus.org/articles/17/5431/2024/). |

## Preparación para integración futura

La prueba aislada emplea el preámbulo y la bibliografía de la base, más [REFERENCIAS_2_2.bib](REFERENCIAS_2_2.bib). Las dos figuras propuestas son **fig_02_ciclo_capa_limite.pdf** y **fig_02_solapamiento_vertical.pdf**, ya preservadas. Las etiquetas de la sección y de la figura de solapamiento conservan su función para las remisiones desde procesos estocásticos e integración. Antes de una integración se revisará si remisiones a expresiones ampliadas, como el cierre de gradiente y el balance de caja, apuntan a la expresión abreviada o a la derivación completa. También se cotejarán las remisiones a los elementos cuyo destino queda abierto. Los números del borrador dependen de su futura composición.

La compilación conjunta con la §2.1 ajustada produjo 19 páginas con bibliografía, 28 ecuaciones numeradas y 29 entradas bibliográficas. Se revisaron las citas, las figuras del ciclo diurno y del solapamiento vertical y la tabla de magnitudes. La última pasada no emitió avisos de referencias indefinidas ni desbordamientos. Esta prueba se hizo en una copia temporal. El manuscrito de origen conserva su SHA y su PDF coincide con la copia preservada.

## Ampliación de retrotrayectorias (27 de diciembre de 2026, por instrucción del autor)

El último párrafo de §2.2.2 se reemplaza por dos párrafos y la ecuación `eq:retrotrayectoria_integral` (2.24 en la compilación de §§2.1–2.6).

| Afirmación | Fuente local leída y localizador |
|---|---|
| Forma integral de la retrotrayectoria | Seinfeld y Pandis (2016), §25.4, ecs. (25.39)–(25.41). |
| Trayectorias frente a líneas de corriente | Holton (2004), §3.3. |
| Marco lagrangiano, dispersión y deposición; opciones de movimiento vertical; sensibilidad en el caso Camp Fire | Li et al. (2020), introducción, tabla 1, §2.2.3 y §3.1.2. El resultado es sobre altura de pluma en simulaciones de dispersión, no sobre error de retrotrayectorias. |
| Errores numéricos y meteorológicos; conjunto con campos desplazados | Mulena et al. (2024), §3.1.2. |
| Convección no resuelta | Wallace y Hobbs (2006), §8.1.4. |
| Función de contribución potencial de fuentes | Seinfeld y Pandis (2016), §26.4.1. |
| Modo retrospectivo de partículas y relación fuente–receptor | Pisso et al. (2019), introducción. Entrada nueva `pisso2019flexpart`. |

La propagación del error de posición y la permanencia de errores comunes a todos los miembros son inferencias propias.

**No incluido por no poder comprobarse:** Stein et al. (2015) y Draxler y Hess (1997, 1998) no están en la biblioteca local. El editor (BAMS) y NOAA ARL rechazaron la descarga (HTTP 403). Se retiró la cita `stein2015borrador` y no se describe el esquema numérico propio de HYSPLIT ni el paso de tiempo o la interpolación. Si se incorporan los PDF a la biblioteca, conviene completar ese pasaje y la cita de la Metodología.

## Cálculo de la trayectoria en HYSPLIT según Stein et al. (2015) (27 de diciembre de 2026)

El PDF del artículo se incorporó a la biblioteca (`biblioteca_tesis/noaa_54765_DS1.pdf`). Queda sin efecto el apartado «No incluido por no poder comprobarse» de la sección anterior en lo que respecta a Stein. Se añade a §2.2.2 la ecuación `eq:hysplit_posicion` (2.25 en la compilación de §§2.1–2.6) y la entrada `stein2015borrador`.

| Afirmación | Localizador (BAMS 96, 2059–2077) |
|---|---|
| Enfoque híbrido lagrangiano y euleriano | p. 2059. |
| Nueva posición por el promedio de la velocidad en la posición inicial y en la primera estimación; las trayectorias consideran solo la advección | p. 2065, ec. (1). |
| Componente turbulenta añadida después de la advección, a partir de la varianza de la velocidad y la escala de tiempo lagrangiana | p. 2065, ecs. (2)–(3). |
| Una trayectoria no representa la mezcla turbulenta; el cálculo hacia atrás supone reversibilidad y se pierde si la trayectoria media toca el suelo | p. 2066. |
| Preprocesadores que convierten los campos meteorológicos a un formato compatible | p. 2067. |

La ecuación (1) de Stein se transcribe con `u` por `V` y `X` por `P_mean`, según la notación del capítulo. El artículo remite al suplemento y a Draxler y Hess (1998), no consultados, para otros detalles; no se describen el paso de tiempo ni la interpolación. Las opciones de movimiento vertical y el caso Camp Fire siguen citados con Li et al. (2020).

