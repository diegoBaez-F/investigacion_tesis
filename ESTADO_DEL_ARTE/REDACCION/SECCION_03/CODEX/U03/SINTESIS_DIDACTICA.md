# U03 · Guía de estudio para el investigador

## Qué se pronostica

Los dos trabajos pronostican el subíndice de calidad del aire asociado al PM₂,₅, un número construido desde concentraciones mediante tramos. La concentración tiene unidades físicas y el error del índice se expresa en puntos de AQI. El AQI puede emplear agregados que incluyen muchas observaciones. Por eso un pronóstico horario de AQI, aun con la misma etiqueta temporal, plantea otra tarea que pronosticar la concentración de esa hora. Un indicador de categorías puede obtenerse de los números del índice para comunicarlos. La exactitud de clasificación requeriría evaluar categorías definidas y contar aciertos en una muestra especificada.

CLEI dedica un artículo completo a comparar SVR y XGBoost en una estación, explorar historia, frecuencia y predictores y entrenar configuraciones por estación. AMARU se presenta como la fase siguiente. Emplea LightGBM horario con historia de un día, variables meteorológicas y estadísticos recientes, modelos generalizados para la red y una aplicación pública. El conjunto de cambios afecta la tarea y la evaluación a la vez.

## Historia, origen y horizonte

En la fig. 4 de CLEI, una predicción se construye con `w` valores pasados del AQI, incluido el valor del origen `t`, y las covariables medidas en el último tiempo. La salida esquemática es la secuencia que comienza en `t+1`. Para una historia de dos días en la rejilla de 5 min se tienen 576 posiciones. Un horizonte de 6 h equivale a 72 pasos en esa rejilla. A 24 h el XGBoost elegido usa 30 min. Allí dos días equivalen a 96 posiciones y el horizonte a 48 pasos. Esa conversión ilustra la diferencia entre duración física y tamaño de entrada o salida.

Un predictor como el día de la semana puede calcularse para cualquier fecha. Un rezago de concentración depende de cuándo se obtuvo y estuvo disponible la lectura. Una ventana móvil alineada en `t` puede usar la secuencia hasta `t`, o terminar en una observación anterior si la última aún no llegó. Una ventana centrada suele usar datos posteriores a su posición central. Un estadístico de 24 filas representa 24 h solo si las filas son horarias y continuas. La frecuencia de emisión de pronósticos, el paso de datos, la ventana histórica y el horizonte se documentan por separado.

## Escalamiento y particiones

MinMax resta el mínimo y divide por el rango. Si el entrenamiento abarca lecturas entre 0 y 40 y una observación posterior vale 80, con el rango del entrenamiento la observación se transforma a 2. Al usar el rango de todos los datos, 40 pasa a 0,5 y 80 a 1. Es un ejemplo aritmético que muestra cómo un extremo futuro puede modificar las entradas de ajuste. La publicación de CLEI declara alcance global. Hace falta el código para comprobar cómo lo ejecutó y qué efecto tuvo en los resultados. Estandarizar la escala puede ser decisivo para la distancia del kernel de SVR. Un árbol de cortes se apoya en el orden de los valores y en la implementación concreta de sus cortes.

En una evaluación temporal hacen falta el orden de los orígenes y la correspondencia entre `fit`, `transform` y cada corte. Separar los índices con una clase como `TimeSeriesSplit` es una forma de producir divisiones ordenadas. Las ventanas, etiquetas, ajustes de transformadores y selección también deben respetar el alcance temporal. En CLEI se declara una prueba en los últimos tres meses y después se escoge el modelo que se llevará a otras estaciones. Probar validación cruzada adicional sobre los modelos elegidos aporta información sobre su comportamiento, mientras la elección en la prueba piloto sigue formando parte de su trayectoria experimental. [Documentación de `TimeSeriesSplit`](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html) · [Separación de transformaciones y evaluación](https://scikit-learn.org/stable/common_pitfalls.html).

## Qué significan los modelos y las métricas

SVR con kernel RBF ajusta una función de regresión con tolerancia ε y penalización C. XGBoost y LightGBM agregan árboles sucesivos para reducir una pérdida. La publicación de LightGBM desarrolla procedimientos de construcción eficiente, pero el nombre del modelo no fija sus parámetros, entradas o tipo de salida. En CLEI se compara con SVR y la ventaja de XGBoost en la prueba piloto depende de las configuraciones ensayadas. En AMARU se reporta una configuración de LightGBM de una etapa distinta. Su resultado tiene valor como evidencia local en su propio diseño.

| Métrica | Pregunta que responde y unidad |
| --- | --- |
| MAE | ¿Cuánto se desvía la predicción en magnitud absoluta en promedio? Se expresa en puntos del índice. |
| RMSE | ¿Cuál es la raíz del promedio de cuadrados del error? Da más peso a diferencias grandes y conserva la unidad original. El MSE, antes de la raíz, tiene unidades al cuadrado. |
| MAPE | ¿Cuál es el error absoluto medio relativo al valor observado? Es sensible a índices pequeños y requiere una regla expresa con ceros. CLEI muestra esa dificultad en la estación 9. |
| R² | ¿Cómo se compara la suma de errores cuadrados con la dispersión alrededor de la media observada dentro de la muestra usada? Un R² de 0,94 suele expresarse como 94 %, con significado distinto de porcentaje de aciertos. |
| *Accuracy* | Necesita una definición. Puede designar una tasa de acierto de clases o una transformación de errores. Los 91 % y 86 % de la introducción del póster quedan indeterminados. |

Los MAE de 2,774 / 4,643 / 7,819 de CLEI son medias de 10 estaciones. Los MAE de 3,11 / 5,98 y los R² de 0,94 / 0,83 de AMARU también se presentan como promedios por estación. El promedio de cocientes o de raíces por receptor puede diferir de la métrica calculada después de reunir todos los ejemplos. Las cifras deben acompañarse del período, plazo, población y modo de agregación.

## Humedad, calibración y el índice

La humedad cumple dos funciones posibles. Una corrige la lectura que el sensor óptico puede sobrestimar con crecimiento higroscópico. La otra sirve de predictor del ambiente que acompaña al material particulado. El código público contemporáneo de Respira da un ejemplo del orden de operaciones: agrega por hora, corrige concentraciones, calcula el AQI y luego construye sus estadísticos. El póster deja abierto si esa versión produjo sus etiquetas de evaluación. Una calibración que usa un mes previo y tiene vigencia posterior todavía requiere identificar cuándo estuvieron disponibles las observaciones de referencia y el factor calculado. En nuestras decisiones futuras, conservar estos tiempos permitiría construir un cotejo reproducible de predictores, objetivos y resultados.
