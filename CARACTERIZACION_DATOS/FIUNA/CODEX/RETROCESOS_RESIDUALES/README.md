# Retrocesos temporales pendientes de FIUNA

**Los 39 retrocesos de la reconstrucción candidata pertenecen a acontecimientos ya caracterizados. Tras aplicar las decisiones aceptadas en memoria quedan cero enlaces con diferencia temporal negativa.**

| Procedencia del retroceso | Casos | Operación que elimina el enlace negativo |
|---|---:|---|
| Bloques de `DUPLICADOS_IDENTICOS` | 35 | Consolidación por marca y coincidencia numérica completa de los siete campos |
| Estacion11, E052 | 1 | Restar una hora a las seis marcas del bloque compensatorio, con el ancla estacional conservada |
| Estacion11, E090, E119 y E120 | 3 | Consolidación por marca, con PM₁, PM₂,₅, PM₁₀ y batería iguales y los mismos tres campos meteorológicos ausentes |
| Sin vínculo archivado | **0** | |

Los 35 retrocesos de la primera fila de la tabla coinciden exactamente con el paso de la última fila del primer bloque a la primera fila de la segunda aparición. Los cuatro de Estacion11 coinciden con los pares físicos consignados en `DUPLICADOS_RESIDUALES/RETROCESOS_VINCULADOS.tsv`. Ningún retroceso original se atribuyó a las 40 rachas por sí solas.

El [balance por estación y año](BALANCE.tsv) sigue la secuencia **39 → 38 → 3 → 0** al incorporar E052, consolidar las coincidencias completas y consolidar las coincidencias parciales, respectivamente. La vista de cálculo conserva la primera aparición de cada marca y vector numérico repetido con ID distintos. La concordancia parcial exige el mismo patrón de campos ausentes, igualdad de todos los campos disponibles y al menos una medición numérica. Se consolidaron 1.432 excedentes completos y 191 parciales. Estos últimos incluyen los tres pares de M032 previamente documentados, que no generan un retroceso propio. Se aplicaron también las 94 normalizaciones de PM₁₀.

La [tabla de los 39 enlaces originales](RETROCESOS_39.tsv) conserva estaciones, filas, ID, marcas de reloj y candidatas, diferencias consecutivas, referencias al expediente correspondiente y filas representantes. El [registro de enlaces remanentes](ENLACES_REMANENTES.tsv) contiene únicamente el encabezado. Al no haber casos nuevos, no se generaron figuras ni se extrajeron nuevas vecindades.

Para reproducir el cotejo desde este directorio, ejecutar `python estudiar_retrocesos.py --salida /tmp/fiuna_retrocesos` con el entorno de los análisis anteriores. El script comprueba las 32 huellas de los CSV y coteja los recuentos de origen por estación y año con `integridad_insumos.tsv`. Las operaciones se realizaron sobre vistas en memoria.
