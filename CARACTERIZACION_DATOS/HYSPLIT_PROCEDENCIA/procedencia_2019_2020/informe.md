# Aire que pasó por fuegos y contaminación en Asunción, abril 2019 – diciembre 2020
Reglas: `reglas.md` (fijadas antes de cruzar; hash en `reglas.sha256`). HYSPLIT ya guardado, sin recalcular. Es asociación, no causa ni fracción de humo.

## A. PM2,5 del núcleo a igual mes, franja de 3 h y viento (cociente con / sin paso; IC 95 % por bloques de 5 días)
| Tramo | Fuegos de la fecha | Fuegos del otro año (control) | Real / control | Horas con / sin |
|---|---|---|---|---|
| Abr 2019 – abr 2020 | 1,85 (1,51–2,22) | 1,17 (1,00–1,36) | 1,59 (1,24–2,01) | 1319 / 1154 |
| May – dic 2020 | 1,82 (1,41–2,30) | 1,32 (0,97–1,81) | 1,38 (0,996–1,88) | 871 / 518 |

En el segundo tramo la diferencia respecto del control no queda demostrada según la regla: el intervalo incluye 1. En las sensibilidades de ese tramo, tres de cinco excluyen 1 y dos no. En el primero lo excluyen las cinco.

## B. Índice de humo frente a humo observado en SGAS (AUC; 0,5 = sin relación)
| Tramo | Observación | General | Mismo mes, hora y viento | Horas / días |
|---|---|---|---|---|
| Abr 2019 – abr 2020 | Humo en METAR | 0,86 (0,72–0,93) | 0,87 (0,69–0,96) | 37 / 15 |
| | Visibilidad < 8 km | 0,80 (0,72–0,86) | 0,82 (0,70–0,90) | 107 / 48 |
| May – dic 2020 | Humo en METAR | 0,95 (0,90–0,98) | 0,91 (0,79–0,97) | 121 / 18 |
| | Visibilidad < 8 km | 0,94 (0,88–0,97) | 0,94 (0,86–0,97) | 202 / 35 |

Los días con humo anotado son pocos: 22 de las 37 horas del primer tramo son de marzo de 2020 y 76 de las 121 del segundo, de septiembre de 2020.

## AOD (A2 y B3)

### Diferencia de AOD con y sin paso por fuegos

Profundidad óptica de aerosoles (AOD) de MODIS. Diferencias a igual mes y clase de viento, con IC del 95 %.

| Tramo | Fuegos de la fecha | Fuegos del otro año (control) | Diferencia frente al control | Pasadas con / sin |
|---|---|---|---|---|
| Abr 2019 – abr 2020 | 0,150 [0,054 a 0,253] | 0,049 [−0,003 a 0,133] | 0,101 [−0,021 a 0,208] | 65 / 31 |
| May – dic 2020 | 0,117 [0,032 a 0,262] | 0,067 [−0,048 a 0,189] | 0,049 [−0,056 a 0,222] | 61 / 22 |

Con los fuegos de la fecha, tanto el AOD como el PM2,5 fueron mayores con paso por fuegos en ambos tramos. Frente al control del otro año, los dos intervalos del AOD incluyen cero. El intervalo del cociente de PM2,5 frente al control excluye 1 solo en el primer tramo.

En las sensibilidades del AOD, el intervalo del contraste frente al control excluyó cero solo con bloques de 10 días en el primer tramo. Los otros tres ajustes (una detección y umbrales de 15 y 8 h, umbrales de 8 y 1 h, y análisis sin clases de viento) incluyeron cero en ambos tramos.

### Correlación del índice de humo con el AOD

| Tramo | Spearman general (IC del 95 %) | Spearman con rangos dentro de cada mes (IC del 95 %) | Pasadas |
|---|---|---|---|
| Abr 2019 – abr 2020 | 0,512 [0,362 a 0,639] | 0,559 [0,451 a 0,645] | 339 |
| May – dic 2020 | 0,600 [0,416 a 0,729] | 0,425 [0,293 a 0,547] | 243 |

El paso por fuegos también se relacionó con el AOD. Con rangos dentro de cada mes, el Spearman fue 0,430 [0,310 a 0,527] y 0,321 [0,186 a 0,452] con los fuegos de la fecha, y 0,208 [0,080 a 0,330] y 0,172 [0,028 a 0,321] con los del otro año. Parte de la relación puede deberse, por tanto, a la ruta o a la época.

## Archivos

- [Comparaciones con y sin paso por fuegos](salidas/A_paso_por_fuegos.csv) y [comparaciones del índice de humo](salidas/B_indice_humo.csv).
- Paso por fuegos ([PDF](salidas/fig_paso_por_fuegos.pdf), [PNG](salidas/fig_paso_por_fuegos.png)).
- Índice de humo frente a observaciones ([PDF](salidas/fig_indice_y_humo_observado.pdf), [PNG](salidas/fig_indice_y_humo_observado.png)).
