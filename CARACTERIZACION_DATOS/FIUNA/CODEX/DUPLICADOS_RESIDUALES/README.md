# Duplicados residuales de FIUNA

**Quedan exactamente 194 excedentes, distribuidos en 193 marcas de Estacion11 y 387 filas.** Un excedente es cada fila después de la primera en una misma estación y marca UTC candidata. El [balance por estación y año](BALANCE.tsv) parte de 3.866 excedentes. La consolidación en memoria de 1.432 copias completas deja 2.434. Las 40 rachas ya estudiadas reúnen 2.280 filas y aportan 2.240 excedentes. Cada racha ocupa una marca diferente y ninguna comparte su marca con filas externas. La resta deja 194; el conteo directo sobre las filas externas produjo la misma cifra.

Se reutilizaron la reconstrucción candidata, las 94 normalizaciones de PM₁₀ y el vínculo entre filas representantes y copias completas. Ninguno de los 94 textos de PM₁₀ normalizados aparece en las 387 filas residuales. La consolidación anterior exige que los siete valores sean numéricos y coincidan. Aquí se distingue la igualdad de los cuatro campos disponibles en Estacion11 de la igualdad completa.

## Distribución y patrones

| Año del CSV | Marcas | Filas afectadas | Excedentes |
|---|---:|---:|---:|
| 2019 | 85 | 171 | 86 |
| 2020 | 65 | 130 | 65 |
| 2021 | 43 | 86 | 43 |
| **Total** | **193** | **387** | **194** |

Se encontraron 192 pares de filas y un grupo de tres, en 106 fechas UTC candidatas. La concentración mayor fue el 24 de septiembre de 2019, con 15 marcas, seguida del 26 de octubre de 2020, con 12. La [distribución por fecha y tamaño](RESUMEN.tsv) permite localizar las demás. Los ID son distintos y aumentan en el orden del CSV en los 193 grupos. En las 195 comparaciones por pares, 168 comparan filas adyacentes y 119 tienen diferencia de ID de una unidad. El resto presenta diferencias de ID de 2 a 12.

Agrupar por solapamiento de los intervalos físicos entre la primera y la última fila de cada marca produce 171 acontecimientos. Hay 167 marcas aisladas con apariciones en filas contiguas, incluida la tripleta D003, y cuatro bloques con varias marcas repetidas. Este agrupamiento describe la estructura del CSV.

| Caso | UTC candidata | Marcas | Diferencia de ID entre copias | Retroceso ligado al bloque | Cotejo |
|---|---|---:|---:|---:|---|
| E052 | 2019-10-08 15:15–15:40 | 6 | 12 | −55 min | Los tres PM cambian en conjunto y la batería cambia en cinco pares. Las marcas originales de cada par distan 60 min. |
| E090 | 2020-08-07 08:50–09:00 | 3 | 3 | −10 min | Dos bloques contiguos iguales en PM y batería, con pasos de 5 min dentro de cada bloque. |
| E119 | 2020-10-26 22:00–23:15 | 12 | 12 | −75 min | Dos bloques contiguos con las mismas marcas y los mismos valores disponibles, incluidos los saltos de la retícula dentro del bloque. |
| E120 | 2020-10-29 22:50–23:20 | 5 | 5 | −30 min | Dos bloques contiguos iguales, con un salto temporal dentro del bloque. |

Los cuatro retrocesos están entre las apariciones de marcas residuales. En E052 las filas 51206–51211 se emparejan con 51218–51223. La reducción de una hora del desfase candidato, cuyo anclaje archivado está en la fila 51213, iguala seis pares de marcas originalmente distintas. El retroceso candidato empieza en la fila 51212, antes de ese anclaje. La secuencia se distingue así de los tres bloques de 2020 que presentan los mismos valores y marcas en ambas apariciones. La comparación local no decide un ajuste alternativo.

## Diferencias de medición

En **187 marcas que aportan 188 excedentes**, coinciden PM₁, PM₂,₅, PM₁₀ y batería. Las seis restantes corresponden a E052. Los 195 pares carecen de temperatura, humedad y presión en ambas apariciones. El resumen siguiente usa diferencia firmada posterior menos anterior; la [tabla de magnitudes](MAGNITUD_DIFERENCIAS.tsv) incluye también las distribuciones por acontecimiento.

| Campo | Pares iguales | Aumentos | Descensos | Máximo absoluto |
|---|---:|---:|---:|---:|
| PM₁ | 190 | 3 | 2 | 0,270 µg/m³ |
| PM₂,₅ | 189 | 5 | 1 | 0,500 µg/m³ |
| PM₁₀ | 189 | 5 | 1 | 1,480 µg/m³ |
| Batería | 190 | 5 | 0 | 1 unidad registrada |
| Temperatura, humedad y presión | — | — | — | Sin pares numéricos |

No hubo simultaneidad entre estaciones dentro del conjunto residual, concentrado enteramente en Estacion11. El cruce con el expediente anterior identificó [23 marcas compartidas con duplicados completos ya estudiados en otras estaciones](COINCIDENCIAS_CON_DUPLICADOS_IDENTICOS.tsv). Una coincidencia de marca candidata no determina un mecanismo común.

## Evidencia y reproducción

- [Tabla de las 387 filas afectadas](REGISTROS.tsv), con año, fecha original, UTC candidata, ID, fila física, siete campos, texto original de PM₁₀ y procedencia.
- [Comparaciones por pares](PARES.tsv), [secuencias](SECUENCIAS.tsv), [acontecimientos](ACONTECIMIENTOS.tsv) y [retrocesos vinculados](RETROCESOS_VINCULADOS.tsv).
- [E119, dos bloques de doce filas](figuras/01_secuencia_superpuesta.pdf), [E052, coincidencias bajo el ajuste horario candidato](figuras/02_ajuste_horario.pdf) y [E003, la tripleta aislada](figuras/03_caso_aislado.pdf). El eje horizontal conserva el orden original del CSV y las figuras incluyen filas vecinas.

Ejecutar desde este directorio con Python, NumPy, pandas, pytz y Matplotlib.

```bash
python estudiar_residuales.py --salida /tmp/fiuna_duplicados_residuales
```

El script reutiliza el lector y el cotejo de huellas de los 32 CSV. Las consolidaciones son vistas en memoria para contar los excedentes. Las marcas candidatas se conservan como hipótesis de trabajo.
