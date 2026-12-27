# Predicción horaria de PM₂,₅ en desarrollo

La ejecución emplea el protocolo de la §4.6 y la configuración congelada en `a87ac9f` antes de ajustar. Comprende las tres divisiones de desarrollo y la validación complementaria de septiembre–octubre de 2019. Los resultados de las tres divisiones corresponden a las mismas validaciones empleadas para la selección. La complementaria examina la temporada de quemas con el entrenamiento de abril a agosto y los hiperparámetros congelados tras esa selección.

## Comparación principal

La tabla identifica qué familia cumple el criterio en el conjunto de estaciones. N1 se compara con persistencia y los demás niveles con su antecesor. Los casos comunes van de 45.832 a 1 h a 45.119 a 24 h. El contraste de seis horas de retraso se muestra solo para los niveles con focos.

| Horizonte | N1 frente a persistencia | N2 frente a N1 | N3 frente a N2, retraso 3 h | N4 frente a N3, retraso 3 h | N3 frente a N2, retraso 6 h | N4 frente a N3, retraso 6 h |
|---|---|---|---|---|---|---|
| 1 h | — | — | — | — | — | — |
| 3 h | Cresta y árboles | — | — | — | Árboles | — |
| 6 h | Cresta y árboles | — | Árboles | — | — | — |
| 12 h | Cresta y árboles | — | — | — | — | — |
| 24 h | — | — | — | — | — | — |

A 3 h, los árboles N3 con retraso de 6 h redujeron el MAE en 0,040 µg/m³ respecto de N2, con IC del 95 % de −0,055 a −0,024. A 6 h, con retraso de 3 h, la reducción fue de 0,050 µg/m³, con IC de −0,075 a −0,026. Los árboles N4 con retraso de 6 h cumplieron la comparación acumulada frente a N2 a 6 h (−0,090 µg/m³, IC de −0,170 a −0,015). El incremento N4 respecto de N3 en ese contraste tuvo IC de −0,103 a +0,019. El ciclo horario obtuvo el menor MAE de todas las configuraciones a 6, 12 y 24 h, tanto en el desarrollo validado como en la validación complementaria.

En Cerrito hubo resultados adicionales. A 1 h cumplieron los árboles N1 frente a persistencia y cresta N2 frente a N1. A 3 h cumplieron los árboles N1 y N3 con retraso de 6 h. A 6 h cumplieron ambas familias N1 y los árboles N3 con retraso de 6 h. A 12 h cumplieron ambas familias N1 y los árboles N2. A 24 h cumplieron los árboles N4 frente a N3 con retraso de 3 h. Las diez estaciones con registro desde 2019 reprodujeron la tabla de comparaciones adyacentes.

## Expectativas y episodios

- A 1 h, la mejor reducción del MAE en el conjunto de estaciones fue de 6,8 % para los árboles N2 en la tercera validación. En el conjunto agrupado, su MAE fue 2,365 µg/m³ frente a 2,471 de persistencia. La reducción agrupada fue de 4,3 %. Ningún nivel cumplió el criterio principal a ese horizonte.
- Entre 3 y 12 h, N2 quedó por encima de N1 en MAE en todas las divisiones para los árboles a 6 h y para cresta a 12 h. A 12 h los árboles N2 mejoraron en las tres divisiones, con un intervalo conjunto de −0,208 a +0,012 µg/m³. La excepción por emplazamiento fue Cerrito, donde los árboles N2 cumplieron a 12 h.
- La temporada de quemas quedó representada en las divisiones principales por una fracción de la primera validación. En sus eventos regionales se dispuso de 5 a 7 estaciones–hora de inicio o permanencia, según el horizonte. La comparación de N4 con N2 durante esos episodios no fue evaluable con el criterio de tres validaciones. En la complementaria hubo 184 casos regionales de inicio o permanencia por horizonte entre 6 y 24 h. N4 redujo el MAE frente a N2 a 6 y 12 h y lo aumentó a 24 h en ambas familias y retrasos. Todos los intervalos de esos contrastes incluyeron el cero.
- Fuera de la temporada de quemas hubo ganancias que contradicen la expectativa de escaso aporte. En eventos regionales, cresta N4 frente a N2 con retraso de 3 h cumplió a 6 y 12 h, con diferencias de −0,820 y −0,851 µg/m³. A 12 h también cumplieron ambas familias con retraso de 6 h. En todas las horas fuera de la temporada, los árboles N4 con retraso de 6 h cumplieron a 6 h (−0,100 µg/m³).

Las tres validaciones principales reunieron 41 eventos, 36 regionales. La complementaria reunió 10, de los cuales 9 fueron regionales. Las fases, los errores, las anticipaciones, las omisiones y las falsas alarmas se presentan en [métricas](tablas/metricas.tsv). Las diferencias pareadas, sus intervalos y los recuentos por división están en [ganancias](tablas/ganancias.tsv). Las duraciones y simultaneidades están en [eventos de evaluación](tablas/eventos_evaluacion.tsv).

## Controles

Se verificaron por perturbación seis orígenes, incluidas fronteras de validación, y ambas ventanas. También se comprobó el corte al minuto de FIRMS en ambas latencias. A 1 h se reconstruyeron 252 casos por validación desde los registros horarios, se cotejó la persistencia con la última hora admisible y se comprobó que cambiar las observaciones de validación no afecta las entradas de entrenamiento. Ninguna configuración alcanzó el umbral del 10 % para la alerta. Los controles demuestran la separación por marcas nominales. La recepción efectiva de observaciones y la disponibilidad operativa de las reconstrucciones quedan indeterminadas. [Prueba temporal](CONTROL_TEMPORAL.json) · [Auditoría de una hora](AUDITORIA_1H.json)

La selección y el ajuste produjeron 40 configuraciones elegidas y 240 evaluaciones de ajustes finales. Se verificaron el número de árboles, la profundidad máxima y el mínimo de casos por hoja en todos los árboles utilizados. Los conjuntos seleccionados tuvieron entre 57 y 228 árboles. La validación 2 tiene 14.400 casos a 1 h en el panel principal y 15.801 en el panel de modelos con persistencia, que incluye casos para los que no existe ciclo horario, como los de Campus UNA. El ciclo sin separación por bloque permitió mantener octubre en la validación complementaria. [Selección](tablas/seleccion.tsv) · [Ajustes y cobertura](tablas/ajustes.tsv)

Entorno de ejecución: CPU de `cluster`, Python 3.11.14, LightGBM 4.6.0, scikit-learn 1.8.0, NumPy 2.4.1, pandas 2.3.3 y PyArrow 18.1.0. Se usaron 12 procesos y dos hilos por ajuste de árboles.

## Reproducción

Desde la raíz de `investigacion_tesis`, con el entorno `env_asu`:

```bash
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=2 MKL_NUM_THREADS=1
exp=EXPERIMENTOS/PREDICCION_HORARIA
tmp_corrida=$(mktemp -d)
python "$exp/preparar.py" --curados /home/dbaez/pm25_ml_experiment/03_data_curated --temporal "$tmp_corrida"
python "$exp/ajustar.py" --temporal "$tmp_corrida" --salida "$exp/tablas" --procesos 12
python "$exp/evaluar.py" --temporal "$tmp_corrida" --salida "$exp/tablas"
python "$exp/auditar.py" --temporal "$tmp_corrida" --salida "$exp"
(cd "$exp" && sha256sum -c SHA256SUMS.txt)
```

Los insumos y sus reglas de corte provienen del [expediente de información disponible](../../CARACTERIZACION_DATOS/INFORMACION_DISPONIBLE/INFORME.md). El directorio temporal contiene entradas derivadas y pronósticos por caso para la verificación. El repositorio contiene los resúmenes, la prueba temporal y los scripts. Los archivos TSV utilizan `NA` para cantidades sin soporte.
