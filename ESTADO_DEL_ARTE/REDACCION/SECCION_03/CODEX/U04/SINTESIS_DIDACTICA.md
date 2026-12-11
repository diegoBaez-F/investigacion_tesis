# U04 · Guía de estudio

## Qué pregunta responde cada publicación

En Santiago, Peña-Ancavil et al. utilizan una única variable de entrada, la historia de PM₂,₅, y comparan reglas para anticipar promedios diarios hasta cuatro semanas. La figura 1 permite entender la diversidad de inviernos en el registro; la figura 2 y las tablas 3–4 resumen la prueba de 2025. Conviene leerlas junto a las figuras 3–4: a 14 días los modelos siguen parte de la evolución de la serie, pero los máximos abruptos son difíciles de reproducir. La LSTM aventaja a ARIMA en el RMSE medio de los cinco plazos y el margen es pequeño respecto del error de ARIMA.

En Pekín, Milli mantiene el pronóstico a una hora y cambia una etapa de procesamiento por vez para cada modelo. Los tres grupos de modelos reciben historias con distinto contenido. Las comparaciones más limpias de procesamiento son las realizadas dentro de cada modelo. Léanse primero las figuras 1–2 y las tablas 1–3 para seguir los datos y el diseño. La figura 5 responde cómo cambia el MAE ante una sustitución en el procesamiento. La figura 8 responde cómo cambia la conclusión si se califica la misma predicción con un verificador transformado. La figura 6 plantea una tercera pregunta, la calidad de reconstrucción en horas enmascaradas durante el entrenamiento.

## Ejemplos propios

Los siguientes números son didácticos y no proceden de las publicaciones. Se supone recepción inmediata salvo indicación en contrario.

### 1. Relleno retrospectivo y origen de emisión

Observaciones $y_1=10$, $y_2$ faltante, $y_3=22$, $y_4=28$ y $y_5$ faltante, en µg/m³. Si el bloque de entrenamiento abarca los días 1 a 4, el relleno hacia atrás asigna 22 al día 2 y la interpolación interior asigna 16. Para pronosticar desde el día 2, $y_3$ aún no existe en el historial disponible: ambos procedimientos anticipan una observación aun dentro del mismo bloque. Desde el día 4, la observación del día 3 ya pertenece a la historia y puede alimentar un relleno retrospectivo del día 2. Si se recibiera recién el día 5, seguiría sin estar disponible en la emisión del día 4.

Si el primer dato de prueba es $y_6=40$ y falta $y_5$, una imputación que usa $y_6$ puede mantenerse dentro de prueba y seguir siendo indebida para un pronóstico emitido al terminar el día 5. Si se imputara el final del entrenamiento con el dato de prueba, además se cruzaría una partición. Preparar una ventana histórica truncada al origen permite aplicar una regla unilateral o reconstruir huecos interiores con observaciones ya conocidas. La comprobación debe incluir los donantes de valores previamente completados y los datos usados para estimar parámetros.

### 2. Una media móvil causal y tres papeles de la serie

A las horas 1, 2 y 3 se observan 20, 20 y 50 µg/m³. El filtro retrospectivo de tres horas da 30 en la hora 3; el valor 50 sigue siendo la observación original. Para entrenar un pronóstico cuya hora objetivo es la 3 se puede usar 50 como etiqueta con historia suavizada (*input mode*), o 30 si se suavizan historia y etiquetas (*series mode*). En ambos casos, al verificar un pronóstico de 35 contra la medición original se obtiene un error absoluto de 15. Evaluar el mismo pronóstico contra 30 da un error de 5. Cambia el verificador, y el error menor dice algo distinto sobre la tarea. Una media centrada para la hora 2 usaría datos de las horas 1, 2 y 3. En un pronóstico emitido al terminar la hora 2 la tercera aún no se habría observado.

La media exponencial de coeficiente 0,5 permite reconstruir $x_t=2s_t-s_{t-1}$ con dos estados suavizados consecutivos. Esa identidad ayuda a entender por qué, en algunos modelos, suavizar solo las entradas puede causar menos daño que cambiar el objetivo. Su generalización a predictores concretos requiere considerar los retardos y el ajuste. En Milli las diferencias observadas dependen del filtro y del modelo.

### 3. Distinguir episodios de fallos de un sensor

Si $Q_1=20$ y $Q_3=60$, el rango intercuartílico es 40 y el umbral superior es 120 µg/m³. Una lectura 145 queda marcada. Para diagnosticar un problema de medición interesa si hay persistencia del valor, saturación, registro de mantenimiento, coherencia con mediciones cercanas y meteorología. Si varios emplazamientos muestran una subida físicamente coherente, el punto puede ser parte de un episodio y es precisamente el que interesa pronosticar. La figura 7 de Milli muestra cuánto puede perderse al reemplazar máximos durante un episodio. Sus umbrales publicados pertenecen a su propia población de entrenamiento.

### 4. Porcentajes y referencias

Supóngase un MAE original de referencia de 12 µg/m³ para un modelo y un MAE de 15 tras una transformación. La subida es 3 µg/m³ o 25 % respecto de 12. Si el mismo pronóstico tiene MAE 8 sobre un objetivo suavizado, resulta −33,3 % respecto del MAE 12 de referencia. Comparar 8 con 15 daría −46,7 %, una pregunta distinta. La figura 8 de Milli usa el primer denominador común por modelo al calcular ambos porcentajes y después toma la mediana de las variaciones. En las tablas de Milli, la persistencia es también una referencia predictiva independiente del procesamiento: se compara el MAE de la predicción del modelo con el de repetir la última observación. Una diferencia entre dos tasas de excedencia, por ejemplo 18 % y 25 %, se expresa como 7 puntos porcentuales, o 38,9 % con respecto a 18 %.

Si el origen es un domingo y la semana previa se observó completa, la referencia estacional puede repetir el lunes para +1 día y el miércoles para +3 días, mientras la persistencia repite el valor del domingo en ambos plazos. Repetir la semana dos veces da para +14 días el valor del domingo de origen. La escritura de un solo rezago de siete días daría en cambio el domingo posterior al origen. El ejemplo ilustra la discrepancia de formulación del artículo de Peña-Ancavil y no resuelve cómo ejecutaron el cálculo.

## Itinerario para volver a las fuentes

1. Peña-Ancavil, pp./PDF 2–5. Localizar la serie agregada, el bloque de tratamiento, la ventana LSTM y la ecuación de referencia semanal. En pp./PDF 6–7 comprobar los errores, los cinco horizontes y el alcance del juicio sobre picos.
2. Milli, pp. 527–532/PDF 5–10. Identificar primero qué hora entra y cuál se pronostica, después qué serie se suaviza y cuál califica el pronóstico. Leer junto con el script líneas 206–242, 272–340 y 530–595.
3. Milli, pp. 533–539/PDF 11–17. Seguir un solo modelo a través de la tabla 5 y figuras 5 y 8. Diferenciar el imputador de cinco vecinos del predictor de diez y seguir los cambios de kNN al modificar el detector y la escala.
4. Trasladar a nuestros registros las preguntas sobre soporte, población, disponibilidad y verificación a partir de [U01](../../../SECCION_01/CONSOLIDACION_U01.md) y [U03](../../CONSOLIDACION_U03.md). Los dos antecedentes motivan comprobar estos aspectos en los datos paraguayos antes de elegir un procedimiento.
