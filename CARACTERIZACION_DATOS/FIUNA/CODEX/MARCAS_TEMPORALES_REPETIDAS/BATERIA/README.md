# Batería de Estacion11 y duración de las rachas

**M005 es atípica si sus 111 registros ocurrieron dentro de los 60 min entre las marcas vecinas y la batería se comportó como en los tramos ordinarios comparables.** En las ventanas más largas sí se observan descensos de 83 a 79, pero el perfil completo de M005 tampoco apareció en una ventana ordinaria de 550 min. La batería aporta una comparación de plausibilidad empírica. La duración física queda indeterminada.

## Referencia ordinaria

Se reutilizaron los tres CSV de Estacion11, su reconstrucción temporal candidata y las 40 rachas del expediente precedente. Los tramos ordinarios exigen filas adyacentes, ID consecutivos, marcas candidatas separadas cinco minutos y dos lecturas numéricas de batería. Se cortó el tramo al llegar a una racha o a una discontinuidad. La unidad de análisis es un punto de la escala original del CSV. «Carga aparente», «descarga aparente» y «estable» indican signo positivo, negativo o nulo del cambio neto durante los 60 minutos ordinarios precedentes. Son descripciones de la lectura, pues el modo eléctrico de la batería carece de un indicador independiente en estos registros.

En 266.440 pasos ordinarios de cinco minutos hubo 237.047 lecturas sin cambio (89,0 %), 14.820 descensos y 14.573 subidas. De los descensos, 14.137 fueron de una unidad, 657 de dos, 25 de tres y uno de cuatro. Este último muestra que un descenso rápido es posible en la serie de referencia global.

**Primer descenso de al menos el nivel indicado respecto de la lectura inicial.** Cada celda muestra mediana en minutos entre los inicios que alcanzaron el umbral y fracción que lo alcanzó dentro de 12 h. El denominador comprende los inicios con 12 h ordinarias continuas hacia delante y una hora ordinaria hacia atrás.

| Descenso | Carga aparente (62.562 inicios) | Descarga aparente (85.460) | Estable (68.813) |
|---:|---:|---:|---:|
| 1 unidad | 280 min · 58,2 % | 60 min · 91,1 % | 40 min · 91,2 % |
| 2 unidades | 400 min · 50,1 % | 140 min · 81,0 % | 130 min · 82,5 % |
| 3 unidades | 460 min · 43,3 % | 220 min · 70,8 % | 215 min · 74,8 % |
| 4 unidades | 480 min · 36,9 % | 300 min · 60,4 % | 310 min · 64,2 % |

Las ventanas se solapan. Los porcentajes son frecuencias descriptivas y los inicios no son réplicas independientes. La mediana condicional solo resume los casos que alcanzaron el descenso. [TIEMPOS_DESCENSO.tsv](TIEMPOS_DESCENSO.tsv) añade cuartiles, horizontes de comprobación, referencias restringidas al nivel 83 y al mes de abril de 2020, y la sensibilidad al usar 30 minutos en la clasificación previa. [CAMBIOS_5MIN.tsv](CAMBIOS_5MIN.tsv) conserva la distribución de saltos por año.

## Rachas y vecindad

En 35 de las 40 rachas la batería termina por debajo de su nivel inicial, en cuatro termina igual y en una termina por encima. Veintiséis descienden sin ninguna subida. De las 2.240 transiciones entre filas internas, 2.125 conservan la lectura, 100 bajan y 15 suben. La batería coincide con la primera lectura del bloque en 31 de los 40 vecinos anteriores y con la última en 38 de los 40 vecinos posteriores. Los tramos ordinarios completos de una hora existen en 23 casos antes y en 23 después. En la hora anterior el cambio está entre −1 y +1, mientras que en la posterior está entre −1 y +5. [RACHAS.tsv](RACHAS.tsv) distingue falta de una hora continua y cambio nulo.

### M005

El vecino anterior marca 83, igual que la primera lectura de M005. Dentro de la racha se alcanzan 82, 81, 80 y 79 por primera vez a **3, 42, 62 y 102 pasos de ID** desde la primera fila. El vecino posterior marca 79. La hora ordinaria anterior tiene cambio neto cero y la posterior baja una unidad. M039 presenta un descenso de 83 a 79 con las primeras llegadas en 4, 42, 60 y 100 pasos de ID, aunque incluye dos subidas. La similitud se observa en orden de adquisición y no establece una escala temporal.

| Referencia desde 83 en 2020 | Inicios con cobertura | Alcanzan 79 o menos | Terminan en 79 | Terminan en 79 sin subidas |
|---|---:|---:|---:|---:|
| 60 min · todas las fases | 5.915 | 0 | 0 | 0 |
| 550 min · todas las fases | 5.495 | 913 | 67 | 0 |
| 60 min · fase previa estable | 2.063 | 0 | 0 | 0 |
| 550 min · fase previa estable | 1.922 | 408 | 31 | 0 |

Los 60 min son el intervalo completo entre anclas, de modo que representan un límite para la hipótesis de que todas las filas ocurrieron entre ellas. Los 550 min son la separación entre la primera y la última fila si se asignan cinco minutos por ID. En la referencia de 2020 con inicio en 83 y 12 h de seguimiento, el menor tiempo observado para alcanzar 79 o menos fue 245 min. En abril fue 275 min. El cero de ocurrencias en 60 minutos se conserva al restringir a abril y al usar 30 minutos para clasificar la fase previa. [M005_REFERENCIAS.tsv](M005_REFERENCIAS.tsv) incluye estos estratos.

El contraste favorece una duración de varias horas frente a una hora **si** la racha responde como los tramos ordinarios desde el mismo nivel. El perfil monotónico completo carece de un análogo observado a 550 min. Cambios del régimen de adquisición o del estado eléctrico podrían alterar la relación entre la lectura y el tiempo. La comparación tampoco resuelve la incompatibilidad entre las dos anclas ya documentada para M005.

## Figuras y reproducción

- [Tiempos de primer descenso por nivel y fase](figuras/01_tiempos_de_descenso.pdf).
- [M005, sus vecinos y la comparación con M039 por ID](figuras/02_m005_y_vecinos.pdf).
- [Cambios netos dentro de las rachas y en las horas ordinarias vecinas](figuras/03_rachas_y_vecinos.pdf).

Ejecutar desde este directorio con Python, NumPy, pandas, Matplotlib y pytz.

```bash
python estudiar_bateria.py --salida /tmp/fiuna_bateria
```

El [script](estudiar_bateria.py) verifica las huellas de los tres CSV y coteja los ID, valores, marcas y anclas con los archivos precedentes. Las duraciones comparadas se mantienen como hipótesis.
