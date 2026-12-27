# Predicción horaria de PM₂,₅ en desarrollo. Corrida 2

La configuración de esta corrida se fijó en `14a207f), después de examinar los resultados de `b2ead4f`. Se aplicó la §4.6 de [la revisión del manuscrito](https://github.com/diegoBaez-F/tesis_maestria/commit/0fd8d1c884d41b83f9ae1424c0b5907dc2f9d631). La [corrida 1](corrida_1/INFORME.md) conserva íntegros su informe y sus tablas. La comparación entre corridas caracteriza las mismas validaciones de desarrollo y no constituye una evaluación en el período de prueba.

## Comparaciones en las tres validaciones

| Horizonte | Referencia RMSE de N1 | Referencia MAE de N1 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | Persistencia | Persistencia | Cresta, Árboles absolutos | Árboles cuadrados, Árboles absolutos | — | — |
| 3 | Persistencia | Ciclo de medianas | Cresta, Árboles cuadrados, Árboles absolutos | Árboles absolutos | — | — |
| 6 | Ciclo de medias | Ciclo de medianas | Cresta, Árboles cuadrados, Árboles absolutos | — | Árboles absolutos (3 h) | — |
| 12 | Ciclo de medias | Ciclo de medianas | Árboles cuadrados, Árboles absolutos | Árboles absolutos | — | — |
| 24 | Ciclo de medias | Ciclo de medianas | Árboles absolutos | Árboles absolutos | — | — |

Se muestran las familias que cumplen el criterio para cada nivel frente a su comparador inmediato. Los retrasos de detección se indican entre paréntesis. Las diferencias se expresan como error del nivel evaluado menos error del comparador.

## Desarrollo validado

| h | Ref. RMSE | C N1 | C N2 | C N3 | C N4 | A N1 | A N2 | A N3 | A N4 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6,193 | 5,868 | 5,866 | 5,870 | 5,869 | 6,057 | 5,911 | 5,894 | 5,958 |
| 3 | 10,950 | 9,409 | 9,387 | 9,389 | 9,362 | 8,915 | 8,800 | 8,835 | 8,858 |
| 6 | 11,199 | 10,766 | 10,705 | 10,714 | 10,657 | 10,531 | 10,361 | 10,312 | 10,272 |
| 12 | 11,203 | 11,051 | 11,087 | 11,081 | 11,074 | 10,966 | 10,925 | 10,948 | 10,928 |
| 24 | 11,244 | 11,079 | 11,071 | 11,014 | 11,017 | 11,120 | 11,073 | 11,079 | 11,080 |

RMSE en µg/m³. C indica cresta y A indica árboles cuadrados. Para N3 y N4 se muestran detecciones con tres horas de retraso.

| h | Ref. MAE | Absolutos N1 | Absolutos N2 | Absolutos N3 | Absolutos N4 |
|---|---|---|---|---|---|
| 1 | 2,471 | 2,251 | 2,225 | 2,226 | 2,234 |
| 3 | 4,369 | 3,466 | 3,419 | 3,443 | 3,448 |
| 6 | 4,364 | 3,913 | 3,918 | 3,902 | 3,916 |
| 12 | 4,355 | 4,078 | 4,040 | 4,037 | 4,031 |
| 24 | 4,369 | 4,155 | 4,106 | 4,103 | 4,113 |

## Validación complementaria

| h | Ref. RMSE | C N1 | C N2 | C N3 | C N4 | A N1 | A N2 | A N3 | A N4 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7,139 | 6,901 | 6,913 | 6,868 | 6,880 | 6,257 | 6,318 | 6,342 | 6,386 |
| 3 | 10,586 | 9,560 | 9,251 | 9,322 | 9,347 | 8,420 | 8,610 | 8,380 | 8,247 |
| 6 | 9,824 | 10,878 | 10,231 | 10,670 | 11,480 | 9,619 | 10,006 | 9,600 | 9,838 |
| 12 | 9,816 | 11,406 | 10,583 | 10,002 | 11,083 | 9,929 | 10,364 | 10,802 | 10,478 |
| 24 | 9,835 | 11,647 | 10,987 | 10,348 | 10,699 | 10,312 | 9,843 | 9,786 | 10,608 |

RMSE en µg/m³. C indica cresta y A indica árboles cuadrados. Para N3 y N4 se muestran detecciones con tres horas de retraso.

| h | Ref. MAE | Absolutos N1 | Absolutos N2 | Absolutos N3 | Absolutos N4 |
|---|---|---|---|---|---|
| 1 | 2,772 | 2,514 | 2,559 | 2,568 | 2,526 |
| 3 | 4,943 | 3,871 | 3,886 | 3,878 | 4,686 |
| 6 | 4,938 | 4,461 | 4,524 | 4,467 | 4,428 |
| 12 | 4,941 | 5,037 | 4,755 | 5,029 | 5,005 |
| 24 | 4,947 | 4,972 | 4,947 | 4,694 | 4,711 |

## Temporada de quemas y eventos regionales

Los episodios y sus fechas son idénticos a los de la corrida 1. En las validaciones principales, la temporada de quemas sólo está representada en la primera división. El criterio de tres validaciones no es evaluable en ese subconjunto. La tabla muestra el contraste N4 frente a N2 durante inicio o permanencia en los eventos regionales de la validación complementaria, con tres horas de retraso y sus intervalos del 95 %.

| h | Casos en las divisiones | Casos complementarios | Cresta ΔRMSE | Árboles cuadrados ΔRMSE | Árboles absolutos ΔMAE |
|---|---|---|---|---|---|
| 1 | 7 | 184 | −0,168 [−0,480, 0,220] | −0,812 [−2,666, 2,325] | 0,414 [−0,029, 0,965] |
| 3 | 7 | 184 | −0,727 [−1,542, 0,944] | −0,858 [−1,907, 6,449] | −0,851 [−1,570, 0,221] |
| 6 | 7 | 184 | −1,199 [−2,540, 1,775] | 0,245 [−0,193, 1,168] | 0,113 [−0,465, 0,821] |
| 12 | 7 | 184 | 0,624 [−0,036, 1,897] | −0,296 [−1,757, 0,008] | −0,903 [−1,323, −0,141] |
| 24 | 5 | 184 | 0,550 [−1,008, 1,840] | −0,695 [−2,937, −0,064] | 0,383 [−0,212, 1,607] |

Las tablas de métricas y ganancias contienen el contraste de seis horas de retraso, las demás fases, las horas fuera de episodios y la comparación fuera de temporada.

## Cambios respecto de la corrida 1

| h | Familia en corrida 2 | Nivel | Retraso | Comparador anterior | Comparador actual | Corrida 1 | Corrida 2 |
|---|---|---|---|---|---|---|---|
| 1 | Cresta | N1 | 0 | persistencia | persistencia | no | si |
| 3 | Cresta | N1 | 0 | persistencia | persistencia | si | si |
| 6 | Cresta | N1 | 0 | persistencia | ciclo_media | si | si |
| 12 | Cresta | N1 | 0 | persistencia | ciclo_media | si | no |
| 1 | Árboles cuadrados | N2 | 0 | N1 | N1 | no | si |
| 3 | Árboles cuadrados | N1 | 0 | persistencia | persistencia | si | si |
| 3 | Árboles cuadrados | N3 | 6 | N2 | N2 | si | no |
| 6 | Árboles cuadrados | N1 | 0 | persistencia | ciclo_media | si | si |
| 6 | Árboles cuadrados | N3 | 3 | N2 | N2 | si | no |
| 6 | Árboles cuadrados | N4 | 6 | N2 | N2 | si | no |
| 12 | Árboles cuadrados | N1 | 0 | persistencia | ciclo_media | si | si |
| 1 | Árboles absolutos | N1 | 0 | persistencia | persistencia | no | si |
| 1 | Árboles absolutos | N2 | 0 | N1 | N1 | no | si |
| 3 | Árboles absolutos | N1 | 0 | persistencia | ciclo_mediana | si | si |
| 3 | Árboles absolutos | N2 | 0 | N1 | N1 | no | si |
| 3 | Árboles absolutos | N3 | 6 | N2 | N2 | si | no |
| 6 | Árboles absolutos | N1 | 0 | persistencia | ciclo_mediana | si | si |
| 6 | Árboles absolutos | N3 | 3 | N2 | N2 | si | si |
| 6 | Árboles absolutos | N4 | 6 | N2 | N2 | si | no |
| 12 | Árboles absolutos | N1 | 0 | persistencia | ciclo_mediana | si | si |
| 12 | Árboles absolutos | N2 | 0 | N1 | N1 | no | si |
| 24 | Árboles absolutos | N1 | 0 | persistencia | ciclo_mediana | no | si |
| 24 | Árboles absolutos | N2 | 0 | N1 | N1 | no | si |

Los cambios comparan criterios, referencias y selecciones coherentes con pérdidas distintas. En la variante absoluta también cambia la pérdida de ajuste de los árboles. Las tres validaciones principales se usaron para seleccionar la configuración de cada corrida.

El mayor descenso de MAE frente a persistencia a 1 h fue del 13,3 %. La auditoría temporal registró 12 alertas con la regla del 10 %.

## Controles y reproducción

Se reconstruyeron los datos de abril de 2019 a abril de 2020 y se cotejaron exactamente con los productos de la corrida 1. Las pruebas de corte y la auditoría de una hora se ejecutaron de nuevo. La comparación de RMSE utiliza en cada réplica los mismos casos para ambas predicciones y calcula ambas raíces antes de restar. En el criterio absoluto se comparan los MAE pareados. Se mantuvieron las particiones, las ventanas candidatas, las semillas, los niveles, los dos retrasos y las reglas de episodios.

Desde la raíz del repositorio de análisis, con el entorno `env_asu`:

```bash
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=2 MKL_NUM_THREADS=1
exp=EXPERIMENTOS/PREDICCION_HORARIA
tmp_corrida=$(mktemp -d)
python "$exp/preparar.py" --curados /home/dbaez/pm25_ml_experiment/03_data_curated --temporal "$tmp_corrida"
python "$exp/ajustar.py" --temporal "$tmp_corrida" --salida "$exp/tablas" --procesos 16
python "$exp/evaluar.py" --temporal "$tmp_corrida" --salida "$exp/tablas"
python "$exp/auditar.py" --temporal "$tmp_corrida" --salida "$exp"
python "$exp/comparar.py"
(cd "$exp" && sha256sum -c SHA256SUMS.txt && cd corrida_1 && sha256sum -c SHA256SUMS.txt)
```

Las [referencias de N1](tablas/referencias_n1.tsv) contienen los errores de selección por división. Las [métricas](tablas/metricas.tsv) distinguen población, temporada, fase, tipo de evento y panel. Los [contrastes](tablas/ganancias.tsv) incluyen los intervalos, y la [comparación de corridas](tablas/comparacion_corridas.tsv) alinea los cambios de criterio. Los [eventos](tablas/eventos_evaluacion.tsv), la [prueba temporal](CONTROL_TEMPORAL.json) y la [auditoría a 1 h](AUDITORIA_1H.json) acompañan a la [configuración](configuracion.json).
