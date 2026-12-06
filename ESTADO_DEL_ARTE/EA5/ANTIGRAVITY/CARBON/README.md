# EA5 — Integración de modelos atmosféricos e inteligencia artificial (`ANTIGRAVITY/CARBON`)

Investigación bibliográfica independiente correspondiente al bloque **EA5** del estado del arte de la memoria (*Maestría en Ciencias de la Inteligencia Artificial — FIUNA*).

## Archivos principales

- `INVESTIGACION_EA5.md` — Síntesis científica crítica estructurada en seis secciones: (1) encuadre respecto de `EA1–EA4`, correspondencia exacta con las Secciones `2.1–2.6` (`B1–B7` y `C1–C7`) y avances experimentales propios sin presuponer la arquitectura final de integración; (2) marco epistemológico que separa mejora predictiva, corrección estadística de sesgo, consistencia física y atribución mecanística, así como resultados demostrados, interpretaciones compatibles e hipótesis pendientes; (3) evidencia empírica verificada en los cinco ejes temáticos; (4) antecedentes sudamericanos y condiciones de transferibilidad a Asunción y la cuenca del Plata; (5) síntesis transversal de ocho modos de fallo y resultados negativos; y (6) matriz de correspondencia verificada con el manuscrito y balance epistémico para el diseño experimental.
- `CORRECCIONES_EA5.md` — Registro detallado de la revisión correctiva focalizada (verificación contra `capitulos/02_marco_teorico.aux` y `02_integracion_validacion.tex`, alcance del ejemplo $b^2 < 1/2$, separación entre contracción de varianza $L^2$, función de pérdida y extremos, matices de sesgo/conservación/estabilidad/atribución, no comparabilidad directa `PM10` vs `PM2,5` en `Díaz-Robles et al., 2026` y métricas exactas de cómputo en `Aurora`).
- `REGISTRO_FUENTES_EA5.tsv` — Registro trazable de las 35 fuentes examinadas (`EA5-01` a `EA5-35`), distinguiendo explícitamente:
  - **20 PDF primarios de acceso abierto** recuperados e incorporados en `/home/dbaez/biblioteca_tesis/` (`EA5-01` a `EA5-20`), verificados mediante encabezado `%PDF-`, conteo de páginas, tamaño en bytes y suma `SHA-256`.
  - **12 PDF preexistentes en `/home/dbaez/biblioteca_tesis/`** (`EA5-21` a `EA5-32`), reutilizados directamente sin duplicar archivos.
  - **3 referencias complementarias de acceso editorial restringido** (`EA5-33` a `EA5-35`), registradas con transparencia como verificadas por metadatos/resumen y evaluaciones independientes sin PDF propio.
- `MATRIZ_EVIDENCIA_EA5.tsv` — Matriz comparativa estructurada de 28 estudios clave con región, soporte espacial/temporal, régimen (pronóstico ex ante frente a análisis/diagnóstico), modelo físico, componente de IA o asimilación, protocolo de validación, métricas cuantitativas verificadas, clasificación epistemológica del logro, resultados negativos/límites y vínculo con `B1–B7` y `C1–C7`.

## Reproducibilidad y materiales de trabajo

- `scripts/01_inventario_y_consulta_api.py` — Inventario `SHA-256` de `/home/dbaez/biblioteca_tesis/` (`155` archivos iniciales) y consultas estructuradas a `OpenAlex`.
- `scripts/02_recuperar_y_extraer_ea5.py`, `scripts/02b_complemento_oa.py` y `scripts/02c_descargar_4_joyas.py` — Consulta complementaria (`Crossref`/`OpenAlex`), descarga de PDF abiertos con control antiduplicado por `SHA-256` y extracción de texto paginado mediante `pdftotext -layout`.
- `scripts/03_extraer_pasajes_clave.py` y `scripts/04_tablas_exactas.py` — Indexación página por página y verificación literal de tablas, métricas y localizadores.
- `scripts/05_generar_registro_y_matriz.py` — Verificación automática de ausencia de duplicados `SHA-256` en toda la biblioteca (`175` archivos totales, `0` duplicados) y generación de `REGISTRO_FUENTES_EA5.tsv` y `MATRIZ_EVIDENCIA_EA5.tsv`.
- `trabajo/` — Inventarios intermedios, consultas JSON y textos extraídos para trazabilidad local.

## Controles de alcance cumplidos

- `/home/dbaez/tesis_maestria` mantenido estrictamente intacto y sin modificaciones.
- Sin duplicados en `/home/dbaez/biblioteca_tesis/` (comprobado por `SHA-256`).
- Sin ejecución de `git commit` ni `git push`.
