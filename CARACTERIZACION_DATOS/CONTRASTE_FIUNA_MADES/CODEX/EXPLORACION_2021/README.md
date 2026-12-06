# Contraste observacional FIUNA–MADES, 2021

Se usaron los 11 CSV FIUNA de 2021 y el libro `2021 completo.xls`. Se reutilizaron el lector y manifiesto de [transiciones granulométricas](../../../FIUNA/CODEX/TRANSICIONES_GRANULOMETRICAS_RAW/README.md), la [caracterización del XLS](../../../MADES/CODEX/CARACTERIZACION_XLS_2021/README.md) y sus ventanas de transición. Se cotejaron las huellas y la cantidad diaria de marcas FIUNA. El ámbito comparativo empieza en marzo por la ausencia de días elegibles en enero y febrero. El archivo MADES ofrece un contraste observacional. Su estación instrumental exacta, unidad, huso y soporte de cada hora siguen pendientes de confirmación.

## Métodos

- **Día y cobertura.** Cada fuente se agrupa por la fecha de su reloj escrito. En FIUNA se promedian las filas numéricas elegibles de una misma marca y luego se toma la media de las marcas distintas del día. Así, una marca repetida cuenta una vez, sin elegir una versión ni modificar el CSV. En MADES cada marca horaria cuenta una vez. El análisis principal exige **≥75 %** de marcas numéricas para cada variable en ambas fuentes: 216 de 288 para FIUNA y 18 de 24 para MADES. La sensibilidad exige, por separado, 50 % (144 y 12) y 90 % (260 y 22). La cobertura se mide respecto del día calendario nominal. El denominador no se reduce en los días incompletos.
- **Dos tratamientos MADES.** El primero conserva todos los números, incluidos negativos y ceros. El segundo hace el cálculo solo con valores no negativos y vuelve a comprobar cobertura. La tabla `sensibilidad_soporte_comun.tsv` contrasta ambos tratamientos tanto en sus propios conjuntos válidos como en la misma intersección de días. No se aplica el filtro a las fuentes originales.
- **Meses y cocientes.** En cada par estación-variable, las medias mensuales ponderan por igual los días comunes elegibles. El cociente diario usa las medias de FIUNA y MADES del mismo día escrito, con denominador MADES estrictamente positivo. Se muestra su mediana mensual y se registra el número de cocientes. Para PM₁₀−PM₂,₅ se usan diferencias, sin cocientes.
- **Fracción gruesa registrada.** PM₁₀−PM₂,₅ se calcula en la misma fila, antes de resumir cada marca y cada día. Se requiere que ambas fracciones sean numéricas. En el tratamiento no negativo, ambas deben ser no negativas. Una diferencia negativa se conserva si los dos niveles cumplen esa regla. `inversiones.tsv` separa estos casos de los pares con algún nivel negativo y de los empates. Las cifras no certifican equivalencia granulométrica entre instrumentos.
- **Episodios.** Se define un día elevado como aquel cuya media supera estrictamente el P90 de su propia fuente, calculado sobre las mismas fechas elegibles para el par, variable y tratamiento. Se registran umbrales, días de cada fuente, coincidencias exactas de fecha y Jaccard. Esta definición describe extremos relativos de cada distribución y no fija un umbral ambiental común. La independencia entre fechas tampoco se presume.
- **Ventanas.** Se usan las anclas ya documentadas para las estaciones 3, 6 y 11. Las ventanas anteriores y posteriores de 7 y 14 días excluyen la fecha del ancla. Los resúmenes se calculan en días emparejados. Los cambios de nivel o de relación con MADES se leen como contrastes locales descriptivos.
- **Desplazamientos.** Se suma −6, −3, −1, 0, +1, +3 y +6 horas a las etiquetas de MADES, se vuelve a agrupar por fecha y se aplican de nuevo los criterios de cobertura. FIUNA permanece en sus marcas escritas. Cada correlación de Pearson y Spearman se ofrece en el soporte propio y en la intersección de fechas elegibles de los siete desplazamientos. El signo positivo asigna una marca MADES a una hora escrita posterior. Los desplazamientos prueban sensibilidad de la partición por fecha y no identifican el huso, la fase del instrumento ni el tiempo de transporte.
- **Figuras.** Las figuras de niveles usan las unidades originales de los números, con µg/m³ como unidad inferida para MADES. Cada variable comparte límites y escala simétrica entre estaciones, días, meses y ventanas. Las figuras principales muestran la intersección de ambos tratamientos MADES al 75 %. Los huecos quedan abiertos. Los cocientes se muestran aparte.

## Resultados del contraste

Las cifras siguientes usan las fechas registradas, el umbral del 75 % y MADES no negativo, salvo indicación distinta.

**Magnitudes y episodios.** Para cada estación, en todos los meses comparables las medias de FIUNA fueron menores que las del XLS para PM₂,₅, PM₁₀ y PM₁₀−PM₂,₅. En agosto, las medias mensuales sobre días comunes de PM₂,₅ fueron 43,86 en MADES y de 0,96 a 14,32 entre las estaciones FIUNA. Para PM₁₀ fueron 68,44 y de 0,96 a 17,81. Por estación y mes, las medianas de los cocientes diarios abarcaron 0,00020–0,641 para PM₂,₅ y 0,000105–0,387 para PM₁₀. Estas son relaciones entre números archivados. Su interpretación metrológica depende de verificar la unidad y comparabilidad. El 20 y 21 de agosto coincidieron como días elevados para las once estaciones y ambas fracciones. En el conjunto de días, de los 30 elevados de MADES coincidieron 4–14 por estación en PM₂,₅ y 3–15 en PM₁₀.

**Ventanas de transición.** Son medias de las medias diarias, en los 14 días previos y los 14 posteriores, excluida la fecha del ancla.

| Estación y fecha | PM₂,₅ FIUNA antes → después | PM₂,₅ MADES antes → después | PM₁₀−PM₂,₅ FIUNA antes → después | PM₁₀−PM₂,₅ MADES antes → después |
|---|---:|---:|---:|---:|
| 3 · 13/09 | 4,179 → 0,028 | 21,062 → 22,997 | 2,027 → 2,48 × 10⁻⁶ | 19,083 → 18,569 |
| 6 · 27/03 | 6,515 → 0,190 | 14,220 → 10,792 | 5,060 → 0,00022 | 14,854 → 11,584 |
| 11 · 25/08 | 3,225 → 1,418 | 67,017 → 22,797 | 1,776 → 1,524 | 29,153 → 19,786 |
| 11 · 01/10 | 0,803 → 0,230 | 30,103 → 10,602 | 0,973 → 0,442 | 20,690 → 10,094 |
| 11 · 17/12 | 0,142 → 0,111 | 16,773 → 22,078 | 0,222 → 0,131 | 17,363 → 18,382 |

*Las diferencias diminutas de 3 y 6 se presentan en el texto como cercanas a cero.* En la estación 3, la mediana del cociente diario PM₂,₅ FIUNA/MADES pasa de 0,191 a 0,00039. En la 6, pasa de 0,387 a 0,00762. En la 11, hay descensos coetáneos en agosto y octubre. En diciembre, FIUNA baja mientras MADES sube. Los patrones de 3 y 6 son cambios locales observados que persisten al variar la cobertura y el tratamiento MADES. El contraste carece de colocación certificada y no identifica una causa instrumental.

**Sensibilidad.** A 75 %, el tratamiento MADES no negativo deja 297 días por estación en PM₂,₅ y 299 en PM₁₀. A 90 %, quedan 284–286 y 295–297 días, respectivamente. En las mismas fechas al 75 %, restringir a no negativos modifica la media MADES de PM₂,₅ en +0,347 y la de PM₁₀ en +0,074. La media de la diferencia gruesa cambia en −0,085. La correlación de Spearman cambia como máximo 0,006 y 0,003 en valor absoluto, respectivamente. Para la diferencia gruesa, el cambio máximo de Spearman fue 0,024. Sobre el mismo soporte entre desplazamientos, la mediana entre las once correlaciones de Spearman de PM₂,₅ es 0,513 a cero horas y 0,520 a +1 h. Para PM₁₀ es 0,444 a cero horas y 0,489 a +6 h. Los máximos individuales varían por estación y fracción, y +6 h es el extremo de la rejilla. No hay un desplazamiento común identificable con estos contrastes.

**Inversiones.** El XLS contiene 145 inversiones entre 7.182 pares numéricos y 128 entre 7.042 pares no negativos. FIUNA no presenta inversiones en los pares comparables de 2021. Las diferencias granulométricas de MADES conservan las inversiones de su población correspondiente. No se interpretan como masa física negativa.

## Reproducción

Desde este directorio, con el entorno local `env_asu` y `MPLCONFIGDIR` apuntando a una carpeta escribible:

```bash
python -B contrastar.py '/ruta/al/data/raw/de/FIUNA' \
  '/home/dbaez/tesis/data/mades/raw/2021 completo.xls' \
  ../../../FIUNA/CODEX/TRANSICIONES_GRANULOMETRICAS_RAW \
  ../../../MADES/CODEX/CARACTERIZACION_XLS_2021 /ruta/a/salida
python -B graficar.py /ruta/a/salida \
  ../../../FIUNA/CODEX/TRANSICIONES_GRANULOMETRICAS_RAW/ventanas.tsv
```

Las tablas conservan medias y cobertura por fecha, pares diarios, medias mensuales, cocientes, fechas elevadas, ventanas, inversiones y sensibilidad a cobertura, tratamiento y desplazamiento. No se corrigieron, calibraron ni imputaron valores. El manuscrito y los insumos quedaron intactos.
