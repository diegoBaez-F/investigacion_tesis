# Tamaño efectivo y grados de libertad con las cuatro particiones

Actualiza las cifras de la §4.6.4 del manuscrito para las particiones y el nivel N4 vigentes. Usa solo el desarrollo (abril de 2019 a abril de 2020), en CPU y sin ajustar modelos. Las funciones son las del [diagnóstico anterior](../INFORME.md), importadas sin cambios.

## Índice de humo para la predicción

`indice_humo_prediccion.py` toma las 9.504 dispersiones archivadas del desarrollo y reemplaza la emisión de los días todavía no publicados por la del último día disponible, `W_{min(d(h), δ(t))}`. La emisión del día D se usa desde las 07 UTC de D+1: `δ(t) = d(t)-1` desde las 07 UTC y `d(t)-2` antes de esa hora. No se ejecutó HYSPLIT. El índice retrospectivo, recalculado en la misma pasada, coincide con la serie archivada en las 9.504 horas. La correlación de Spearman entre ambos índices es 0,891. En una primera versión, que usaba `d(t)-1` a toda hora, era 0,924; las dos versiones coinciden desde las 07 UTC y difieren en 2.581 de los 2.772 orígenes anteriores a esa hora. Dos orígenes (10/9/2019, 06 y 07 UTC) se comprobaron con un cálculo directo. El cálculo tardó unos 3 min con 48 procesos. Las 07 UTC proceden de la documentación de GFAS v1.2 del ECMWF (datos garantizados a esa hora), conocida por el resumen de un buscador: la página (https://confluence.ecmwf.int/x/to1CBQ) rechazó el acceso automático y falta su lectura directa.

## Tamaño efectivo

Error absoluto de la persistencia, pesos de Bartlett espaciotemporales y truncamiento a 168 h, en estaciones–hora equivalentes.

| Bloque | 1 h | 3 h | 6 h | 12 h | 24 h |
|---|---:|---:|---:|---:|---:|
| Desarrollo (96.132 casos comunes) | 1.492 | 1.022 | 789 | 714 | 725 |
| Validación 1 · 1 sep – 28 oct 2019 | 515 | 305 | 177 | 113 | 101 |
| Validación 2 · 29 oct – 31 dic 2019 | 307 | 216 | 157 | 131 | 129 |
| Validación 3 · ene – feb 2020 | 381 | 184 | 118 | 81 | 146 |
| Validación 4 · mar – abr 2020 | 360 | 284 | 222 | 193 | 238 |

Las validaciones 2 a 4 son las antiguas 1 a 3 y sus 210 valores por método, junto con los del desarrollo, se reproducen. El rango de las validaciones pasa de 81–381 a 81–515. Con el error cuadrático, que corresponde a la métrica principal, el desarrollo equivale a 4.358 casos a 1 h y a entre 1.297 y 2.501 a plazos mayores, y las validaciones a entre 162 y 1.044.

En la validación 1, el ciclo por bloque de meses carece de datos de entrenamiento en octubre: 7.200 casos comunes a 1 h, que suben a 13.920 con la media de todos los meses prevista en el manuscrito.

## Grados de libertad

Desarrollo, horizonte de 1 h, ventana de 48 h, detecciones con retraso de 3 h. N4 reemplaza las tres sumas en ruta por el índice de humo.

| Cobertura | N4 | λ = 0 | 0,01 | 0,1 | 1 | 10 | 100 |
|---|---|---:|---:|---:|---:|---:|---:|
| Completa | anterior | 75 | 71,99 | 56,65 | 27,22 | 7,12 | 1,79 |
| Completa | índice de humo | 73 | 70,06 | 55,17 | 26,61 | 6,98 | 1,78 |
| 75 % y mediana | anterior | 83 | 72,00 | 56,66 | 27,23 | 7,12 | 1,79 |
| 75 % y mediana | índice de humo | 81 | 70,07 | 55,18 | 26,62 | 6,98 | 1,78 |

La cifra del manuscrito corresponde a ventanas completas, igual que la anterior. Con 75 % de cobertura, completar huecos rompe la dependencia exacta entre la historia y sus medias y diferencias, y el valor sin penalización sube a 81; con λ = 1 no cambia.

Para λ > 0 se reproducen los 3.200 valores anteriores que se conservan. Para λ = 0 se reproducen 278 de 400 y los demás difieren en una unidad: la tolerancia anterior, cercana a la precisión de máquina, contaba a veces como rango un autovalor nulo con ruido de redondeo. Aquí se exige 1e-10 del autovalor máximo. El menor conservado es 1e-7 y el mayor descartado 1e-13. El 75 anterior no estaba afectado; el 83 de la tabla figuraba como 84 en el archivo anterior.

## Reproducción

Desde la raíz de `investigacion_tesis`, con el Python de `env_asu` y `OMP_NUM_THREADS=1`:

```bash
D=CARACTERIZACION_DATOS/INFORMACION_DISPONIBLE/cuatro_particiones
python $D/indice_humo_prediccion.py --procesos 48
python $D/recalcular.py casos
python $D/recalcular.py grados --curados /home/dbaez/pm25_ml_experiment/03_data_curated --procesos 24
```
