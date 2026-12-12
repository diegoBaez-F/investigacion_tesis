# U06 · Guía de estudio

## Un mismo dato meteorológico puede cumplir funciones distintas

En Buenos Aires, el predictor recibe variables de ERA5 junto con el historial de NO₂ y el calendario. Puede usar la información meteorológica en la medida en que el ajuste encuentra relaciones útiles en los datos. En AirPhyNet, la distancia hace más fuerte la relación difusiva entre estaciones cercanas y el viento orienta el intercambio en el operador de advección. Así, la arquitectura prescribe parte de cómo interactúan las estaciones. La señal meteorológica y el modo de incorporarla son dos decisiones diferentes. La Fig. 1 de AirPhyNet separa los dos operadores, y la Fig. 2a muestra su ablación en Pekín.

Para interpretar la ablación de Buenos Aires, seguir la Fig. 3 y la p. 12. El modelo con historia y calendario es la base. Se pueden agregar precursores y meteorología por separado y luego juntos. La comparación satelital parte del modelo que ya incluye ambas fuentes. Un cambio próximo a cero con esa columna satelital y ese tratamiento describe el aporte incremental observado en las tres estaciones, con su cobertura efectiva. La Tabla 1, en cambio, compara modelos en orígenes diarios comunes.

## Un modelo de transporte tiene su propia malla de cálculo

La malla de LOTOS–EUROS indica dónde representa concentraciones y procesos químicos. La malla de WRF o de ECMWF indica dónde están las variables con las que se fuerza el modelo. Las dos fuentes se llevan a la malla química. Usar una malla química de 1 km con campos de entrada de aproximadamente 7 km no confiere a la meteorología la capacidad de resolver estructuras de 1 km. En la Fig. 12, la verificación superficial muestra qué configuración reproduce mejor las observaciones. Las Figs. 13–14 permiten ver dónde aparecen los máximos simulados del 3 al 5 de marzo. Una diferencia entre ambas simulaciones ayuda a formular preguntas sobre la representación meteorológica, con la configuración completa como término de comparación.

## Dos maneras de estimar un máximo y dos maneras de evaluar un episodio

Bertrand usa MOS para estimar concentraciones a partir de la mediana de CAMS, información meteorológica y observaciones anteriores. Un modelo local aprende con el historial de cada estación. El global agrupa estaciones y se vuelve a ajustar cada día. El desesgado previo aprovecha exclusivamente los errores recientes del ensamble en el sitio para corregir el predictor de concentración del contaminante objetivo.

En la Tabla 2, un modelo estima directamente el máximo del día. En la Tabla 3 se corrige cada concentración horaria y se toma el máximo de las 24 estimaciones. Para PM₂,₅ el ahorro relativo del RF global se redondea a 31 % en ambos procedimientos. La reducción se calcula como `100 × (1 − RMSE corregido / RMSE crudo)`. El RMSE crudo vale 14,9 µg/m³ en la Tabla 2 y 15,2 µg/m³ en la Tabla 3. Los dos porcentajes, por su denominador y redondeo, admiten errores absolutos distintos.

Para evaluar excedencias se cuentan aciertos, falsas alarmas y episodios omitidos. El CSI divide los aciertos por la suma de esos tres recuentos. El RMSE resume distancias entre valores predichos y observados. El CSI da cuenta de alarmas bajo un umbral y agregación definidos. Al leer las Figs. 5–6, observar qué procedimiento se aplica al máximo diario de O₃ y cuál a la media diaria de PM₁₀. Las dos decisiones pueden valorar de forma distinta un mismo pronóstico.

[Localizadores de los cuatro originales y contraste completo](INFORME_INVESTIGACION.md)
