# U04 · Propuesta para el estado del arte

Borrador documental para discusión. Las referencias [102] y [108] representan respectivamente las claves `penaancavil2026easantiago` y `milli2026eapreproc`. Los localizadores detallados se conservan en la matriz y el informe.

## Santiago, §3.3

> Peña-Ancavil et al. [102] compararon modelos univariados para pronosticar el promedio diario de PM₂,₅ en la estación La Florida de Santiago, Chile. Usaron registros horarios de SINCA para construir promedios por día calendario, con entrenamiento entre 2010 y 2023, selección en 2024 y prueba en 2025 a 1, 7, 14, 21 y 28 días. En cada origen móvil reestimaron ARIMA y SARIMA con la historia acumulada y aplicaron la LSTM ya entrenada sobre ventanas móviles de la serie diaria regularizada. La comparación incluyó una referencia *Seasonal Naive* semanal.
>
> La LSTM obtuvo el menor RMSE en los cinco horizontes. A 1 y 28 días registró 7,61 y 12,98 µg/m³, frente a 7,78 y 13,33 de ARIMA y 14,24 y 16,13 de la referencia semanal. El R² de la LSTM pasó de 0,754 a 0,284 entre ambos plazos. En el invierno de 2025, el cotejo a 14 días mostró que los modelos seguían parte de la evolución de las concentraciones, aunque les costaba reproducir máximos abruptos.

La referencia semanal se presenta con sus resultados publicados. La secuencia de relleno y la limitación de la ecuación semanal a varios ciclos quedan localizadas en el registro. El párrafo no extiende la evaluación de picos a otros períodos ni atribuye el margen exclusivamente a la arquitectura.

## Pekín, §3.3

> Milli [108] comparó el efecto de cinco etapas del preprocesamiento sobre diez modelos de pronóstico de PM₂,₅ a una hora. Utilizó las mediciones horarias de la Embajada de Estados Unidos en Pekín y los registros meteorológicos del aeropuerto. Con los datos de 2010 a 2013 ajustó los modelos y con los de 2014 evaluó sus predicciones frente a las concentraciones observadas. Al estudiar el suavizado, distinguió entre transformar los retardos de PM₂,₅ y transformar también las concentraciones que el modelo aprendía a predecir.
>
> Al suavizar los retardos y la variable objetivo de entrenamiento, el MAE frente a las observaciones aumentó entre 5,1 % y 92,7 % según el filtro y el modelo. La sustitución de concentraciones marcadas mediante el rango intercuartílico elevó el MAE de nueve modelos entre 29,9 % y 35,1 % y lo redujo 6,7 % en el predictor kNN. Cuando los mismos pronósticos se evaluaron contra las concentraciones suavizadas, las reducciones medianas del MAE frente a la configuración de referencia fueron de 47,1 % a 54,5 % según el filtro. Con el procesamiento de referencia, siete modelos obtuvieron un MAE entre 11,73 y 11,94 µg/m³ y la persistencia alcanzó 11,96 µg/m³. El estudio muestra cuánto pueden cambiar los resultados al modificar las concentraciones usadas para ajustar y evaluar el pronóstico.

La propuesta conserva el resultado de persistencia y especifica que el rango 47,1–54,5 % se refiere solo a los tres filtros. La figura 8 también incluye las medianas de los tres detectores (−4,3 a −11,1 %). Si se decide mencionar la imputación, el aporte más informativo es que la interpolación produjo mejores pronósticos que KNN pese a que la reconstrucción por KNN fue comparable o más precisa en dos de tres tasas de faltancia simulada. Este ensayo alteró los huecos de entrenamiento. Se prefiere separar el antecedente de Milli del párrafo sobre modelos fundacionales y decisiones durante episodios de humo, si el investigador aprueba la delimitación.

## Destino de las observaciones sobre la tabla y la síntesis

La fila de Peña-Ancavil puede conservar su comparador, plazos y extremos numéricos, precisando el alcance del comentario sobre máximos. La referencia semanal no equivale a la persistencia horaria de Milli. El encabezado de Tabla 3.1 y la conveniencia de una fila de Milli requieren la evaluación del conjunto. Se preserva la corrección pendiente de CLEI 2023: 5 min a 6 y 12 h y 30 min a 24 h.

Para §3.5 se preservan dos relaciones que pueden retomarse en su reconstrucción: los márgenes LSTM–ARIMA en la serie diaria de Santiago y los márgenes respecto de persistencia y el cambio de verificador en la serie horaria de Pekín. Sus diseños permiten fundamentar la elección de comparadores y verificadores, con un alcance distinto de una comparación del aporte de covariables atmosféricas. La exposición futura puede evitar repetir cifras y salvedades ya desarrolladas en §3.3.
