# Sensibilidad de las medias horarias de PM₂,₅ a las ausencias de 2020

21 de diciembre de 2026. Experimento exploratorio para fundamentar §4.3.5. Los productos FIUNA v1 y FIUNA horario exploratorio v1 se emplearon como fuentes de solo lectura.

## 1. Patrón recuperado

El [expediente histórico COBERTURA_RAW](/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/FIUNA/CODEX/COBERTURA_RAW/README.md) documentó huecos de cuatro posiciones a cinco minutos, con inicios separados por 50 minutos en julio–septiembre de 2020. En el producto v1 reconstruido, los metadatos de cobertura de las once estaciones reproducen 29.121 huecos de cuatro posiciones; 29.090 de los 29.110 pares de inicios consecutivos se separan 50 minutos. Este conteo usa el trimestre UTC como bloque continuo, a diferencia del conteo histórico por mes y marcas originales. No establece la causa física o informática de la ausencia.

El ciclo de seis posiciones presentes seguidas de cuatro ausentes produce diez máscaras horarias posibles (desplazamientos de fase de cinco minutos). Las diez se observaron en el trimestre. Cada estación presenta cinco máscaras periódicas, salvo Cerrito, que presenta diez. De las 24.288 estaciones-hora del trimestre, 24.246 (99,83 %) corresponden exactamente a este patrón: 7.383 con seis lecturas, 4.645 con siete y 12.218 con ocho. Las extensiones entre extremos son respectivamente 25, 50 y 55 minutos. Las máscaras de disponibilidad de PM₂,₅ coinciden con las de registro en todo el trimestre.

Para contraste se inventariaron todas las máscaras parcialmente observadas del año UTC 2020: 37.696 estaciones-hora de 1–11 lecturas (148 máscaras distintas); 56.834 horas completas, 2.091 sin lectura, dentro de 96.621 horas con las doce posiciones de la retícula v1. Las horas sin lectura carecen de media parcial y se contabilizan aparte. No se simularon valores para ellas. Los totales y frecuencias por estación/mes se preservan en `inventario_mascaras_2020.tsv` y `periodicidad_JAS.tsv`.

## 2. Diseño y reserva de datos

Los valores de concentración se leyeron únicamente para los períodos UTC 2019-01-01–2020-01-01 y 2020-01-16–2020-05-01 (extremos finales excluidos), coherentes con las ventanas históricas de desarrollo y validación regional. Se conservaron todas las horas con 12 valores numéricos completos en esos intervalos, incluidas las concentraciones elevadas. Resultaron 90.953 estaciones-hora (63.391 de 2019 y 27.562 de 2020) de las once estaciones. La estación 1 aporta únicamente horas de 2020. La separación entre ventanas de enero de 2020 se conserva. Las lecturas de concentración desde el 1 de mayo de 2020, todo 2021 y la cola UTC de 2022 quedaron fuera de la evaluación. Las máscaras de cobertura de 2020 se consultaron aun en los meses posteriores a abril, exclusivamente como metadatos de ausencia, con el fin explícito de reproducir el patrón. Tal uso no constituye evaluación de concentraciones de esos meses. El trabajo histórico de la tesis ya examinó diversos períodos; la reserva es específica de esta nueva evaluación y no certifica que las series sean inéditas para toda la investigación. La futura partición de entrenamiento y prueba queda abierta.

Para cada hora completa de una estación se aplicaron todas las máscaras distintas de esa estación y se calculó la media de las posiciones conservadas. Se comparó con la media de las doce lecturas, no con una medición metrológica externa de referencia. El peso de cada máscara es su frecuencia relativa dentro de la familia de máscaras observada en esa estación (patrón exacto de julio–septiembre, o todas las horas parciales de 2020). Cada hora completa aporta peso total uno antes de estratificar; las estaciones aportan según horas completas disponibles. Se obtuvieron 498.375 combinaciones del patrón periódico y 5.311.258 para todas las máscaras parciales del año. Son contrafactuales repetidos de las mismas horas, no observaciones independientes. Se preservan los resultados por combinación de estación, hora y máscara. No se presupone que las ausencias reales fueran aleatorias o independientes de las concentraciones, ni se estiman directamente las medias desconocidas de 2020.

Sea e = media parcial − media completa. Se verificó la identidad e = (12−n)/12 × (media presente − media omitida). Sesgo, MAE, RMSE y cuantiles de |e| se estiman con los pesos indicados; el P95 es el percentil empírico ponderado. El error relativo resumido divide el MAE por la media completa ponderada, evitando dividir por lecturas individuales cercanas a cero.

## 3. Variación dentro de la hora

Para distinguir condiciones se calculó, antes del enmascaramiento, el máximo cambio absoluto entre las once parejas consecutivas de cinco minutos. Por estación se fijaron Q25 y Q75 sobre las horas completas de los dos períodos de desarrollo. Estable = máximo cambio ≤Q25; cambio rápido = ≥Q75; intermedio = entre ambos. Los umbrales son descriptivos específicos de estación (Q25 0,949–3,649 y Q75 2,891–13,260 µg/m³ por cinco minutos). Los grupos contienen 22.751, 45.450 y 22.752 horas, respectivamente. Son estratos retrospectivos de sensibilidad, no criterios de admisibilidad ni etiquetas físicas de episodio. La tabla `regimenes_desarrollo.tsv` fija exactamente sus valores y soportes. También se registraron rango intrahorario y cambio neto entre extremos. Este último diferencia aumento y descenso netos, sin representar necesariamente el inicio o disipación de un episodio.

## 4. Resultados principales

Todas las cifras de error se expresan en µg/m³.

| Variación | Horas completas | Sesgo | MAE | RMSE | P95 absoluto |
|---|---:|---:|---:|---:|---:|
| Estable | 22.751 | −0,0014 | 0,146 | 0,214 | 0,447 |
| Intermedia | 45.450 | −0,0014 | 0,402 | 0,603 | 1,246 |
| Cambio rápido | 22.752 | +0,0066 | 1,940 | 3,951 | 6,562 |

El MAE del patrón periódico es aproximadamente 13,3 veces mayor durante cambios rápidos. El sesgo medio casi nulo resulta de compensación de errores positivos y negativos al recorrer las fases; no significa que las estimaciones individuales sean precisas. El P99 absoluto de las horas de cambio rápido es 15,31 y el máximo 152,24. Las tablas de mayores sobreestimaciones y subestimaciones conservan las horas y máscaras para su posible examen posterior, con independencia de su admisibilidad instrumental. En aumento y descenso netos dentro de las horas rápidas se obtuvieron MAE de 2,014 y 1,861, respectivamente. El resultado de mayor error durante cambios rápidos aparece en las once estaciones y en ambas ventanas de desarrollo por separado.

La escala de concentración difiere entre grupos (media completa ponderada 4,00, 7,95 y 18,76 µg/m³). Para explorar si la diferencia persiste a niveles semejantes se estratificó adicionalmente por la media completa, con franjas descriptivas de 5, 10 y 25 µg/m³. El MAE estable frente a rápido es 0,114 frente a 0,643 hasta 5; 0,214 frente a 1,029 en (5,10]; y 0,321 frente a 1,805 en (10,25]. El resultado persiste en esas franjas. Por encima de 25 hay únicamente 17 horas estables, frente a 4.859 rápidas; esa comparación tiene soporte desigual. La estratificación es descriptiva y no elimina completamente diferencias de estación, concentración, meteorología o composición ni representa una atribución causal.

## 5. Cobertura y extensión temporal

| Lecturas del patrón | MAE estable | MAE cambio rápido | P95 absoluto rápido |
|---:|---:|---:|---:|
| 6 | 0,173 | 2,285 | 7,629 |
| 7 | 0,165 | 2,271 | 7,594 |
| 8 | 0,123 | 1,615 | 5,441 |

Siete lecturas pueden producir un error similar a seis durante cambios rápidos: importa la distribución intrahoraria junto a la cantidad de lecturas. Esta tabla pondera las frecuencias observadas y los conjuntos de estaciones por número de lectura difieren (la categoría de siete no existe para todas). Como comprobación pareada, se comparó, en las mismas 90.953 horas, el error absoluto medio condicional a las máscaras de seis frente a ocho de cada estación, con igual peso por hora. En las horas rápidas se obtiene 2,379 frente a 1,655 µg/m³; ocho resulta mejor en 79,04 % de las horas rápidas y 74,95 % de las estables. Existe variación caso a caso.

Al requerir seis más 30 minutos de extensión, se retiene alrededor de 68,84 % de la masa de máscaras periódicas, frente a 100 % con solo seis. Para cambios rápidos el MAE pasa de 1,940 a 1,784 y el P95 de 6,562 a 6,061. Se trata de una reducción moderada que tiene como contrapartida la pérdida de aproximadamente el 31 % de estos casos. Nueve y doce dejarían fuera todas las máscaras periódicas exactas. La fracción retenida en el ensayo es ponderada por estación y hora de desarrollo; en el período real julio–septiembre son 16.863/24.246 máscaras exactas las de siete u ocho lecturas (69,55 %). El contraste previo del producto horario completo es 16.894 horas con seis y extensión ≥30, incluidas las máscaras no periódicas.

En la sensibilidad anual, los grupos de 1–5, 6–8 y 9–11 lecturas dan MAE de cambio rápido de 6,374, 1,908 y 0,865 respectivamente (P95 22,893, 6,458 y 2,935). En condiciones estables son 0,352, 0,144 y 0,067. Las máscaras con menos de seis son infrecuentes, de modo que estos resultados ilustran la magnitud potencial del error condicionado a aparecer y no su frecuencia global. Para doce lecturas la media coincide por definición con la referencia completa; para cero lecturas no existe estimación parcial. La evaluación no establece una regla universal de admisibilidad. Los criterios de cobertura pueden además cambiar el soporte de episodios y períodos meteorológicos.

## 6. Entregables y verificaciones

- `inventario_mascaras_2020.tsv`, `periodicidad_JAS.tsv`, `pesos_mascaras.tsv`: reconstrucción de patrones y pesos.
- `regimenes_desarrollo.tsv`: umbrales por estación, horas y asignación de grupos.
- `patron_50min_*`: resultados por estación, período, máscara, número de observaciones, régimen, dirección, nivel y comparación pareada; `mayores_*`: casos extremos de error.
- `ausencias_2020_*` y `sensibilidad_criterios.tsv`: comparación con las demás máscaras del año y contraste de requisitos de cantidad y extensión.
- `detalles/`: 22 Parquet de combinaciones contrafactuales, separando patrón periódico y todas las máscaras parciales por estación. `peso` es frecuencia condicional de máscara por estación, no probabilidad atribuida a un episodio meteorológico. `frecuencia_observada` cuenta la máscara original en su familia. `inicio_utc` designa el inicio de la hora completa de desarrollo.
- `figuras/`: patrón de presencia y distribución del error por régimen y estación.
- `MANIFIESTO.json`, `SHA256SUMS.txt`, generadores originales de esta evaluación: insumos, versiones, comprobación de integridad y reproducción.

Se cotejaron todas las medias completas con las del producto horario congelado, así como la correspondencia entre recuentos y máscaras y la identidad algebraica del error para cada combinación. Los programas no modifican las dos fuentes ni el manuscrito. Quedan para discusión la utilidad de los criterios de seis, nueve y doce observaciones; la posible sensibilidad a los cambios rápidos, y la definición de la futura evaluación predictiva. No se aplican exclusiones, secciones de prueba definitivas ni cambios de procesamiento.
