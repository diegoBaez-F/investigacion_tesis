# Paso 3: decisiones fijadas antes de calcular humo y de abrir observaciones

1. Llegadas: 2019-09-01 00 a 2019-09-21 23 UTC (504). La llegada t representa la hora [t-1h, t].
2. CONTROL y SETUP.CFG del paso 2; malla -17.5 -57.5, 45x45, 0.5°; niveles 100 500 1000 2000 3000 5000 m; promedios horarios.
3. Vientos: aug19.w4, w5, sep19.w1, w2, w3 en todas. Las llegadas del 21 a las 22 y 23 h agregan sep19.w4
   (w3 termina el 21 a las 21 UTC; sin w4 la corrida aborta).
4. Celdas HYSPLIT centradas en el nodo (verificado con volcado de partículas). El píxel GFAS que cae sobre
   un borde se reparte por área entre las celdas que toca.
5. Q = pm2p5fire x área esférica del píxel (R = 6371 km) x 3600, según el día UTC en que empieza la hora fuente.
6. H = apt del mismo día y píxel, en m sobre el suelo. Si es 0, falta o < 500: 500. Si > 5000: 5000.
7. S = media de 0 a H ponderada por espesor; la capa cortada por H aporta su fracción.
8. Humo = 1e9 x suma(Q x S). Solo emisiones dentro del recorte GFAS disponible (10.15°S a 36.55°S, 73.95°O a 43.05°O).
9. Media diaria de humo del día d: llegadas d 01 a d+1 00, que cubren [d 00:00, d+1 00:00), igual que las
    observaciones. El 21 usa 23 (la llegada 22 00 no está en el encargo); la llegada 01 00 queda en la serie
    horaria pero no entra en ninguna media. (Enmendado antes de calcular humo y de abrir observaciones.)
10. Observaciones: red LME-FIUNA (producto intermedio D, columnas utc y pm25), solo 2019-09-01 a 2019-09-21 UTC.
    Media horaria por estación en [h, h+1) con al menos 6 lecturas; mediana entre todas las estaciones con dato;
    media diaria de esas medianas, solo días con al menos 18 horas.
11. Spearman entre medias diarias. Criterio fijado por el autor: si es menor que 0.4, se detiene.
