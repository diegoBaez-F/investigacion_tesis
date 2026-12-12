# U07 · Guía de estudio

## Qué predice la versión de calidad del aire

Aurora aprende a avanzar en el tiempo un estado geofísico multivariable. El estado combina meteorología, perfiles y columnas totales de cinco gases y concentraciones superficiales de partículas. La malla global de 0,4° representa campos extensivos en el espacio y las predicciones se realimentan para obtener plazos sucesivos. Un perfil en niveles de presión, una columna total integrada en altura y una concentración superficial son tres magnitudes diferentes, con observaciones de referencia y unidades distintas.

El preentrenamiento aprende una representación inicial con datos meteorológicos y climáticos. El ajuste incorpora los objetivos y los datos CAMS de composición. En el ajuste autorregresivo se usan adaptadores de bajo rango (LoRA) para que el modelo aprenda a continuar un pronóstico formado en parte por predicciones anteriores. Li emplea pesos ya publicados y ejecuta inferencia. La diferencia entre ambos estudios explica por qué las cifras de preentrenamiento y adaptación pertenecen a etapas distintas del cronometraje de una corrida.

## Cómo leer el tiempo publicado

En Li, 12 h es el intervalo de tiempo atmosférico entre salidas y 120 h es el horizonte. Las salidas de +12 a +120 h forman diez estados. Los 120 s son el tiempo de ejecución de toda la corrida en una A6000. Dividir 120 por diez da 12 s por intervalo como promedio aritmético a partir del total. El estudio no cronometró diez pasos individuales en el resultado publicado. Como la corrida utiliza una sola tarjeta, 120 s equivalen aproximadamente a 0,033 GPU-h. El estudio de los autores de Aurora comunica otro cronometraje, referido a horas de plazo en una A100.

## Qué demuestra cada comparación

Bodnar compara dos pronósticos globales contra un análisis CAMS. Li contrasta también los campos interpolados contra estaciones y muestra que una reducción del sesgo anual puede coexistir con picos subestimados. Estimar PM₂,₅ superficial en una retícula e interpolarlo a estaciones no aporta una verificación de pronóstico local horario. En otros pasajes del capítulo, FastCTM emula trayectorias de un simulador regional, d’Hondt refina espacialmente salidas existentes y MOS corrige estadísticamente simulaciones. Que todos empleen aprendizaje automático no vuelve intercambiables las variables, los horizontes, los verificadores ni los costes de sus tareas.

[Informe y fuentes](INFORME_INVESTIGACION.md)
