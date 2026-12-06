# EA4 — Predicción estadística e IA aplicada a la calidad del aire

## Contenido

- `INVESTIGACION_EA4.md`: informe principal. Incluye la auditoría de fuga de información y comparabilidad de Carlés 2023/2024, el corpus sudamericano, los antecedentes internacionales, la tabla comparativa, las contradicciones y la agenda.
- `REGISTRO_FUENTES_EA4.tsv`: registro de fuentes con referencia, identificador, versión, procedencia, ruta en `biblioteca_tesis`, páginas, SHA-256, estado y localizadores.

## Estado

- **Completado:** auditoría de Carlés 2023 (CLEI) y 2024 (AMARU); recuperación y lectura de 12 PDFs; archivo en `biblioteca_tesis/inteligencia_artificial/08_evaluacion_y_calidad_aire/`; verificación de hashes y ausencia de duplicados.
- **Pendiente / bloqueado:**
  - Recalde et al. (2026), *Data in Brief* (DOI 10.1016/j.dib.2026.112752): PDF no recuperado por bloqueo de ScienceDirect/Europe PMC. Metadata verificada; no se usó para cifras.
  - López-Restrepo et al. (2020), *Atmospheric Environment* (DOI 10.1016/j.atmosenv.2020.117507): PDF no recuperado; se reserva para EA5 por su componente de asimilación física.
  - Sasse et al. (2025), *Journal of Big Data* (DOI 10.1186/s40537-025-01193-8): descarga bloqueada; se optó por Milli (2026) como referencia metodológica sobre fuga/preprocesamiento.

## Límites

- No se modificó el manuscrito ni se hicieron commits.
- La integración física/CTM–ML no se desarrolla aquí; corresponde a EA5.
- No se repiten los marcos C1–C7 ni los antecedentes de EA1–EA3.

## Reproducibilidad

Todos los PDFs archivados se validaron con `pdfinfo`, se les calculó SHA-256 y se comprobó que no duplican los ejemplares previos de la biblioteca IA. Los textos se extrajeron con `pdftotext -layout` para la lectura y localización de tablas.
