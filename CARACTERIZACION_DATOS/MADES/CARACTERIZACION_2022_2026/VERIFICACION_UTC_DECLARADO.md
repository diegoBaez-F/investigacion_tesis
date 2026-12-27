# Verificación de integridad y cobertura

La regeneración partió del estado e02a1cb. No se ejecutaron los bloques históricos WRF ni CHIMERE–FIUNA. Los productos reducidos que alimentan los paneles de 2019–2020 se conservaron. Los manifiestos del repositorio de investigación permiten comprobar los productos de la nueva revisión. El archivo local version_anterior conserva la versión previa.

| Cotejo | Resultado |
|---|---|
| Claves del producto API | 1.694.469 filas con marca UTC, alineadas a hora y sin duplicados por estación, variable e instante. |
| Conciliación de entradas | Por estación y canal, las filas válidas se reparten entre marcas únicas del agregado subhorario, réplicas coherentes descartadas, filas conflictivas excluidas y copias históricas de los pares cotejados de PM₁₀ excluidas del agregado. |
| Soporte | Cada agregado supera el mínimo de lecturas de la tabla 05. Las sumas de la cobertura anual y de la cobertura mensual de PM₂,₅ reproducen el panel. Ninguna cobertura porcentual excede el 100 %. |
| Discrepancia relativa PM₁₀ | 108 pares de valor coincidente y tres horas de diferencia. Ambas marcas y valores quedan trazados. Se comprobaron exactamente 108 lecturas controladas que aportan a nueve horas. Las nueve horas que contenían solo la segunda copia histórica quedaron ausentes. Las restantes filas son idénticas al panel previo a esta regla. |
| Cotejo puntual de tiempo | Se recuperaron en el panel las horas que contienen las observaciones de Costanera a las 22:00 UTC del 12 de septiembre de 2024 y 02:00 UTC del 22 de diciembre de 2024, además de Kunak a las 06:00 UTC y Costanera a las 03:00 UTC del 1 de enero de 2026. |
| PM₂,₅ de septiembre | 2.352 observaciones archivadas enlazadas por valor con sus nuevos agregados, 2.346 pares recalculados sobre las horas con CHIMERE disponible. La columna simulada coincide con la archivada en todos los nuevos pares. |
| Viento de septiembre | 2.616 pares WRF–MADES en seis estaciones. La reconstrucción observada reproduce los valores de la serie de procedencia en el soporte común al comparar las marcas con el desfase de una hora diagnosticado. Los nuevos emparejamientos se hicieron directamente en UTC. |
| Aislamiento | Tablas XLS 01–04 idénticas a las previas. Tablas WRF–CHIMERE 01, 03, 04, 06 y 07 idénticas, así como el bloque no MADES de la tabla meteorológica 02. |

El cotejo de las marcas evalúa integridad de procesamiento y no pretende certificar los relojes instrumentales.
