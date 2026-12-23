# Recuperación acotada de reportes de humo

Consulta del 23 de diciembre de 2026. Se recuperan fuentes contemporáneas coincidentes con las fechas del plan del 18/08/2026. La coincidencia permite respaldar documentalmente un episodio; el plan no conserva los enlaces de origen, de modo que la identificación de la fuente exacta usada por el investigador sigue condicionada a su revisión.

## Publicaciones institucionales y testimonios contemporáneos

| Episodio | Fecha | Fuente consultada | Evidencia / alcance |
|---|---|---|---|
| E02 | 26/08/2019 | MADES, [Comunicado sobre monitoreo de la calidad de aire en Asunción](https://www.mades.gov.py/2019/08/26/comunicado-sobre-monitoreo-de-la-calidad-de-aire-en-asuncion/) | Comunicado oficial sobre incendios en el norte del Chaco y seguimiento de posible contaminación de Asunción con datos FIUNA y otros productos. Coincide exactamente con el reporte oficial citado por el plan. No cuantifica la concentración en la ventana. |
| E04 | 17/09/2019, referido al 16/09 | MADES, [Calidad del aire mejoró ante el ingreso de frente frío en las ultimas horas](https://www.mades.gov.py/2019/09/17/calidad-del-aire-mejoro-ante-el-ingreso-de-frente-frio-en-las-ultimas-horas/) | Documenta concentraciones altas el día 16, picos FIUNA de días anteriores y dispersión asociada al ingreso frontal. La unidad y el intervalo de integración de las cifras divulgadas requieren cotejo con los registros. |
| E04 | 16/09/2019 | La Nación, [Humo llega a Asunción y urgen que se declare emergencia nacional](https://www.lanacion.com.py/pais/2019/09/16/humo-llega-a-asuncion-y-urgen-se-declare-emergencia-nacional/) | Reportaje contemporáneo de presencia visible de humo en Asunción. No proporciona una serie de concentraciones. |
| E04 | 16/09/2019 | [Estado del Clima Paraguay 2019](https://transparenciaclimatica.mades.gov.py/wp-content/uploads/2025/10/Estudio-del-Clima-Paraguay-2019.pdf#page=73), capítulo 3.6, fotografía atribuida a Juan Carlos Meza | Documentación institucional retrospectiva de incendios, sequía y humo visible en Asunción en la fecha. La fotografía fechada constituye evidencia visual complementaria; no debe confundirse con el registro METAR. |
| E10 | 05/03/2020 | ABC Color, [Intensa humareda en zona de la Costanera](https://www.abc.com.py/tv/abc-noticias/2020/03/05/intensa-humareda-en-zona-de-la-costanera/) | Nota contemporánea localizada por buscador; apertura directa no disponible. |
| E10 | 06/03/2020 | MADES, [Informes sobre puntos de calor y situación del aire](https://www.mades.gov.py/2020/03/06/informes-sobre-puntos-de-calor-y-situacion-del-aire/) | Informe contemporáneo localizado por buscador, que describe acumulación de partículas y condiciones de dispersión desfavorables a partir del día anterior. Apertura directa no disponible durante la consulta. |
| E10 | 15/03/2020 | Última Hora, [Asunción y otras ciudades afectadas por humareda](https://www.ultimahora.com/asuncion-y-otras-ciudades-afectadas-humareda-quemazones-n2875058) | Describe presencia de humo en capital y Central, citando fuentes institucionales y bomberos. Coincide con el último día ancla del plan; no acredita humo continuo durante todo el intervalo. |
| E12 | 28/08/2020 | MADES, [Comunicado – Recomendaciones para protegerse del humo provocado por incendios](https://www.mades.gov.py/2020/08/28/comunicado-recomendaciones-para-protegerse-del-humo-provocado-por-incendios/) | Advertencia institucional ante incendios y mala calidad aparente del aire. No cuantifica el aporte de las fuentes al PM₂,₅. |
| E12 | 28/08/2020 | Última Hora, [Humareda cubre el cielo asunceno a raíz de focos de incendios](https://www.ultimahora.com/humareda-cubre-el-cielo-asunceno-raiz-focos-incendios-n2902191) | Observación contemporánea de humo en la capital y área metropolitana, incluye explicación de Meteorología. |
| E13 | 27/09/2020 | ABC Color, [Unos 1.700 focos de incendio llenan de humo el país y bomberos están sobrepasados](https://www.abc.com.py/nacionales/2020/09/27/unos-1700-focos-de-incendio-llenan-de-humo-el-pais-y-bomberos-estan-sobrepasados/) | Testimonio contemporáneo de humo y contaminación visible en la capital y alrededores dentro de la campaña. No identifica los reportes exactos de todos los días que motivaron la ventana de 33 días. |

Las fuentes se registran mediante referencias y alcance comprobable, sin reproducir sus textos completos. Se distinguen noticias contemporáneas, comunicados oficiales y publicaciones retrospectivas.

## Archivo de partes meteorológicos

- Iowa Environmental Mesonet (IEM), [catálogo de estaciones de Paraguay](https://mesonet.agron.iastate.edu/sites/networks.php?network=PY__ASOS&station=SGAS) y [archivo ASOS/AWOS/METAR](https://mesonet.agron.iastate.edu/request/download.phtml?network=PY__ASOS). La estación SGAS corresponde a Asunción/Aeropuerto, identificador de la observación aeronáutica archivada. IEM es el archivo secundario que conserva los partes; no se identificó un archivo local de las transmisiones consultadas en agosto de 2026.
- NOAA/NWS Aviation Weather Center, [Product information, Weather](https://aviationweather.gov/help/data/): el código de tiempo presente FU identifica humo. Es una observación del fenómeno en el entorno del aeródromo, con su instante y localización; no mide concentración de PM₂,₅, composición, origen físico de la masa ni su extensión regional.
- Se limitó la recuperación a los días ancla que aparecen explícitamente en el plan, incluidos los extremos de las campañas largas. No se calculan frecuencias anuales ni se infiere persistencia a partir de los partes no consultados. En el directorio `METAR_SGAS/` quedan la respuesta CSV de cada consulta y `CONSULTAS.tsv`, con URL, huella SHA-256 y localizador de marcas que contienen literalmente FU como grupo separado. La ausencia de ese grupo es un resultado limitado a las respuestas recuperadas en la fecha UTC, y no descarta humo en otra parte de la ciudad o fuera del intervalo.

### Resultado de la recuperación puntual

Se intentaron 21 fechas explícitas del plan: cuatro respuestas completas guardadas y 17 fallidas (limitación HTTP 429 o falta de conectividad). La fecha E01 tuvo una consulta inicial exitosa cuyo cuerpo íntegro no fue guardado; el extracto literal de los dos partes FU se preserva en METAR_SGAS/E01_2019-07-22_EXTRACTO.txt. La consulta repetida recibió 429. Se detuvo la búsqueda al obtener estos resultados.

| Episodio | Fecha UTC | Evidencia puntual recuperada |
|---|---|---|
| E01 | 22/07/2019 | Extracto directo, partes FU a las 21:00 y 21:20 UTC. |
| E02 | 22/08/2019 | Respuesta completa, partes FU a las 15:00 y 16:00 UTC. |
| E11 | 30/07/2020 | Respuesta completa, sin grupo FU literal en los partes archivados de esa fecha. La motivación del plan queda por corroborar mediante otra fuente. |
| E12 | 27/08/2020 | Respuesta completa, parte FU a las 23:00 UTC. |
| E15 | 23/11/2020 | Respuesta completa, parte FU a las 09:00 UTC. |

Las otras fechas conservan el resultado explícito de error en el registro, sin etiquetarlas como ausencia de humo. La evidencia es puntual y no se estimaron frecuencias, duraciones del fenómeno ni nuevos criterios de selección.
