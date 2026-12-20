# Incorporación de §4.5.1. Diseño de simulaciones, dominios y períodos

19 de diciembre de 2026. El investigador aprueba la revisión editorial y la figura A. Se incorpora la subsección y se difiere su validación independiente.

## Decisiones del investigador

- Ambas campañas utilizaron el mismo dominio geográfico, según confirma el investigador. Se describen conjuntamente las características documentadas comunes: versiones de WRF y CHIMERE, dominio regional, espaciamiento de 9 km, 220 × 200 puntos de definición meteorológica, techo de 50 hPa en WRF, 15 capas CHIMERE y parámetros de presión 998 y 300 hPa, y forzamiento horario fuera de línea. Se conserva la verificación histórica de la proyección Lambert, 219 × 199 celdas de masa, 45 interfaces y 44 capas WRF, junto con la reserva documental para 2024. La confirmación del dominio geográfico no constituye por sí sola una comprobación de igualdad exacta de atributos, celdas ni coeficientes verticales.
- Los episodios históricos se identificaron a partir de la mediana de PM₂,₅ de LME–FIUNA y la persistencia de concentraciones elevadas. La capacidad de almacenamiento condicionó el número final de episodios simulados. No se introducen umbrales retrospectivos; su recuperación y comprobación corresponden a §4.4.1. Septiembre de 2024 responde al mismo interés científico y a la relevancia ambiental y social del episodio.
- La tabla contiene los quince episodios históricos y la reconstrucción mensual de septiembre de 2024. Se mantiene la ventana nominal de siete días de E03 y su ventana de análisis de seis. La nota explica los límites de integración, inicio inclusivo y fin exclusivo a las 00 UTC, y conserva la reserva sobre la comprobación del límite final de los archivos de 2024.
- Se simplifica la explicación de reinicios y se elimina el párrafo final de correspondencia temporal. Se conserva la inicialización química de 2024 a las 00 UTC del 1 de septiembre. Las fechas exactas de arranque meteorológico y eventuales intervalos de calentamiento permanecen pendientes.
- Se incorpora la figura A, PNG original, sin rediseño ni transformación del archivo. Se conserva la figura B en PDF vectorial original para §4.5.5; no se incluye en la memoria en esta etapa.
- Se incorpora la referencia `baezrincon2026argencon` al trabajo de Diego Báez y Ángel Rincón (2026), *Satellite and In Situ Assessment of a CHIMERE Simulation During the September 2024 Fire Episode in Paraguay*. Se cotejó el artículo propio y la [comunicación institucional de FIUNA del 19/11/2026](https://www.ing.una.py/FIUNA3/?p=91162), que corrobora su presentación en el VIII Congreso IEEE ARGENCON 2026, Córdoba, del 11 al 13 de noviembre. Se cita como trabajo presentado, sin asignar volumen, páginas de actas o DOI no comprobados.

## Integridad documental y cartográfica

| Documento o figura | SHA-256 |
|---|---|
| [PROPUESTA_4_5_1.md](PROPUESTA_4_5_1.md) | `aceb40aba0899348d7696fa118c9ce1162d2a2e19934e02f011fa4ab67bced17` |
| [PROPUESTA_4_5_1_REVISADA.md](PROPUESTA_4_5_1_REVISADA.md) | `1c24c87618463c85d2c22990b1ced3f9e5b74f3f7475fa4decdd40df62f978b2` |
| [Figura A original](WRF_CHIMERE_4_5_1/mapa_dominio_paraguay_wrf.png) | `2eb6d9d402450789358d43b1e911e1a2691e1624e1b212bfac372db95cc8dacb` |
| [Figura B original, reservada](WRF_CHIMERE_4_5_1/fig01_wrf_domain_grid_admin.pdf) | `a1121f1e6690c20bd301f1799c8dde99a9a3739fa278a71dcc4c4f0389e07426` |

Las copias coinciden byte a byte con los originales ubicados en Debian. El PNG de la memoria coincide con la figura A. Se conservan los expedientes científicos que sustentan las propuestas anteriores y los localizadores de los generadores y fuentes documentados. No se ejecutaron simulaciones ni se reconstruyeron las figuras.

El cotejo documental de 2024 debe abarcar la proyección, los puntos de masa, interfaces y coeficientes verticales y la correspondencia exacta de las celdas; los registros de arranque y el cierre de septiembre, el calentamiento y las configuraciones de reinicio requieren acceso a cluster. Se conserva la decisión sobre la ventana de E03. §4.2.5 continúa aplazada hasta completar MADES. §4.4 se reserva mediante un ajuste temporal del contador LaTeX que se retirará cuando se incorpore esa sección. No se inicia §4.5.2.


## Compilación y verificación editorial

Base de la memoria `a114035`. Se verificó la conservación byte a byte de las secciones precedentes y de las 140 entradas bibliográficas anteriores. La tabla consta de los 16 períodos aprobados; sus 15 filas históricas se cotejaron con la propuesta revisada.

Compilación XeLaTeX/Biber satisfactoria en copia aislada: 219 páginas y 141 referencias; nueva cita [141] y contenido/numeración de las 140 referencias anteriores idénticos en la comparación de texto extraído. Figura 4.4 y Tabla 4.4 numeradas automáticamente; §4.5.1 en las páginas impresas 200–202 (PDF 201–203), nueva referencia en la página impresa 218 (PDF 219). Se inspeccionaron esas cuatro páginas. Se mantuvieron juntos los párrafos de configuración e inicialización para evitar su división por flotantes, sin modificar la figura original. Se conservan 5 Overfull, 69 Underfull y el aviso de xdvipdfmx, sin nuevos avisos relevantes.

| Archivo de la memoria | SHA-256 |
|---|---|
| `capitulos/03_metodologia.tex` | `47c8da961fe80b819c77723745f88dd0feca35e1883467d015a0b8b571cd34ae` |
| `bibliografia/referencias.bib` | `9462cee71a20bcc35f7442e4f6416ad5fca338e6f7a4466347a17eaa2e645c97` |
| `figuras/fig_04_dominio_regional_wrf_chimere.png` | `2eb6d9d402450789358d43b1e911e1a2691e1624e1b212bfac372db95cc8dacb` |
| `main.pdf` | `0d15c5ac3d19554df6f4c4682a205d943dc6a5d3392f9d84b5d5fe7cd9f46a04` |
| `main_anotado.pdf` | `369287ee80d4225c4e076e602bc2cc91d54c073895ed1c4b952631696218d398` |

PDF anotado personal intacto y fuera de Git.


## Corrección editorial localizada: configuración única · 19 de diciembre de 2026

El investigador confirma que los dieciséis períodos corresponden a una única configuración WRF–CHIMERE. Esta confirmación amplía la decisión anterior sobre el dominio geográfico y actualiza la presentación del diseño. Se describe una sola vez WRF 4.3.3 y CHIMERE v2023r3, dominio regional Lambert (23,5° S, 58,5° O; paralelos estándar 15° S y 30° S), espaciamiento de 9 km, definición escalonada 220 × 200 y malla común de masa 219 × 199, WRF con 44 capas atmosféricas delimitadas por 45 interfaces y techo de 50 hPa, CHIMERE con 15 capas, parámetros de primera interfaz 998 hPa y techo 300 hPa, y acoplamiento fuera de línea mediante campos meteorológicos horarios. El texto emplea la nomenclatura común aprobada por el investigador.

La correspondencia documental entre las cabeceras y configuraciones de ambas campañas sigue pendiente de cotejo en cluster, incluida la proyección, geometría exacta, interfaces y coeficientes verticales. Estos cotejos corresponden a la comprobación de la configuración única confirmada por el investigador. Permanecen además los registros de inicialización meteorológica, reinicio, calentamiento y cierre temporal. La inicialización química de septiembre de 2024 a las 00:00 UTC del día 1 está documentada en ARGENCON y se conserva en el expediente; se retira su mención específica del texto de §4.5.1. El cierre del mes completo se presenta en la nota de la tabla según el período publicado. Se mantiene la discusión de la selección de episodios para §4.4.1.

La campaña de septiembre de 2024 se menciona por su período, relevancia ambiental y social y evaluación en ARGENCON. Se conservan las 16 filas de la Tabla 4.4, incluida la nota sobre E03; se elimina de la nota cartográfica-temporal la cláusula que remitía a la comprobación del último archivo, preservada en este expediente. La figura A mantiene su archivo original y la figura B permanece reservada para §4.5.5.

Compilación XeLaTeX/Biber satisfactoria en copia aislada, base de la memoria `bc4c7d5`: 219 páginas, 141 referencias idénticas en texto y numeración, 5 Overfull, 69 Underfull y aviso preexistente de xdvipdfmx. Se inspeccionaron las páginas impresas 200–202 (PDF 201–203). La corrección se restringe a §4.5.1 y preserva las restantes secciones, las entradas bibliográficas, filas de tabla y figura. Validación independiente diferida.

| Archivo vigente | SHA-256 |
|---|---|
| `capitulos/03_metodologia.tex` | `b04e0cd247ddbe20f003bd3634217ae49a73e494bb5a25be32cf8cdebc404bf4` |
| `bibliografia/referencias.bib` | `9462cee71a20bcc35f7442e4f6416ad5fca338e6f7a4466347a17eaa2e645c97` |
| `figuras/fig_04_dominio_regional_wrf_chimere.png` | `2eb6d9d402450789358d43b1e911e1a2691e1624e1b212bfac372db95cc8dacb` |
| `main.pdf` | `cf8685e822c5492e1e00a96220d33f982431c33e1a48f879d9d217569dea91f9` |
| `main_anotado.pdf` | `369287ee80d4225c4e076e602bc2cc91d54c073895ed1c4b952631696218d398` |

No se realizaron commits ni pushes en esta revisión. No se inició §4.5.2.
