# Filas sin fecha ni hora en los CSV originales de FIUNA

Las **72 filas** son registros terminales compuestos literalmente por nueve separadores (`;;;;;;;;;`). Cada una contiene diez campos vacíos. No hay fecha, hora, ID ni valores de PM₁, PM₂,₅, PM₁₀, temperatura, humedad, presión o batería. Se encontraron en los 22 CSV de 2020–2021, en bloques de una a seis filas. Los diez CSV de 2019 no tienen casos.

| Año del CSV | CSV con casos | Filas | Vecino posterior fechado de la misma estación |
|---|---:|---:|---|
| 2020 | 11 | 34 | Primera fila del CSV de 2021 |
| 2021 | 11 | 38 | Fuera del alcance del depósito examinado |
| **Total** | **22** | **72** | |

## Vecinos y posibilidad de reconstrucción

La [tabla de 72 filas](FILAS_SIN_FECHA.tsv) conserva el camino del CSV, el número de línea, los diez campos originales, el texto literal y los vecinos físicos inmediatos. Los vecinos físicos pueden ser otras filas vacías del mismo bloque. Se identifican por separado la última observación fechada anterior y, si existe, la primera observación fechada posterior de la misma estación. La [tabla de anclas](ANCLAS.tsv) conserva todos sus campos originales y su UTC candidata.

- **Bloques de 2020.** Las once anclas anteriores tienen marca original del 31 de diciembre de 2020 a las 23:55 y las once posteriores corresponden al 1 de enero de 2021 a las 00:00. En la UTC candidata son las 02:55 y 03:00 del 1 de enero. En todas las estaciones las separan **cinco minutos y una unidad de ID**. No hay una posición intermedia para reconstruir. Si se forzara un paso de cinco minutos desde el ancla anterior, la primera marca propuesta coincidiría con la del ancla posterior y su ID hipotético también.
- **Bloques de 2021.** La última observación fechada del archivo es del 31 de diciembre de 2021 a las 23:55, equivalente a las 02:55 UTC candidata del 1 de enero de 2022. El depósito no incluye el CSV anual siguiente. Sin ID en las filas vacías y sin ancla posterior, no se puede evaluar la compatibilidad de una reconstrucción con ambas anclas.

El criterio de cinco minutos por unidad de ID no produce ninguna marca admisible para las 72 filas. En [BLOQUES_TERMINALES.tsv](BLOQUES_TERMINALES.tsv) se documentan las separaciones entre anclas por estación y año. La columna de colisión de [FILAS_SIN_FECHA.tsv](FILAS_SIN_FECHA.tsv) indica que no se evaluó una asignación individual, ya que no se obtuvo ninguna marca candidata por ID. El caso forzado de 2020 se descarta por incompatibilidad con el intervalo y colisión con el sucesor. La estructura es compatible con líneas vacías añadidas al final de los CSV. Su origen material queda indeterminado.

El [script](estudiar_fechas_ausentes.py) coteja las 32 huellas del inventario y aplica el lector y la reconstrucción temporal ya documentados. Las filas físicas se numeran desde 1, sin contar el terminador del archivo como una fila. Ejecutar desde este directorio con `python estudiar_fechas_ausentes.py --salida /tmp/fiuna_fechas_ausentes` en el entorno de los análisis previos.
