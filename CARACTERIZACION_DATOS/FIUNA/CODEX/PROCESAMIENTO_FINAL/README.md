# Transformación del intermedio al producto final FIUNA

**Fuentes rectoras.** `CorrectionCalculation.ipynb`, única celda de 525 líneas y salida guardada. Recalde, Bernal, Rincón y Stalder (2026), *Data in Brief* 66, 112752, [artículo](https://doi.org/10.1016/j.dib.2026.112752), §6, Tabla 2 (p. impresa 6 / PDF 6), y §7.4, pasos 2–4 (p. impresa 9 / PDF 9, inspección visual). [Depósito v1](https://doi.org/10.17632/7zxs93dv42.1). Para este cotejo, «intermedio» significa exclusivamente `processed_data.csv` y «final» significa `processed_final_20251216_173316.csv`.

## Flujo efectivo y disponibilidad

| Etapa y líneas de la celda | Operación y columnas | Qué información utiliza |
|---|---|---|
| Carga, 10–35 y 465–469 | Lee `DATETIME_UTC` como fecha y normaliza su zona a UTC. | Transformación de la etiqueta, sin usar otras filas. La etiqueta indica tiempo de observación bajo la convención del depósito. |
| Suplemento, 37–154 y 471–472 | Para códigos que contienen `11`, solicita `Hourly(Point(-27.3333,-58.7333,70), inicio, fin)`. Lee solo `temp` y `rhum`, asigna UTC y remuestrea de una hora a cinco minutos con interpolación lineal sin límite explícito. Une por marca exacta y rellena solo celdas faltantes de temperatura y HR. Reincorpora Estacion11 al final. | Usa la consulta retrospectiva sobre todo el intervalo. Dentro de cada par de horas, los valores entre ambas usan la hora posterior. Ni el CSV ni el notebook registran horas de publicación de las entradas horarias o banderas de procedencia. |
| Interpolación, 156–200 y 474–475 | Por estación, ordena cronológicamente y completa por separado PM₂,₅, PM₁₀, temperatura, HR y presión mediante `interpolate(method='linear', limit=36, limit_direction='both')`. Escribe columnas `_INTERPOLATED`. | Cada hueco interior usa los dos extremos. La extrapolación constante inicial usa el primer dato posterior. La terminal usa el dato anterior. Un valor original preserva su dependencia previa, incluida la meteorología suplementaria. |
| Humedad, 202–250 y 477–478 | Combina PM interpolado y HR interpolada a la misma marca. Escribe PM₂,₅ y PM₁₀ `_CORRECTED`. No modifica PM₁ ni recalcula concentraciones con temperatura, presión o batería. | Operación puntual sobre esas entradas. Puede heredar información futura de PM o de HR. |
| Remuestreo con spline, 252–308 | Función definida, **sin llamada** en el flujo efectivo. Sus instrucciones de spline y arrastre no intervienen en este producto. | Sin efecto en el CSV. |
| Media móvil, 310–339 y 481–482 | Aplica una media centrada de 288 filas con al menos 144 valores no nulos a `MP2.5_INTERPOLATED` y `MP10_INTERPOLATED`. | En la retícula, la ventana interior para una etiqueta $t$ cubre $t-12$ h a $t+11$ h 55 min inclusive, sin exigir que los 144 datos válidos sean consecutivos. Hereda además la dependencia de los extremos usados para interpolar PM. |
| AQI, 341–407 y 484–485 | Usa las dos medias móviles de PM **interpolado**. Transforma por tramos, redondea, clasifica por separado. | Hereda la ventana centrada y el uso posterior de la interpolación. El AQI publicado no depende del suplemento de humedad ni de la corrección higroscópica. |
| Exportación, 412–453 y 488–490 | Selecciona las columnas disponibles, retira la etiqueta de zona sin cambiar la hora UTC y guarda UTF‑8 con BOM. | Operación de formato. Se omiten las medias móviles porque el exportador busca nombres `_CORRECTED_24H_AVG`, mientras la función crea `_INTERPOLATED_24H_AVG`. |

La condición de disponibilidad operativa tiene dos componentes. La regla matemática puede requerir marcas posteriores a $t$, y una marca anterior o igual a $t$ puede conocerse más tarde por transmisión, publicación o revisión. El depósito permite identificar la primera dependencia y no dispone de los relojes necesarios para probar la segunda.

### Límite de interpolación

Para un bloque interior de $k$ nulos entre $x_0$ y $x_{k+1}$, la posición $j$, de 1 a $k$, recibe $x_0+(x_{k+1}-x_0)j/(k+1)$ **si $j\leq36$ o $k+1-j\leq36$**. Por ello se rellenan los $k$ valores hasta $k=72$. Si $k>72$, se rellenan 36 valores en cada extremo con la recta definida por ambos bordes, dejando nulo el centro. No se recorta el intervalo de cálculo de la pendiente a tres horas. En los extremos de la serie, si hay un único ancla, se copia dicha ancla hasta 36 posiciones. Una serie enteramente nula permanece nula. El límite de tres horas de la llamada equivale a 36 **filas** en cada dirección. Para los huecos, $5k$ minutos mide el tiempo representado por las filas nulas, mientras la separación de las observaciones que los encierran es $5(k+1)$ minutos. El paso 2 del artículo describe una regla de huecos completos que difiere de la implementada.

### Corrección de humedad

Sea $P$ el PM interpolado en µg/m³ y $r$ la HR interpolada como número porcentual, por ejemplo 90 para 90 %. Con ambos valores presentes y $r>80$, el notebook ejecuta

```text
P_corregido = P / exp(0,25 (r − 40)).
```

En las demás filas conserva $P$ y, si falta $P$, el resultado es nulo. El valor $r=80$ no entra en la rama exponencial. El exponente es adimensional y el coeficiente operativo es 0,25 por punto porcentual, por lo que la división conserva la unidad de masa por volumen. La función declara por defecto 0,014, pero la llamada efectiva pasa 0,25. La expresión comentada en la celda carece de efecto. El artículo imprime $P/[1+0{,}014(r-40)]$, con referencia del 40 % y el mismo umbral. Por ejemplo, a 90 % el factor de retención es 0,5882 según el artículo y $3{,}727\times10^{-6}$ en la ejecución reconstruida. El paso por 80 % produce un salto: por la derecha el factor del notebook tiende a $e^{-10}\approx 4{,}540\times10^{-5}$.

La Tabla 2 cita [4], Crilley et al. (2018), *Atmos. Meas. Tech.* 11, 709–720, [DOI](https://doi.org/10.5194/amt-11-709-2018). El ejemplar local, §3.3, pp. impresas 715–717 / PDF 7–9, ecuaciones (4)–(5), utiliza una relación κ–Köhler con actividad acuosa $r/100$, densidades y un parámetro estimado, distinta de ambas expresiones de Recalde y del notebook. El §7.4 de Recalde remite a [5], Hojaiji et al. (2017), [DOI](https://doi.org/10.1109/SAS.2017.7894056), cuya fórmula no se cotejó en texto completo. La referencia [6], [Alphasense AAN 003, pp. 1–2](https://www.alphasense.com/-/media/project/oneweb/oneweb/alphasense/products/application-notes/aan_003_app-note_v0.pdf?revision=b7d514f2-48da-4bbb-ba26-6f52bf52896b), versa sobre la respuesta de sensores electroquímicos de oxígeno. Esa nota no sustenta el ajuste de PM aquí observado. La concordancia numérica de una fórmula con el CSV establece su uso, sin evaluar su validez metrológica.

### AQI y esquema de salida

La fórmula del notebook es $I=I_l+(I_h-I_l)$C-C_l$/(C_h-C_l)$. El artículo, p. 9, imprime $C-C_l$ en el denominador, aunque el texto declara interpolación entre puntos de corte. El [documento EPA de septiembre de 2018](https://www.airnow.gov/sites/default/files/2020-05/aqi-technical-assistance-document-sept2018.pdf), §II, Ec. 1 y Tabla 5, pp. impresas 9–10 / PDF 13–14, emplea la diferencia entre puntos de corte y prescribe truncar PM₂,₅ a una décima y PM₁₀ a entero antes del cálculo. El notebook prescinde de ese truncamiento, selecciona la primera rama cuyo extremo superior contiene a $C$, rechaza negativos y nulos, y redondea el índice con Pandas. Une las dos bandas altas de la tabla EPA en un solo tramo y prolonga ese último tramo por encima de su extremo superior si $C$ lo supera.

| Banda AQI | PM₂,₅, µg/m³ | PM₁₀, µg/m³ |
|---|---:|---:|
| 0–50 | 0–12,0 | 0–54 |
| 51–100 | 12,1–35,4 | 55–154 |
| 101–150 | 35,5–55,4 | 155–254 |
| 151–200 | 55,5–150,4 | 255–354 |
| 201–300 | 150,5–250,4 | 355–424 |
| 301–500 | 250,5–500,4 | 425–604 |

Las categorías se calculan del índice redondeado, usando 50, 100, 150, 200 y 300 como límites superiores y `No data` cuando falta. El producto conserva cadencia de cinco minutos. No contiene agregación horaria, ninguna media móvil exportada, índice combinado, región, banderas de interpolación/corrección ni excedencias diarias. Se distinguen del archivo observado los componentes mencionados en la Tabla 2 o en el paso 4 del artículo. La exportación histórica que aparece en la salida guardada usa otro nombre y carpeta, pero comparte el sufijo de ejecución 20251216_173316.

## Correspondencia numérica y procedencia meteorológica

La reconstrucción conserva las **3.090.138 claves estación–UTC** y el orden del producto. La única reorganización de bloques es mover Estacion11 al final, lo que cambia la posición de 3.010.950 filas. El resto de las variables base es idéntico cuando se compara por clave. Sobre las columnas cotejadas independientemente, 50 celdas difieren en la representación flotante, con diferencia absoluta máxima de $5{,}421\times10^{-20}$. Con tolerancia absoluta $10^{-11}$ y relativa $2\times10^{-14}$ no hay discrepancias ni cambios en el patrón de nulos. Los AQI redondeados y sus categorías coinciden por completo.

**Estacion11.** El intermedio carece de temperatura, HR y presión para las 286.121 filas de esa estación. La salida guardada del notebook declara 23.843 horas Meteostat y 286.105 sustituciones por variable. El final coincide con esos conteos. Su temperatura y HR base contienen 23.843 anclas horarias consecutivas de 2019-04-13 16:00 a 2022-01-01 02:00 UTC. La interpolación lineal desde las anclas publicadas reproduce exactamente sus 286.105 valores no nulos para cada campo. Las 262.262 marcas interiores no horarias usan el extremo de la hora siguiente. Las columnas `_INTERPOLATED` completan otras 16 posiciones para cada campo, cinco al inicio con la primera ancla y once al final con la última. La presión de Estacion11 permanece íntegramente nula. Las mediciones de las demás estaciones no reciben suplemento externo.

El artículo identifica Cerrito, Benjamín Aceval como punto de referencia. La salida de `Map.ipynb` sitúa Estacion11 en −24,9546°, −57,5448°. El punto pasado a Meteostat (−27,3333°, −58,7333°, 70 m de altitud) dista aproximadamente **290 km** en arco de círculo máximo. La prueba local y sin conexión con Meteostat 1.6.8, usando los catálogos y datos en caché, selecciona 87166 (Corrientes Aero.) y 87155 (Resistencia Aero.). La llamada con `Point` no fija el ID de una sola estación, y el notebook no exporta los indicadores de fuente o de datos modelados. Las estaciones que contribuyeron efectivamente a cada hora del archivo histórico quedan sin identificación independiente.

Faltan en la caché anual local los archivos que esa implementación solicita para 2021–2022 de esos identificadores. En el tramo 2019–2020 verificable, el cálculo sin red reproduce 180.949 valores de temperatura de 180.949 comparados. Para HR difieren 15.157 valores de 180.949, hasta 2,5 puntos porcentuales, por lo que la caché parcial no reproduce íntegramente el insumo histórico. Los scripts distinguen esta prueba independiente de la reconstrucción **condicionada** a la meteorología base del CSV final. Bajo esa condición, las columnas meteorológicas interpoladas y las de PM corregido de Estacion11 coinciden exactamente. Esta limitación no afecta la comprobación independiente de su PM interpolado, medias centradas y AQI, que se calculan a partir del PM del intermedio. El ensayo con caché local no descarga datos.

## Efectos sobre cobertura y granulometría

| Variable | Celdas nulas en el intermedio | Suplemento externo a 5 min | Interpolación de segundo paso | Nulos después |
|---|---:|---:|---:|---:|
| PM₂,₅ | 194.091 | 0 | 169.620 | 24.471 |
| PM₁₀ | 194.184 | 0 | 169.713 | 24.471 |
| Temperatura | 465.274 | 286.105 | 154.698 | 24.471 |
| Humedad relativa | 465.274 | 286.105 | 154.698 | 24.471 |
| Presión atmosférica | 465.274 | 0 | 154.682 | 310.592 |

`huecos_por_duracion.tsv` cuenta posiciones reconstruidas por variable, estación, año local derivado, longitud original del hueco y tipo de borde, después del suplemento cuando corresponde. `reconstrucciones_anuales.tsv` separa el suplemento externo. Todos los valores PM reconstruidos usan un ancla posterior. En cada fracción, una corrida de 71 filas vacías se llena completa y en ocho corridas de más de 72 se rellenan 576 posiciones en total, 72 por corrida. Por ejemplo, el hueco de Estacion10 entre 22/10 y 22/11 de 2020 tiene 8.819 posiciones. Se mantienen 8.747 nulas en el centro. El ajuste de los bordes usa la recta entre las dos observaciones que encierran el hueco entero. Para la primera posición reconstruida de ese hueco, el ancla derecha está 30 días, 14 horas y 55 minutos después.

**Periodicidad de 2020.** Las 138.540 posiciones antes vacías en huecos de cuatro lecturas reciben un valor interpolado en ambas fracciones, incluyendo las 116.500 de huecos iniciados en julio–septiembre. De las 138.540 posiciones, 32.307 también pasan por la rama exponencial. El producto final conserva las columnas PM₂,₅ y PM₁₀ base con sus nulos originales. La desaparición del patrón concierne a la disponibilidad de valores en las columnas derivadas.

**Ceros y orden granulométrico.** Se conservan 34.667 tripletas en cero y la racha de 73 marcas de Estacion3. Se añaden 12 ceros por cada fracción interpolada al completar huecos entre ceros. El ajuste de humedad preserva los ceros. La rama exponencial se activa en 951.480 posiciones por fracción, 935.593 positivas y 15.887 ceros. En las positivas activadas, el factor observado de retención abarca de $3{,}059\times10^{-7}$ a $4{,}517\times10^{-5}$. El PM₁ queda en la escala original. Entre PM₂,₅ y PM₁₀ aparecen siete inversiones después de interpolar por separado y se conservan después de corregir. Se cuentan además 898.076 posiciones con PM₁ base superior a PM₂,₅ corregido. Esa desigualdad compara columnas con tratamientos diferentes y no describe el orden de las lecturas originales.

**Transiciones.** Los cambios ya presentes en las columnas observadas siguen visibles al interpolar y, en varias ventanas, sus magnitudes se modifican por la humedad. En Estacion3, la mediana de PM₁₀−PM₂,₅ en 14 días pasa de 0,600 a 0 en el intermedio y de 0,371 a 0 en las columnas corregidas. En Estacion6, la mediana previa de 2,415 se convierte en 2,435 al interpolar y en 0,000127 al corregir, mientras la posterior sigue en cero. En Estacion4, la mediana posterior al 20/04/2020 pasa de 0,010 intermedio a $4{,}03\times10^{-7}$ corregido. Las diez anclas reutilizan el expediente previo y se examinan en ventanas contiguas de 7 y 14 días alrededor de cada instante. Cambian tanto el conjunto de pares disponibles como sus magnitudes. Las cifras describen la sensibilidad del registro al procesamiento.

**Media móvil y AQI.** Bajo la base de PM interpolado se reproducen 3.065.675 índices disponibles por fracción. Como control del insumo efectivo, manteniendo la regla de cálculo y cambiando solo la entrada a PM corregido, 1.899.070 índices comparables de PM₂,₅ y 1.716.661 de PM₁₀ cambiarían. Se trata de un contraste para identificar la dependencia de la columna publicada.

## Reproducción y archivos

```bash
# Opcional: reconstruir el tramo de caché para cotejo independiente parcial.
python -B intentar_meteostat_local.py /home/dbaez/.meteostat/cache /tmp/meteo_2019_2020.csv --fin 2020-12-31T23:59
python -B auditar.py '/ruta/al/directorio-con-data-y-notebooks' \
  ../TRANSICIONES_GRANULOMETRICAS_RAW/ventanas.tsv \
  /home/dbaez/biblioteca_tesis/medicion_atmosferica/Recalde2026.pdf \
  /ruta/aislada/tablas --meteo-local /tmp/meteo_2019_2020.csv
python -B verificar.py /ruta/aislada/tablas --meteo-local /tmp/meteo_2019_2020.csv
python -B graficar.py /ruta/aislada/tablas /ruta/aislada/figuras
```

La opción de caché es prescindible para el cotejo condicionado y para la reconstrucción independiente del PM y AQI. Se usa el entorno local `env_asu`. `EJECUCION.txt`, `VERIFICACION.txt` y `CONTROL_METEOSTAT.txt` conservan los resultados y localizadores. `cotejo_columnas.tsv` da por estación el alcance de cada igualdad, incluidos los elementos meteorológicos condicionados. `periodicidad_2020.tsv`, `granulometria_anual.tsv`, `transiciones.tsv` y `correccion_y_aqi.tsv` documentan efectos sobre las concentraciones y el AQI. `ejemplos_series.tsv` conserva extractos puntuales para el PDF vectorial. Sus puntos base son las lecturas originales retenidas en el intermedio, según el cotejo previo del [procesamiento intermedio](../PROCESAMIENTO_INTERMEDIO/README.md).

La investigación se limita al depósito y a la prueba meteorológica local. Los CSV originales, intermedios y finales permanecen intactos.
