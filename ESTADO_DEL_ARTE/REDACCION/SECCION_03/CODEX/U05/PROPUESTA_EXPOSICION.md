# U05 · Propuesta de cambios puntuales en §3.3

Borrador para discusión. Conservar la frase de transición «Los estudios siguientes evalúan tareas predictivas diferentes: continuar una serie conocida, predecir un sitio con entradas enmascaradas o transferir un modelo entre ciudades». Los siguientes cambios se limitan a los fragmentos identificados. Los números de referencia representan las claves automáticas registradas.

## Peralta [104] · Sustitución del pasaje del estudio

> En Santiago, Peralta et al. [104] pronosticaron las concentraciones horarias de PM₂,₅ a partir de las 24 horas previas de mediciones en otras estaciones y de las coordenadas del sitio receptor. Construyeron los ejemplos enmascarando las variables históricas del sitio objetivo. Utilizaron los datos de 2012 para el ajuste y dividieron los de 2013 entre validación y prueba. En la demostración publicada, excluyeron del conjunto de ajuste las mediciones del receptor seleccionado y emplearon parte de sus datos del año siguiente para validar la red.
>
> A una hora, LSTM-4 obtuvo un R² medio de 0,741 y un RMSE de 9,85 µg/m³ con las siete estaciones cercanas, y un R² de 0,657 al considerar once estaciones. Los autores sugirieron que la inclusión de estaciones más distantes podía contribuir a la diferencia entre ambos grupos. En el pronóstico simultáneo de las 24 horas siguientes, el R² medio fue de 0,380 para LSTM-4 con siete estaciones y de 0,378 para GRU con once. Las referencias se construyeron con los últimos valores de PM₂,₅ de las otras estaciones para el pronóstico a una hora y con sus últimas 24 observaciones para el pronóstico multihora [104].

Si se desea conservar el detalle de los comparadores a una hora, puede añadirse «La referencia basada en los últimos valores obtuvo un R² medio de 0,002 con siete estaciones y de −0,501 con once». La estación observada proporciona el dato para verificar las concentraciones que el modelo pronostica. La demostración respalda la segunda frase sobre exclusión y validación; se recomienda citar también el enlace al notebook en el registro de respaldo. Localizadores rectificados: §4.4.1 y tabla 6, p. 11; §5, pp. 12–18; tablas 7–10, pp. 14–18.

## Mamani-Suclla [105] · Sustitución del pasaje local y externo

> En Arequipa, Mamani-Suclla et al. [105] compararon 44 algoritmos y métodos de ensamble para pronosticar PM₂,₅ y PM₁₀ a partir de los registros de cuatro nodos IoT. A un paso de 10 minutos, el ensamble *Stacking Ridge K-Fold*, con validación cruzada temporal, obtuvo en PM₂,₅ un R² de 0,9019 y un RMSE de 1,98 µg/m³. Los autores evaluaron el procedimiento sobre un registro horario de Ciudad de México e indicaron que durante esa validación prescindieron de reentrenamiento y adaptación al nuevo dominio. En PM₂,₅, el ensamble con validación cruzada obtuvo un R² de 0,5535 y *Stacking Ridge* obtuvo −0,1119. El artículo no especifica el horizonte de esos resultados externos [105].

Se conserva la distinción entre la validación temporal de *stacking* descrita en §3.7 y la etiqueta «K-Fold» de las tablas. Para rastrear las afirmaciones, véanse §3.5 p. 16, §3.7 p. 22, §4.2 p. 28, §4.4 tabla 9 p. 32 y §4.5 tabla 10 y figs. 17–18, pp. 33–35.

## Bharadwaj [106] · Conservación del párrafo y sustitución de una oración

Mantener la comparación global y por conjunto de modelos fundacionales, la formulación sobre el MASE de Kairos, los resultados de CPCB y la distinción entre MASE y CRPS. En la oración que empieza «Asimismo, una inspección de corpus públicos», sustituir únicamente esa oración por la siguiente.

> Al revisar los corpus de preentrenamiento disponibles públicamente, los autores identificaron algunas estaciones de CNEMC y de la red británica AURN en Londres también presentes en el conjunto de evaluación. Los períodos de esas estaciones no se superpusieron en los archivos examinados [106].

Se conserva el nombre *Seasonal Naive*, que identifica la referencia estacional diaria. El término *zero-shot* se conserva porque aquí designa la aplicación sin actualizar pesos con AQA-Data. El pasaje relativo a Berlinghieri et al. queda fuera de esta sustitución. Localizadores de apoyo: §3.1 p. 3; §4.1 tabla 1 p. 4; apéndices B–C pp. 7–8 y F tabla 48 p. 20.
