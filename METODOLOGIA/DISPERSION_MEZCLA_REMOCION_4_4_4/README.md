# Dispersión, mezcla vertical y remoción · §4.4.4

Expediente de ejecución científica del 25 de diciembre de 2026, posterior a la aprobación preliminar de la [propuesta](../PROPUESTA_4_4_4_DISPERSION_MEZCLA_REMOCION.md). El [informe](INFORME.md) consigna resultados, supuestos, decisiones de ejecución y límites. Los localizadores bibliográficos de la propuesta conservan su función de respaldo para una futura incorporación al manuscrito.

## Reproducción

Los scripts se ejecutaron con Python 3.11 y las bibliotecas NumPy, pandas, PyArrow, netCDF4 y Matplotlib del entorno chimere-analysis. Usar un directorio separado para los intermedios. Los datos de entrada se leen en su ubicación existente.

1. Ejecutar el siguiente comando en cluster con E08 E09 E10, y en compute-0-0 con E01 E02 E03 E04 E05 E06 E07. Ejecutar E09 una segunda vez en compute-0-0 con --solo-quimica, porque sus salidas CHIMERE se conservan en ese nodo. Colocar ventanas.csv y estaciones_fiuna.tsv junto al extractor en ambos nodos. Los CSV fijan las fechas canónicas y coordenadas archivadas. Las filas E11–E15 son contexto documental.

       python -B extraer_modelos.py /opt/apps/chimere/projects/paraguay_fire_2024 /tmp/dispersion-salida E08 E09 E10

2. Reunir los TSV intermedios de ambos nodos en una misma carpeta, sin mezclar copias de un mismo episodio. Desde el expediente, ejecutar:

       python -B analizar.py /tmp/dispersion-salida resultados
       python -B verificar.py

Las opciones de analizar.py documentan las rutas configurables. Las rutas de procedencia corresponden a los archivos de los nodos donde fueron leídos. Los intermedios contienen columnas horarias y perfiles simulados. Git contiene resúmenes, fichas breves, figuras y programas. Las huellas de artefactos se comprueban también con sha256sum -c SHA256SUMS.txt.

## Organización de resultados

| Prefijo | Contenido |
|---|---|
| 00 | Huellas completas de archivos compactos y huellas de extracciones de ERA5 y FIUNA D de desarrollo. Para los NetCDF grandes se registra archivo, tamaño, cobertura y huella de la extracción, según el alcance de cada guion. |
| 01–02 | Cobertura observacional, ciclos y viento DINAC, y HR concurrente con las tres fracciones FIUNA. |
| 03–04 | BLH de ERA5, contrastes de viento y BLH con PM₂,₅, y giros definidos con DINAC. |
| 05–07 | Inventario WRF–CHIMERE, pares por variable y ventana, perfiles, lluvia simulada y fichas E03/E05. |
| 08 | Metadatos, signos, presencia por especie y bin, y coocurrencia de deposición y precipitación simuladas. |

Las cinco figuras PDF son productos científicos candidatos. El expediente queda sujeto a revisión del investigador y validación científica independiente.

La sensibilidad de localización se genera mediante sensibilidad_ubicacion.py, con el proyecto CHIMERE, el CSV archivado de 86218, el directorio de resultados y la lista de episodios. Ejecutar E08 en cluster y E03 E05 juntos en compute-0-0. Los dos archivos de salida pueden reunirse con los demás resultados.

Versiones de ejecución comprobadas en cluster: Python 3.11.16, NumPy 2.4.6, pandas 3.0.5, PyArrow 25.0.0, netCDF4 1.7.4 y Matplotlib 3.11.1.
