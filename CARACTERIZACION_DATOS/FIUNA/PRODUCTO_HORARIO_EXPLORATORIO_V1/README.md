# Producto horario exploratorio FIUNA v1 (2019–2021)

Consolidación documental del producto horario exploratorio construido y verificado en Debian el 21 de diciembre de 2026 a partir de `fiuna_intermedio_propio_v1`, para fundamentar la discusión de §4.3.5.

## Ubicación de los productos voluminosos fuera de Git

Los once archivos Parquet horarios (`horario/Estacion1.parquet`–`Estacion11.parquet`, 44 MB, 289.377 estaciones-hora incluidas las 33 de `cola_utc_2022`) y las once copias individuales mensuales redundantes (`tablas/Estacion*_mensual.tsv`, 1,1 MB, contenidas íntegramente en `tablas/cobertura_y_niveles_mensuales.tsv`) permanecen fuera de Git en Debian:

`/home/dbaez/pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_horario_exploratorio_v1/`

Sus sumas de verificación completas se preservan íntegras en [SHA256SUMS_PRODUCTO_EXTERNO.txt](SHA256SUMS_PRODUCTO_EXTERNO.txt).

## Contenido versionado en este expediente

- [INFORME.md](INFORME.md): informe técnico completo de construcción, esquema, sensibilidad de cobertura y continuidad con los expedientes históricos.
- [MANIFIESTO.json](MANIFIESTO.json): manifiesto de insumos, versiones de software y verificación independiente contra `fiuna_intermedio_propio_v1/D`.
- Generadores y verificación: [construir_fiuna_horario.py](construir_fiuna_horario.py), [finalizar_fiuna_horario.py](finalizar_fiuna_horario.py) y [documentar_fiuna_horario.py](documentar_fiuna_horario.py).
- Tablas principales (`tablas/`): `balance_estaciones.tsv`, `red_anual.tsv`, `cobertura_y_niveles_anuales.tsv`, `cobertura_y_niveles_mensuales.tsv`, `calidad_mensual_por_variable.tsv` y `calidad_y_procedencia_mensual.tsv`.
- Figuras (`figuras/`): `RED_COBERTURA_PM25.png` y las once series longitudinales `Estacion1.png`–`Estacion11.png`.
- Integridad: [SHA256SUMS.txt](SHA256SUMS.txt) (verificable desde este expediente) y [SHA256SUMS_PRODUCTO_EXTERNO.txt](SHA256SUMS_PRODUCTO_EXTERNO.txt) (verificable desde la raíz externa de datos).

## Decisión preliminar asociada

La aceptación preliminar del criterio de cobertura de seis observaciones válidas por hora, sin extensión temporal mínima obligatoria y preservando todos los indicadores de cobertura y procedencia, se registra en [METODOLOGIA/CONSOLIDACION_4_3_5_PRELIMINAR_COBERTURA.md](../../../METODOLOGIA/CONSOLIDACION_4_3_5_PRELIMINAR_COBERTURA.md). No se aplican exclusiones físicas, interpolaciones ni particiones experimentales en este expediente.
