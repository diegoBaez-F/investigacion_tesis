# U05 — Informe de investigación y auditoría

## Alcance y trazabilidad

La investigación independiente quedó preservada en `FASE1_INVESTIGACION_ORIGINAL.md` antes de consultar la memoria. Su SHA-256 es:

```text
2050aebda025a38393fde6a0565f53fafa2362072d0810660d317033f2039129
```

La fase de auditoría consultó exclusivamente, mediante `git show`, las observaciones personales y los pasajes correspondientes de `notas/segunda_revision_personal_estado_del_arte.md` y `capitulos/03_estado_del_arte.tex` en el commit `d5742911452c14ce4fee131a2f1444f8816a38e6`. No se consultó la versión actual de esos archivos ni productos de otros agentes.

## Dictamen ejecutivo

1. **Peralta et al. (2022):** las cifras y la crítica sobre generalización a un emplazamiento ausente del ajuste están sustentadas. Deben corregirse dos aspectos. El protocolo de enmascaramiento es internamente contradictorio en el artículo y no puede presentarse como inequívoco; además, el resultado rotulado en la memoria como «a +24 horas» es el promedio de 24 salidas simultáneas entre `t+1` y `t+24`, no una única métrica del plazo 24.
2. **Mamani-Suclla et al. (2026):** la reserva personal sobre la transferencia Arequipa–Ciudad de México está plenamente justificada. La fuente afirma a la vez condiciones y partición propias para ambos conjuntos y ausencia de reentrenamiento o adaptación. Tampoco declara el horizonte de la tabla externa. No puede certificarse que las cifras mexicanas correspondan a un predictor local congelado ni al mismo plazo físico.
3. **Bharadwaj et al. (2026):** las cifras, el orden de modelos, los valores de CPCB y la descripción general de la agregación son correctos. La cautela sobre preentrenamiento también es correcta: el control cubre corpus públicos inspeccionados, no todos los corpus posibles. Conviene precisar que `zero-shot` significa ausencia de actualización de pesos con AQA-Data, aunque cada inferencia sí utiliza 168 horas de la serie objetivo.

Los dictámenes por afirmación se registran en `AFIRMACIONES_AUDITADAS.tsv`.

## 1. Peralta et al. (2022)

### Protocolo y alcance espacial

La memoria afirma que se entrenaron modelos por estación con las entradas de la estación objetivo enmascaradas. Esta lectura coincide con §4.4.1: las variables históricas de la estación objetivo se sustituyen por `−1` tanto en entrenamiento como en prueba, mientras esa estación aporta la salida. Sin embargo, unas líneas después el artículo declara que inicialmente se eliminaron esos datos durante el entrenamiento y que los resultados mejoraron al volver a considerarlos. La contradicción afecta el protocolo exacto de las tablas y debe quedar visible.

El cuaderno enlazado no resuelve la discrepancia. En el commit inspeccionado elimina del entrenamiento las columnas de la estación elegida y las filas en que esa estación es objetivo, y luego la evalúa. Esa implementación corresponde a una exclusión más estricta que parte de la descripción del artículo; además, requiere configurar manualmente cada experimento. Sirve como evidencia de una ruta implementada, no como certificación de todas las tablas publicadas.

La valoración «no demuestra el mismo desempeño predictivo en un sitio ausente de todo ajuste» es pertinente. En el protocolo descrito principalmente por el artículo, cada red se entrena con las salidas históricas de su estación objetivo. Incluso con sus entradas enmascaradas, esa estación no es desconocida para la función objetivo. Por tanto, el experimento no equivale a entrenar sin observaciones objetivo del emplazamiento y transferir luego el predictor a un sitio nuevo.

### Resultados y referencias

- Para una hora y siete estaciones, LSTM-4 obtiene R² medio 0,741 y RMSE 9,85 µg/m³ (tabla 7).
- Para una hora y once estaciones, LSTM-4 obtiene R² medio 0,657 (tabla 8).
- La caída al añadir cuatro estaciones distantes se presenta correctamente como hipótesis de los autores, no como efecto causal demostrado.
- En las tablas 9 y 10, el R² medio de 0,380 resume 24 R² correspondientes a las salidas `t+1,…,t+24`. La memoria debe sustituir «a +24 horas» por una formulación como «en el pronóstico conjunto de las 24 horas siguientes».
- Las cifras de las bases simples son correctas. A una hora, sus R² medios son 0,002 y −0,501 para siete y once estaciones. Para el experimento multi-salida, se usa la media de los últimos 24 valores de PM2.5 de las estaciones de entrada. La publicación no ofrece una fórmula suficientemente detallada para atribuir más propiedades a esas bases.

### Decisión sobre la observación personal

La observación de la p. 176 sobre generalización debe **conservarse**. Ya es correcto reemplazar «habilidad» por «desempeño predictivo». La formulación final debería separar:

1. lo que el artículo declara sobre el enmascaramiento;
2. la contradicción del propio §4.4.1;
3. el hecho independiente de que el experimento principal no prueba transferencia a un sitio sin salidas utilizadas durante el ajuste.

## 2. Mamani-Suclla et al. (2026)

### Tarea local

La memoria describe correctamente la tarea principal `t+1` a 10 minutos, los 44 algoritmos y los resultados de Stacking Ridge K-Fold: R² 0,9019 y RMSE 1,98 µg/m³ para PM2.5. El mismo ensamble obtiene R² 0,9170 y RMSE 3,01 µg/m³ para PM10. Existe además un experimento local a `t+6` (60 minutos) en §4.4; por ello no debe caracterizarse todo el estudio como limitado al único horizonte de 10 minutos.

### Validación mexicana

La tabla 10 confirma para Stacking Ridge K-Fold R² 0,5535 en PM2.5 y 0,5582 en PM10. El stacking ordinario obtiene −0,1119 y −0,1589. La fila de síntesis de la memoria reproduce correctamente el valor de PM2.5 y señala la ambigüedad externa.

El material público permite precisar el problema:

- El conjunto mexicano es horario y contiene 11.263 registros únicos entre el 31 de enero de 2022 y el 30 de mayo de 2023; el conjunto local es de 10 minutos.
- §3.5 dice que ambos conjuntos mantuvieron el mismo preprocesamiento, generación de variables, métricas y esquema de partición entrenamiento/prueba.
- §4.5 afirma después que durante la validación externa no hubo reentrenamiento, transferencia ni adaptación.
- La tabla 10 y las figuras 17–18 no declaran el horizonte mexicano. Las figuras locales 15–16 sí están rotuladas `t+6`, pero ese rótulo no se extiende documentalmente a las figuras mexicanas.

No hay base para elegir una de las dos narrativas ni para inferir que «mismo esquema de partición» significó solo una separación pasiva de evaluación. En consecuencia, es correcto afirmar que no puede certificarse independientemente la transferencia de un predictor congelado al mismo plazo físico. Sería improcedente afirmar positivamente que tal transferencia fue demostrada.

### Otras inconsistencias que limitan la reproducibilidad

- El conteo declarado de cuatro nodos, 144 registros por día y 180 días produciría 103.680 registros, no 25.920.
- 18.172 no es el 70 % de 25.920; 5.192 representa cerca del 20 %, no el 15 %.
- La conclusión menciona 25.964 registros.
- La limitación L4 niega haber evaluado horizontes de una hora o más, pese al experimento `t+6 = 60 min` de §4.4.
- Los datos locales se ofrecen únicamente a solicitud; el DOI de Mendeley corresponde al conjunto mexicano.

Estas inconsistencias no invalidan por sí solas las cifras tabuladas, pero impiden reconstruir de manera inequívoca el flujo experimental.

### Decisión sobre la observación personal

La observación de la p. 176 sobre transferencia debe **conservarse y reforzarse documentalmente**, sin acusar un procedimiento específico no comprobado. El dictamen adecuado es «protocolo no certificable por contradicción y omisiones de la fuente», no «transferencia fallida demostrada» ni «validación externa correctamente congelada».

## 3. Bharadwaj et al. (2026)

### Resultados y protocolo

La exposición de la memoria es fiel en sus cifras principales:

- VisionTS++: MASE normalizado 0,7785.
- TiRex: 0,7825.
- TimesFM-2.5: 0,7831.
- PatchTST: 0,8300; DLinear: 0,8999.
- Kairos: 1,0121, única TSFM peor que Seasonal Naive en el agregado.
- En CPCB, DLinear y PatchTST obtienen 1,1438 y 1,0544.

Diez de once TSFM quedan por debajo de 0,8300 y, por tanto, superan al mejor modelo supervisado en el MASE normalizado global. Esto no significa que superen a todos los supervisados en cada red o contaminante.

El protocolo usa series horarias univariadas, contexto de 168 horas, horizonte de 24 horas y avance de ventana de 24 horas. Los modelos fundacionales no reciben actualizaciones de peso ni adaptación a AQA-Data. No obstante, cada inferencia recibe las 168 observaciones recientes de la propia serie estación–contaminante; `zero-shot` no significa inferencia sin datos de calidad del aire.

### Fórmula y agregación de MASE

El código publicado precisa la explicación del artículo. Para una ventana y serie, calcula:

```text
MASE = mean(abs(y - mediana_del_pronóstico))
       / mean(abs(contexto[24:] - contexto[:-24]))
```

Después promedia ventanas por serie, series por contaminante y contaminantes con igual peso dentro de cada red. Cada puntuación se divide por la de Seasonal Naive en la misma red y se toma la media geométrica entre redes. Antes de esa agregación, excluye de MASE y CRPS las series cuya media entre modelos supera 50; el filtro no se aplica a MAE ni RMSE.

La oración de la memoria es correcta a nivel general. Puede ganar precisión indicando que la normalización ocurre por red antes de la media geométrica y que existe la exclusión común de series degeneradas. El valor 1,0000 de Seasonal Naive corresponde a esta normalización agregada, no a que su MASE bruto sea necesariamente uno.

### Preentrenamiento

La fuente inspecciona los corpus de preentrenamiento públicamente disponibles y encuentra algunas estaciones coincidentes de CNEMC y AURN Londres, sin intersección temporal con AQA-Data. Ese análisis apoya la ausencia de coincidencia temporal en los corpus revisados. No permite demostrar ausencia en corpus no divulgados ni constituye una auditoría exhaustiva de la procedencia de cada modelo.

La redacción de la memoria —«control parcial de exposición y no descarta solapamiento fuera de esa muestra»— es científicamente prudente y no convierte una posibilidad en evidencia de contaminación. Para evitar que «muestra» se confunda con una muestra de estaciones, sería más preciso decir «fuera de los corpus públicamente disponibles que fueron inspeccionados».

### Decisión sobre la observación personal

La observación sobre preentrenamiento debe **mantenerse**. No hay fundamento para afirmar contaminación efectiva del conjunto de evaluación. Sí hay fundamento para limitar el alcance de la comprobación publicada.

## 4. Cambios conceptuales recomendados, sin intervenir la memoria

1. Presentar el enmascaramiento de Peralta como protocolo declarado pero internamente contradictorio; no usar el cuaderno como prueba de todas las tablas.
2. Reemplazar en Peralta «a +24 horas» por «en el pronóstico conjunto de `t+1` a `t+24`, promediado entre los 24 plazos».
3. Conservar la crítica de generalización de Peralta, fundada en el uso de salidas históricas de la estación objetivo durante el ajuste descrito.
4. Conservar la imposibilidad de certificar la transferencia Arequipa–México y explicarla como contradicción documental, diferencia de cadencia y ausencia de horizonte externo declarado.
5. Mantener para Bharadwaj la distinción entre pesos congelados y contexto observado de inferencia.
6. Acotar el control de contaminación a los corpus públicos efectivamente inspeccionados.

No se propone modificar cifras experimentales ni convertir incertidumbres documentales en conclusiones sobre procedimientos no observados.
