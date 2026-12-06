# EA4 — Predicción estadística e IA aplicada a la calidad del aire

## Contenido

- `INVESTIGACION_EA4.md`: informe principal. Incluye la auditoría de admisibilidad, protocolo y documentación de Carlés 2023/2024, el corpus sudamericano, los antecedentes internacionales, la tabla comparativa, las contradicciones y la agenda.
- `CORRECCIONES_EA4.md`: registro de las correcciones de interpretación aplicadas en esta versión, con la clasificación error/riesgo/deficiencia y la base C1–C7.
- `REGISTRO_FUENTES_EA4.tsv`: registro de fuentes con referencia, identificador, versión, procedencia, ruta en `biblioteca_tesis`, páginas, SHA-256, estado y localizadores.

## Estado

- **Completado:** auditoría de Carlés 2023 (CLEI) y 2024 (AMARU); recuperación y lectura de 12 PDFs nuevos; archivo en `biblioteca_tesis/inteligencia_artificial/08_evaluacion_y_calidad_aire/`; verificación de hashes y ausencia de duplicados; corrección de la interpretación científica y del registro EA4-03.
- **Fuente paraguaya reutilizada:** Recalde et al. (2026), *Data in Brief* 66:112752, ya disponible en `biblioteca_tesis/medicion_atmosferica/Recalde2026.pdf` (16 pp.; SHA-256 `37eaca842f37d6d3d0e48fbbeaf4366df2ec89ffc48d6868223fbc8778b43678`), estudiada en EA1–EA2. Se usa para disponibilidad y limitaciones de datos, no para métricas de modelo.
- **Pendiente / bloqueado:**
  - López-Restrepo et al. (2020), *Atmospheric Environment* (DOI 10.1016/j.atmosenv.2020.117507): PDF no recuperado; se reserva para EA5 por su componente de asimilación física.
  - Sasse et al. (2025), *Journal of Big Data* (DOI 10.1186/s40537-025-01193-8): descarga bloqueada; se optó por Milli (2026) como referencia metodológica sobre fuga/preprocesamiento.

## Límites

- No se modificó el manuscrito ni se hicieron commits.
- La integración física/CTM–ML no se desarrolla aquí; corresponde a EA5.
- No se repiten los marcos C1–C7 ni los antecedentes de EA1–EA3; se usan como criterios de lectura.
- Las afirmaciones sobre vacíos de literatura se limitan al corpus recuperado.

## Reproducibilidad

Los 12 PDFs nuevos se validaron con `pdfinfo`, se les calculó SHA-256 y se comprobó que no duplican los 77 ejemplares previos de la biblioteca IA. El ejemplar de Recalde se verificó por separado. Los textos se extrajeron con `pdftotext -layout` para la lectura y localización de tablas.
