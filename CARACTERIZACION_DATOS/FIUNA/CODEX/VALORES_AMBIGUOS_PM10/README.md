# Contexto de los 94 registros ambiguos de PM₁₀ de FIUNA

Se ordenan las filas por UTC candidato y comienza un grupo nuevo cuando pasan más de seis horas entre dos registros ambiguos consecutivos. El agrupamiento permite leer conjuntamente registros próximos. No atribuye los grupos a episodios atmosféricos comunes. La ventana de cada figura va de seis horas antes de la primera marca a seis horas después de la última. No se amplió ninguna ventana.

El script lee los CSV originales y reaplica en memoria los cortes ya comprobados de la hipótesis horaria candidata, por estación y número de línea. El eje usa UTC candidato. La tabla de registros conserva la fecha escrita y la asignada. Se conservaron ambas filas ambiguas cuando compartían una marca, incluida la que el producto intermedio publicado descartó al resolver duplicados. Los 94 textos se cotejaron por archivo, línea y fecha.

En la parte superior se muestran las tres fracciones de cada estación afectada. Los diamantes naranjas sitúan exclusivamente el valor candidato del PM₁₀ ambiguo, quitando el primer punto del texto, y no se enlazan a la línea de PM₁₀ observado. En el centro se muestra el PM₁₀ de las demás estaciones, en dos grupos cuando son más de cinco. Abajo se muestra la humedad de las estaciones afectadas con lecturas disponibles. Las líneas solo conectan marcas contiguas válidas separadas cinco minutos. Las ausencias quedan abiertas. La franja tenue abarca desde el primer al último registro ambiguo del grupo, y una línea vertical indica un grupo de marca única.

Los paneles de concentración de una figura comparten escala y límites en µg/m³. Para hacer visibles simultáneamente los registros ordinarios y los extremos, la escala es lineal hasta 10 µg/m³ y logarítmica por encima. El límite superior se ajusta entre acontecimientos. No se imputó, suavizó ni corrigió por humedad.

La tabla ACONTECIMIENTOS.tsv incluye también los límites de la ventana y el rango de candidatos. REGISTROS_AMBIGUOS.tsv conserva los 94 textos, sus candidatos y los valores hermanos de la misma fila.

## Reproducción

Desde este directorio, con el Python de env_asu, indicándole una carpeta de salida separada:

~~~sh
python -B graficar_acontecimientos.py "$(realpath ..)" /ruta/a/salida
~~~

## Acontecimientos

| Figura | Primer y último candidato en UTC | Registros | Estaciones afectadas |
|---|---|---:|---|
| [E01](figuras/E01_2020-01-29.pdf) | 29/01/2020 21:00–30/01/2020 02:40 | 5 | Estacion2, Estacion3, Estacion6, Estacion7 |
| [E02](figuras/E02_2020-03-05.pdf) | 05/03/2020 22:20 | 1 | Estacion7 |
| [E03](figuras/E03_2020-03-18.pdf) | 18/03/2020 22:10–22:15 | 2 | Estacion2, Estacion7 |
| [E04](figuras/E04_2020-07-07.pdf) | 07/07/2020 09:10 | 1 | Estacion11 |
| [E05](figuras/E05_2020-08-14.pdf) | 14/08/2020 06:30–09:50 | 9 | Estacion1, Estacion3, Estacion6 |
| [E06](figuras/E06_2020-09-17.pdf) | 17/09/2020 07:05 | 1 | Estacion3 |
| [E07](figuras/E07_2020-09-18.pdf) | 18/09/2020 06:50–10:35 | 34 | Estacion6, Estacion7, Estacion8, Estacion10, Estacion11 |
| [E08](figuras/E08_2020-11-17.pdf) | 17/11/2020 12:35 | 1 | Estacion9 |
| [E09](figuras/E09_2021-04-17.pdf) | 17/04/2021 05:05–07:55 | 4 | Estacion8, Estacion11 |
| [E10](figuras/E10_2021-06-08.pdf) | 08/06/2021 06:50–08:25 | 4 | Estacion3, Estacion8 |
| [E11](figuras/E11_2021-06-10.pdf) | 10/06/2021 07:05–10:25 | 13 | Estacion7, Estacion8 |
| [E12](figuras/E12_2021-07-16.pdf) | 16/07/2021 07:45–13:55 | 9 | Estacion7, Estacion11 |
| [E13](figuras/E13_2021-08-30.pdf) | 30/08/2021 13:10 | 1 | Estacion9 |
| [E14](figuras/E14_2021-09-13.pdf) | 13/09/2021 15:20 | 1 | Estacion3 |
| [E15](figuras/E15_2021-11-10.pdf) | 10/11/2021 13:55 | 1 | Estacion9 |
| [E16](figuras/E16_2021-11-26.pdf) | 26/11/2021 05:10–05:40 | 5 | Estacion10 |
| [E17](figuras/E17_2021-12-21.pdf) | 21/12/2021 15:55 | 1 | Estacion9 |
| [E18](figuras/E18_2021-12-24.pdf) | 24/12/2021 12:10 | 1 | Estacion9 |
