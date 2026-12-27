# Respaldo prioritario verificado · 26 de diciembre de 2026

Desde cluster, la simulación de rclone confirmó las 562 rutas del lote prioritario y la consulta previa informó 2.893.014.405.066 bytes libres en Drive. La copia se ejecutó entre 16:32 y 16:44, hora de Asunción, en los destinos ya existentes de `gdrive_archivo:WRF_CHIMERE_ARCHIVO/`. Se transfirieron 54.344.938 bytes (51,83 MiB) en 562 archivos.

| Lote | Archivos por checksum en Drive | Diferencias |
|---|---:|---:|
| E10, proyecto | 312 | 0 |
| Septiembre de 2024, proyecto | 201 | 0 |
| Septiembre de 2024, evaluación corregida | 30 | 0 |
| Septiembre de 2024, originales MADES | 19 | 0 |

La comprobación `rclone check --one-way` se realizó con las listas exactas de los cuatro lotes, por tamaño y hash MD5 disponible en Google Drive. Se contrastaron las rutas de los informes `.check` con las listas de origen y con las rutas copiadas. Los lotes auxiliares 05 y 06, de 220 NetCDF, quedaron fuera de la ejecución. Se conservan los archivos y comprobaciones de la operación en este directorio.
