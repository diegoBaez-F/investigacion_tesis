# Evidencias seleccionadas del cierre U03

Estos archivos documentan las comprobaciones posteriores realizadas para la [consolidación](../CONSOLIDACION_U03.md). Las publicaciones completas, los modelos, las tablas de datos y el código de aplicación completo se conservan en sus fuentes. Las imágenes son recortes con encabezados y sin modificación de los valores impresos.

| Evidencia | Procedencia y localizador |
| --- | --- |
| `clei_diseno.png` | Ejemplar CLEI de la biblioteca, Figura 2, PDF 3, y Figura 4, PDF 5. Render de Poppler ajustado a 1550 px en el lado mayor y recortes sin remuestreo adicional. |
| `clei_configuraciones.png` | Mismo ejemplar y procedimiento, Tablas III–IV (PDF 6) y VI (PDF 8). |
| `amaru_metricas.png` | PDF institucional recuperado por Antigravity, render de Poppler a 1900 px en el lado mayor. Recortes de la introducción, tabla 2 y figura 3 de la única página. |
| `FRAGMENTOS_RESPIRA.txt` | Líneas seleccionadas de los archivos públicos de `data_retriever`, con número, revisión y SHA-1 del objeto Git completo. Se eliminan espacios finales en la presentación. Los fragmentos proceden de copias de Antigravity verificadas con los árboles Git y de archivos adicionales de GitHub Raw sujetos al mismo cotejo. |

Para reproducir el cotejo de los pósteres se usa `pdftotext -layout` y `pdftoppm -scale-to 1900 -png` en ambos binarios y `cmp` sobre cada par de salidas. Para recuperar los archivos completos de Respira, usar el commit y la ruta que constan en cada bloque del archivo de fragmentos. El SHA-1 de Git se calcula sobre `blob <tamaño>\0` seguido de los bytes originales. [Huellas SHA-256 de las evidencias](SHA256SUMS.txt).
