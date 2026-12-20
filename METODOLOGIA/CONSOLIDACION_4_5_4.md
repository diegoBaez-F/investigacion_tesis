# Consolidación e incorporación provisional de §4.5.4

20 de diciembre de 2026. Base de la memoria `15f4ca2`. El investigador aprueba preliminarmente la redacción de «Productos simulados y operadores de comparación», con los ajustes indicados antes de incorporación. Se conserva `PROPUESTA_4_5_4.md` íntegra (SHA-256 `39eb54b3cac996cbd8c3e2b57e73c3bf421e3f03d7d76ffe3498153966c7691a`), incluyendo los cotejos de respaldo recuperados en sus §§4–5. La versión incorporada es la subsección de `capitulos/03_metodologia.tex`; no se duplica la redacción en este registro.

## Decisiones aplicadas

- Se conserva el operador histórico FIUNA de promedio de los dos estados instantáneos (ecuación 4.11) y la asignación horaria de registros CHIMERE de septiembre 2024 a MADES mediante etiqueta de media hora y `floor('h')`. Son procedimientos distintos. El texto no atribuye equivalencia física ni usa el promedio trapezoidal para la evaluación MADES de ARGENCON.
- Nota al pie: coordenadas representativas de Campus UNA, Itaipú Km 3,5, Itaipú Piscicultura e Itaipú Tati Yupi, según metadatos `mades_stations_1_7.csv` recuperados. No equivale a confirmación del emplazamiento exacto. Se conserva el radio de 15 km y la alternativa de vecino más próximo.
- Se añade `\cite{nasamodis04l2}` existente para MODIS. Se mantiene la conversión espectral mediante Ångström en una sola ecuación numerada (4.12), con longitud de onda en nm. No se altera el contenido de la bibliografía. Se conservan las referencias `esa2021tropomino2`, `esa2021tropomico` y `baezrincon2026argencon`.
- Se preservan las descripciones diferenciadas de NO₂ (columna parcial hasta 300 hPa, remapeo TM5, kernel troposférico, corrección de masa de aire y tropopausa) y CO (50 capas, completado a priori, kernel híbrido y cobertura de presión ≥0,60), así como la condición de piloto específico E01. No se afirma que el aporte a priori sea predicción autónoma ni se extiende la ejecución a los demás episodios.
- Dos ecuaciones con etiquetas `eq:media_horaria_simulada`, `eq:conversion_espectral_aod`; cero tablas y cero figuras nuevas. Se preserva el resto de la memoria.

## Compilación y verificación visual

XeLaTeX → Biber → XeLaTeX → XeLaTeX en copia aislada `/tmp/build_tesis_4_5_4.9c2j8p/`. Resultado 223 páginas, 141 referencias; cero errores, citas y referencias cruzadas indefinidas, 5 Overfull y 69 Underfull (recuentos previos). Inspección de PDF 205–207 (impresas 204–206): tabla 4.6 previa íntegra, §4.5.4 y ecuaciones 4.11–4.12 legibles, nota al pie y referencias resueltas. El PDF vigente se conserva localmente fuera de Git. `capitulos/03_metodologia.tex` SHA-256 `23b6b3a5b07c46006e798167f025e129e4f9c5456f75280667f11004d1fef5d7`; PDF compilado `b5c2ff7ee8e573d995217c4d5e94ab1137b5ca4807df319aa97545cf5a470c67`; PDF anotado personal intacto `369287ee80d4225c4e076e602bc2cc91d54c073895ed1c4b952631696218d398`.

## Preservación y comprobaciones pendientes

Se preservan en `RESPALDO_WRF_CHIMERE/` los índices directos de Drive, la lista de selección de metadatos, el inventario y registro de comprobaciones del paquete ARGENCON de noviembre y los inventarios históricos del paquete WRF–CHIMERE. Se conservan originales, manifiestos y huellas. La documentación interpretativa permanece en la propuesta y dictamen 4.5.3, sin duplicación. No se descargaron archivos ni se ejecutaron experimentos.

Validación independiente de §4.5.4: pendiente; no se localizó un dictamen independiente específico. La comprobación editorial y de compilación no sustituye esa validación. Se mantiene la lista de comprobaciones de §5 de la propuesta: cabeceras, familias y tiempos físicos de salidas 2024; geometría WPS; índices nativos FIUNA y emplazamientos MADES; generador MODIS, colección y QA; implementaciones primarias de columnas y kernels TROPOMI, cobertura por pasada y criterios de evaluación históricos. Los pendientes ya resueltos mediante los respaldos no deben repetirse. La revisión personal permanece pendiente y no se inicia §4.5.5.
