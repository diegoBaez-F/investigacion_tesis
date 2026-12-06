# De los CSV originales al producto intermedio de FIUNA

El cotejo abarca los 32 CSV del depósito publicado, la única celda de código de `DataIntegrity.ipynb`, su salida guardada y los cuatro CSV intermedios. Se consultó el ejemplar local del artículo de Recalde et al. (2026), *Data in Brief* 66, 112752, DOI 10.1016/j.dib.2026.112752. El alcance termina en `processed_data.csv`.

## Artículo, código y archivos

La Tabla 1 (p. impresa/PDF 5) describe los campos crudos. El §7.3 (p. impresa/PDF 8) distingue el muestreo nominal cada cinco minutos del almacenamiento y la transmisión por lotes. El §7.4, paso 1 (p. impresa/PDF 9), declara lectura flexible, eliminación de duplicados, identificación de huecos y remuestreo. El paso 2 sitúa la interpolación en una etapa posterior. El `README.md` y `pipeline.dot` del depósito confirman el orden lógico de ambas etapas.

| Etapa | Implementación en la única celda, líneas de código contadas desde 1 | Cotejo y significado |
|---|---|---|
| Lectura | 9–30 y 200–239. Itera 2019–2021 y `Estacion*.csv` por carpeta. Detecta separador y comillas mirando la primera línea. Lee sin encabezado, con diez nombres fijados, UTF-8 y alternativa Latin-1. | El código de estación proviene del nombre del archivo. El año de carpeta se usa durante la ingestión y desaparece del producto. `flujo.tsv` registra la estructura y orden de los bloques observados. |
| Tipos | 241–252. Quita comillas en extremos, reemplaza marcadores nulos y convierte con `to_numeric(errors='coerce')`. | Se conserva la magnitud numérica aceptada. El código carece de una regla para descifrar separadores decimales múltiples, convertir unidades o corregir calibres. Los campos rechazados quedan nulos. |
| Fechas | 31–87 y 254–276. Prueba d-m-año, d/m/año y luego m/d/año, variantes con año de dos dígitos y un analizador general. Una hora sin dos puntos puede convertirse en hora entera o caer en `00:00`. Localiza en `America/Asuncion` con `pytz`, convierte a UTC y elimina los `NaT`. | Un caso aceptado simultáneamente como día/mes y mes/día toma la primera interpretación del código. La zona es una convención impuesta por el procesamiento y no verifica el reloj físico. Las fechas ambiguas o inexistentes para esa zona se pierden al localizar. |
| Duplicados | 128–157 y 285–286. Por archivo, clave estación–marca UTC, conserva la primera fila en el orden del CSV. | No promedia duplicados de marca exacta. El ID no interviene para elegir la fila y se omite en el producto. La igualdad de las siete variables publicadas se distingue de la igualdad del ID en el recuento. |
| Retrocesos | 96–97 y 166–170. Ordena por UTC tras descartar marcas inválidas y resolver duplicados. | Ordenar no corrige ni reconstruye el instante físico. `retrocesos.tsv` traza los retrocesos UTC visibles antes del ordenamiento. `flujo.tsv` cuenta también los retrocesos en el reloj local entre las filas con UTC utilizable. |
| Retícula | 159–187 y 294–298. Por archivo, aplica media por columna en bins de cinco minutos, con borde izquierdo incluido y etiqueta en el borde izquierdo, bajo la convención de Pandas. | Crea todos los bins desde el que contiene la primera marca hasta el que contiene la última. Una marca fuera de retícula puede aportar a una fila etiquetada antes de esa marca. Solo promedia las siete columnas de medición y diagnóstico. |
| Ausencias | 89–126. El informe genera una retícula desde `floor(mínimo)` hasta `ceil(máximo)`, inclusivos, y busca etiquetas sin coincidencia exacta. Líneas 183–185 para la bandera del producto. | `WAS_MISSING` indica ausencia de marca exacta, no necesariamente ausencia de toda contribución dentro del bin. Un bin realmente vacío tiene las siete columnas numéricas nulas. No se imputan ceros ni se interpolan datos. El informe puede incluir una etiqueta final adicional si el extremo queda fuera de retícula. |
| Salidas | 297–321. `DATA_SOURCE` se decide por igualdad del número de filas retenidas y remuestreadas, para todo un bloque, y se concatenan los bloques sin un orden cronológico global. | El marcador `resampled` no indica que se alteró o imputó esa fila. El manifiesto de insumos identifica los CSV exactos. |

El código contiene rutas Windows fijas y usa nombres y ubicaciones que no coinciden literalmente con todo lo mostrado en sus salidas guardadas y con la organización del depósito. Por ejemplo, la salida guardada menciona `intermedio/duplicados.csv`, mientras el código intenta escribir `duplicated.csv`; para el informe de huecos el código usa el directorio base de entrada. El cotejo reproduce las operaciones matemáticas y de lectura, sin ejecutar el notebook ni depender de sus rutas.

## Disponibilidad temporal

Para un bin etiquetado (t), cada valor intermedio es la media de las mediciones aceptadas con marcas en ([t,t+5\ \mathrm{min})). Si alguna de esas marcas es estrictamente posterior a (t), ese valor solo puede obtenerse después de dicha marca y de la recepción de la observación. Incluso en retícula, las marcas de observación no acreditan hora de recepción. La identificación retrospectiva de huecos y del extremo final usa todo el tramo disponible. En particular, el máximo observado y `DATA_SOURCE` caracterizan un bloque cerrado. Retener la primera fila del archivo define una precedencia en el archivo exportado, no un historial comprobado de versiones disponibles al emitir. No se observan en esta etapa sustituciones por la siguiente observación ni interpolación lineal. Cualquier uso prospectivo requiere un corte de disponibilidad explícito.

## Reproducción

`auditar.py` reconstruye las operaciones en memoria, dejando una salida tabular aislada. `EJECUCION.txt` conserva versiones y resultados. No escribe productos sustitutos dentro del depósito. Ejecutar con el Python de `env_asu`:

```bash
python -B auditar.py \
  '/ruta/al/directorio-del-deposito-que-contiene-data-y-notebooks' \
  ../TRANSICIONES_GRANULOMETRICAS_RAW/ventanas.tsv \
  /home/dbaez/biblioteca_tesis/medicion_atmosferica/Recalde2026.pdf \
  /ruta/a/salida-aislada
```

## Ejemplos trazados directamente

| Caso | CSV original | Producto intermedio |
|---|---|---|
| PM₁₀ con dos puntos | Estacion1, 2020, fila 58.008, ID 60370. El 14 de agosto a las 03:30 figuran `149.729;212.909;1.107.150`. | A las 07:30 UTC conserva PM₁=149,729 y PM₂,₅=212,909. PM₁₀ está vacío y `WAS_MISSING=False`. |
| Fracciones no numéricas con marca presente | Estacion10, 2021, fila 88.980, ID 246261, 5 de noviembre a las 21:55. Las tres fracciones son `N/A`. | A las 00:55 UTC del día siguiente mantiene las tres fracciones vacías, la temperatura 22,2 y `WAS_MISSING=False`. |
| Duplicado con discrepancia | Estacion11, 27 de abril de 2020 a las 02:15, 111 filas con ID 110090–110200. Las primeras dos registran PM₂,₅ de 16,659 y 15,829. | A las 06:15 UTC queda la primera fila, PM₂,₅=16,659. |
| Retroceso | Estacion1, 8 de marzo de 2020, 04:55 (ID 21001) seguido de 04:00 (ID 21002). | La marca 07:00 UTC se publica en orden cronológico y con PM₂,₅=33,049, de la primera aparición de esa marca (ID 20990). La segunda aparición tenía PM₂,₅=18,670. |

## Criterios del cotejo

La clave de comparación es estación, año del archivo (recuperado por la regla de zona del propio flujo) y marca UTC. Se exige igualdad exacta del índice, orden dentro de cada bloque, intervalos, banderas, patrones de celdas nulas e informe de ausencias. Para las siete columnas numéricas se registra la igualdad de números binarios y, por separado, la coincidencia con tolerancia absoluta (10^{-12}) y relativa (10^{-14}). La cuenta de desplazamientos de posición compara las filas retenidas antes y después de ordenar. La incidencia de duplicados se distingue en filas implicadas, grupos, excedentes retirados y grupos donde la elección de la primera frente a la última fila cambia al menos una de las siete columnas.

En las ventanas de transición se reutilizan las diez anclas del estudio previo. Para evitar cortar una transición intradiaria por la medianoche se usan intervalos contiguos ([a-d,a)) y ([a,a+d)), de 7 o 14 días en el reloj local utilizado por el notebook. Se conservan los denominadores de diferencias, medianas y P90, los ceros y las igualdades positivas, desde la población cruda interpretable en UTC hasta la retícula publicada. Estas ventanas tienen una convención distinta de las comparaciones previas por días completos.

## Resultados cuantificados

La reconstrucción coincide con las **3.090.138 filas** publicadas, con las siete columnas numéricas iguales también en la comprobación exacta y con la misma secuencia de claves, banderas y huecos. En los 32 bloques no hubo marcas retenidas fuera de retícula ni bins con dos marcas distintas. Por tanto, en este depósito la media de cada bin no altera las magnitudes numéricas de la fila retenida. Tampoco se observaron contribuciones con marca posterior a la etiqueta del bin, aunque la regla de remuestreo las permite en general.

| Balance de filas | 2019 | 2020 | 2021 | Total |
|---|---:|---:|---:|---:|
| Leídas de los CSV | 772.771 | 972.287 | 1.155.945 | 2.901.003 |
| Sin fecha u hora utilizable antes de localizar | 0 | 34 | 38 | 72 |
| Hora local descartada al localizar | 120 | 243 | 264 | 627 |
| Duplicados retirados | 949 | 2.710 | 597 | 4.256 |
| Observaciones retenidas | 771.702 | 969.300 | 1.155.046 | 2.896.048 |
| Posiciones vacías incorporadas | 2.628 | 190.188 | 1.274 | 194.090 |
| Filas publicadas | 774.330 | 1.159.488 | 1.156.320 | 3.090.138 |

**Fechas y retrocesos.** Todas las marcas interpretables se obtienen con día primero y año de cuatro dígitos. En 2019 se usan guiones y en 2020–2021 barras. Las 627 filas que pierden su hora UTC se concentran en cinco intervalos del reloj local. En las horas inexistentes de los cambios de octubre se descartan 120 (2019-10-06, 00 h), 111 (2020-10-04, 00 h) y 132 (2021-10-03, 00 h). En las horas ambiguas se descartan 132 (2020-03-21, 23 h) y 132 (2021-03-27, 23 h). Son pérdidas inducidas por la localización y no pruebas de fallos de adquisición. Entre las filas con UTC válida hay 72 retrocesos consecutivos en el orden del CSV. En 71, la fila al otro lado del retroceso ya tiene una ocurrencia previa de su marca y se descarta. Entre las filas retenidas, el ordenamiento cambia siete posiciones en Estacion11 de 2019. Esas siete posiciones se cuentan respecto de la secuencia ya deduplicada.

**Duplicados y campos de medición.** Los 4.256 descartes provienen de 2.005 grupos repetidos que involucran 6.261 filas. En 436 grupos cambia al menos una de las siete columnas numéricas al elegir la última fila en vez de la primera. La conversión numérica rechaza 94 textos con agrupaciones múltiples de puntos, todos de PM₁₀. Noventa y tres corresponden a filas retenidas y aparecen como celdas vacías. El caso de las tres fracciones `N/A` se absorbe como nulo ya en la lectura y permanece en la retícula. La bandera de ausencia distingue la falta de marca de la falta de una medición específica.

**Informes auxiliares.**

- `missing_packets_report.csv` reproduce, en el mismo orden, las 194.090 marcas vacías de la retícula. Los huecos se detectan por marca estación–UTC y no por saltos del ID. Todos los huecos comparados fueron nulos en las siete columnas.
- `duplicated.csv` contiene las 90 filas de 45 grupos de Estacion9 de 2021, el último bloque publicado. Se cotejaron sus marcas, ID y campos numéricos. El código reescribe el auxiliar cuando encuentra duplicados, lo que explica que el depósito conserve ese bloque y no el inventario completo.
- `date_parse_errors.csv` tiene encabezado de tres campos, 72 registros de tres campos sin estación y 144 de trece campos con estación y año. Los 216 llevan el motivo `missing_date_or_time`. Los 144 registros identificados son exactamente el doble del recuento reconstruido por estación y año. Esto es compatible con reutilizar un registro de anexado de varias corridas, pero el archivo no permite reconstruir el historial de ejecución. Su conteo tampoco registra las 627 pérdidas al localizar. Para el balance se usa la correspondencia con el crudo y el producto.

**Huecos periódicos.** Los 34.635 saltos crudos de 25 minutos de 2020 corresponden a **138.540 posiciones** vacías, marcadas y presentes en el informe. En julio–septiembre, las 29.125 secuencias de cuatro marcas comprenden 116.500 posiciones. Los 29.072 pares de inicios separados exactamente 50 minutos dentro de una estación y mes conservan esa estructura de ausencia. Incluso con retícula regular, el patrón sigue presente en el soporte observado. Su causa queda indeterminada.

**Ceros y transiciones.** Las tripletas en cero pasan de 34.689 filas en crudo con fecha local a 34.670 después de localizar y 34.667 después de resolver duplicados. Al incorporar los huecos no se añade ningún cero. En Estacion3 de 2021 quedan 22.660 tripletas en cero y se conserva la racha de 73 marcas consecutivas. En las diez anclas, los conteos elegibles, igualdades positivas, medianas y P90 de las diferencias son iguales en la serie retenida y en el producto publicado. Por ejemplo, a 14 días, la mediana de PM₁₀−PM₂,₅ pasa de 0,600 a 0 en Estacion3 y de 2,415 a 0 en Estacion6. En Estacion2 en junio de 2020 pasa de 3,0905 a 0,020, mientras aumenta la media de PM₂,₅. En Estacion4 y Estacion11 también se preserva la compresión observada en las ventanas documentadas. Los cambios existían en los registros y el ordenamiento y regularización de la retícula los conservan. El cotejo no identifica su origen instrumental o atmosférico.

## Archivos del expediente

- `tablas/flujo.tsv`, `parseo.tsv`, `fechas_descartadas.tsv`, `duplicados.tsv`, `retrocesos.tsv` y `tokens_no_numericos.tsv` documentan las distintas vías de transformación.
- `tablas/periodicidad_2020.tsv`, `ceros_y_igualdades.tsv` y `transiciones.tsv` documentan el traslado de los hallazgos al producto intermedio.
- `tablas/parse_errors_publicado.tsv` y `parse_errors_detalle.tsv` registran la estructura del auxiliar. `tablas/insumos.tsv` conserva identidad, tamaños y huellas.
- `verificar.py` comprueba las huellas de los insumos, las identidades de conteo y el soporte periódico desde las tablas. `VERIFICACION.txt` conserva los resultados. `AVISOS_LECTURA.txt` conserva los avisos de tipo mixto de Pandas en PM₁₀.

El depósito quedó intacto. La etapa de corrección posterior y cualquier decisión de exclusión quedan fuera de este expediente.
