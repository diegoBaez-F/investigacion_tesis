# FIUNA — Estructura y cobertura temporal de los CSV crudos

Inspección de solo lectura de los 32 archivos de `data/raw/` del depósito de Recalde et al. (2026), DOI del artículo `10.1016/j.dib.2026.112752` y del depósito `10.17632/7zxs93dv42.1`. Se utilizaron las fechas y horas del CSV, sin asignar huso ni convertir a UTC. El inventario de insumos conserva ruta relativa, tamaño y SHA-256. El artículo documenta el intervalo nominal de adquisición de cinco minutos y la transmisión cada 30 minutos en §7.3. El CSV carece de un reloj de recepción.

## Qué se cuenta

- Las filas físicas incluyen 72 líneas finales vacías. Solo las parejas fecha–hora interpretables definen marcas temporales. Se cuentan por separado las filas fechadas y las marcas únicas de la estación y el año.
- La retícula toma las posiciones de cinco minutos desde la medianoche que estén comprendidas entre la primera y la última marca del archivo, con extremos incluidos cuando caen en la retícula. Cada mes usa la intersección con ese intervalo. La columna `posiciones_calendario` permite ver cuándo el mes está parcialmente comprendido. Por ejemplo, enero–marzo de 2019 y Estacion1 durante todo 2019 carecen de intervalo evaluable. Las marcas fuera de la retícula, si existen, se cuentan aparte.
- Ante una marca repetida, el exceso de filas es `n−1`. Si hay `d` vectores distintos en las siete columnas de medición y batería, se desglosa como `n−d` repeticiones de valores idénticos y `d−1` variantes adicionales. Se usa igualdad de los valores textuales exportados, sin editar ni elegir filas. La identidad de los diez campos, incluido el ID, se cuenta por separado.
- Una marca con registro puede carecer de un valor numérico finito de PM₂,₅. Para esa última cuenta basta que al menos una fila en la marca tenga un número finito. Esta comprobación sintáctica no certifica validez instrumental ni plausibilidad física.
- Un hueco de `k` marcas consecutivas ausentes dura `5k` minutos en esta definición. Dos marcas presentes separadas 25 minutos delimitan cuatro ausencias y un hueco de 20 minutos. Los períodos de coausencia de red contienen al menos dos estaciones ausentes en cada marca. El conjunto de estaciones puede cambiar dentro del período. Las comparaciones por pares usan solo el tramo entre marcas extremas común a ambas estaciones.
- Los saltos de 25 minutos se describen en dos órdenes. En cronología se usan marcas únicas para determinar las cuatro ausencias. En el orden físico se conservan todas las filas y se calcula la diferencia de ID de cada transición fechada. Ambos conteos pueden diferir cuando intervienen repeticiones o retrocesos.

## Resultados para discusión

| Año | Archivos | Filas fechadas | Marcas únicas | Marcas esperadas | Ausentes | Cobertura | Huecos |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2019 | 10 | 772.771 | 771.822 | 774.450 | 2.628 | 99,6607 % | 1.225 |
| 2020 | 11 | 972.253 | 969.543 | 1.159.488 | 189.945 | 83,6182 % | 47.557 |
| 2021 | 11 | 1.155.907 | 1.155.310 | 1.156.320 | 1.010 | 99,9127 % | 388 |

Las coberturas reunidas ponderan por marcas esperadas. Las 2.896.675 marcas únicas del inventario están en la retícula. Se observan 2.005 marcas repetidas, con 4.256 filas en exceso. De estas, 1.623 repiten un vector de valores y 2.633 agregan un vector distinto en su marca. Las 2.005 marcas incluyen 1.569 con valores uniformes y 436 con diferencias. Todas las repeticiones tienen ID distintos dentro de su marca. En Estacion11, el 27-04-2020 a las 02:15, aparecen 111 filas con 111 vectores distintos e ID consecutivos entre 110090 y 110200. La única marca con registro pero sin PM₂,₅ numérico finito es Estacion10, 05-11-2021 a las 21:55, con `N/A`.

**2020–2021.** En 2020 la cobertura conjunta fue de 59,97–59,98 % en julio–septiembre. En los mismos meses de 2021 fue de 99,91–99,95 %. Todas las estaciones tienen un intervalo anual completo en ambos años. En 2020 hubo 34.635 huecos de cuatro marcas, equivalentes a 138.540 ausencias, el 72,94 % de las ausencias de ese año. En 2019 y 2021 se observaron 177 y 56 huecos de ese tamaño. El hueco individual más largo fue de 44.095 minutos (30 días, 14 horas y 55 minutos), en Estacion10 en 2020. Las marcas presentes que lo delimitan son 2020-10-22 16:55 y 2020-11-22 07:55.

**Periodicidad y coincidencias.** En julio–septiembre de 2020 hubo 29.125 huecos de cuatro marcas. De los 29.092 pares de inicios consecutivos de esos huecos dentro de la misma estación y mes, 29.072 se separan exactamente 50 minutos. Las fases difieren entre estaciones. En el conjunto de 2020 aparecen 3.018 saltos cronológicos de 25 minutos con ambos extremos comunes a Estacion3, Estacion6, Estacion8 y Estacion9. En toda la red hubo al menos dos estaciones sin registro en 483 posiciones en 2019, 42.268 en 2020 y 90 en 2021. Como contraste por pares, Estacion3 y Estacion6 compartieron 13.286 posiciones ausentes en 2020, el 80,25 % de la unión de sus ausencias en el tramo común. La coincidencia y la periodicidad describen un patrón del depósito. La etapa que lo produjo queda indeterminada.

**Evidencia de ID.** En el orden físico, 34.579 de los 34.643 saltos de 25 minutos de 2020 tienen incremento de ID igual a uno. En 2019 son 177 de 177 y en 2021, 53 de 56. Los 72 retrocesos temporales tienen ID creciente, incluidos 42 de incremento unitario. Por ejemplo, en Estacion1 el 08-03-2020 la marca 04:55 con ID 21001 va seguida por 04:00 con ID 21002. Se repiten retrocesos de 55 minutos en las once estaciones en fechas puntuales. La continuidad del ID prueba continuidad de la numeración exportada en esos pasos. Sin documentación sobre cuándo se asignaba el ID y sobre los relojes de adquisición y recepción, esa continuidad por sí sola deja sin resolver qué ocurrió en las posiciones omitidas o por qué retrocedió una marca.

## Archivos

| Ruta | Contenido |
|---|---|
| `tablas/estacion_anio.tsv`, `tablas/cobertura_mensual.tsv` | Inventarios anual y mensual, denominadores y separación de cobertura de registro y de PM₂,₅ numérico. |
| `tablas/duplicados_por_marca.tsv` | Cada marca repetida, multiplicidades, variantes e ID. |
| `tablas/huecos.tsv`, `tablas/distribucion_huecos.tsv` | Episodios individuales y distribución exacta por año, estación y duración. |
| `tablas/coincidencia_pares.tsv`, `tablas/simultaneidad_mensual.tsv`, `tablas/periodos_simultaneos.tsv` | Intersecciones por pares, conteos por cantidad de estaciones expuestas y ausentes, y períodos de coausencia. |
| `tablas/transiciones_id.tsv`, `tablas/retrocesos.tsv` | Conteos por diferencia temporal e incremento de ID. Retrocesos con marcas, ID y números de línea. |
| `tablas/saltos25_cronologicos.tsv`, `tablas/saltos25_orden_archivo.tsv` | Coincidencia de los extremos de los saltos entre estaciones y transiciones originales de 25 minutos. |
| `tablas/resumen_saltos25_mensual.tsv`, `tablas/intervalos_entre_saltos25.tsv` | Frecuencias mensuales y separación de inicios consecutivos de huecos de cuatro marcas. |
| `tablas/fuentes_raw.tsv`, `reticula.npz` | Inventario verificable y matriz de estados usada por las figuras. La matriz conserva códigos, origen y resolución. |
| `figuras/` | Cobertura mensual, cronología diaria y detalle de cinco minutos, y distribución de los huecos. |

## Reproducción

Se ejecutó con Python 3.11.14, NumPy 2.4.1 y Matplotlib 3.10.8 del entorno existente `env_asu` del clúster. Desde este directorio, indicar como entrada la carpeta `data/raw` que contiene `Datos 2019`, `Datos 2020` y `Datos 2021`, y dar una carpeta de salida separada.

```bash
python -B analizar_cobertura.py /ruta/a/data/raw /ruta/a/salida
python -B verificar_cobertura.py /ruta/a/salida
python -B graficar_cobertura.py /ruta/a/salida
```

La matriz `reticula.npz` ordena las filas por estación 1–11 y las columnas por retícula de cinco minutos. Los estados son −1 fuera del intervalo, 0 ausente, 1 con filas pero sin PM₂,₅ numérico finito y 2 con al menos un PM₂,₅ numérico finito. Los cuadros mensuales y diarios resumen el inventario temporal. No se editaron ni remuestrearon las mediciones.
