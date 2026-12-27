# Evidencia para discutir el contraste FIUNA–MADES de 2021

## Lectura de la figura

[Figura compacta, PDF vectorial](fig_fiuna_mades_episodios_transiciones_2021.pdf). El panel (a) muestra las fechas de agosto en que el libro MADES superó su P90 y cuántas de las once estaciones FIUNA superaron su propio P90 en esa misma fecha registrada. Los paneles (b) y (c) muestran las medias diarias archivadas de PM₂,₅ y PM₁₀−PM₂,₅ en las ventanas ya documentadas para las estaciones 3 y 6. Se representan 14 días a cada lado y se excluye la fecha del ancla. Las cuatro series comparables de cada fuente conservan sus niveles en la escala original de los valores archivados. La escala vertical es simétrica logarítmica, con tramo lineal cerca de cero.

## Episodios compartidos

- El **20 y 21 de agosto** coinciden en las once estaciones FIUNA y en el libro MADES, para ambas fracciones. Son las únicas dos fechas con coincidencia unánime para cada fracción en el soporte de marzo a diciembre. El panel se centra en agosto para distinguir días consecutivos al tamaño de impresión.
- De los 30 días elevados de MADES por fracción, las coincidencias por estación abarcan **4–14 días en PM₂,₅** y **3–15 en PM₁₀**. La coincidencia de agosto coexiste con diferencias sustanciales fuera de esos dos días.
- Un día elevado supera estrictamente el P90 de la propia fuente. Cada umbral se calculó sobre las mismas fechas elegibles del par, con al menos 75 % de las marcas nominales en ambas fuentes y valores MADES no negativos. El soporte fue de **297 días comunes** por estación en PM₂,₅ y **299** en PM₁₀. El criterio compara extremos relativos de cada registro.

## Transiciones locales

Medias de las medias diarias en cada tramo de 14 días. Las cifras representan los números archivados.

| Estación y ancla | Variable | FIUNA antes → después | MADES antes → después |
|---|---|---:|---:|
| 3 · 13 de septiembre | PM₂,₅ | 4,179 → 0,028 | 21,062 → 22,997 |
| 3 · 13 de septiembre | PM₁₀−PM₂,₅ | 2,027 → 0,00000248 | 19,083 → 18,569 |
| 6 · 27 de marzo | PM₂,₅ | 6,515 → 0,190 | 14,220 → 10,792 |
| 6 · 27 de marzo | PM₁₀−PM₂,₅ | 5,060 → 0,000224 | 14,854 → 11,584 |

En la estación 3, el descenso de PM₂,₅ en FIUNA coincidió con un aumento de la media del libro MADES. En la 6 descendieron ambas, con un cambio más pronunciado en FIUNA. En las dos ventanas, PM₁₀−PM₂,₅ quedó cerca de cero en FIUNA y permaneció claramente positivo en MADES. El expediente documenta la persistencia de estos contrastes al variar la cobertura y el tratamiento de valores negativos. Son cambios de los registros locales frente a la serie comparadora y su origen requiere evidencia independiente.

## Límites del contraste

- **Instrumentos y emplazamiento.** El emplazamiento instrumental exacto del XLS MADES y su colocación respecto de FIUNA siguen sin confirmarse. Los valores sirven para contrastar la secuencia temporal y los cambios de cada registro. Una diferencia de nivel o de fracciones no establece un sesgo instrumental ni permite calibrar las redes.
- **Unidades y fracciones.** La unidad del libro MADES permanece inferida. La figura utiliza «valores archivados» y conserva la diferencia PM₁₀−PM₂,₅ como un contraste entre canales. En el agregado del XLS se registraron 128 inversiones entre 7.042 pares no negativos. Esta diferencia registrada por sí sola no certifica una fracción gruesa física equivalente entre instrumentos.
- **Referencia temporal.** Se cotejan fechas escritas, con huso y soporte horario del XLS pendientes de confirmación. En el soporte común de la sensibilidad archivada, la mediana de Spearman de PM₂,₅ fue 0,513 con las fechas escritas y 0,520 al desplazar MADES una hora. Los máximos variaron entre estaciones y fracciones. Ese contraste no identifica una corrección común de reloj ni permite recuperar horas de inicio compartidas.

## Trazabilidad

- La versión para el manuscrito se genera con `python graficar_revision.py --figura-tesis RUTA.pdf`. Conserva los recuentos, las series y la transformación de los ejes del PDF de revisión. Las precisiones sobre la escala y la referencia temporal figuran en el pie del manuscrito.
- Expediente [EXPLORACION_2021](../../CARACTERIZACION_DATOS/CONTRASTE_FIUNA_MADES/CODEX/EXPLORACION_2021/README.md), commit de origen `759eaf9`. Se verificaron las 20 entradas de su manifiesto SHA-256.
- El panel (a) suma los indicadores de excedencia FIUNA ya archivados en [fechas_elevadas.tsv](../../CARACTERIZACION_DATOS/CONTRASTE_FIUNA_MADES/CODEX/EXPLORACION_2021/tablas/fechas_elevadas.tsv) en las fechas elevadas para MADES. Los totales por estación proceden de [episodios.tsv](../../CARACTERIZACION_DATOS/CONTRASTE_FIUNA_MADES/CODEX/EXPLORACION_2021/tablas/episodios.tsv).
- Los paneles (b) y (c) usan [pares_diarios_75.tsv](../../CARACTERIZACION_DATOS/CONTRASTE_FIUNA_MADES/CODEX/EXPLORACION_2021/tablas/pares_diarios_75.tsv) y recuperan las dos ventanas seleccionadas de [la figura de transiciones](../../CARACTERIZACION_DATOS/CONTRASTE_FIUNA_MADES/CODEX/EXPLORACION_2021/figuras/03_transiciones.pdf). La tabla de esta nota se extrajo de [transiciones.tsv](../../CARACTERIZACION_DATOS/CONTRASTE_FIUNA_MADES/CODEX/EXPLORACION_2021/tablas/transiciones.tsv). El [script de figura](graficar_revision.py) ordena y representa los resultados archivados, aplicando solo las agrupaciones y selecciones necesarias para el gráfico.
