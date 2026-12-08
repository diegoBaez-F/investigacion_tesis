# Verificación del producto intermedio propio

## Balance comprobado

| Resultado | Conteo |
|---|---:|
| CSV originales con huella y tamaño concordantes | 32 |
| Filas físicas registradas en A | 2.901.003 |
| Filas terminales vacías | 72 |
| Filas con contenido observacional cotejadas | 2.900.931 |
| Representantes temporalmente asignables en B | 2.897.064 |
| Copias asignables vinculadas a B desde A | 1.620 |
| Filas físicas temporalmente indeterminadas en C | 2.247 |
| Vectores representantes en C | 2.244 |
| Posiciones de D | 3.090.138 |
| Posiciones sin observación de D | 193.074 |
| Posiciones observadas de D con uno o más campos nulos | 271.272 |

El balance físico es 72 + 2.897.064 + 1.620 + 2.247 = 2.901.003. Las expectativas anteriores se cotejaron con los resultados computados y no hubo discrepancias de conteo. La consolidación de B vincula 1.432 excedentes de siete campos y 188 de cuatro campos. Las tres copias numéricas de M032 están dentro de las 2.247 filas físicas de C. Su vínculo reduce a 2.244 el número de vectores representantes de C y no altera el balance de B.

## Transformaciones y controles

- Se verificaron las 94 normalizaciones de PM₁₀ contra sus tokens originales, y los 534 registros compensados en los 23 bloques. Las anclas estacionales se comprobaron con los controles heredados de marcas e ID.
- Las cuatro rachas autorizadas aportan 33 filas asignadas por ambas anclas sin colisiones. Las otras 36 aportan 2.247 filas con UTC asignada nula y todas sus mediciones conservadas.
- B fue comprobado en orden de adquisición, antes de ordenar o reindexar. Dentro de cada archivo y entre archivos anuales de una estación, sus marcas son únicas, estrictamente crecientes y caen en la retícula. El conjunto de B ocupa 2.897.064 posiciones en D.
- El verificador volvió a leer los CSV a partir del registro de fuentes, cotejó las longitudes y desplazamientos de bytes de las 2.901.003 filas, y comparó los siete valores decimales de las 2.900.931 filas observacionales con los Parquet persistidos. Para las copias asignables recuperó los valores a través del representante. Para C comprobó cada fila directamente. B contiene 813.816 celdas de medición nulas.
- Los valores de las posiciones observadas de D son idénticos a los de B. En las posiciones vacías son nulos la clave de observación, la máscara y los siete campos. No se usaron agregación, interpolación ni imputación.

## Reproducibilidad

Se ejecutó dos veces el constructor con los mismos CSV e insumos archivados en el entorno env_asu. Los 65 archivos generados en ambos directorios, incluidos los Parquet, tablas y manifiesto, coincidieron por SHA-256. VERIFICACION.json conserva el resultado del verificador. SHA256SUMS_DATOS.txt permite cotejar la copia publicada en el almacenamiento científico local.

La unidad de presión se conserva en la escala numérica original y queda pendiente de conciliación documental antes de la caracterización física. No se adoptaron decisiones sobre validez metrológica ni se ajustaron las concentraciones.
