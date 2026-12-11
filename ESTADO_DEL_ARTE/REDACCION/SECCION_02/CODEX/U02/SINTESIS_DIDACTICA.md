# U02 · Guía de estudio

## De la pregunta a las entradas del modelo

La autora quiso estudiar cómo se dispersa el material particulado en Asunción. Una estación aporta concentraciones en un punto. Para representar su evolución en una región también hacen falta las condiciones meteorológicas, la ubicación, hora y composición de las emisiones, y un modelo que calcule el transporte y la transformación de las especies. El estudio conecta estos tres problemas con WRF, SMOKE y CMAQ, respectivamente. Objetivos en p. 7 / PDF 22 y esquema general en §§4.11–4.13.

| Componente | Qué recibe y qué entrega | Cómo aparece en la tesis |
|---|---|---|
| WRF | Toma campos atmosféricos externos y características del terreno, y resuelve la meteorología en una malla regional. | GDAS/FNL de 0,25° cada seis horas. WRF con 5 km en el dominio exterior, 1 km en el interior y 33 niveles declarados. MCIP adapta sus salidas al procesamiento químico. |
| SMOKE | Toma un inventario y genera emisiones en las celdas, horas y especies requeridas por el modelo químico. | NCO prepara archivos mensuales CAMS-GLOB-ANT. SMOKE genera productos de transporte vial, residencial e industria. El enlace ECIP adapta los productos para CMAQ. |
| CMAQ | Usa meteorología, emisiones y concentraciones químicas iniciales y laterales para simular transporte y transformación. | CMAQ 5.3.2 y CCTM con CB06r5. La fuente ilustra especies de aerosol y cortes de PM₂,₅. ICON y BCON explican la función de las condiciones químicas, cuyos archivos concretos quedan sin identificar. |

El anidamiento permite representar la meteorología con más detalle sobre la ciudad mientras una malla más grande cubre su entorno. Refinar el espaciamiento ayuda a representar estructuras más pequeñas, pero la información que aporta un inventario regional sigue dependiendo de su resolución y calidad. Dividir una celda de inventario en celdas más pequeñas exige una regla de reparto. Esa regla no crea mediciones locales ni permite saber por sí misma qué fuente dominó la concentración.

## Cómo leer los resultados

- **Figs. 39–48, pp. 97–101 / PDF 112–116.** Los recuadros presentan el dominio y los mapas mensuales de humedad relativa, presión y temperatura. Los mapas describen los campos medios de WRF para julio–diciembre de 2019. Para relacionar un episodio en un receptor con transporte se necesitan además campos de viento y un soporte temporal apropiado.
- **Figs. 25–38, pp. 89–96 / PDF 104–111.** Comparar los mapas POC de transporte, residencial e industria permite ver cómo varían las emisiones procesadas entre sectores. Las curvas de PEC muestran ciclos en el sector del transporte diésel. Una emisión tiene unidades de cantidad por tiempo, según la representación. La concentración ambiente se expresa como masa por volumen y depende de lo que sucede con las partículas desde que se emiten.
- **Figs. 16–24, pp. 81–86 / PDF 96–101.** Las curvas de sulfato, amonio y nitrato ofrecen evidencia de salidas químicas. La tabla 6 distingue modos de aerosol. Aitken y acumulación representan dos poblaciones finas de distinto tamaño, y CMAQ contempla además un modo grueso. En la fig. 24 el fondo gris solo deja ver las divisiones geográficas. Para decidir qué representan los ceros habría que comparar los datos numéricos con los límites y valores faltantes configurados en el gráfico. Las fechas de los cortes son distintas de la cobertura de simulación.
- **Figs. 49–50, pp. 103–104 / PDF 118–119.** La estación 9 permite examinar cómo coinciden los perfiles horarios de material particulado, temperatura y humedad. Estas asociaciones motivan hipótesis físicas. Para estimar el sesgo del modelo frente a esa estación se necesitan pares de concentración con fracción de partícula, hora, lugar y soporte comparables.

## Organización temporal y trabajo de implementación

Una manera de orientarse en la lectura es escribir tres líneas de tiempo. La sección 6.3 declara un año de simulación meteorológica y muestra julio a diciembre de 2019. Para esos seis meses se prepararon inventarios CAMS. En los mapas de PM₂,₅ aparecen cuatro fechas al comienzo de julio de 2019. Una salida diaria, una media mensual y un corte instantáneo responden a preguntas distintas aunque estén dentro del mismo mes.

La instalación en la DMH, el acceso desde FIUNA y las conversiones de formatos y proyección son resultados técnicos del trabajo. Un inventario preparado para gases de efecto invernadero no necesariamente contiene la especiación o los perfiles que necesita un modelo de composición atmosférica. Adaptar las rejillas fue una dificultad concreta. El volumen de archivos da contexto al trabajo computacional. La tesis no incluye registros de pared, memoria o tareas MPI que permitan comparar costes o diagnosticar la duración química.

Al estudiar nuestro uso de WRF–CHIMERE son transferibles las preguntas sobre malla, condiciones de entrada, unidades, perfiles, disponibilidad de archivos y cotejo con estaciones. Para contrastar un episodio de transporte conviene distinguir los observables. Un AOD evalúa la extinción integrada en columna y el PM₂,₅ superficial mide la concentración cerca del suelo. El expediente de C7 documenta ejemplos de ambos tipos de producto, mientras que crear y evaluar pares comparables para un objetivo horario sigue siendo una tarea metodológica propia.

Para una primera lectura personal, recorrer pp. 66–78 / PDF 81–93, figs. 24, 39 y 50, y §7. En cada paso conviene localizar la entrada, el producto que sale del modelo y la observación con la cual podría evaluarse. El informe contiene las versiones, unidades y localizadores de mayor detalle.
