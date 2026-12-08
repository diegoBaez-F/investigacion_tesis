# Marcas temporales consecutivamente repetidas en FIUNA

Se examinaron los 32 CSV en orden de adquisición. Un grupo es una racha máxima de filas consecutivas con la misma marca UTC candidata, ID distintos y al menos un desacuerdo numérico observado entre dos ID. Se aplicaron en memoria las 94 normalizaciones aceptadas de PM₁₀ y la consolidación previa de coincidencias completas de siete campos, conservando la primera fila y los vínculos de procedencia. Ninguna de las 1.432 filas consolidadas pertenece a las rachas aquí contabilizadas. En M032, tres pares coinciden en los cuatro campos disponibles y carecen de datos meteorológicos. Si se consolidaran también esas coincidencias parciales, quedarían 2.277 registros en los mismos 40 grupos.

## Distribución

**40 grupos, 2.280 registros y 36 fechas UTC candidatas**, todos en Estacion11. Los bloques tienen de 6 a 111 filas.

| Mes UTC candidato | Grupos | Registros |
|---|---:|---:|
| 2020-04 | 8 | 717 |
| 2020-05 | 5 | 419 |
| 2020-06 | 1 | 99 |
| 2020-07 | 4 | 42 |
| 2020-09 | 5 | 50 |
| 2020-10 | 5 | 62 |
| 2020-11 | 11 | 823 |
| **2020** | **39** | **2.212** |
| 2021-05 | 1 | 68 |
| **Total** | **40** | **2.280** |

Los ID crecen en los 40 grupos, incluidas las transiciones con sus anclas. Son consecutivos en 39. En M022 falta el ID 143817 entre 143816 y 143818. Las tablas por [estación y año](RESUMEN_ESTACION_ANIO.tsv), [fecha](RESUMEN_FECHAS.tsv) y [longitud](RESUMEN_LONGITUD.tsv) permiten localizar los resultados. [REGISTROS.tsv](REGISTROS.tsv) conserva los valores y sus referencias a filas e ID originales.

## Anclas y colisiones

Para cada ID del bloque se calculó una marca desde cada vecino inmediato, desplazando la marca del vecino cinco minutos por unidad de diferencia de ID. Se verificó si las dos propuestas coinciden y si sus marcas ya están ocupadas por otras filas de la misma estación fuera del bloque, sobre las series candidatas consolidadas.

- **4 casos compatibles con ambas anclas y sin colisiones**, M021, M023, M028 y M030, con 33 registros. Las cuatro propuestas tampoco colisionan entre sí. La compatibilidad es interna al modelo de cinco minutos por ID.
- **3 casos con propuestas de anclas discrepantes y ambas libres de colisiones**, M019, M020 y M029. Las alternativas difieren en 20, 20 y 15 minutos, respectivamente.
- **33 casos con colisiones desde cualquiera de las dos anclas**. La [tabla por grupo](GRUPOS.tsv) conserva ambas ventanas, las colisiones y las marcas vecinas.

### M005, los 111 registros del 27 de abril de 2020

Las filas físicas **33990–34100**, ID **110090–110200**, registran **02:15** en el reloj original y **06:15** en la UTC candidata. Las anclas candidatas son **06:10** (ID 110089) y **07:10** (ID 110201). Hay **60 min** entre anclas, frente a **560 min** a cinco minutos por ID. La hipótesis desde el ancla anterior asigna **06:15–15:25 del 27 de abril**. Desde la posterior asigna **21:55 del 26 de abril–07:05 del 27**. Cada alternativa colisiona con 100 marcas ajenas al bloque.

Por orden de ID, PM₁ y PM₂,₅ fluctúan entre 11,729–14,969 y 13,880–17,729 µg/m³. PM₁₀ abarca 14,229–31,079 µg/m³ y presenta un salto máximo de 16,480 µg/m³ entre ID sucesivos, frente a una mediana de 1,345. La batería varía de 79 a 83 en la escala original, con salto máximo de una unidad. Las medianas de salto de PM₁ y PM₂,₅ se parecen a las de sus vecinos de cinco minutos (0,640 frente a 0,640 y 0,800 frente a 0,829 µg/m³, respectivamente). El máximo de PM₁₀ supera al de esos vecinos (16,480 frente a 11,440 µg/m³). La variación es observable en orden de ID. Su separación efectiva en tiempo físico queda indeterminada.

## Continuidad y contraste meteorológico

Se calcularon saltos absolutos entre ID consecutivos, saltos de entrada y salida y una referencia de hasta 12 filas a cada lado, usando como referencia pares de ID consecutivos separados cinco minutos por la marca candidata. La [tabla de continuidad](CONTINUIDAD_MEDICIONES.tsv) presenta resultados por variable y grupo. Los 2.280 registros contienen PM₁, PM₂,₅, PM₁₀ y batería. Temperatura, humedad relativa y presión están ausentes en todos ellos. Las series hermanas aportan contexto para cada ventana hipotética. En M005 muestran enfriamiento durante el tramo nocturno propuesto desde el ancla posterior y calentamiento en el tramo diurno propuesto desde el ancla anterior. El [cotejo meteorológico](CONTRASTE_METEOROLOGICO.tsv) registra la cobertura de las hermanas y la falta de pares con Estacion11, que impide comprobar una evolución meteorológica común.

## Figuras y reproducción

Cada PDF muestra primero las marcas original, candidata e hipotéticas y las mediciones en orden de ID. La segunda página compara PM₂,₅, PM₁₀ y meteorología con las estaciones hermanas en la UTC candidata. El sombreado indica cada ventana hipotética y la línea punteada, la marca repetida candidata.

- [M005 · 111 filas, anclas incompatibles y colisiones](figuras/01_estacion11.pdf).
- [M030 · 10 filas, ambas anclas coinciden y dejan libres las posiciones](figuras/02_dos_anclas.pdf).
- [M019 · 12 filas, dos propuestas distintas libres de colisiones](figuras/03_anclas_discrepantes.pdf).

Ejecutar desde este directorio con Python, NumPy, pandas, Matplotlib y pytz.

```bash
python estudiar_marcas.py --salida /tmp/fiuna_marcas_repetidas
```

El script verifica las huellas archivadas de los 32 CSV y coteja en ellos las correspondencias de los insumos de consolidación. Las asignaciones hipotéticas se conservan como evidencia para discutir los grupos.
