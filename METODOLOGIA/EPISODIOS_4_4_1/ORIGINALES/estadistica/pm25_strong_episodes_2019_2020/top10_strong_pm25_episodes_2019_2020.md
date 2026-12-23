# Episodios fuertes PM2.5 2019–2020

Selección exclusivamente con `target_pm25` (verificado idéntico a `pm25_regional_median`), regularizado a horas UTC. No se usaron FIRMS, HYSPLIT, meteorología, estación del año ni resultados ML.

- Ventana retrospectiva: `[t-5h, t]`, exactamente 6 observaciones válidas.
- Candidatos válidos: **15362**.
- Selección: orden descendente de la media de 6 h, empate por timestamp más temprano; exclusión de `±72 h` inclusive, por lo que los seleccionados quedan separados por >72 h.
- Percentil: proporción empírica de ventanas válidas con media <= la media del episodio.

| Rank | t0 UTC | Ventana 6 h | Media | Mediana | Máximo | Valores horarios | Percentil |
|---:|---|---|---:|---:|---:|---|---:|
| 1 | 2019-11-08T10:00:00Z | 2019-11-08T05:00:00Z–2019-11-08T10:00:00Z | 165.083 | 172.143 | 202.217 | 131.52, 160.37, 183.91, 201.95, 202.22, 110.52 | 100.00% |
| 2 | 2020-09-18T11:00:00Z | 2020-09-18T06:00:00Z–2020-09-18T11:00:00Z | 125.477 | 106.371 | 206.164 | 79.20, 85.13, 127.61, 206.16, 199.84, 54.92 | 99.97% |
| 3 | 2020-08-14T11:00:00Z | 2020-08-14T06:00:00Z–2020-08-14T11:00:00Z | 98.441 | 84.972 | 175.320 | 67.41, 132.51, 175.32, 96.59, 73.35, 45.46 | 99.93% |
| 4 | 2019-04-02T19:00:00Z | 2019-04-02T14:00:00Z–2019-04-02T19:00:00Z | 69.745 | 66.759 | 84.655 | 59.17, 68.39, 64.98, 84.65, 76.15, 65.13 | 99.87% |
| 5 | 2020-04-30T11:00:00Z | 2020-04-30T06:00:00Z–2020-04-30T11:00:00Z | 64.948 | 68.431 | 79.579 | 56.90, 64.01, 73.09, 79.58, 72.85, 43.25 | 99.82% |
| 6 | 2020-11-11T10:00:00Z | 2020-11-11T05:00:00Z–2020-11-11T10:00:00Z | 64.009 | 64.319 | 102.969 | 35.40, 61.69, 66.95, 72.50, 102.97, 44.54 | 99.81% |
| 7 | 2020-07-07T10:00:00Z | 2020-07-07T05:00:00Z–2020-07-07T10:00:00Z | 63.525 | 62.157 | 94.019 | 46.03, 43.50, 54.65, 94.02, 73.29, 69.66 | 99.80% |
| 8 | 2020-05-22T07:00:00Z | 2020-05-22T02:00:00Z–2020-05-22T07:00:00Z | 62.188 | 61.892 | 76.945 | 50.27, 55.27, 76.94, 68.51, 69.73, 52.39 | 99.78% |
| 9 | 2019-06-18T11:00:00Z | 2019-06-18T06:00:00Z–2019-06-18T11:00:00Z | 56.570 | 56.638 | 59.807 | 56.75, 53.80, 57.31, 55.22, 59.81, 56.53 | 99.69% |
| 10 | 2019-08-26T17:00:00Z | 2019-08-26T12:00:00Z–2019-08-26T17:00:00Z | 55.614 | 52.599 | 93.775 | 42.09, 49.11, 63.67, 93.77, 56.08, 28.95 | 99.69% |

## Verificación del timestamp solicitado

`2019-11-08 10:00 UTC` aparece como candidato natural: media de 6 h **165.082500**, ranking global **1** de 15362.
Fue seleccionado dentro del top 10 separado: **sí, rank 1**.
