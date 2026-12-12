# U06 · Propuesta de exposición para discusión

Cambios localizados respecto a §3.4 de la memoria `b339f0c`. Los números reproducen las referencias de ese borrador. Los localizadores de respaldo están en la matriz y el informe.

## Apertura de §3.4

Conservar el título. Se propone reemplazar la introducción, con las cinco vías ya desarrolladas en la sección.

> La integración física y estadística puede aprovechar variables atmosféricas como predictores o para construir relaciones espaciales en un grafo. También comprende el posprocesamiento estadístico de simulaciones a través de Model Output Statistics (MOS), la asimilación de observaciones, la incorporación de restricciones físicas en modelos híbridos y la emulación o el refinamiento de simuladores mediante modelos fundacionales. Estas vías pueden combinarse en un mismo sistema.

## Hettige et al. [109]

Sustituir el tramo de AirPhyNet hasta el antecedente de Wang. Conservar este último fuera del cambio.

> Hettige et al. [109] pronosticaron concentraciones de PM₂,₅ a 24, 48 y 72 horas en 35 estaciones de Pekín y 11 de Shenzhen. AirPhyNet utiliza las concentraciones, la velocidad y la dirección del viento de las 72 horas previas, con pasos de tres horas. El modelo representa la difusión mediante un grafo ponderado por distancia y la advección mediante relaciones dirigidas construidas a partir del viento. Una ecuación diferencial neuronal combina ambos procesos. Las emisiones, la química secundaria y la deposición quedan fuera de esa representación. Los autores comunicaron reducciones medias de MAE y RMSE del 3,7 % y el 6,1 % en la partición cronológica 7:1:2, y del 8,3 % y el 8,1 % al reducir el tramo de ajuste a 3:1:6. El comparador de referencia varió según la ciudad, el plazo y la métrica. En los casos de cambios bruscos de concentración, el MAE y el RMSE fueron, en promedio, un 6,2 % y un 4,6 % menores que con AirFormer. En un ensayo separado, añadir las dos variables de viento como entradas auxiliares empeoró el desempeño de los comparadores evaluados, salvo PM2.5-GNN.

Se conserva el conocimiento sobre el alcance físico en el informe. Las cifras resumidas de Hettige se atribuyen a los autores y la discordancia en la tabla permanece en el expediente.

## Aira [103]

Conservar la mención directa de la red y los resultados. Se propone precisar el comparador, la métrica y el régimen de evaluación con un ajuste local.

> En tres estaciones de Buenos Aires, Aira [103] evaluó el aporte de distintas fuentes a la predicción horaria de NO₂. A 24 horas, en orígenes horarios de 2025, la incorporación de meteorología ERA5 redujo el RMSE medio por estación ponderado por observaciones en 0,34 ppb, y la de precursores locales lo redujo en 0,19 ppb. Con ambas fuentes la reducción frente al modelo con historia de NO₂ y calendario fue de 0,50 ppb. Añadir las columnas troposféricas de TROPOMI sobre esta última configuración produjo un cambio de +0,00 ± 0,02 ppb entre cinco semillas, y de +0,05 ppb al emplear la pasada del mismo día. El estudio empleó ERA5 retrospectivamente.

## Hinestroza-Ramírez et al. [111]

Conservar la introducción directa adoptada en la etapa 2.

> En dos períodos de 2019, Hinestroza-Ramírez et al. [111] compararon simulaciones de LOTOS–EUROS en el valle de Aburrá con meteorología de WRF y de ECMWF. En el dominio interior del modelo químico, de aproximadamente 1 km, usaron campos meteorológicos horarios de WRF a 1,1 km o de ECMWF a 0,07°. Con las observaciones superficiales de PM₂,₅ como referencia, la configuración con WRF obtuvo menor RMSE medio y mayor correlación en ambos períodos. El sesgo fraccional medio fue similar entre configuraciones y más negativo en el primer período. En los campos simulados del 3 al 5 de marzo, la configuración con WRF concentró los valores más altos en el fondo del valle.

## Bertrand et al. [112]

Sustituir solo el tramo de Bertrand. Conservar Glahn y Lowry y los contrastes posteriores. En la futura versión, conservar una oración por resultado cuando mejore la lectura.

> Bertrand et al. [112] corrigieron los pronósticos europeos de CAMS, definidos entonces por la mediana de siete modelos de transporte químico, entre ellos CHIMERE. Los predictores meteorológicos procedían de IFS. Evaluaron las primeras 24 horas de los pronósticos en 2019. Compararon ajustes locales entrenados con datos de 2018, limitados a junio–septiembre para O₃, y un ajuste global, común a las estaciones y actualizado cada día con los tres días precedentes. Para el ajuste global, restaron de la concentración prevista el sesgo medio del ensamble en cada estación durante esa ventana. En las 498 estaciones de PM₂,₅, el Random Forest global redujo el RMSE medio por estación de CAMS en un 37 % para la media diaria, un 31 % para el máximo diario pronosticado directamente y un 22 % para la concentración horaria. Los RMSE de referencia fueron 6,6, 14,9 y 8,6 µg/m³, respectivamente. En el máximo diario directo, las regresiones penalizadas locales Ridge y LASSO alcanzaron una reducción del 33 %.
>
> En los ensayos locales de sensibilidad, ampliar el conjunto meteorológico deterioró el pronóstico del máximo diario de O₃ por mínimos cuadrados ordinarios con el período de ajuste más corto. Para PM₂,₅, obtener el máximo diario a partir de las predicciones horarias del Random Forest global redujo un 31 % el RMSE respecto de los máximos de CAMS crudo, cuyo RMSE medio por estación fue de 15,2 µg/m³.
>
> Para las excedencias de O₃, los modelos lineales locales ajustados al máximo diario obtuvieron mejores resultados de detección que los árboles locales, y el mejor índice crítico de éxito del enfoque global diario fue de 0,34 con gradient boosting, frente a 0,22 de la persistencia. Para las excedencias de la media diaria de PM₁₀, el Random Forest global aplicado a predicciones horarias alcanzó un índice de 0,40 [112].

Los cinco algoritmos se cotejaron tanto en el ajuste local como en el global. Los porcentajes de la exposición indican reducciones relativas del RMSE.
