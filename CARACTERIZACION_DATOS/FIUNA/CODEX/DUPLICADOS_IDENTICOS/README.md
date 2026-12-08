# Duplicados FIUNA con ID distintos y siete valores iguales

Se examinaron los 32 CSV originales. Un grupo reúne filas de una misma estación con la misma marca UTC candidata, siete valores numéricos iguales y al menos dos ID distintos. Un campo ausente no cuenta como medición igual. Se empleó igualdad decimal exacta, sin tolerancia. El script reutiliza el lector, las reglas horarias y los anclajes de `REFERENCIA_TEMPORAL/REVISION_CODEX/auditar_estructura.py`, y verifica las huellas archivadas de los 32 CSV. La fecha del archivo determina el año de la tabla. Las fechas y horas de los acontecimientos se expresan en UTC candidata.

## Resultados

| Año del CSV | Grupos | Filas en los grupos |
|---:|---:|---:|
| 2019 | 832 | 1.701 |
| 2020 | 335 | 675 |
| 2021 | 215 | 438 |
| **Total** | **1.382** | **2.814** |

- **Concentración.** El 23–25 de septiembre de 2019 reúne 255 grupos (65, 142 y 48). El máximo de 2020 es el 31 de enero, con 24 grupos, y el de 2021 es el 2 de agosto, con 50. Estacion10 y Estacion9 suman 273 y 225 grupos, respectivamente, a lo largo del depósito. La [tabla por estación y año](RESUMEN_ESTACION_ANIO.tsv) conserva los ceros y la [tabla diaria](RESUMEN_FECHAS.tsv) localiza las fechas por estación.
- **Separaciones de ID.** De las 1.432 diferencias entre apariciones sucesivas dentro de cada grupo, 853 son de +1, 283 de +2 y 296 de +3 a +19. Todas son positivas en orden de archivo. Hay 1.280 pares sucesivos en filas contiguas, de modo que proximidad de filas e ID consecutivos son propiedades distintas. En los bloques repetidos se observan desplazamientos constantes de ID, por ejemplo +13 en un bloque de 13 filas y +10 en un bloque de 9.
- **Filas y secuencias.** Hay repeticiones de una sola fila y 35 pares de bloques completos (34 en 2020 y uno en 2021), que abarcan 152 grupos distintos. Se exige que ambos bloques sean contiguos, físicamente disjuntos y que cada posición corresponda al mismo grupo en ambas copias. Esto evita contar cinco copias seguidas de una sola observación como una secuencia de observaciones distintas. Las alineaciones por desplazamiento se detallan en [SECUENCIAS.tsv](SECUENCIAS.tsv), con el indicador `bloque_completo`.
- **Simultaneidad.** Hay [81 marcas compartidas](SIMULTANEOS.tsv) por al menos dos estaciones con duplicados propios: 71 con dos estaciones, 9 con tres y una con cuatro. El 24 de septiembre de 2019 reúne 24 de las 81 marcas. El 5 de noviembre de 2019 a las 08:45 aparecen coincidencias simultáneas en Estacion2, Estacion4, Estacion7 y Estacion8. El 6 de noviembre de 2020 a las 14:10 coinciden Estacion2 y Estacion4 dentro de sendos bloques de seis filas repetidas, iniciados a las 13:25 y 14:05, respectivamente. La simultaneidad se refiere a la marca reconstruida y se comprueba por separado en cada estación.
- **PM₁₀ ambiguo.** Se aplicaron las 94 interpretaciones aceptadas y se cotejó cada una por estación, año, fila, ID, texto y marcas. Dos de esas filas entran en el conteo, ambas en Estacion10 el 18 de septiembre de 2020 a las 10:10 (G1099). Los CSV registran `1.016.519` como texto en ambos casos. [FILAS_COINCIDENTES.tsv](FILAS_COINCIDENTES.tsv) conserva el texto original, el valor comparado, la marca original y la candidata para cada fila incluida.

## Figuras

| Caso | Estación | UTC candidata inicial | Figura |
|---|---|---|---|
| Repetición aislada con ID consecutivos, simultánea con otras estaciones | Estacion4 | 2019-11-05 08:45 | [Fila repetida](figuras/01_fila_repetida.pdf) |
| Secuencia más larga, 13 filas de corrido en cada copia | Estacion10 | 2020-09-18 10:00 | [Secuencia de 13](figuras/02_secuencia_de_13.pdf) |
| Nueve filas en cada copia, con separación de ID de diez | Estacion8 | 2020-11-03 23:25 | [Secuencia de 9](figuras/03_secuencia_de_9.pdf) |

El eje horizontal conserva el orden de filas del CSV. El fondo azul indica la primera aparición y el naranja, la repetición. Se muestran la marca candidata, el ID y los siete valores registrados como puntos. [FIGURAS.tsv](FIGURAS.tsv) identifica las filas de cada bloque. [GRUPOS.tsv](GRUPOS.tsv) reúne todos los grupos, incluidos los de tres o más filas.

## Reproducción

Desde este directorio, con Python, NumPy, pandas, pytz y Matplotlib:

```bash
python estudiar_duplicados.py --salida /tmp/fiuna_duplicados
```

La salida contiene únicamente tablas diagnósticas y figuras.
