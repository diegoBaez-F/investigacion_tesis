# Consolidación científica de C2

Las cuatro unidades de C2 fueron revisadas y aprobadas científicamente por el investigador. La consolidación conserva sus **74 afirmaciones, 40 contraejemplos, 48 discrepancias y precisiones y 52 entradas documentales**. La validación independiente de C2 mediante Carbon u otros modelos permanece diferida, complementaria y no bloqueante. La arquitectura preliminar de Carbon se utiliza como antecedente con el alcance documentado en los informes. Las precisiones nuevas de esta consolidación quedan sometidas a revisión del investigador. [Matriz de las 74 afirmaciones](MATRIZ_ESTADO_VALIDACION_C2.tsv)

## 1. Base documental y trazabilidad

| Unidad | Informe | Adenda aplicada | Afirmaciones | Contraejemplos | Discrepancias |
| --- | --- | --- | ---: | --- | ---: |
| U01 | [Información disponible, origen y no anticipación](../U01/INVESTIGACION_C2_U01.md) | [Marcas, selección, procedencia y régimen retrospectivo](../U01/ADENDA_C2_U01.md) | 19 | CE01–CE14 | 14 |
| U02 | [Formulación matemática del objetivo](../U02/INVESTIGACION_C2_U02.md) | [Retransformación, cuantiles y propagación](../U02/ADENDA_C2_U02.md) | 15 | CE15–CE23 | 11 |
| U03 | [Funciones de pérdida y decisiones óptimas](../U03/INVESTIGACION_C2_U03.md) | [CE33, aleatorización y selección medible](../U03/ADENDA_C2_U03.md) | 20 | CE24–CE33 | 13 |
| U04 | [Predicción probabilística y reglas de puntuación](../U04/INVESTIGACION_C2_U04.md) | — | 20 | CE34–CE40 | 10 |

La matriz presenta una fila por identificador, en el orden del registro aprobado. Conserva en columnas separadas el enunciado y las dependencias originales, junto con la formulación consolidada, las hipótesis, las dependencias probatorias y el localizador por líneas del informe o de la adenda. Las referencias C2-DOC remiten a edición, versión, página impresa y PDF, procedencia y comprobación del inventario. Los casos y precisiones están vinculados por identificador. El informe usa CE como abreviatura de C2-CE, y los códigos CC2 designan las precisiones propuestas en esta consolidación. [Afirmaciones aprobadas](../REGISTRO_AFIRMACIONES_C2.tsv) · [Contraejemplos](../REGISTRO_CONTRAEJEMPLOS_C2.md) · [Discrepancias y precisiones](../REGISTRO_DISCREPANCIAS_C2.md) · [Inventario documental](../INVENTARIO_DOCUMENTAL_C2.tsv)

El enlace con C1 se localiza en (2.120)–(2.123) para observación e información y en (2.130)–(2.136) para condicionamiento, núcleos, medias y proyecciones. La agregación física recupera §2.1 (2.6)–(2.8) y el caso de ponderación por caudal de C1 (2.121). De la arquitectura se recuperan el planteamiento de C2, sus fundamentos físicos y los apartados A2 y A3 de la auditoría. Las versiones bibliográficas verificadas se mantienen con los localizadores ya aprobados. [C1](/home/dbaez/tesis_maestria/capitulos/02_procesos_estocasticos.tex) · [Sección 2.1](/home/dbaez/tesis_maestria/capitulos/02_marco_teorico.tex) · [Arquitectura de Carbon](/home/dbaez/investigacion_tesis/IA/C1/CODEX/confrontacion/arquitectura/PROPUESTA_CARBON_FUNDAMENTOS_IA.md) · [Auditoría de Codex](/home/dbaez/investigacion_tesis/IA/C1/CODEX/confrontacion/arquitectura/AUDITORIA_CODEX_FUNDAMENTOS_IA.md)

## 2. Continuidad científica y puentes entre unidades

| Punto de enlace | Paso matemático y función en C2 |
| --- | --- |
| **C1 y §2.1 → U01–U02** | La concentración física \(\rho(t)\) puede integrar un operador de observación. El objetivo \(Y_{n,h}\) es un registro procesado con ventana y versión de verificación declaradas. La identidad de promedios sobre una partición necesita operadores y coberturas compatibles. El paso del tiempo por sí solo no vuelve observable la integral de la parte transcurrida. U01-01, U02-01 y U02-02. |
| **U01 → U02–U04** | El historial retenido define \(\mathcal G_{u_n}^{\mathrm{disp}}\). Las salidas y los artefactos de emisión son medibles al corte, con procedencia y plazo compatibles. Una historia auxiliar \(\mathscr H_{n,j}\supseteq\mathcal G_n\) permite enunciar transiciones. Integrar sobre esa historia mediante torre conserva \(\mathcal G_n\) como información de emisión. La ampliación autorizada por semillas es otro objeto. U01-02–03, U02-05 y U03-04.d. |
| **U02 → U03** | La acción óptima depende del núcleo verdadero \(Q_n=\mathcal L(Y_{n,h}\mid\mathcal G_n)\) y de la pérdida. Si se cambia el objetivo a \(g(\mathbf Y_n)\), se usa la ley imagen correspondiente. Una media lineal puede calcularse desde marginales. La ley de un máximo, un recuento o una unión puede requerir información conjunta o un pronóstico directo del funcional. U02-03–04, U03-04–05. |
| **U03 → U04** | Una ley pronosticada \(\widehat P_n\) puede ser una acción medible. Su pérdida se integra bajo \(Q_n\). Una regla propia vuelve óptimo emitir \(Q_n\) dentro de la clase definida y una estrictamente propia lo distingue en riesgo en el dominio regular. La calibración de una probabilidad emitida se refiere a otra condición. U03-01, U04-01 y CE34. |
| **Cuantiles entre U02, U03 y U04** | La inversa generalizada escoge un representante inferior en U02. U03 identifica \(\{a:F(a^-)\le\tau\le F(a)\}\) como el conjunto de óptimos pinball. U04 integra la pérdida pinball usando esa inversa en todos los niveles para obtener CRPS. Emitir un número finito de cuantiles permite evaluar esos niveles. CE40 delimita qué información queda sin identificar. |
| **Finitud entre U03 y U04** | Las esperanzas ordinarias de variables integrables y las extendidas de variables no negativas tienen alcances distintos. Una varianza condicionada finita casi seguramente puede integrar a infinito. Para interpretar una divergencia como exceso de riesgo hay que justificar la resta por separado. CE25, CE33, CE36, CE38 y CE39. |
| **Dependencia entre U02, U03 y U04** | Las marginales no fijan el acoplamiento en una clase general. Una suma separable puede usar solo marginales para calcular el riesgo, aunque una restricción conjunta cambie las acciones admisibles. Una suma de puntuaciones marginales estrictas identifica directamente las marginales activas. Para un máximo o una alerta de trayectoria, las leyes imagen pueden cambiar con el acoplamiento. CE18 y CE29–CE32. |

La distinción entre **existencia**, **medibilidad de la elección** y **realización operativa** atraviesa las cuatro unidades. Un máximo de recepciones puede no existir en U01. Una transición puede tener una representación medible condicionada a una historia auxiliar sin que el estado se observe al corte en U02. En U03, un ínfimo en acciones abiertas puede no alcanzarse, y un conjunto no vacío de óptimos puntuales exige una selección medible para inducir una regla. En U04, la puntuación de una densidad aleatoria requiere una versión medible conjuntamente con el resultado. La matriz indica qué hipótesis se utilizan en cada caso.

## 3. Inventario de notación propuesto

La propuesta conserva la notación de C1 donde tiene un papel estable. Los cambios de símbolo de la tabla son para una futura redacción. Las derivaciones aprobadas y la columna de formulación original de la matriz preservan las convenciones de origen.

| Objeto | Símbolo propuesto y convención |
| --- | --- |
| Probabilidad de base | \((\Omega,\mathscr F,\mathbb P)\). \(\mathscr F\) designa la \(\sigma\)-álgebra ambiente. |
| Origen, horizonte, registro | \(n\) indexa el origen, \(h\) el horizonte nominal, \(k=k(n,h)\) el registro y \(j\) una posición en la trayectoria. \(H\) es el número de horizontes. Se usa \(k=n+h\) cuando se declara el alineamiento correspondiente. |
| Corte, entrega, validación | \(u_n\) es el corte y \(e_n\) el instante de emisión con \(u_n\le e_n\). \(u_{\rm aj}\) es el corte de ajuste, antes \(\tau\) en U01. \(t_k\) se reserva para la marca del registro. Ventana nominal \(I_k=[a_k,b_k)\), duración \(\ell_k\) y soporte efectivo declarado aparte si hay huecos. |
| Mensajes y versiones | \(i=(j_{\rm dato},v)\) para dato y versión, \(A_i\) para su tiempo de acceso y \(D_i\) para su contenido. \(M_i(u)\) indica llegada y \(W_i(u)\) es el mensaje marcado. \(\bot\) representa ausencia. \(v_*(n,h)\) permite explicitar el identificador de verificación cuando depende del origen y el horizonte. |
| Información y ampliaciones | \(\mathcal G_u^{\mathrm{disp}}\), abreviada \(\mathcal G_n\) en el corte \(u_n\). \(\mathcal G_u^{\mathrm{ret}}\) para un conjunto declarado con insumos retrospectivos, \(\widetilde{\mathcal G}_u^{\mathrm{disp}}\) para semillas autorizadas y \(\mathscr H_{n,j}\) para la filtración auxiliar de estados. \(\mathcal A\vee\mathcal B=\sigma(\mathcal A\cup\mathcal B)\). La \(\mathcal I\) de C1 se reserva para la información invariante. |
| Registro y magnitud física | \(Y_{k,v}\) para registro procesado, \(Y_{n,h}=Y_{k(n,h),v_*(n,h)}\) para objetivo y \(\mathbf Y_n\) para su vector. \(\rho(t)\) es la trayectoria física y \(\langle\rho\rangle_I\) su promedio ideal. \(Y_{\rm pas},Y_{\rm rem}\) designan la descomposición física truncada en el corte, antes \(P,R\) en U02. |
| Estado y transición | \(X^{\mathrm{est}}_{n,j}\) para el estado y \(T_{n,j}(\omega,x,B)\) para el núcleo de transición. En U02 aparecían \(S_j,L_j\). \(\mu_{n,j}\) es la ley del estado al corte. |
| Ley verdadera y ley emitida | \(Q_{n,h}=\mathcal L(Y_{n,h}\mid\mathcal G_n)\) y \(\widehat P_{n,h}\) para la ley emitida. Se suprime \(h\) para un vector o funcional ya declarado. Usar \(Q,P\) para leyes fijas. El \(K_n\) de U02 es el núcleo verdadero \(Q_n\) en U04. Para imágenes, \(g_\#Q\) o \(Q\circ g^{-1}\). |
| CDF y densidades | \(F_P,F_Q\) son las CDF de \(P,Q\) sobre \(\mathbb R\). El par abreviado \(F,G\) se declara solo en los desarrollos escalares pertinentes. \(f_P,f_Q\) son densidades respecto de la misma \(\mu\). \(g\) se reserva para transformaciones y \(f_{\rm pred}\) para la regla computacional cuando pueda confundirse con una densidad. |
| Cuantiles | \(\mathcal Q_F(\tau)=\{x:F(x^-)\le\tau\le F(x)\}\) es el conjunto. \(q^-_F(\tau)\) es la selección inferior \(Q_F(\tau)\) de U02 y \(q^+_F(\tau)\) su extremo superior. \(\tau\) se reserva para niveles cuantílicos, con \(\rho_\tau\) de U03. La \(\rho(t)\) física siempre lleva su argumento temporal. |
| Acciones y pérdidas | \((\mathcal D_{\rm act},\mathscr D_{\rm act})\) es el espacio de acciones, \(a\) una acción puntual, \(\delta\) una regla y \(\delta^\star\) una selección óptima. \(L(a,y)\) o \(L(\omega,a,y)\) es su pérdida. \(S(P,y)\) puntúa una ley emitida, con valores menores preferibles. \(A_i\) y \(a_k\) conservan sus usos temporales. |
| Riesgo, entropía y divergencias | \(r_n(\omega,a)\) y \(R(\delta)\) para riesgo condicionado y poblacional de una acción. \(R_S(P;Q)=\int S(P,y)\,Q(\mathrm dy)\) para puntuación de una ley. \(H_S(Q)=R_S(Q;Q)\) y \(D_S(Q,P)\) para entropía y exceso en su dominio. \(\mathrm{KL}(Q\Vert P)\) se define por cociente, con la verdad primero. |
| Excedencia y alerta | \(b_{\rm exc}\) es el umbral en unidades del objetivo, \(J_{b_{\rm exc}}=\mathbf1_{\{g(\mathbf Y_n)>b_{\rm exc}\}}\) el evento, \(q_{\rm exc}=\mathbb P(J=1\mid\mathcal G_n)\) su probabilidad verdadera y \(\widehat p_{\rm exc}\) la emitida. \(p^\star_{\rm alerta}\) es el umbral de acción por costos. En el caso de dos eventos, \(q_{12}\) designa su probabilidad de intersección. |

En el artículo rector, \(S_{\rm GR}\) se maximiza y \(d_{\rm GR}(P,Q)\) escribe primero el pronóstico. En C2 \(S=-S_{\rm GR}\) y \(D_S(Q,P)=d_{\rm GR}(P,Q)\) donde existe la comparación. El Brier de dos categorías duplica la convención escalar. En CRPS, la CDF de la medida puntual observada es un escalón. En la pérdida logarítmica, la densidad depende de la medida dominante. [U04-01–04](../U04/INVESTIGACION_C2_U04.md)

## 4. Precisiones resultantes de la auditoría

| Código | Hallazgo | Resolución propuesta en la matriz |
| --- | --- | --- |
| **CC2-01** | U01-02.c comprime «la selección por prioridad es medible si hay máximo». En el desarrollo se usa numerabilidad y comparabilidad de marcas observadas. En U01-03.a, la composición prueba medibilidad de la salida y la procedencia y el plazo se verifican por separado. | Restringir la primera prueba al catálogo numerable y la política observable del informe. Formular la segunda conclusión como medibilidad matemática y conservar la auditoría de la ejecución. La adenda de U01 ya resuelve el alcance de normalización y acceso retrospectivo. |
| **CC2-02** | Algunas dependencias reúnen un fundamento y un contraste pedagógico. Las cotas de dos eventos de U02-03.c se demuestran sin usar la identidad de medias de U02-03.b. La recuperación de la CDF en U02-03.d precede a la equivarianza del cuantil. La prueba pinball de U03-03.a identifica el conjunto de óptimos y tampoco requiere equivarianza. | Vincular cotas a inclusión–exclusión y no negatividad de celdas. Usar la inversa generalizada de U02-03.d directamente en U04-04.c. Anclar U02-05.b en la torre de C1 (2.131) y tratar la proyección afín como contraste. |
| **CC2-03** | El control de U02-02.a alude a ventanas disjuntas. Para una trayectoria concreta solo importan los intervalos etiquetados activos. U02-02.c menciona continuidad al discutir el supremo puntual y su recuperación. | La suma coincide con la medida de la unión si los intervalos etiquetados no se solapan en medida positiva. En un intervalo de duración positiva, la continuidad puede identificar el supremo puntual con el esencial. Aun con continuidad, los promedios finitos pueden perder información sobre el supremo. |
| **CC2-04** | El campo de control de U02-04.b afirma que el factor \(\exp(s^2/2)\) «exige» una ley condicional normal. El informe y la adenda derivan el resultado como un caso particular. La frase del registro invierte el sentido de la condición. | Rectificación científica propuesta. «Si \(Z\mid\mathcal G_n\) es normal de media \(m_Z\) y varianza \(s^2\), el factor vale \(\exp(s^2/2)\). Para otra ley se integra la exponencial bajo la ley condicionada». La normalidad es suficiente para la fórmula y puede coincidir el valor numérico en una ley no normal. La formulación original queda visible. |
| **CC2-05** | U03-05.c dice que combinar decisiones marginales requiere conmutación. Con un conjunto de óptimos no unitario, conmutar con una selección concreta es más fuerte de lo necesario. | La condición es que la combinación pertenezca al conjunto de minimizadores de la pérdida para el funcional. Si el óptimo es único, la pertenencia se reduce a igualdad. CE20–CE21 permiten estudiar la distinción conjunto–selección. |
| **CC2-06** | Un peso cero puede dejar una marginal identificada por restricciones de clase. Por ejemplo, si ambas marginales deben ser iguales, identificar una determina la otra. Un funcional con inversa medible en el soporte puede identificar la ley de origen. | Formular el resultado como identificación directa de las marginales activas o de la ley imagen. Identificar la ley completa requiere que el mapa de marginalización o de imagen sea inyectivo en la clase. CE18, CE32 y CE40 siguen siendo controles en las clases generales que admiten sus leyes. |
| **CC2-07** | Las referencias abreviadas como «D05» requieren desambiguación y algunos textos históricos de las adendas conservan el estado anterior a su aprobación definitiva. | Usar identificadores completos y localizadores por líneas. U01–U04 quedan aprobadas por el investigador y la validación independiente de C2 sigue diferida. Conservar las versiones bibliográficas efectivamente cotejadas aunque el nombre del archivo use el año editorial. |

Para comprobar la no necesidad señalada en CC2-04, basta una información trivial. Una variable simétrica en \(\{-1,1\}\) tiene varianza uno y \(\mathbb E e^Z=\cosh(1)<e^{1/2}\), porque \(\log\cosh(1)=\int_0^1\tanh x\,\mathrm dx<1/2\). La ley que asigna \(1/(2b^2)\) a cada uno de \(-b,b\) y la masa restante a \(0\), con \(b>1\), también está centrada y tiene varianza uno. Su momento exponencial es \(1+(\cosh b-1)/b^2\), que supera \(e^{1/2}\) para \(b\) suficientemente grande. Una mezcla de las dos leyes conserva la varianza y permite igualar exactamente \(e^{1/2}\) por linealidad de la esperanza. La mezcla es discreta y \(Y=e^Z\) cumple las hipótesis de U02-04.b. Este control resuelve la necesidad lógica de la condición propuesta sin añadir un identificador al registro de contraejemplos aprobado.

Las adendas resuelven tres correcciones de alcance que conviene mantener al recuperar los resultados. U02-05 usa \(\mathcal G_n\subseteq\mathcal F_0\) para permitir incertidumbre inicial y un núcleo de transición que puede depender de \(\omega\) por información conocida al corte. U03-04 exige controlar la dependencia entre semilla y costos en un empate. U03-05 distingue la intersección de óptimos marginales de la selección medible. En U04, la estrictitud logarítmica se usa en el dominio regular con autoentropía finita. La integral de cocientes conserva su definición en casos en que la diferencia de riesgos falla. [Adenda U02](../U02/ADENDA_C2_U02.md) · [Adenda U03](../U03/ADENDA_C2_U03.md) · [U04-03](../U04/INVESTIGACION_C2_U04.md)

## 5. Función de los contraejemplos y de las discrepancias

Los 40 casos se conservan como material de investigación. «Clave» señala un caso que conviene reconstruir para entender un límite matemático. «Complementario» señala una variación, un control o una ilustración que gana sentido junto al caso principal. Esta clasificación orienta el estudio personal y deja abierta la selección editorial.

| Casos | Clase y relación con las afirmaciones | Papel en el estudio |
| --- | --- | --- |
| **CE01, CE15** | Controles temporales de U01-01 y U02-01. CE01 separa validez de acceso. CE15 muestra una ventana futura al corte y en curso al emitir, y otra ya concluida con verificación pendiente. | Reconstruir ambos relojes. Los números son ilustrativos y carecen de valor como estimaciones de latencia. |
| **CE02** | Caso límite de U01-02.a. Un cero recibido y un dato ausente pueden compartir el valor enmascarado. | Clave para entender la etiqueta de ausencia. Su argumento difiere de la pérdida temporal de CE14. |
| **CE03, CE04, CE14** | Refutaciones de la equivalencia entre vista instantánea e historia, U01-02.b–d. CE03 pierde una versión sustituida. CE04 pierde el bit anterior al deslizar la ventana. CE14 pierde solo la marca de recepción. | CE14 es mínimo y tiene una ley explícita. CE04 añade dos tiempos con bits independientes. CE03 sirve para expedientes históricos de versiones y su comparación es punto a punto. |
| **CE05** | Refutación matemática de medibilidad separada como requisito suficiente para composición operativa, U01-03.a. | Clave. Fijar una coordenada deja secciones borelianas, mientras que componer con la diagonal recupera un indicador no boreliano. |
| **CE06, CE07** | Refutaciones complementarias en U01-03.d. CE06 muestra cancelación de datos efectivamente leídos. CE07 muestra dependencia perfecta usando información ya disponible. | Conviene reconstruir los dos. La salida medible y la procedencia responden preguntas distintas, y la dependencia estadística no fecha los datos. |
| **CE08, CE09** | Ilustraciones punto a punto del corte de uso, U01-04.a/b. Ventana centrada e interpolación bilateral comparten el principio de que una entrada posterior a una etiqueta puede ya estar disponible al emitir. | CE09 permite estudiar además la elección medible de los extremos. Ninguno fija un método de imputación para la tesis. |
| **CE10** | Contraejemplo de normalización de U01-04.c. Dos archivos futuros compatibles dan salidas diferentes con la misma vista pasada. La adenda da masa positiva a ambas historias. | Clave para pasar de una contradicción punto a punto a la imposibilidad de una representación casi segura bajo la ley especificada. Relacionar con CE06. |
| **CE11, CE12, CE13** | Ilustraciones de U01-04.d/e y U01-05. CE11 separa parcial, pronóstico del total y total efectivo. CE12 separa ajuste, emisión y verificación. CE13 distingue trayectoria pronosticada y retrospectiva con la misma llegada. | Tres aplicaciones del mismo criterio de procedencia a objetos distintos. Las latencias, políticas de archivo y versiones efectivas son empíricas y quedan para Metodología. |
| **CE16, CE17** | Contraejemplos de identificación física en U02-02. CE16 conserva medias de ventanas solapadas y cambia la media gruesa. CE17 conserva la media de una ventana y cambia su extremo y duración física de excedencia. | Ambos son clave. Afectan preguntas distintas, la reconstrucción de otra media y la de un funcional no lineal. |
| **CE18** | Refutación de identificación conjunta en U02-03 y U04-05. Tres acoplamientos conservan ambas marginales y cambian la unión de excedencias y la ley de la media. | Caso central de dependencia. Recuperar las cuatro celdas y la unión antes de pasar a CE32. |
| **CE19** | Control algebraico de U02-04.b. Se obtienen media geométrica \(3\), aritmética \(5\) y factor \(5/3\). | Ilustración mínima de Jensen y del factor de retransformación. El razonamiento de CC2-04 aborda otra cuestión, la necesidad de normalidad. |
| **CE20, CE21** | Contraejemplos a la conmutación del cuantil inferior, U02-04.c y U03-03.d. El primero usa una aplicación estrictamente creciente con salto. El segundo usa redondeo. | Complementarios. Ambos conservan pertenencia al conjunto de medianas, pero CE20 muestra que monotonía estricta sin regularidad lateral es insuficiente. |
| **CE22, CE23** | Refutaciones de iteración de medias para mapas no lineales en U02-05. En CE22 la incertidumbre nace con una innovación; en CE23 está en la distribución inicial. | Reconstruir CE23 primero y luego CE22. La integración de una transición no equivale a evaluarla en un solo estado representativo. |
| **CE24** | Falta de un acto óptimo, U03-01.c y U03-02.c. Un ínfimo finito en acciones abiertas queda fuera del espacio admisible. | Clave para separar existencia de selección. CE31 trata otra situación, una restricción que sí permite un mínimo distinto. |
| **CE25, CE33** | Contraste sobre momentos en U03-02 y U04-01.b. En ambos, \(Y\) tiene segundo momento global infinito y momento condicionado finito. | Es indispensable compararlos. En CE25 el riesgo óptimo global vale \(1/4\); en CE33 todas las acciones tienen riesgo global infinito pese a la unicidad condicionada. |
| **CE26, CE27, CE28** | Control algebraico y casos límite de U03-03. Cruce estricto por un átomo, intervalo de óptimos de una ley discreta e intervalo de medianas en una ley continua. | Cada caso delimita una afirmación distinta. CE28 impide usar continuidad como prueba de unicidad. |
| **CE29, CE30** | Refutaciones en U03-04. Igual media y alertas opuestas en CE29; decisión invertida al factorizar sin respaldo costos futuros e indicadores en CE30. | Ambos son clave. El primero exige conocer el evento y su probabilidad. El segundo exige el producto adecuado de evento y costos. |
| **CE31** | Restricción de acciones en U03-05.b/d. El vector de óptimos marginales queda excluido y se obtiene una solución diferente. | Clave para separar factibilidad de la estructura de dependencia de resultados. La adenda añade la condición de selección medible en el caso general. |
| **CE32** | Refutación de que el máximo de decisiones marginales sea la decisión cuadrática para el máximo, U03-05.c y U04-05.b. | Complementa CE18 con un cálculo de pérdida. Mantener las dos leyes conjuntas como control de la misma colección marginal. |
| **CE34** | Calibración con información no utilizada, U04-01.d y U04-02.a. | Clave para distinguir calibración, optimalidad condicionada y estimación del desempeño. |
| **CE35** | Casos de soporte para log-score, U04-03.a/b. Orden de KL, pronóstico de masa nula y soporte común con KL infinita en la variante numerable. | Reconstruir primero la tabla finita y luego la serie de la variante. Distinguen falta de continuidad absoluta y falta de integrabilidad. |
| **CE36, CE38** | Dos fallos de la resta logarítmica, U04-03.c/d. CE36 tiene riesgos ambos infinitos; CE38, autoesperanza indefinida por las dos partes infinitas. | No son equivalentes. En CE36 existe un riesgo extendido y KL es finita. En CE38 ni la esperanza con signo existe, aunque el cociente de una ley consigo misma dé cero. |
| **CE37** | Control de densidad y escala, U04-03.e. El valor individual puede cambiar de signo y el exceso se conserva. | Complementario. Separa la medida de referencia, el valor individual y la comparación entre leyes. |
| **CE39** | Contraejemplo de colas en U04-04.e. CRPS puntual finito con primer momento y auto-riesgo infinitos. | Clave para explicar por qué el dominio de cada representación y el de la estrictitud esperada deben declararse por separado. |
| **CE40** | Refutación de identificación de una CDF desde un número finito de cuantiles en U02-03.d y U04-05.c. | Clave y distinto de CE18. Aquí falta información sobre la propia marginal, mientras CE18 ya fija ambas marginales completas. |

Los controles exactos de Brier en los extremos, del factor de pinball y de CRPS por tramos y pares siguen en U04. La matriz vincula afirmaciones y casos, incluidos los reutilizados en varias unidades. El siguiente cuadro agrupa las 48 precisiones originales por función. Los números de la segunda columna se leen dentro de cada unidad.

| Unidad | Discrepancias del registro | Alcance consolidado |
| --- | --- | --- |
| U01 | D01, D03, D08, D09 | Relojes, versiones, cita efectiva de Lim y acceso de productos. Identificación bibliográfica resuelta. Latencias y procedencia requeridas en Metodología. |
| U01 | D02, D06, D11, D12 | Representación marcada, adaptación frente a previsibilidad, pérdida de historia y máximo. Precisiones matemáticas resueltas en informe y adenda, con alcance de selección explicitado en CC2-01. |
| U01 | D04, D05, D07, D10, D13, D14 | Trayectorias, operadores tardíos, procedencia, archivos históricos, alcance punto a punto o casi seguro y oráculo. D05 y D07 expresan una condición de uso, no una clasificación general del método. Evidencia histórica pendiente de Metodología. |
| U02 | D01, D02, D03, D09 | Soporte, recompilación de medias, máximos y horizonte propio. D09 conserva el diseño abierto y CC2-03 precisa el alcance matemático de D03. |
| U02 | D04, D06 | Identificación marginal/conjunta y conjunto de cuantiles. La adenda demuestra pertenencia de la imagen al conjunto transformado. U04 usa esa distinción. |
| U02 | D05 | Retransformación y esperanza extendida, resueltas en la adenda. CC2-04 corrige el sentido de la condición suficiente de normalidad en el registro breve. |
| U02 | D07, D10, D11 | Proyección lineal, iteración de medias, historia auxiliar y núcleo aleatorio. La distribución inicial condicional puede ser no puntual. Se conserva el contraste entre referencia bibliográfica y formulación propia. |
| U02 | D08 | Versiones de archivo de Lim y Gneiting. Cuestión documental resuelta por identificación del ejemplar, independiente de las hipótesis de las afirmaciones. |
| U03 | D01, D08, D12 | Alcanzabilidad, restricciones conjuntas y selección medible. Régimen producto bajo mínimos y selecciones, o prueba de factibilidad de los óptimos. |
| U03 | D02, D03, D04, D10 | Riesgos extendidos, segundo momento, raíz del MSE y finitud condicionada frente a global. CE25 y CE33 son los controles cruzados. |
| U03 | D05, D09 | Cuantil conjuntista y decisión para un funcional. CC2-05 explicita pertenencia, manteniendo la conmutación como condición suficiente. |
| U03 | D06, D07, D11 | Matriz de Wilks, costos dependientes y aleatorización. La adenda separa independencia conjunta suficiente y condición exacta de preservación del empate. |
| U03 | D13 | Estado transversal de la validación independiente. Diferida, complementaria y no bloqueante para C2. |
| U04 | D01, D04 | Orientación de pérdida y escala de Brier. Diferencias de convención resueltas explícitamente. |
| U04 | D02, D05, D06 | Existencia de esperanzas, dominio regular logarítmico y escala. La divergencia por cociente está definida en casos donde la resta de riesgos no existe. |
| U04 | D03 | Calibración respecto del pronóstico frente a optimalidad en la información. CE34 delimita el enunciado. La calibración empírica concreta queda fuera de la consolidación. |
| U04 | D07, D08, D09 | Colas de CRPS, factor cuantílico y diferencia entre ley empírica y estimación por realizaciones. Se preservan las demostraciones y los controles de U04. |
| U04 | D10 | Identificación de cuantiles, marginales y acoplamiento. CC2-06 declara qué se identifica directamente y qué depende de restricciones de clase. |

## 6. Itinerario de reconstrucción para estudio personal

Los itinerarios siguientes son rutas de estudio, con preguntas de comprobación y localizadores para volver a las demostraciones completas. Un resultado puede ser prescindible en la futura exposición y seguir siendo necesario para entender por qué se imponen sus hipótesis.

### 6.1. De la disponibilidad a una regla medible

**Conocimientos previos.** Preimágenes, \(\sigma\)-álgebra generada por una variable, rectángulos de producto y filtración. Recuperar C1 (2.122)–(2.123).

1. Construir la preimagen del evento «llegó» y la preimagen de un conjunto de mensajes marcados. Comprobar que el valor auxiliar de \(D_i\) cuando no llega el mensaje queda oculto por \(\bot\).
2. Construir el truncamiento \(W_i(u)\mapsto W_i(s)\) para \(s\le u\) y deducir \(\mathcal G_s^{\mathrm{disp}}\subseteq\mathcal G_u^{\mathrm{disp}}\). Repetir el argumento cuando se almacenan todos los mensajes binarios, y comprobar con CE14 por qué falla para dos instantáneas solas.
3. Para una elección de versión numerable, representar el evento de elegir \(i\) como la llegada de \(i\) y la ausencia de un candidato de mayor prioridad. Con hora de recepción, comparar las marcas elegibles y resolver empates. Probar la falta de máximo en \(A_i=1-1/i\). Después justificar la composición de característica y artefacto mediante rectángulos y aplicar CE05.
4. Auditar una salida y sus insumos por separado. CE06 permite un valor medible con una implementación inadmisible. CE07 muestra que la información física útil puede estar legítimamente asociada al futuro. CE10 distingue una incompatibilidad de historias de una imposibilidad casi segura.

**Aplicación.** Clasificar una ventana de estación, un producto numérico y una trayectoria a partir de los mismos criterios de recepción y versión. Reconstruir el ejemplo CE13 haciendo explícitas la llegada de la trayectoria y la fecha del campo usado. [U01, §§01–05](../U01/INVESTIGACION_C2_U01.md) · [Adenda U01](../U01/ADENDA_C2_U01.md)

### 6.2. Del soporte físico a la variable objetivo

**Conocimientos previos.** Integral de Lebesgue temporal, medidas imagen y operadores de observación. Recuperar §2.1 (2.6)–(2.8) y C1 (2.120)–(2.121).

1. Para \(A_j=\ell_j^{-1}\int_{I_j}\rho(t)\,\mathrm dt\), extender cada peso a una densidad \(w_j\mathbf1_{I_j}/\ell_j\). La igualdad de medias para toda \(\rho\) acotada equivale a igualdad casi por doquier de \(\sum_j w_j\mathbf1_{I_j}/\ell_j\) con \(\mathbf1_I/|I|\). Para la necesidad, usar indicadores de los conjuntos en que la diferencia de densidades es positiva o negativa. Para la suficiencia, integrar la trayectoria.
2. En una partición se obtienen pesos \(\ell_j/|I|\). Para ponderación por caudal, recuperar las masas de caudal de cada subintervalo y verificar que numerador y denominador corresponden al mismo operador. Probar CE16 y CE17 para distinguir la pérdida de una media gruesa de la pérdida de extremos y duración.
3. Separar el promedio ideal en \(Y_{\rm pas}+Y_{\rm rem}\). Si \(Y_{\rm pas}\) es medible al corte, para un conjunto \(B\) usar \(\int\mathbf1_{\{Y_{\rm pas}(\omega)+r\in B\}}K_{\rm rem}(\omega,\mathrm dr)\). Justificar la identidad primero con funciones rectangulares en valor pasado y restante y luego por extensión monótona. Si la parte pasada no se observó efectivamente, mantenerla dentro de la incertidumbre.

**Aplicación.** Definir qué significa predecir un promedio horario de PM₂,₅, una parte aún no observada o un máximo de registros. La verificabilidad de esos objetos depende del soporte y de la versión de medición. [U02, §§01–02](../U02/INVESTIGACION_C2_U02.md)

### 6.3. De la ley al corte a la propagación y los funcionales

**Conocimientos previos.** Núcleo regular, esperanza condicional, linealidad, propiedad de torre y medida imagen. Recuperar C1 (2.130)–(2.132).

1. Para \(\mathbf Y_n\) y un funcional boreliano \(g\), verificar que el núcleo imagen en \(B\) es el núcleo vectorial en \(g^{-1}(B)\). En CE18 tomar cuatro celdas, fijar las marginales y variar la probabilidad de intersección. Comprobar qué sucede con la unión, la media esperada y la distribución de la media.
2. En la historia auxiliar \(\mathscr H_{n,j}\), si \(T_{n,j}(\omega,x,B)\) da la transición al estado siguiente, aplicar torre a su indicador. La ley al corte cumple \(\mu_{n,j+1}(\omega,B)=\int T_{n,j}(\omega,x,B)\,\mu_{n,j}(\omega,\mathrm dx)\). Para llegar a esta identidad con dependencia en \(\omega\), comprobar primero indicadores de rectángulos en la información del corte y el estado, y extender la identidad por clase monótona. Repetir el paso para cilindros finitos para reconstruir el camino bajo la hipótesis de transición adecuada.
3. Para la media, comparar \(\mathbb E[m_j(\omega,X^{\rm est}_{n,j})\mid\mathcal G_n]\) con \(m_j(\omega,\mathbb E[X^{\rm est}_{n,j}\mid\mathcal G_n])\). Extraer coeficientes conocidos si \(m_j\) es afín bajo integrabilidad. Comprobar en CE23 la pérdida de dispersión al sustituir un estado inicial por su media y en CE22 el mismo fallo tras la primera innovación.
4. Usar Jensen sobre el núcleo para la retransformación de CE19. La extracción no negativa de \(e^{-m_Z}\) muestra que el factor condicionado vale \(e^{-m_Z}\mathbb E[e^Z\mid\mathcal G_n]\). Explicar por qué esta finitud casi segura no demuestra integrabilidad del factor antes de condicionar.

**Aplicación.** Una salida vectorial de concentraciones o de covariables atmosféricas puede estar disponible al corte y no especificar una distribución de trayectorias. La ley del camino necesita hipótesis de transición o un acoplamiento declarado. [U02, §§03–05](../U02/INVESTIGACION_C2_U02.md) · [Adenda U02](../U02/ADENDA_C2_U02.md)

### 6.4. Riesgo, selección y decisiones cuantílicas

**Conocimientos previos.** Medibilidad producto, convexidad, derivadas unilaterales, integración condicionada y convergencia dominada. Recuperar C1 (2.130)–(2.135).

1. Demostrar \(r_n(\omega,\delta(\omega))=\mathbb E[L(\omega,\delta(\omega),Y)\mid\mathcal G_n]\) con rectángulos en corte y resultado, y avanzar a pérdidas no negativas por clase monótona. Integrar una desigualdad de riesgos para justificar Bayes poblacional. Probar el converso bajo referencia finita a partir de que una variable no negativa de esperanza cero se anula casi seguramente.
2. Completar el cuadrado bajo cada ley condicionada para obtener \(v_n+(a-m_n)^2\). Reconstruir las series de CE25 y CE33 e identificar el término que se puede integrar. Distinguir distancia mínima en un conjunto de acciones, alcanzabilidad del ínfimo y medibilidad. CE24 y CE31 sirven para comprobar esas etapas por separado.
3. Para pinball, fijar la pendiente respecto de la acción a cada lado de \(y\). Los cocientes de diferencias están uniformemente acotados y la convergencia dominada da las pendientes izquierdas y derechas \(F(a^-)-\tau\) y \(F(a)-\tau\). Aplicar el criterio convexo de mínimo y demostrar que el representante inferior es medible mediante una unión numerable de sucesos \(F(q)\ge\tau\) con \(q\) racional.
4. Reconstruir CE26, CE27 y CE28 para distinguir salto, nivel plano discreto y nivel plano continuo. Para CE20–CE21 probar las inclusiones \(\{g(Y)<g(x)\}\subseteq\{Y<x\}\) y \(\{Y\le x\}\subseteq\{g(Y)\le g(x)\}\); concluir pertenencia al conjunto y comprobar qué sucede con el representante inferior.

**Aplicación.** Una mediana o un cuantil alto de concentración son decisiones para pérdidas distintas de la media cuadrática. La formulación teórica deja por decidir qué pérdida responde a la pregunta del estudio. [U02, §04 y adenda](../U02/ADENDA_C2_U02.md) · [U03, §§01–03](../U03/INVESTIGACION_C2_U03.md) · [CE33](../U03/ADENDA_C2_U03.md)

### 6.5. De una probabilidad de excedencia a una acción

**Conocimientos previos.** Esperanza de un indicador, producto condicionado y comparación de dos costos.

1. Para \(p=\mathbb P(J=1\mid\mathcal G_n)\), comparar \(c_{\rm FP}(1-p)\) y \(c_{\rm FN}p\). Tratar explícitamente el empate y los costos nulos antes de dividir. Reproducir el cambio de referencia de la matriz de Wilks restando \(C\) en la columna con evento y comprobar que el umbral resultante es \(C/L\) bajo las hipótesis correspondientes.
2. Para costos aleatorios, la comparación es la de \(\mathbb E[C_{\rm FP}(1-J)\mid\mathcal G_n]\) y \(\mathbb E[C_{\rm FN}J\mid\mathcal G_n]\). Reconstruir CE30 para ver por qué separar el producto requiere una condición adicional.
3. Con \(D\) el indicador de alertar, \(Z_0,Z_1\) los costos de ambas acciones y empate finito, el costo de la política mezclada difiere del costo base en \(\mathbb E[D Z_1\mid\mathcal G_n]-\mathbb E[D Z_0\mid\mathcal G_n]\). Es cero cuando ambas esperanzas coinciden. La condición de independencia de la semilla es un modo suficiente de obtenerlo. Explicar por qué una semilla conectada con el resultado futuro puede cambiar el problema de información.

**Aplicación.** Distinguir la excedencia física de PM₂,₅, su probabilidad al corte y el umbral de alerta. CE29 muestra que idéntica media puede llevar a acciones opuestas. [U03, §04](../U03/INVESTIGACION_C2_U03.md) · [Adenda U03, §2](../U03/ADENDA_C2_U03.md)

### 6.6. Propiedad estricta, Brier y pérdida logarítmica

**Conocimientos previos.** Esperanzas en sentido extendido, densidad respecto de una medida de referencia, desigualdad del logaritmo y comparación de riesgos.

1. Fijar una clase de leyes y distinguir \(R_S(P;Q)\), \(H_S(Q)\) y \(D_S(Q,P)\). Recuperar el orden de los argumentos y el cambio de signo de Gneiting y Raftery. Mostrar por qué una regla estricta determina un óptimo de riesgo en una clase, mientras que CE34 permite calibración de una probabilidad constante que desaprovecha información del corte.
2. Desarrollar \(q(1-p)^2+(1-q)p^2=q(1-q)+(p-q)^2\). Evaluar las cuatro esquinas de \([0,1]^2\). Comprobar que sumar los dos indicadores complementarios duplica el resultado. Elegir una probabilidad por Brier y una alerta por costos son problemas distintos.
3. Para la pérdida logarítmica, estudiar \(t=g/f\) en \(\{0<g<f\}\). La cota \(t\log(1/t)\le1/e\) acota la parte negativa de KL. Con \(s=f/g\) sobre \(\{g>0\}\), usar \(-\log s\ge1-s\) para verificar la desigualdad y la igualdad solo para leyes iguales. Después separar \(-\log f=-\log g+\log(g/f)\). La integrabilidad absoluta de \(\log g\) bajo \(Q\) justifica identificar KL con la diferencia de riesgos.
4. Reconstruir CE35 con masa nula y comparar el orden de KL. Para CE36, comprobar que cada bloque aporta al menos \(\log 2\) al auto-riesgo, mientras que el cociente es dos sobre la masa verdadera. Para CE38, comprobar que cada bloque aporta \(\pm\log 2\) y que divergen ambas partes. Rehacer CE37 cambiando de escala y comparar el jacobiano común con el cociente de densidades.

**Aplicación.** Evaluar una probabilidad de excedencia o una densidad de concentraciones exige saber cuál objeto se emitió y cómo se representa el soporte de la observación. La decisión de incluir masas puntuales o agrupar resultados modifica la ley evaluada. [U04, §§01–03](../U04/INVESTIGACION_C2_U04.md)

### 6.7. Tres pruebas de CRPS y sus dominios

**Conocimientos previos.** Tonelli, continuidad derecha de una CDF, independencia de copias y cuantil generalizado de U02.

1. Para umbral \(z\), fijar \(j_z=\mathbf1_{\{y\le z\}}\) y reconocer Brier escalar con pronóstico \(F(z)\). Obtener \(\mathbb E|X-y|\) como integral de \(F(1-j_z)+(1-F)j_z\) mediante la distancia entre dos escalones. Para dos copias independientes, \(\tfrac12\mathbb E|X-X'|\) integra \(F(1-F)\). Restar con ambas esperanzas finitas en \(\mathcal P_1\) y comprobar el caso puntual \(X=a\).
2. Representar pinball por longitudes a cada lado de \(y\). Usar \(q^-_F(\tau)\le z\iff\tau\le F(z)\) para integrar \(\tau\) desde 0 hasta \(F(z)\) a la izquierda y \(1-\tau\) desde \(F(z)\) hasta 1 a la derecha. Los resultados \(F(z)^2/2\) y \((1-F(z))^2/2\) fijan el factor dos. Tonelli permite el cambio de orden y no exige densidad ni continuidad estricta.
3. Integrar el riesgo de Brier bajo la CDF verdadera \(G\) para obtener \(\int G(1-G)+\int(F-G)^2\). Verificar por colas cuándo es finito el primer término. Si el segundo es cero, para cualquier \(x\) elegir \(z_m\downarrow x\) fuera del conjunto nulo y concluir \(F(x)=G(x)\). CE39 permite comprobar que una puntuación puntual puede existir finita aun si el riesgo autoesperado es infinito.
4. Interpretar los pares de un pronóstico empírico. Con ley equiponderada se usa \(m^2\) pares incluyendo diagonales. Si los puntos son copias iid de una ley que interesa evaluar, se usan \(m(m-1)\) pares distintos para estimar la distancia esperada. Identificar cuál comparación necesita independencia. Verificar los valores exactos en \(y=2\) y \(y=3\) para la ley discreta del informe.

**Aplicación.** Una ley emitida como conjunto finito de realizaciones puede ser el pronóstico que se evalúa o una representación muestral de otra ley. Esta elección cambia la justificación matemática del término de distancias. [U04, §04 y controles exactos](../U04/INVESTIGACION_C2_U04.md)

### 6.8. De marginales a distribución conjunta y desempeño del funcional

**Conocimientos previos.** Ley imagen, esperanza lineal, riesgo condicionado y propiedad estricta.

1. Bajo pesos activos \(w_j>0\) conocidos, expandir el exceso de una suma de puntuaciones en \(\sum_j w_j D_j(Q_j,P_j)\). Con referencia finita, la suma no negativa se anula si y solo si se anulan todos sus términos. Determinar qué identifica cada \(D_j\) y qué deja indeterminado el mapa \(P\mapsto(P_j)_j\).
2. Para una decisión separable, sumar las diferencias respecto de los mínimos marginales. Distinguir una cota alcanzable en el producto de acciones de su alcanzabilidad con restricción conjunta. Si la intersección de óptimos factibles es no vacía casi seguramente, justificar la selección medible, por ejemplo mediante enumeración y elección del primer candidato apto. CE31 muestra una restricción que excluye el óptimo marginal.
3. Comparar dos acoplamientos con marginales idénticas en CE18 y CE32. Bajo uno de ellos, el máximo observado puede ser constante mientras la combinación de medias predichas da otro valor. Reconstruir la ley del máximo por imagen y decidir con la pérdida escalar apropiada. En CE40 comprobar que un número finito de niveles puede dejar indeterminada incluso una sola CDF.
4. Interpretar la regla de energía solo como una referencia localizada para evaluar leyes vectoriales en otra investigación. Para esta fase, distinguir evaluación de una distribución escalar, de cuantiles puntuales, de marginales y de la ley de un funcional, con el alcance que ya se puede demostrar.

**Aplicación.** Evaluar probabilidades por horizonte permite estudiar una parte del pronóstico. Una decisión sobre un episodio, su máximo o la ocurrencia de alguna excedencia requiere declarar cuál es el objetivo y cuál es la información de dependencia que utiliza. [U02, §03](../U02/INVESTIGACION_C2_U02.md) · [U03, §05](../U03/INVESTIGACION_C2_U03.md) · [U04, §05](../U04/INVESTIGACION_C2_U04.md)

## 7. Comprobaciones de integridad y cuestiones pendientes

Se cotejaron las 52 filas del inventario contra los SHA-256 de los 28 archivos distintos a los que remiten. Todas coincidieron, incluida la huella de la biblioteca empleada. Se verificó la existencia de 74 identificadores científicos únicos, 40 contraejemplos consecutivos y 48 precisiones con identificadores únicos por unidad. Se comprobaron los localizadores por líneas de la matriz y se volvieron a ejecutar los controles exactos de U02, U03, la adenda de U03 y U04. La comprobación documental no constituye validación científica independiente. El repositorio estaba limpio en la base de C1 indicada abajo.

Huellas de los once archivos fuente, registradas antes de la consolidación y comprobadas después de su entrega.

| Archivo | SHA-256 |
| --- | --- |
| U01/ADENDA_C2_U01.md | 515e153ac3fed4346b2ecbea2b6f47bdd62cebdf037d785464961c9401cd9649 |
| U01/INVESTIGACION_C2_U01.md | 404643a36c0d57846ec54acefe5a77f9e424f2d4e2cb2743a2eec0e717dc6d4b |
| U02/ADENDA_C2_U02.md | c9bb07425c23f20fbb1ff7067d0b7bb432d726c8526571daefb9c6e2c9ebf2a6 |
| U02/INVESTIGACION_C2_U02.md | 997d356d1906a1fd37d76081a7ecb8d6738cba54ac64769fe8d847c827f26b76 |
| U03/ADENDA_C2_U03.md | 54093ce58086ffd134551a893b2efbb1166ff00f1280a947a8abf697a874dbc9 |
| U03/INVESTIGACION_C2_U03.md | 781f476c2fe0457381f863826ae192312b0411971decbcdc47594048ad9693bb |
| U04/INVESTIGACION_C2_U04.md | d03f36ee7efe084cf13893b3ebdb4c7ec176b3ce590eb592b1eaa88161257651 |
| REGISTRO_AFIRMACIONES_C2.tsv | 1a28c858098ab1a6c194715ceef53a10448bd327eee1b559f360bad9b46ad01c |
| REGISTRO_CONTRAEJEMPLOS_C2.md | 6054c5262a77dd54a196efe3da92e1c03ba6353131a689badc794d7fd5a8c04f |
| REGISTRO_DISCREPANCIAS_C2.md | a8b4f31607770ec106db9d071afaed87eeee26160c830c54a56517427752daf0 |
| INVENTARIO_DOCUMENTAL_C2.tsv | 20c8e2894ac923be03eeb5bb83a4fc79a74052eb335a58664c8c20ed46f9a77b |

La procedencia de C1 corresponde al commit 291e1e18be76de251cf809379a53b717562d5e3e. Los siete archivos de informes y adendas y los cuatro registros aprobados conservan su contenido. La consolidación crea únicamente este informe y la matriz.

Quedan pendientes la revisión de las precisiones CC2 por el investigador y la futura decisión editorial sobre qué demostraciones presentará el manuscrito y cuáles conservará el material de estudio. Las preguntas de validación independiente de cada informe se mantienen como recurso opcional. En el diseño experimental se documentarán el soporte y la versión de los registros, los archivos de procedencia y latencia, el régimen de información de cada comparación, los horizontes, los costos y las reglas de evaluación seleccionadas con sus dominios. El análisis de esas elecciones, las métricas experimentales definitivas y la redacción requieren una autorización posterior.
