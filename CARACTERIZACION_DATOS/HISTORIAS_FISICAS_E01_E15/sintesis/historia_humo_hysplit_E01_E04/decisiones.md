# Decisiones fijadas antes de mirar los valores
1. Serie: paso4 `humo_horario.csv`, sin recalcular las corridas. La llegada t representa [t-1 h, t] y se empareja con la hora de PM2,5 que empieza en t-1 h. Hora local = UTC-4.
2. Ventanas (días locales completos): E01 18-25/07, E02 19-28/08, E03 05-12/09, E04 11-19/09 de 2019.
3. PM2,5: media horaria con >= 6 lecturas; núcleo = mediana de las estaciones 2 a 10; en los picos de Cerrito, también su valor.
4. Picos y mínimos: los ya elegidos en las historias; se omite el que era del modelo (10/09 02 h).
5. Regla: percentil del humo a esa hora dentro de su ventana. Máximo: >= 67 acompaña, <= 33 no acompaña, resto intermedio. Mínimo: al revés.
6. Correlación horaria (Pearson y Spearman) y diaria (Spearman, días locales con >= 18 h de ambas series).
7. Origen: emisión GFAS separada por píxel según país (Natural Earth 10m) y, en Paraguay, Occidental/Oriental; misma suma del paso 4. La suma de regiones debe reproducir la serie.
