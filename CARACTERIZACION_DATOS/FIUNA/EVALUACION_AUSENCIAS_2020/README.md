# Evaluación de sensibilidad a las ausencias de 2020 (FIUNA)

Consolidación documental del experimento exploratorio ejecutado el 21 de diciembre de 2026 en Debian sobre 90.953 estaciones-hora completas de desarrollo (2019-01-01 a 2020-01-01 y 2020-01-16 a 2020-05-01 UTC) y las máscaras de cobertura de 2020 como metadatos, para fundamentar la decisión de cobertura de §4.3.5.

## Ubicación de los productos voluminosos fuera de Git

Los veintidós archivos Parquet contrafactuales por estación (`detalles/Estacion*_patron_50min.parquet` y `detalles/Estacion*_ausencias_2020.parquet`, 122 MB, correspondientes a 498.375 combinaciones del patrón periódico y 5.311.258 de todas las máscaras parciales de 2020) permanecen fuera de Git en Debian:

`/home/dbaez/pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_evaluacion_ausencias_2020/`

Sus sumas de verificación completas se preservan íntegras en [SHA256SUMS_PRODUCTO_EXTERNO.txt](SHA256SUMS_PRODUCTO_EXTERNO.txt).

## Contenido versionado en este expediente

- [INFORME.md](INFORME.md): diseño experimental, reserva de datos, definición de estratos intrahorarios, resultados principales y contraste de criterios de cobertura y extensión.
- [MANIFIESTO.json](MANIFIESTO.json): períodos de desarrollo, máscaras periódicas, versiones de software y huellas SHA-256 de los 22 Parquet de entrada (`fiuna_horario_exploratorio_v1/horario` y `fiuna_intermedio_propio_v1/D`).
- Generadores: [evaluar_ausencias_fiuna.py](evaluar_ausencias_fiuna.py) y [contraste_nivel_ausencias.py](contraste_nivel_ausencias.py).
- Tablas principales (18 archivos `.tsv`): inventario de máscaras (`inventario_mascaras_2020.tsv`, `periodicidad_JAS.tsv`, `pesos_mascaras.tsv`), regímenes (`regimenes_desarrollo.tsv`), sensibilidad del patrón periódico (`patron_50min_*.tsv`, `mayores_sobreestimaciones.tsv`, `mayores_subestimaciones.tsv`) y contraste anual de criterios (`ausencias_2020_*.tsv`, `sensibilidad_criterios.tsv`).
- Figuras (`figuras/`): `patron_y_error.png` y `error_por_estacion.png`.
- Integridad: [SHA256SUMS.txt](SHA256SUMS.txt) (verificable desde este expediente) y [SHA256SUMS_PRODUCTO_EXTERNO.txt](SHA256SUMS_PRODUCTO_EXTERNO.txt) (verificable desde la raíz externa de datos).

## Decisión preliminar asociada

La aceptación preliminar del criterio de seis observaciones por hora sin extensión temporal mínima obligatoria, preservando los indicadores de cobertura y procedencia, se registra en [METODOLOGIA/CONSOLIDACION_4_3_5_PRELIMINAR_COBERTURA.md](../../../METODOLOGIA/CONSOLIDACION_4_3_5_PRELIMINAR_COBERTURA.md).
