# Incorporación editorial de §4.2.2 — MADES

23 de diciembre de 2026. El investigador autoriza incorporar la redacción propuesta con una tabla compacta de identificación de emplazamientos y familias instrumentales. La validación científica independiente permanece pendiente.

## Evidencia preservada y comprobación histórica

La propuesta original [PROPUESTA_4_2_2_MADES.md](PROPUESTA_4_2_2_MADES.md) se preserva íntegramente, SHA-256 `155cd30acc7b4973ec9ff292e79a0fee08b0f186783796c01ea059452c4191e6`. Conserva los fundamentos, localizadores, tablas de trabajo, reservas de procedencia y cobertura, y decisiones pendientes. El expediente de caracterización de MADES se versionó previamente en `87efea5`.

Se contrastaron las identificaciones mediante `ADQUISICION_DATOS/MADES/CODEX/RECONOCIMIENTO_API/tablas/comparacion_estaciones.tsv`, `estaciones_notebook.tsv`, `instrumentos_documentados.tsv` y el archivo `05_work/climategraph/mades_stations_1_7.csv` del proyecto atmosférico en cluster. La exportación histórica `OIZOM - UNA - Promedio 24 horas - 2024.csv` (encabezado y nombre del archivo) respalda la familia Oizom de Campus UNA (ID 4), ausente del catálogo de diciembre de 2026. Los ID 5–7 se vinculan por las denominaciones históricas de Itaipú y las fichas actuales, que identifican su familia Oizom. La posición representativa usada en la evaluación sigue documentada en §4.5. Los ID 8 y 9 conservan el código de dispositivo y cambian de nombre y coordenadas respecto del catálogo archivado, donde las coordenadas estaban próximas a Parque Guasú; no se conoce la fecha exacta de traslado. La tabla identifica los emplazamientos documentados por el catálogo de diciembre de 2026 y la estación histórica ID 4, sin atribuir simultaneidad operativa durante toda la serie.

## Decisiones de incorporación

- Incorporación de §4.2.2 con la etiqueta `sec:observaciones_mades`, retirada del ajuste temporal del contador y nueva tabla `tab:estaciones_mades` de tres columnas y diez filas. Se preserva la figura de estaciones de la evaluación de septiembre de 2024 en §4.5.
- La redacción de la propuesta se conserva con ajustes editoriales localizados: se precisa diciembre de 2025 como inicio de las series API locales de referencia y Kunak; se omite la conversión de viento de km/h a m/s y se mantienen en §4.5 los operadores y procedimientos de comparación. El manuscrito recoge la identificación provisional de los libros y el carácter de las cadencias observadas.
- Se incorporan `madespnuma2023`, `madesportal2026` y `madesapi2026` en la bibliografía utilizando los metadatos de portada del informe de mayo de 2023 y el registro de consulta de portal y servicio del 6 de diciembre. Se reutiliza `baezrincon2026argencon`. Se conservan las entradas y citas preexistentes; la nueva primera cita del trabajo ARGENCON y la incorporación de las tres fuentes alteran la numeración automática posterior.
- Se mantienen pendientes las precisiones instrumentales, metrológicas, de relojes y procedencia histórica contempladas en la propuesta y la validación independiente específica.

La adquisición MADES P1 no se consultó ni intervino. No se inicia otra subsección. No se modifican las tablas de datos, caracterizaciones ni archivos originales.

## Verificación de composición

Compilación XeLaTeX + Biber con `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex` satisfactoria, 231 páginas, 143 entradas bibliográficas, cero citas o referencias indefinidas. Se conservaron las fuentes preexistentes y se añadieron tres claves; las citas textuales previamente presentes siguen intactas y resueltas. Se verificaron las páginas PDF 188–193 (impresas 187–192), en particular §4.2.2 en las impresas 189–191 y la tabla 4.2 en la impresa 190. Se corrigió el desbordamiento vertical detectado en la página de la Tabla 4.1 de FIUNA modificando exclusivamente su opción de colocación de `[!t]` a `[tp]`; la tabla ocupa ahora una página propia, con pie de página legible y contenido íntegro. Se conservan cinco avisos Overfull hbox, 69 Underfull y el aviso preexistente de xdvipdfmx; no hay desbordamiento vertical en la versión final.

Huellas SHA-256 de los productos finales:
- `capitulos/03_metodologia.tex`: `b2aa7fdfc861e853e2762948ed6e41fb20f3f8b299b4932a3ceb48ac1f0def54`.
- `bibliografia/referencias.bib`: `959cd34207b603d87f1214d6d88e069a80acbb33ef90290d06ce1ddab0f01dc7`.
- `main.pdf`: `fec7bb2ab8a8726ebb35ec358caee9678fcac56790221c341ba1fb8f714950bb`.

Validación independiente específica y revisión personal del PDF generado: pendientes.
