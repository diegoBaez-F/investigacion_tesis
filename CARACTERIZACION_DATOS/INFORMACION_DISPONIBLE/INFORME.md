# Información disponible para la predicción horaria de PM₂,₅

Diagnóstico del diseño de la §4.6 del manuscrito, commit `24710f8`. Se examinaron las tres divisiones de desarrollo, el desarrollo completo y la validación secundaria de septiembre–octubre de 2019. El producto FIUNA de desarrollo contiene 96.423 estaciones–hora válidas de abril de 2019 a abril de 2020. Cada origen y cada inicio de hora objetivo es anterior al 1 de mayo de 2020 UTC. Se calcularon los errores de las tres referencias del diseño y el espectro de las matrices de entrada.

## Resultados

**Casos comunes a las tres referencias.** Cada cifra cuenta estaciones–hora con objetivo observado y las tres referencias disponibles.

| División y fase | 1 h | 3 h | 6 h | 12 h | 24 h |
|---|---:|---:|---:|---:|---:|
| 1 · entrenamiento | 48.888 | 48.888 | 48.888 | 48.888 | 48.888 |
| 1 · validación | 15.360 | 15.340 | 15.310 | 15.250 | 15.130 |
| 2 · entrenamiento | 64.248 | 64.248 | 64.248 | 64.248 | 64.248 |
| 2 · validación | 14.400 | 14.380 | 14.350 | 14.290 | 14.170 |
| 3 · entrenamiento | 80.060 | 80.060 | 80.060 | 80.060 | 80.060 |
| 3 · validación | 15.352 | 15.330 | 15.297 | 15.231 | 15.099 |
| Desarrollo | 96.132 | 96.132 | 96.132 | 96.132 | 96.132 |
| Secundaria · entrenamiento | 34.968 | 34.968 | 34.968 | 34.968 | 34.968 |
| Secundaria · validación | 7.200 | 7.180 | 7.150 | 7.090 | 6.970 |

El ciclo por estación y bloque carece de perfil de Campus UNA en la validación 2 y de su perfil abril–septiembre en la validación 3. En la validación secundaria, el entrenamiento cubre abril–agosto y los casos comunes se concentran en septiembre. El informe registra las dos alternativas de ciclo y la sensibilidad a los orígenes de frontera en [la tabla de referencias alternativas](tablas/sensibilidad_referencias.tsv). Los MAE de persistencia a 1 h en casos comunes fueron 2,52, 1,94 y 2,78 µg/m³ en las tres validaciones. A 6 h fueron 6,04, 4,38 y 7,33 µg/m³. A 24 h la referencia del día anterior y la persistencia coinciden sobre los casos comunes, porque ambas emplean la última hora cerrada disponible cuando esa hora fue observada.

**Tamaño efectivo.** La tabla muestra la estimación espaciotemporal con pesos de Bartlett para el error absoluto, en unidades de estaciones–hora equivalentes. Cada celda muestra 24 h / 168 h de truncamiento.

| División y fase | 1 h | 3 h | 6 h | 12 h | 24 h |
|---|---:|---:|---:|---:|---:|
| 1 · entrenamiento | 2.072 / 1.111 | 1.445 / 715 | 1.141 / 530 | 1.020 / 461 | 1.004 / 444 |
| 1 · validación | 373 / 307 | 262 / 216 | 185 / 157 | 164 / 131 | 226 / 129 |
| 2 · entrenamiento | 2.269 / 1.197 | 1.542 / 797 | 1.152 / 603 | 1.009 / 538 | 1.154 / 527 |
| 2 · validación | 714 / 381 | 417 / 184 | 295 / 118 | 204 / 81 | 399 / 146 |
| 3 · entrenamiento | 2.733 / 1.242 | 1.844 / 829 | 1.387 / 636 | 1.206 / 575 | 1.414 / 584 |
| 3 · validación | 514 / 360 | 353 / 284 | 276 / 222 | 240 / 193 | 279 / 238 |
| Desarrollo | 3.254 / 1.492 | 2.203 / 1.022 | 1.667 / 789 | 1.454 / 714 | 1.697 / 725 |

En el desarrollo a 6 h, con truncamiento a 168 h, se obtuvieron 789 casos efectivos para el error absoluto con Bartlett espaciotemporal, 561 con pesos rectangulares y 6.200 al conservar solo la dependencia temporal. El error firmado dio 73.031 con Bartlett espaciotemporal. A 1 h el cálculo firmado alcanza 440.595 frente a 96.401 observados. Los incrementos de persistencia de una serie horaria continua se compensan al sumarse, por lo que el tamaño efectivo de su media firmada puede superar el conteo nominal. Para interpretar la precisión del MAE se muestran los tamaños derivados del error absoluto. Se conservan la [ACF](tablas/autocorrelacion.tsv), la [correlación espacial](tablas/correlacion_estaciones.tsv) y los [tamaños por estimador](tablas/casos_efectivos.tsv).

**Eventos regionales.** Se aplica el umbral de concentración de cada estación y el P75 de exposición ponderada a 500 m, con retraso nominal de 3 h.

| División y fase | Eventos | Con exposición alta | Sin exposición alta |
|---|---:|---:|---:|
| 1 · entrenamiento | 64 | 26 | 38 |
| 1 · validación | 6 | 3 | 3 |
| 2 · entrenamiento | 86 | 34 | 52 |
| 2 · validación | 6 | 4 | 2 |
| 3 · entrenamiento | 100 | 48 | 52 |
| 3 · validación | 29 | 27 | 2 |
| Desarrollo | 129 | 61 | 68 |
| Secundaria · entrenamiento | 46 | 17 | 29 |
| Secundaria · validación | 10 | 8 | 2 |

El P90 urbano supletorio para Campus UNA en validación 2 cambia el conteo a 11 eventos, 5 con exposición alta. En todo el desarrollo se cuentan 61 eventos con exposición alta en alguna hora a 500 m, 50 si se exige en el inicio y 67 si se acepta en cualquiera de las tres alturas. El [catálogo de eventos](tablas/eventos.tsv) contiene fechas, duración y simultaneidad. El [catálogo por estación](tablas/rachas.tsv) conserva los tramos que lo componen.

**Sensibilidad a perfiles ausentes.** A 1 h, el perfil urbano supletorio aumenta los casos comunes de la validación 2 de 14.400 a 15.813, con MAE del ciclo de 3,54 µg/m³ sobre ese conjunto. En la validación 3, el ciclo sin bloque para los casos sin perfil eleva la cobertura común de 15.352 a 16.072 y da un MAE de 5,66 µg/m³. En la secundaria, la misma variante recupera octubre y eleva la cobertura de 7.200 a 14.640 casos, con MAE del ciclo de 4,95 µg/m³ para septiembre–octubre. Solo en octubre, sobre 7.440 casos comunes, los MAE de persistencia, día anterior y ciclo fueron 2,58, 4,80 y 4,46 µg/m³. Estos errores se refieren a poblaciones de evaluación distintas. A 24 h en la validación 1, admitir orígenes previos a la frontera eleva los casos comunes de 15.130 a 15.360.

**Grados de libertad.** En desarrollo a 1 h, las ventanas completas de 24 h dejan 95.772 casos con objetivo para N1 y 95.661 para N4. Para 48 h resultan 95.174 y 95.063. Con la cobertura del 75 % y mediana, N4 reúne 96.198 y 96.000 casos, respectivamente. La [tabla de soporte](tablas/soporte_entradas.tsv) incluye cada horizonte y bloque. Para un retraso de 3 h, las matrices completas de desarrollo a 1 h arrojan los siguientes grados de libertad efectivos, incluido el intercepto.

| Ventana | Penalización | N1 | N2 | N3 | N4 |
|---|---:|---:|---:|---:|---:|
| 24 h | 0 | 39 | 46 | 48 | 51 |
| 24 h | 0,1 | 30,81 | 36,41 | 38,09 | 40,39 |
| 24 h | 1 | 15,99 | 18,65 | 19,50 | 20,49 |
| 24 h | 10 | 4,49 | 5,06 | 5,24 | 5,47 |
| 48 h | 0 | 63 | 70 | 72 | 75 |
| 48 h | 0,1 | 47,07 | 52,67 | 54,35 | 56,65 |
| 48 h | 1 | 22,73 | 25,39 | 26,23 | 27,22 |
| 48 h | 10 | 6,16 | 6,72 | 6,90 | 7,12 |

La curva completa, su sensibilidad al tratamiento de huecos y las reconstrucciones con retraso de 6 h figuran en [grados de libertad](tablas/grados_libertad.tsv). Las tablas marcan con `NA` las métricas y umbrales que carecen de soporte. Los [casos](tablas/casos.tsv) y los [errores](tablas/referencias.tsv) incluyen el detalle por estación, así como Cerrito (estación 11) y el conjunto de estaciones con registro desde 2019. En errores se incluye también el desglose por mes.

## Convenciones y alcance

**Casos y referencias.** La hora objetivo de horizonte \(h\) empieza en \(t+h-1\), donde \(t\) es el cierre de la última hora de referencia. En entrenamiento se aplicó la desigualdad estricta del manuscrito al cierre del objetivo. En validación se exigió que tanto el origen como el intervalo objetivo se situaran dentro del bloque. La sensibilidad admite orígenes anteriores al bloque con objetivos íntegros en validación. La historia previa al inicio de cada validación se puede usar al emitir. Los meses de las tablas corresponden al inicio UTC del objetivo.

La persistencia toma el último valor horario válido cuya hora ya cerró, con una variante que exige la hora inmediatamente anterior. La referencia del día anterior usa la hora objetivo menos 24 horas. El ciclo usa la mediana de cada estación por hora y bloque abril–septiembre u octubre–marzo, con los datos del calendario de entrenamiento. Se toma el cierre nominal como la primera oportunidad de uso del registro horario, ya que no se dispone de su hora de recepción. Los errores son predicción menos observación. Se informan MAE, RMSE, sesgo y reducción de MAE sobre pares con persistencia. Se presentan los casos disponibles por referencia y la comparación sobre casos comunes. Los errores del entrenamiento y del desarrollo completo describen esos mismos períodos, incluido el ciclo construido en ellos. Para un perfil ausente se cuantificaron dos variantes, la mediana de la propia estación tras agrupar los meses de entrenamiento y el perfil del bloque calculado con las estaciones urbanas 2 a 10.

**Dependencia.** La ACF de Pearson emplea pares de errores con rezagos en la retícula UTC y la matriz espacial usa pares contemporáneos. Para el tamaño efectivo se centra y divide el error firmado por la desviación estándar de su estación en el bloque. Sea \(z_{s,t}\) el error estandarizado, \(Z_t=\sum_s z_{s,t}\) y \(n\) el total estimable. Se obtiene \(n^2/D_L\), con \(D_L=\sum_t Z_t^2+2\sum_{k=1}^{L}w_k\sum_t Z_t Z_{t+k}\) y \(w_k=1-k/(L+1)\). Cada suma usa los términos observados en las dos horas pertinentes. Se repitió el cálculo con el error absoluto, con pesos rectangulares y, por separado, conservando solo las contribuciones de una misma estación. El tamaño efectivo se refiere a la media de errores firmados estandarizados y depende del estimador y del bloque. Los tamaños individuales de los pliegues no se suman, porque los entrenamientos se solapan.

**Eventos y exposición.** Se exige una concentración estrictamente mayor que el P90 de la estación durante seis horas contiguas o más. Un hueco corta la racha. Las rachas se delimitan dentro de cada fase. Las que comparten al menos una hora forman un evento regional, también por encadenamiento. Se registra el número máximo de estaciones en coincidencia real y se señalan los bordes que recortan una racha. Cuando falta P90 propio, la sensibilidad usa el P90 de las observaciones agrupadas de las estaciones 2 a 10. Cada evento tiene exposición alta si alguna de sus horas supera el P75 horario de entrenamiento de la exposición ponderada en la ruta de 500 m. Las alternativas usan la exposición al inicio, la suma sin ponderar a 500 m o cualquiera de las tres alturas con sus P75 respectivos.

Para FIRMS/VIIRS se usaron focos de vegetación. N3 suma potencia en los círculos de 100 y 1.000 km durante las 24 h previas al origen, reteniendo detecciones hasta el corte por latencia. En N4 se aplican el radio de 100 km y la ventana horaria de 24 h de la §4.4.4 en cada punto de paso. La hora exacta de detección debe ser, además, igual o anterior a la hora de arribo menos la latencia. Se cuentan los pares detección–punto, incluso si una detección contribuye en varios puntos. La ponderación física para eventos sigue la expresión de la §4.4.4. FIRMS conserva el instante de detección. Los retrasos de 3 y 6 horas son escenarios nominales y las trayectorias y la meteorología son reconstrucciones.

**Matrices de entrada.** Además de las 24 o 48 horas de PM₂,₅, N1 incluye medias de 3, 6, 12 y 24 h, diferencias del último valor con 1, 3, 6 y 12 h antes, estación como indicador y senos y cosenos del ciclo diario y anual. N2 usa DINAC para viento, temperatura y presión, FIUNA urbana para humedad y ERA5 para altura de la capa límite, en la hora anterior al origen. La dirección se representa como seno y coseno, con ambas componentes nulas en calma. N3 incorpora las dos sumas radiales y N4 las tres sumas en ruta sin ponderar. Se comparó cobertura completa con una opción que exige el último valor y al menos 75 % de la ventana local, calcula las medias recientes con lo disponible y usa la mediana de entrenamiento para completar columnas. Las entradas se centran, se escalan a varianza unitaria y se retiran las columnas constantes. Con autovalores \(d_i\) de \(X^\top X/n\), los grados de libertad son \(1+\sum_i d_i/(d_i+\lambda)\), con intercepto libre y rango numérico en \(\lambda=0\). La geometría temporal es la del horizonte de entrenamiento. La existencia y el valor del objetivo quedan fuera de este cálculo. La cobertura con etiqueta se informa por separado.

## Reproducción

Desde la raíz de `investigacion_tesis`, con el entorno `env_asu`:

```bash
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 conda run -n env_asu python \
  CARACTERIZACION_DATOS/INFORMACION_DISPONIBLE/analizar.py \
  --curados /home/dbaez/pm25_ml_experiment/03_data_curated
(cd CARACTERIZACION_DATOS/INFORMACION_DISPONIBLE && sha256sum -c SHA256SUMS.txt)
```

Ejecución con Python 3.11.14, NumPy 2.4.1, pandas 2.3.3, SciPy 1.17.1 y PyArrow 18.1.0. Se requiere el [producto FIUNA de desarrollo](../FIUNA/CARACTERIZACION_OBSERVACIONAL_MULTIFRACCION_DESARROLLO_2A/productos/horario_desarrollo_2A.parquet), la caché meteorológica del expediente [H1](../FISICA_ATMOSFERICA_H1/INFORME.md) y los parquet locales de FIRMS y HYSPLIT. La lectura de FIUNA verifica primero los límites de todos los grupos del producto de desarrollo. Las lecturas filtradas de meteorología, FIRMS y HYSPLIT devuelven registros anteriores al corte. La reconstrucción usa hasta 72 h previas al inicio como contexto de incendios. La exposición se reconstruye en cada ejecución y se mantiene en memoria.
