# Consolidación preliminar de particiones temporales FIUNA (Alternativa 2A)

21 de diciembre de 2026. Registra la adopción preliminar de la **Alternativa 2A** y la implementación de su manifiesto reproducible en [PARTICIONES_TEMPORALES_FIUNA_2A/](PARTICIONES_TEMPORALES_FIUNA_2A/README.md), en continuidad con [CONSOLIDACION_PRODUCTO_HORARIO_FIUNA.md](CONSOLIDACION_PRODUCTO_HORARIO_FIUNA.md) y [PROPUESTA_PARTICIONES_TEMPORALES_FIUNA.md](PROPUESTA_PARTICIONES_TEMPORALES_FIUNA.md). No se entrenan modelos ni se modifica el manuscrito.

## 1. Decisiones consolidadas

1. **Esquema adoptado preliminarmente (2A):** validación temporal progresiva de tres pliegues expansivos dentro del bloque de desarrollo (`2019-04-01` a `2020-05-01` UTC), con **prueba principal sellada en mayo–diciembre de 2020** (`2020-05-01` a `2021-01-01` UTC) y **2021 reservado para experimentos complementarios** (`2021-01-01` a `2022-01-01` UTC, sin compromiso de uso).
2. **Preservación de `E06`:** el corte del primer pliegue se fija en **`2019-10-29 00:00:00 UTC`**, manteniendo íntegro `E06` (`2019-10-30` a `2019-11-06`, 168 h, Alta GFAS) dentro de `fold_1_validacion`. Los cinco episodios de la temporada 2020 (`E11`–`E15`) quedan 100 % íntegros en `prueba_principal`; únicamente `E08` (`2019-12-28` a `2020-01-04`, Baja GFAS) atraviesa el límite anual entre `fold_1_validacion` (96 h) y `fold_2_validacion` (72 h).
3. **Separación causal exacta por horizonte:** para todo bloque $[a, b)$ y horizonte $h \in \{1, 3, 6, 12, 24\}\text{ h}$, se exige $t_n \ge a$ y $t_n + h\Delta t \le b$ (sin márgenes adicionales arbitrarios), con `pm25_cubre_6 == True` en la hora de referencia y en la hora objetivo. Se distingue formalmente el uso legítimo de historia causal anterior al origen ($t \le t_n$) de la contaminación entre entrenamiento y evaluación (fuga de etiquetas $t_i + h\Delta t > a$, ajuste de transformaciones fuera del bloque de entrenamiento o selección sobre la prueba).
4. **Tratamiento de `Estacion1`:** ausente en `fold_1` y sin datos de ajuste en `fold_2` (arranca el `2020-01-01 03:00 UTC`). En modelos independientes por estación participa desde `fold_3` y en `prueba_principal`; en modelos globales puede analizarse además en `fold_2` como transferencia espacial. Toda evaluación comparativa reportará por separado `nucleo_10_estaciones` y `red_11_estaciones`.

## 2. Tamaños muestrales efectivos base (orígenes elegibles `pm25_cubre_6`)

| Partición y rol | Subconjunto | $h=1$ | $h=3$ | $h=6$ | $h=12$ | $h=24$ | Común 5h |
|---|---|---:|---:|---:|---:|---:|---:|
| `fold_1` entrenamiento (`2019-04-01..2019-10-29`) | Núcleo 10 est. | 49.128 | 49.108 | 49.078 | 49.018 | 48.898 | 48.898 |
| `fold_1` validación (`2019-10-29..2020-01-01`) | Núcleo 10 est. | 15.360 | 15.340 | 15.310 | 15.250 | 15.130 | 15.130 |
| `fold_2` entrenamiento (`2019-04-01..2020-01-01`) | Núcleo 10 est. | 64.488 | 64.468 | 64.438 | 64.378 | 64.258 | 64.258 |
| `fold_2` validación (`2020-01-01..2020-03-01`) | Núcleo 10 est. / E1 | 14.400 / 1.436 | 14.380 / 1.434 | 14.350 / 1.431 | 14.290 / 1.425 | 14.170 / 1.413 | 14.170 / 1.413 |
| `fold_3` entrenamiento (`2019-04-01..2020-03-01`) | Red 11 est. (E1) | 80.324 (1.436) | 80.302 (1.434) | 80.269 (1.431) | 80.203 (1.425) | 80.071 (1.413) | 80.071 (1.413) |
| `fold_3` validación (`2020-03-01..2020-05-01`) | Red 11 est. (E1) | 16.072 (1.462) | 16.050 (1.460) | 16.017 (1.457) | 15.951 (1.451) | 15.819 (1.439) | 15.756 (1.435) |
| `desarrollo_completo` (`2019-04-01..2020-05-01`) | Red 11 est. (E1) | 96.396 (2.898) | 96.374 (2.896) | 96.341 (2.893) | 96.275 (2.887) | 96.143 (2.875) | 96.080 (2.871) |
| **`prueba_principal` (`2020-05-01..2021-01-01`)** | **Núcleo 10 / E1 / Red 11** | **56.649 / 5.876 / 62.525** | **56.610 / 5.874 / 62.484** | **56.555 / 5.871 / 62.426** | **56.449 / 5.865 / 62.314** | **56.237 / 5.853 / 62.090** | **56.137 / 5.845 / 61.982** |
| `reserva_complementaria_2021` (`2021-01-01..2022-01-01`) | Red 11 est. | 96.360 | 96.338 | 96.305 | 96.239 | 96.107 | 96.107 |

*Nota:* los conteos por estación individual y para `grupo_I_6_estaciones` se conservan íntegros en `tamanos_muestrales_estacion_horizonte.tsv` y `resumen_particiones_por_horizonte.tsv`. La longitud de ventana histórica $L$ (a definir en §4.6.2) podrá acotar marginalmente los primeros orígenes tras el arranque o tras huecos de `Estacion7`/`Estacion10`.

## 3. Continuidad

El manifiesto reproducible y las tablas quedan consolidados en `investigacion_tesis` y registrados en `ESTADO_TESIS.md`. No se inició entrenamiento de modelos ni edición del manuscrito.
