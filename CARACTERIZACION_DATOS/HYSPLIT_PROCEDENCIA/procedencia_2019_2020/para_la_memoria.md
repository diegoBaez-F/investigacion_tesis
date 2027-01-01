# Traslado a la memoria: aire que pasó por fuegos
Propuesta para revisión del autor. Nada de esto está incorporado al manuscrito. Fuente de los números: `informe.md`.

## Período completo en Resultados (propuesta revisada el 2027-01-01)
Se presentan los dos tramos, separados. Una versión anterior de este plan proponía retirar mayo–diciembre de 2020 por ser la prueba de la predicción horaria; se corrige porque describir esos meses no altera la prueba si los modelos ya están fijados.
- Diseño de la predicción: `0fd8d1c` (27/12/2026). Selección de ventanas e hiperparámetros, solo con desarrollo: `38ecc57` (27/12/2026). Ambos son anteriores a esta comparación (31/12/2026).
- Condición: no cambiar entradas, modelos ni selección a partir de lo visto en mayo–diciembre de 2020. Un cambio posterior se declara y la prueba deja de ser independiente para él.
- En Metodología basta una oración: la configuración se fijó antes de caracterizar el PM2,5 de ese período.

## Dónde va cada cosa
| Contenido | Lugar propuesto | Estado |
|---|---|---|
| Dispersión hacia atrás: 1.200 partículas, 120 h, GDAS1; horas de paso sobre celdas con fuego | Metodología, «Trayectorias retrospectivas y conectividad fuente–receptor». Hoy solo describe trayectorias de 48 h | Falta redactar |
| Comparación a igual mes, hora y viento; control con fuegos del otro año; intervalos por bloques de 5 días | Metodología, «Ventilación y exposición a focos de incendio» | Falta redactar |
| Índice de humo: emisiones GFAS por sensibilidad HYSPLIT; se usa solo su orden | Metodología, misma subsección | Falta redactar |
| PM2,5 y AOD con y sin paso por fuegos; figura `fig_paso_por_fuegos` | Resultados, después de «Asociaciones con la meteorología y los focos de incendio» | Números listos |
| Índice frente a humo en METAR, visibilidad y AOD; figura `fig_indice_y_humo_observado` | Resultados, a continuación | Números listos |
| Historias físicas de los episodios (fichas) | Resultados, subsección nueva por decidir | E05 con ficha; E01–E04 sin ficha única |
| Qué sostiene la procedencia regional y qué no | Discusión, sección nueva. Hoy solo trata WRF–CHIMERE | Falta redactar |

Las dos figuras muestran ambos tramos y sirven como están.

## Afirmaciones que los datos sostienen
Abril 2019 – abril 2020:
- A igual mes, hora y viento, el PM2,5 fue 1,85 veces mayor cuando el aire había pasado por fuegos (1,51–2,22). Con los fuegos del otro año el cociente fue 1,17 (1,00–1,36).
- El AOD fue 0,150 mayor (0,054–0,253), sin diferencia demostrada frente al control.
- El índice de humo distinguió las horas con humo anotado (AUC 0,87; 0,69–0,96) y con visibilidad menor de 8 km (0,82; 0,70–0,90), y se relacionó con el AOD (Spearman 0,56 dentro del mes).

Mayo – diciembre de 2020:
- El PM2,5 fue 1,82 veces mayor con paso por fuegos (1,41–2,30) y el AOD 0,117 mayor (0,032–0,262). Ninguno supera de forma demostrada al control.
- El índice distinguió las horas con humo anotado (AUC 0,91; 0,79–0,97) y con visibilidad menor de 8 km (0,94; 0,86–0,97), y se relacionó con el AOD (Spearman 0,43 dentro del mes).

## Lo que no debe afirmarse
- Causa, ni fracción de humo en el PM2,5.
- Que el AOD supere al control, en ningún tramo, ni el PM2,5 en el segundo.
- Que el índice sea una concentración: solo se usa su orden.

## Límites que conviene declarar
- Humo anotado en 15 días del primer tramo y 18 del segundo; 22 de las 37 horas del primero son de marzo de 2020 y 76 de las 121 del segundo, de septiembre de 2020.
- Las historias E01–E04 se conocían antes de fijar las reglas y esos días están incluidos.
- GDAS1 tiene 1° de resolución y no representa circulaciones locales.
- GFAS disponible no cubre toda la región de procedencia.
- El paso con fuegos del otro año también se relaciona con el AOD (Spearman 0,21 dentro del mes): parte de la relación puede venir de la ruta o la época.
