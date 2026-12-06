# MADES — Inventario histórico local de Parquet y cobertura 2019–2021

**Parquet.** Los archivos persistentes están en `/home/dbaez/tesis/data/mades/raw/`, con subdirectorios numéricos 1–10. En `pm25_ml_experiment/01_data_raw/mades/`, `source_raw` es un enlace a ese árbol. El otro conjunto crudo está en `pm25_ml_experiment/01_data_raw/mades/pm10/`, con seis Parquet separados de diciembre de 2024. El inventario leyó las fechas internas de **194** Parquet del árbol histórico, **6** de la adquisición adicional de PM₁₀ y **6** derivados identificados en `03_data_curated` o `04_features`. Los **206** archivos suman **cero filas fechadas en 2019, 2020 o 2021**, tanto en PM₂,₅ como en PM₁₀. En el árbol histórico hay 23 archivos con PM₂,₅. La serie regular más antigua comienza en Costanera, carpeta `2/pm25_2023.parquet`, el **23/11/2023 a las 19:00, −03:00**. La carpeta 2 contiene además una fila aislada fechada el 31/12/2004 en `pm25_2004.parquet`. Su procedencia puntual queda abierta y es ajena al intervalo buscado.

Los [notebooks de adquisición y análisis](/home/dbaez/tesis/projects/anteproyecto) son `20_mades.ipynb`, `21_mades2.ipynb` y `22_mades_download.ipynb`. Este último conserva el flujo desde el servicio oficial `calidadaire.mades.gov.py` hacia el árbol Parquet. El experimento tabuló el inventario previo en [source_inspection/mades](/home/dbaez/pm25_ml_experiment/00_docs/tables/source_inspection/mades) y conserva [scripts de adquisición e inspección](/home/dbaez/pm25_ml_experiment/09_scripts/acquisition) y [registros de descarga](/home/dbaez/pm25_ml_experiment/02_logs/mades). Se localizaron las representaciones archivadas del catálogo y del portal. No se ejecutaron sus descargas.

## Estaciones e instrumentos documentados

| Identificador en catálogo API guardado | Ubicación y tipo consignado |
|---|---|
| 1 | Referencia Parque Guasú, Asunción. Tipo Thermo Fisher y mismo nombre en la ficha web guardada. |
| 2 y 3 | Costanera de Asunción y Villa Elisa. Tipo Oizom. |
| 8, 9 y 10 | Asunción, sector de Parque Guasu. Tipo Kunak. El 10 lleva el nombre del parque y los tres tienen coordenadas próximas. |
| 4, 5, 6 y 7 | Subdirectorios históricos con datos de la API. Los identificadores no figuran en la copia local del catálogo consultado. |

Los CSV de exportación de 2024 nombran además Oizom en Costanera, UNA y Villa Elisa. El [informe MADES–PNUMA](/home/dbaez/biblioteca_tesis/medicion_atmosferica/MADES_PNUMA2023_InformeFinalSNAP.docx), final del §3.1 y §§3.2–3.4, documenta que la estación de referencia del Parque Guasu fue instalada en **marzo de 2021**, junto a la avenida Madame Lynch, y mide ambas fracciones. El informe, la [ficha web guardada](/home/dbaez/pm25_ml_experiment/01_data_raw/stations_metadata/mades_web/station_pages/station_1_estacion-de-referencia-parque-guasu.html) y el [JSON del catálogo](/home/dbaez/pm25_ml_experiment/01_data_raw/stations_metadata/mades_api/mades_stations.json) no fijan un modelo, método, número de serie o historial metrológico de los analizadores de PM que permita atribuirlos específicamente al libro legado de 2021.

## Archivo legado separado

Se localizó `mades.zip` en la papelera local. Su registro indica que estuvo en `/home/dbaez/tesis/data/mades/raw/mades.zip`. Los nueve miembros coinciden por SHA-256 con los archivos ya extraídos. Incluye los tres `* completo.xls`, exportaciones de 2024 de Parque Guasu y Oizom, y meteorología de 2024. El ZIP no incluye Parquet. La hoja de 2021 identifica el canal como **MADES_PARAGUAY**, sin código de estación ni huso. El archivo nombrado `PArque guasu 2024 (2).xlsx` comparte los encabezados `MADES_PARAGUAY` y la misma estructura de ocho columnas. Junto con el informe institucional, esto respalda la asociación con Parque Guasu, que queda provisional para 2021.

El libro antiguo de 2021 contiene **8.760 posiciones horarias**, únicas y regularmente espaciadas. Hay **7.182 celdas numéricas de PM₂,₅ y 7.201 de PM₁₀** en 304 fechas. En enero están vacías. En febrero se observan solo cuatro marcas simultáneamente en cero (05/02, 05:00–08:00). Su significado queda sin establecer, especialmente por quedar antes de la instalación declarada. Los primeros positivos en PM₁₀ y PM₂,₅ se fechan el 01/03 a las 11:00 y 18:00, respectivamente. El último valor de ambas fracciones figura el 31/12 a las 23:00. Los conteos de marzo a diciembre por mes, como PM₂,₅/PM₁₀, son **698/717, 720/720, 743/743, 720/720, 634/634, 743/743, 718/718, 740/740, 718/718 y 744/744**. Se contabilizaron por separado **134 negativos de PM₂,₅ y 28 de PM₁₀**. La presencia numérica se distingue de la validez metrológica. No se localizaron mediciones MADES de 2019–2020 en los conjuntos auditados.

## Fechas comunes con FIUNA

El cruce se realizó por fecha escrita en cada fuente, sin sincronizar relojes ni resolver si la marca horaria corresponde al inicio o al fin del intervalo. El XLS tiene **304 fechas comunes con cada una de las once estaciones FIUNA** en 2021, al exigir que MADES tenga ambas fracciones numéricas en al menos una hora y que FIUNA tenga registros en la fecha. Al exigir un par estrictamente positivo de MADES, quedan **303 fechas**.

Las transiciones de **Estacion4 del 20/04/2020**, **Estacion2 del 25/06/2020** y el episodio de **Estacion2 del 23/01/2021** carecen de PM disponible en el legado en el día ancla y sus ±7 días. Sí hay **24 pares horarios numéricos en cada día ancla** de Estacion2 (13/03 y 06/06/2021), Estacion6 (27/03/2021), Estacion3 (13/09/2021) y Estacion11 (25/08, 01/10 y 17/12/2021). Las siete fechas previas y las siete posteriores también tienen pares. Su cantidad varía de 155 a 168 por tramo. Se entregan también ventanas de ±14 días y conteos de pares no negativos. Es un solapamiento para contraste temporal descriptivo entre emplazamientos y frecuencias distintas. La identidad instrumental legada y la alineación horaria siguen abiertas.

## Reproducibilidad

El inventario por archivo y su fecha efectiva está en `tablas/inventario_parquet.tsv`. Los conteos por estación y mes para Parquet están en `tablas/parquet_pm_por_estacion_mes.tsv`. Los otros TSV contienen el manifiesto del ZIP, los libros, los conteos mensuales del XLS, los días comunes y las ventanas de transición. La inspección usó Python del entorno existente `env_asu`, con PyArrow, pandas, NumPy y xlrd. Solo se escribieron estos resultados derivados.

```bash
python -B auditar_mades.py \
  /home/dbaez/tesis/data/mades/raw \
  /home/dbaez/pm25_ml_experiment \
  /home/dbaez/.local/share/Trash/files/mades.zip \
  /home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/FIUNA/CODEX/TRANSICIONES_GRANULOMETRICAS_RAW \
  /ruta/a/salida
```
