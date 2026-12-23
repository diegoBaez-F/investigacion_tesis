# Caracterización observacional de FIUNA: PM₁, PM₂,₅ y PM₁₀

23 de diciembre de 2026. Propuesta metodológica preliminarmente aprobada. Resultados científicos para discusión, exclusivamente bloque de desarrollo 2A, del 1 de abril de 2019 00 UTC al 1 de mayo de 2020 00 UTC (fin exclusivo). Se estudian las once estaciones sin abrir la reserva de prueba ni 2021. El objeto es caracterizar la variabilidad observada; la determinación de procesos atmosféricos requiere los bloques físicos posteriores.

## 1. Soporte y reproducibilidad

La retícula contiene 9.504 horas por estación y 104.544 estaciones-hora calendario. Las tres fracciones comparten exactamente la máscara de admisibilidad: **96.423 estaciones-hora con cubre_6** en cada fracción; 96.177 con cubre_9 y 94.798 con cubre_12. Son 2.900 horas elegibles de Estacion1 y 93.523 del núcleo de 2–11. Hay 1.153.633 tripletas subhorarias numéricas en el intervalo filtrado, incluidas las horas de cobertura insuficiente; cuatro tripletas de ceros, ninguna inversión granulométrica ni valores negativos. La igualdad de máscaras acredita el soporte comparable entre fracciones; el cero y el orden numérico no certifican exactitud metrológica.

La ventana común de las once estaciones desde 1/1/2020 03 UTC tiene 2.893 horas completamente comparables entre sitios; en el núcleo 2–11 se obtuvieron 9.100 horas con todos los sitios válidos. Se cotejaron los 1.848 coeficientes ACF previos de PM₂,₅ (error máximo absoluto 9,99×10⁻¹⁶), 22 umbrales y 44 combinaciones de rachas previas, y mediante agrupación independiente 2.376 intervalos-fracción de las ventanas subhorarias seleccionadas. Las comprobaciones del balance de rachas, episodios, cotas y sello resultaron satisfactorias. La validación científica independiente queda pendiente.

## 2. Magnitud, variabilidad y evolución temporal

En la ventana de las once estaciones con soporte completo, Campus UNA presenta las mayores medianas PM₁ (6,02) y PM₂,₅ (7,73 µg/m³); Barrio Jara tiene la mayor mediana PM₁₀ (11,62). El fondo urbano Ñu Guasu presenta las menores medianas de las tres fracciones (1,55; 2,17; 3,87). Cerrito registra 3,82; 5,01; 8,15. Las distribuciones individuales, sus intervalos intercuartílicos y cuantiles superiores quedan en `distribuciones.tsv` y `distribuciones_soporte_red_completo.tsv`; la figura 01 representa las distribuciones por estación dentro de la misma ventana, con la cobertura propia. La comparación exacta de horas completas está en la segunda tabla.

Mediana de las series de grupo sobre las mismas 9.100 horas del núcleo 2–11 (mediana por hora de las ocho estaciones de tráfico y registro individual de cada fondo):

| Grupo | PM₁ | PM₂,₅ | PM₁₀ |
|---|---:|---:|---:|
| Tráfico | 4,20 | 5,59 | 9,57 |
| Ñu Guasu | 2,66 | 3,66 | 6,44 |
| Cerrito | 4,61 | 5,94 | 9,67 |

Unidades µg/m³. En las horas comunes de la red 11 (enero–abril de 2020), las medianas de las nueve estaciones de tráfico agregadas por hora son 3,58; 4,79; 7,73. Las diferencias medianas contemporáneas Ñu Guasu menos tráfico son −1,75, −2,23 y −3,65, respectivamente. Las de Cerrito son −0,13, −0,19 y +0,14. No son concentraciones medias espaciales de Asunción ni estimaciones de exposición poblacional.

La evolución mensual muestra una disminución en octubre–diciembre de 2019 respecto de agosto–septiembre y una recuperación en marzo–abril de 2020 en varias estaciones. En el semestre abril–septiembre, la mediana horaria de la serie de tráfico en horas completas es 5,07 / 6,69 / 11,84, frente a 3,36 / 4,56 / 7,86 en octubre–marzo (PM₁/PM₂,₅/PM₁₀). Los perfiles diurnos muestran en las estaciones metropolitanas aumentos nocturnos, mínimos de tarde y máximos secundarios matutinos en varios emplazamientos; Cerrito presenta un perfil diferente con concentraciones elevadas de madrugada en abril–septiembre. Las figuras 02–03 documentan estos patrones. La equiponderación de meses calendario modifica la amplitud de la media horaria como máximo absoluto en el núcleo en 0,381, 0,469 y 0,469 µg/m³, respectivamente. El soporte incluye dos abriles y no permite extrapolar una climatología de largo plazo.

**Hipótesis explicativas:** cambios en emisiones, estabilidad y mezcla, transporte regional y humedad pueden contribuir a los ciclos y contrastes. Su contribución relativa queda abierta; las fracciones instrumentales y los emplazamientos individuales delimitan el alcance del resultado.

## 3. Dependencia temporal y espacial

Mediana de ACF Pearson de anomalías (núcleo de diez):

| Fracción | 1 h | 3 h | 6 h | 24 h | 168 h |
|---|---:|---:|---:|---:|---:|
| PM₁ | 0,830 | 0,523 | 0,266 | 0,128 | 0,005 |
| PM₂,₅ | 0,818 | 0,509 | 0,254 | 0,124 | 0,004 |
| PM₁₀ | 0,661 | 0,319 | 0,142 | 0,072 | 0,007 |

PM₁ y PM₂,₅ presentan una persistencia estadística semejante, superior a PM₁₀ en los retardos inmediatos. Al excluir Estacion4 del resumen, las medianas a 1 h son 0,826 / 0,815 / 0,671, preservando el orden. El centrado por fase atenúa los picos diarios de la ACF; no mide tiempo de residencia física. Figura 04. La respuesta instrumental, fuentes locales y variabilidad atmosférica pueden contribuir a la menor persistencia de PM₁₀. No se estima su efecto causal.

Medianas de Spearman de anomalías entre pares de estaciones en la ventana común de 2020:

| Categoría (n pares) | PM₁ | PM₂,₅ | PM₁₀ |
|---|---:|---:|---:|
| Tráfico–tráfico (36) | 0,740 | 0,738 | 0,690 |
| Fondo urbano–tráfico (9) | 0,657 | 0,664 | 0,634 |
| Fondo rural–tráfico (9) | 0,501 | 0,498 | 0,468 |
| Fondo rural–fondo urbano (1) | 0,423 | 0,425 | 0,419 |

La señal compartida se conserva en los pares con Cerrito, aunque es menor que en los pares de tráfico. La CCF descriptiva agregada para los metropolitanos presenta mediana máxima local a cero frente a ±1 h para las tres fracciones; los pares con Cerrito muestran valores a −1 y 0 h próximos (PM₂,₅: 0,472 y 0,458). El signo positivo significa que la estación b antecede a la a. Esto describe la dependencia conjunta, no establece dirección física de transporte. Las observaciones no constituyen réplicas independientes, y los fondos urbano y rural son emplazamientos individuales. Figura 05.

## 4. Relaciones granulométricas y estabilidad

Los cocientes de medias horarias sobre marcas emparejadas PM₁/PM₂,₅ tienen medianas por estación de aproximadamente 0,715–0,795; las de PM₂,₅/PM₁₀ abarcan 0,495–0,735, reflejando una mayor diversidad de la fracción gruesa registrada. Son cocientes de fracciones operacionales del instrumento, no mediciones de composición química.

En Estacion4, el cambio documentado del 19–21/04/2020 se examina con siete días UTC previos (12–18) y posteriores (22–28), excluyendo los de transición. En las marcas de cinco minutos con ambas fracciones positivas:

| Igualdad | Antes | Después |
|---|---:|---:|
| PM₁ = PM₂,₅ | 0/2.016 (0 %) | 182/2.015 (9,03 %) |
| PM₂,₅ = PM₁₀ | 24/2.016 (1,19 %) | 1.182/2.015 (58,66 %) |

Las medianas horarias de las diferencias de fracción fina y gruesa pasan de 1,187 a 0,303 y de 1,766 a 0,015 µg/m³. Se reconoce una pérdida abrupta de separación granulométrica registrada, cuya magnitud exige cautela al interpretar PM₁₀ y cocientes posteriores. La causa instrumental específica requiere bitácoras y referencias; también pueden influir la composición y las condiciones ambientales. Se preservan todas las lecturas y se reporta sensibilidad temporal; ninguna decisión de exclusión general se introduce. La compresión documentada en Estacion2 desde junio de 2020 queda fuera del intervalo de trabajo. Figura 06.

## 5. Intensidad, duración y extensión de episodios observados

Se conserva el diagnóstico de rachas locales por P90/P95 de cada estación y fracción con censura y sensibilidad a separaciones observadas inferiores a seis horas. Para P90 y sin separación, en las estaciones 2–11 se observaron 2.833, 2.862 y 3.286 rachas locales verificadas (PM₁, PM₂,₅ y PM₁₀); 14, 14 y 12 censuradas, respectivamente. La duración mediana es 2 h en las tres fracciones. Este diagnóstico mide transiciones en el instrumento, pudiendo representar episodios físicos locales o regionales.

Nuevo catálogo de coincidencias multisitio, mínimo de dos estaciones simultáneamente sobre sus cuantiles locales, sin unir ausencias. Se presentan los resultados sobre el núcleo fijo de diez estaciones:

| Fracción | Episodios verificados P90 | Censurados | Horas confirmadas multisitio | Mediana duración verificada (h) | Máxima duración verificada (h) | Horas de superación simultánea de los diez P90 |
|---|---:|---:|---:|---:|---:|---:|
| PM₁ | 343 | 26 | 1.650 | 3 | 24 | 137 |
| PM₂,₅ | 341 | 23 | 1.653 | 3 | 29 | 132 |
| PM₁₀ | 408 | 27 | 1.703 | 2 | 24 | 90 |

Las horas confirmadas incluyen episodios censurados; las indeterminadas por observación insuficiente o inicio escalonado son 211 / 205 / 214. Con P95 local las horas multisitio son 857 / 856 / 885 y las horas en que superan las diez estaciones son 49 / 48 / 36. El P90/P95 se calcula en la población evaluable de desarrollo. Las distancias máximas de estaciones simultáneamente sobre umbral llegan a 43,06 km, medida de extensión observada entre receptores y no extensión de una pluma continua.

En la ventana de 11 estaciones, usando los umbrales del desarrollo, las horas multisitio P90 son 360 / 354 / 329; al calcular los cuantiles únicamente en la ventana común, son 533 / 535 / 539. Esta sensibilidad acredita que las duraciones y frecuencias dependen de la población de referencia. Los dos catálogos tienen significado explícito; no se atribuye la diferencia a un cambio de contaminación. La cobertura y censura quedan en tablas por hora y evento. Figuras 07–08.

### Casos observacionales de interés

- El evento PM₂,₅ P90 del 17/06/2019 20 UTC dura 29 h consecutivas con dos o más sitios y llega a abarcar las diez estaciones. El 18/06 a las 07 UTC se registra el máximo horario PM₁₀ del desarrollo en Estacion2 (2.507,54 µg/m³, 12 lecturas) y 1.719,66 en Estacion4. Las otras nueve estaciones tienen mediana PM₁₀ de 447,56; la humedad horaria de las nueve estaciones metropolitanas disponibles varía de 91,22 a 97,66 %. Recalde et al. (2021) documentaron contaminación elevada y neblina el 18 de junio. El patrón compartido aporta evidencia de un fenómeno multisitio; los niveles gruesos extraordinarios deben examinarse por su sensibilidad óptica a humedad y condiciones de aerosol antes de interpretarlos como masa seca real.
- El 01/10/2019 a las 22 UTC, Ñu Guasu registra máximos horarios de PM₁ y PM₂,₅ de 349,18 y 470,30 µg/m³; las medianas de las otras nueve estaciones son 11,20 y 14,35. La humedad registrada en Ñu Guasu es 33,02 %. Es un extremo localizado en esa hora, con magnitudes finas que merecen interpretación a partir de fuentes y procesos locales e información de calidad. Las concentraciones contemporáneas no prueban una causa.
- Otras coincidencias de PM₂,₅ de extensa duración incluyen 26/08/2019 11 UTC (24 h y diez estaciones) y 29/04/2020 16 UTC (24 h y diez estaciones). La observación y cálculo terminan dentro del desarrollo. Las ventanas históricas WRF y los catálogos de serie regional previa tienen criterios propios; este catálogo describe simultaneidad observacional sin utilizar emisiones o salidas de modelo para seleccionar las horas.

## 6. Interpretación integrada y limitaciones

Los hallazgos son coherencia espacial de múltiples fracciones, contrastes observacionales urbano-rurales, ciclos diarios/estacionales, menor dependencia estadística del PM₁₀ y cambios de separación de las fracciones en E4. Se reconocen fenómenos multisitio y extremos con contraste espacial fuerte. Las hipótesis explicativas incluyen transporte regional, acumulación, diferencias de fuentes, mezcla y sensibilidad de los contadores ópticos, que deben contrastarse con meteorología, emisiones y simulaciones en otros bloques. Las fracciones de masa y sus diferencias proceden del mismo equipo y no son observaciones químicas independientes. Los máximos no se han filtrado a posteriori. Ni los 55 pares ni las horas consecutivas se consideran independientes; no se han realizado pruebas de significación ingenuas ni se han fijado parámetros predictivos. Los criterios de episodios son operacionales para esta caracterización, sujetos a discusión, y no constituyen clasificación causal o sanitaria. No se generalizan los resultados a todo 2019–2021 ni a Paraguay completo.

## 7. Productos candidatos

Ocho figuras vectoriales y sus vistas PNG, tablas por estación, fracción, mes, semestre, hora, par y evento; producto horario limitado a desarrollo, manifiesto y verificación. Las figuras 01, 03, 04, 05, 06 y 08 son candidatas principales; 02 y 07 presentan el contexto longitudinal. El detalle de procedimientos y datos se conserva en README. Se recomienda la revisión científica independiente y del investigador antes de incorporar cifras o figuras al manuscrito.
