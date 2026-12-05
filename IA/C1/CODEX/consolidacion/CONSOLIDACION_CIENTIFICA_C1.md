# Consolidación científica de C1

La fase de investigación comprende **31 fichas** de cuatro unidades y su revisión provisional por el investigador. Se desglosan en **60 afirmaciones de trabajo** en el [registro TSV](REGISTRO_AFIRMACIONES_C1.tsv), incluida una deducción adicional de U04 aquí comprobada. Cada fila conserva el identificador y localizador en la ficha de origen, el enunciado vigente, las condiciones, el tipo lógico, la bibliografía, las dependencias y el estado. La investigación fue cotejada internamente. El dictamen independiente sigue pendiente y se podrá iniciar desde el [expediente para Carbon](EXPEDIENTE_VALIDACION_CARBON_C1.md).

## Corpus, alcance y arquitectura

| Unidad | Informe y precisiones vigentes | Fichas |
|---|---|---:|
| U01 · Representación estocástica | [Investigación](../INVESTIGACION_C1_UNIDAD_01.md) · [Adenda](../ADENDA_C1_UNIDAD_01.md) | 7 |
| U02 · Momentos, dependencia temporal y estacionariedad | [Investigación](../INVESTIGACION_C1_UNIDAD_02.md) · [Adenda](../ADENDA_C1_UNIDAD_02.md) | 8 |
| U03 · Esperanza condicional y geometría de la predicción | [Investigación](../INVESTIGACION_C1_UNIDAD_03.md) · [Adenda](../ADENDA_C1_UNIDAD_03.md) | 8 |
| U04 · Ergodicidad e inferencia a partir de una realización | [Investigación](../INVESTIGACION_C1_UNIDAD_04.md) · Deducción adicional en este informe | 8 |

Se conservaron los siete archivos de unidades y adendas enumerados por el investigador. No se localizó un archivo previo e independiente con nombre de adenda de U04 en el árbol de investigación. La aceptación provisional comunicada y la deducción nueva quedan registradas aquí. El [inventario documental](INVENTARIO_DOCUMENTAL_C1.tsv) identifica y verifica las huellas de los insumos.

Los puntos de partida fueron la [propuesta de Codex](../PROPUESTA_INVESTIGACION_C1.md) y la [propuesta de Carbon](../../CARBON/PROPUESTA_INVESTIGACION_C1.md). La [revisión comparativa](../REVISION_COMPARATIVA_C1.md) delimitó el programa y corrigió el significado de las dos clases de predicción, el alcance del núcleo regular, la caracterización de autocovarianzas y las afirmaciones sobre cambio de régimen, evaluación aleatoria y PM₂,₅. Los pasajes exploratorios y los tratamientos condicionados en esas propuestas conservan su función de respaldo. Los cuatro manifiestos son el censo de páginas para las unidades, separado de las búsquedas preliminares y bibliotecas candidatas.

C1 forma parte de la propuesta para la sección 2.4 y prepara la representación de la concentración **observada** que se pretende pronosticar. El blanco de trabajo es un registro procesado escalar de un receptor y un intervalo definido. Admite covariables genéricas y mantiene simbólicos instrumento, frecuencia, horizonte y disponibilidad real. La física atmosférica y los balances de 2.1–2.3 justifican examinar posibles variables exógenas. El aporte predictivo efectivo exige una comparación empírica que controle la tarea, el horizonte, las fuentes disponibles y el protocolo. C2 recibirá los objetos de información y la distribución condicional. C3 recibirá la distinción entre proyecciones, estimación bajo dependencia y generalización. C7 recibirá las proyecciones anidadas y la separación entre pertinencia física y ganancia predictiva. Las decisiones para C4–C6 siguen condicionadas por el diseño y por los modelos que efectivamente se evalúen. [Arquitectura y estado originales](/tmp/PROPUESTA_CARBON_FUNDAMENTOS_IA.md) · [Auditoría y reservas C1–C7, §§1, 3, 6–7](/tmp/AUDITORIA_CODEX_FUNDAMENTOS_IA.md) · [Estado de la tesis](/home/dbaez/tesis_maestria/ESTADO_TESIS.md)

## Deducción adicional de U04 · Autocorrelación consistente con dos autocovarianzas inconsistentes

**Propuesta del investigador y comprobación de Codex.** Sean \(A\) equiprobable en \(\{1,2\}\) y \((\varepsilon_t)\) signos iid simétricos, independientes de \(A\). Escribimos \(B_t=\varepsilon_t+\varepsilon_{t-1}\) y \(W_t=AB_t\). El desplazamiento de los signos es ergódico. \(B_t\) es una función de dos coordenadas sucesivas y los productos \(B_{t+h}B_t\) son observables acotados del mismo desplazamiento. Birkhoff da, para cada \(h\ge0\) fijo y \(N>h\),
\[
 \bar B_N\to0,\qquad
 \frac{1}{N-h}\sum_{t=0}^{N-h-1} B_{t+h}B_t\ \longrightarrow\
 b(h)=\mathbb E[B_hB_0]=
 \begin{cases}2&h=0,\\1&h=1,\\0&h\ge2.\end{cases}
\]
El producto de dos signos distintos tiene esperanza cero. Para \(h=0\) sobreviven dos cuadrados, para \(h=1\) uno y para \(h\ge2\) ninguno. Así \(\gamma_W(h)=\mathbb E[A^2]b(h)=(5/2)b(h)\). El promedio producto de \(W\) tiene límite \(A^2 b(h)\). En \(h=0,1\) sus límites aleatorios difieren de 5 y \(5/2\) respectivamente, de modo que las autocovarianzas de esos desfases son inconsistentes. Para \(h\ge2\), el límite de la autocovarianza muestral sí coincide con cero.

**Centro y denominador.** Con media conocida cero vale la factorización por \(A^2\) en cada par. Con centro muestral, \(\bar W_N=A\bar B_N\) y \(W_t-\bar W_N=A(B_t-\bar B_N)\), así que la factorización vale también exactamente para cualquier \(N\). El centrado no cambia los límites de los promedios de productos de \(B\). Su corrección con divisor \(N-h\) es \(-\bar B_N(L_{N,h}+R_{N,h})+\bar B_N^2\), donde \(L_{N,h},R_{N,h}\) son las medias de \(B_t\) y \(B_{t+h}\) sobre los pares disponibles. Ambas convergen a cero a \(h\) fijo, por Birkhoff, y también están acotadas. Con divisor \(N\) se multiplica toda la autocovarianza por \(1-h/N\), que tiende a uno. En \(h=0\) ambos divisores coinciden.

**Cociente y norma.** En toda muestra donde la varianza estimada es positiva, el cociente de estimadores de \(W\) coincide exactamente con el cociente de los de \(B\), si se usan las mismas convenciones de centrado y divisores. La positividad se da eventualmente casi seguramente porque la estimación de varianza converge a \(2A^2>0\). El cociente satisface
\[
 \widehat\rho_W(h)\ \longrightarrow\
 \frac{A^2 b(h)}{2A^2}=\frac{b(h)}2=\rho_W(h)
 \quad\text{casi seguramente en cada desfase fijo.}
\]
En particular, \(\widehat\rho_W(1)\to1/2\). Por simetría se obtiene lo mismo en \(-1\), con 1 en 0 y 0 para \(|h|\ge2\). Un evento común de probabilidad uno se obtiene por intersección numerable para todos los desfases fijos. La afirmación no es uniforme sobre desfases que crecen con \(N\).

Cauchy–Schwarz acota \(|\widehat\rho_W(h)|\) por 1 con divisor \(N\) para todas las autocovarianzas, y por \(N/(N-|h|)\) con divisor ajustado. La segunda cota es a lo sumo 2 eventualmente a desfase fijo. Si el cociente no se define por denominador cero en una muestra finita, se puede asignar cero como convención técnica para estudiar la convergencia. Con esta extensión uniforme para \(N\) suficientemente grande, la convergencia dominada aplicada al error cuadrático da **convergencia en \(L^2\)** en ambos casos. El cálculo finito exhaustivo comprueba la cancelación para ambas amplitudes, centros y divisores, así como las cotas. La convergencia se establece por el argumento anterior. [C1-U04-05 y C1-U04-07](../INVESTIGACION_C1_UNIDAD_04.md) · [Resultados reproducibles](resultados_consolidacion.txt) · [Ejemplo CE22](REGISTRO_CONTRAEJEMPLOS_C1.md)

## Mapa de dependencias matemáticas

Las flechas de la primera tabla indican qué resultado es indispensable para **la demostración elegida** o qué argumento alternativo permite evitarlo. Los nexos entre capítulos de un manuscrito futuro se indican aparte.

| Desde → hacia | Dependencia efectiva y prueba de cierre |
|---|---|
| U01 operador y registros medibles → U01 leyes finitas, historia, U02 momentos, U03 condicionamiento y U04 ley canónica | Se necesitan variables medibles con espacios de valores e índices definidos. La gravimetría ponderada es una realización posible del operador y constituye un nexo físico, en vez de una premisa general de los teoremas. |
| U01 compatibilidad de leyes → U02 suficiencia de admisibilidad de \(\kappa\) | La normal centrada de cada dimensión se define por su matriz PSD, admitiendo singularidad, y sus marginales coinciden con las leyes de sublistas. A.3.1 de Durrett construye la ley producto. La necesidad de que el núcleo sea PSD se prueba directamente como varianza y no usa extensión. |
| U01 leyes finitas → U04 espacio canónico, con U02 estacionariedad estricta | El proceso dado induce una ley por imagen y los cilindros determinan su invariancia. Se requiere extensión de Kolmogorov solo si se parte de una familia compatible de leyes en vez de un proceso ya construido. El segundo orden no sustituye la invariancia de las leyes. |
| U02 momentos y covarianza → U03 producto interno, ecuaciones normales y caso singular | El segundo momento hace integrables los productos y PSD la matriz de covarianzas. La igualdad modalidad marginal/conjunta se descarta antes de utilizar factorización gaussiana de las características en U03. |
| U01 filtración → U03 elección de \(\sigma(X)\) y de información anidada | La historia es un ejemplo de sub-σ-álgebra. Radon–Nikodym prueba existencia en \(L^1\) con una sub-σ-álgebra arbitraria, sin recurrir a historia natural, ergodicidad, núcleo regular ni proyección. |
| U03 existencia en \(L^1\) y propiedades → U03 ley regular y representación \(f(X)\) | Se usan esperanzas condicionales de indicadores de semiejes racionales, coherencia simultánea y una clase determinante. Doob–Dynkin trata la dependencia de \(\sigma(X)\). Una ley regular no interviene en la prueba de existencia de la media. |
| U03 existencia, sustitución de factores y Jensen → U03 proyección y espacios anidados | Jensen ubica la media condicional de \(Y\in L^2\) dentro de \(L^2(\mathscr G)\); la cerradura se demuestra por subsucesión. Cauchy–Schwarz y extracción de factores dan ortogonalidad y Pitágoras. La torre identifica las composiciones \(P_0P_1=P_1P_0=P_0\). La demostración elegida no define \(L^1\) mediante esa proyección. |
| U04 ley canónica y sucesos invariantes + U03 esperanza condicional → U04 Birkhoff | La preservación da contracciones, compatibilidad de integrales con eventos invariantes e identificación del límite. Birkhoff aporta la existencia casi segura. Para \(L^2\) hay una ruta alternativa mediante isometría y telescopado, con la misma proyección. Ninguna se usa para justificar Radon–Nikodym. |
| U04 Birkhoff + U02 productos y estimadores → U04 consistencia escalar y vectorial | Aplicar al observable coordenada para la media y al producto para covarianzas. Cauchy–Schwarz da integrabilidad del producto con segundos momentos. La media cuadrática de productos exige control adicional. Los estimadores cruzados requieren hipótesis conjuntas o verificar el límite invariante de cada producto. Para autocorrelaciones también intervienen el denominador positivo y cotas del cociente. |
| U02 varianza finita de la media → U04 criterio en \(L^2\) de segundo orden | Contar pares con cada desfase permite consistencia en \(L^2\) sin ninguna interpretación ergódica. La información invariante proporciona la interpretación del límite solo en el marco estrictamente estacionario. |

La agregación entre U01 y U02 anticipa los estimadores que actúan sobre una serie procesada. La relación entre ese operador y \(S^d\) en U04 devuelve una condición sobre la ley de salida, sin alterar la construcción de los registros. La proyección afín y la media condicional de U03 comparan clases formadas con **la misma** información. La comparación poblacional de información anidada de C7 es otro problema. Las pruebas de U03 entregan la herramienta de ortogonalidad y torre para ese desarrollo futuro. La [selección preliminar](PROPUESTA_SELECCION_MANUSCRITO_C1.md) identifica estos nexos con C2–C7.

## Auditoría transversal de coherencia

| Eje | Formulación vigente y alcance |
|---|---|
| Magnitud y reloj | El campo y la concentración seleccionada de 2.2, la respuesta y la lectura, el registro procesado \(Y_{k,v}\) y su valor \(y_{k,v}\) cumplen funciones diferentes. \(s\) puede designar tiempo físico de adquisición y el entero \(t\) un índice. En una base regular de separación \(\delta t\), el desfase \(k\) de las salidas de un promedio con avance \(d\) vale \(kd\delta t\) firmado. El índice no implica esa conversión en datos irregulares. |
| Espacios y σ-álgebras | \(\Omega_{\rm prob}\) es el espacio probabilístico, \(\Omega_{\rm tr}\) el espacio canónico y \(\Omega(t)\) el dominio físico usado en otro contexto. \(\mathscr H_k\) es historia elegida, \(\mathscr G\) información condicionante genérica y \(\mathscr I\) la σ-álgebra **invariante** de U04. Para C2 se propone un símbolo indexado distinto, por ejemplo \(\mathscr F^{\rm disp}_u\), de modo que el lector pueda separar información disponible de invariancia. |
| Medibilidad e integrabilidad | Medibilidad conjunta del integrando más condiciones trayectoria a trayectoria definen la observación. \(L^1(\mathbb P)\) y \(L^2(\mathbb P)\) se justifican separadamente. Para promedios ponderados importa \(\nu_q\); para el registro aleatorio, \(\mathbb P\). Medibilidad global de alineaciones o ajustes no asegura acceso al emitir. Una ley condicional regular usa control simultáneo de versiones y, en C1, espacio de valores boreliano estándar suficiente. |
| Núcleos y desfases | La convención es \(\Gamma_{ij}(h)=\operatorname{Cov}(Z_{t+h,i},Z_{t,j})\). Cambiar los canales permuta el signo. La semidefinición positiva se afirma para el núcleo de bloques y para \(\Gamma(0)\), con posibles singularidades. La ACF y CCF requieren denominadores positivos y sus bandas muestrales tienen nulos propios. |
| Estacionariedad y gaussianidad | La invariancia de leyes implica la de momentos si estos existen. El recíproco necesita, por ejemplo, gaussianidad conjunta, incluida la degeneración, y no mera gaussianidad marginal. Una estandarización por fase fija escala y media; para segundo orden queda verificar el núcleo. Estacionariedad estricta, ergodicidad y ajuste operativo a las series de la tesis son cuestiones distintas. |
| Consistencia y dependencia | Incorrelación no equivale a independencia. Bloques independientes son suficientes para independencia de sus promedios disjuntos. Ergodicidad conjunta da constancia de límites para todos los observables integrables; la consistencia de un promedio particular no da la recíproca. La sumabilidad absoluta es suficiente para la media cuadrática y no es necesaria. El segundo momento basta para consistencia c.s. de productos fijos bajo ergodicidad; para \(L^2\) de esos productos o para bandas asintóticas hay hipótesis adicionales. |
| Predicción | Los enunciados de U03 son poblacionales, calculados bajo una misma tarea y ley. La forma de la media condicional, la distribución condicional, la capacidad de una clase y el error de un modelo aprendido no son intercambiables. Un pico en CCF no prueba mecanismo físico ni aporte incremental. |

Se registraron dos precisiones transversales que merecen confirmación antes de redactar. El dominio de \(\sigma(X)\) completado se trata mediante representantes del espacio original. La mejora por ampliar una clase bajo la misma información no responde a la pregunta empírica de ampliar covariables. Los ejemplos redundantes para exposición se conservan con sus cálculos en el [catálogo de contraejemplos](REGISTRO_CONTRAEJEMPLOS_C1.md). Las discrepancias de bibliografía, hipótesis y edición se agrupan en su [registro específico](REGISTRO_DISCREPANCIAS_C1.md).

## Inspecciones, ejemplares y controles

Una inspección es una fila de los manifiestos de U01–U04. Una página única se identifica por **SHA-256 del ejemplar y número físico del PDF**, aun si una unidad usó texto y otra renderizó una página. Se excluyen de estos totales los pasajes solo localizados en propuestas, la exploración comparativa, los archivos de control y las figuras generadas. En la inspección del cuerpo se incluyen las páginas del manuscrito, clasificadas por separado.

| Fuente | Inspecciones | Páginas únicas | Correspondencias con Carbon | Páginas únicas con correspondencia |
|---|---:|---:|---:|---:|
| Boyd–Vandenberghe 2004 | 1 | 1 | 0 | 0 |
| Brockwell–Davis 1987 | 4 | 4 | 4 | 4 |
| Brockwell–Davis 2016 | 9 | 9 | 8 | 8 |
| Durrett 2019 | 18 | 18 | 18 | 18 |
| Grimmett–Stirzaker 2001 | 3 | 3 | 1 | 1 |
| Hamilton 1994 | 6 | 3 | 6 | 3 |
| Hsieh 2023 | 2 | 2 | 2 | 2 |
| Shumway–Stoffer 2011 | 29 | 26 | 29 | 26 |
| Vallero 2008 | 6 | 6 | 0 | 0 |
| Von Storch–Zwiers 1999 | 2 | 2 | 2 | 2 |
| Wilks 2006 | 4 | 4 | 4 | 4 |
| Williams 1991 | 5 | 4 | 5 | 4 |
| **Bibliografía, 12 ejemplares** | **89** | **82** | **79** | **72** |
| Manuscrito, ejemplar adicional | 10 | 10 | 0 | 0 |
| **Total, 13 PDF de origen** | **99** | **92** | **79** | **72** |

Los manifiestos por unidad dan **25, 35, 23 y 16** inspecciones y **9, 34, 20 y 16** correspondencias. De las 79, 63 son cotejos textuales al omitir espacios y 16 son coincidencias byte a byte de PNG. Se repiten Shumway–Stoffer PDF 41–43, Hamilton PDF 60–61 y 293, y Williams PDF 107. Las coincidencias documentales verifican procedencia y reproducción y no constituyen validación matemática independiente.

Las huellas de los 13 PDF originales coinciden con los manifiestos. Se verificaron las 99 imágenes archivadas y las 16 coincidencias directas con PNG de Carbon. La integridad del resto de materiales se documenta mediante huellas de referencia y se comprueba al repetir el script. Los artefactos de texto de Carbon son los contrastados durante cada unidad y se preservan como insumos. No se extrajo ni renderizó nuevamente la biblioteca para esta consolidación. Las lecturas de contexto al margen de los cuatro manifiestos se citan con sus alcances propios. El [inventario TSV](INVENTARIO_DOCUMENTAL_C1.tsv) distingue filas de inspección, artefactos e insumos.

| Unidad | Controles reproducibles basados en aritmética exacta o enumeración | Evidencia disponible |
|---|---|---|
| U01 | Selector y agregados, leyes compatibles, particiones observacionales | [Script](../unidad01/comprobar_afirmaciones.py) · [Salida](../unidad01/resultado_comprobaciones.txt) |
| U02 | Núcleo inadmisible, matrices de desfase, agregación, ciclos, divisores | [Script](../unidad02/comprobar_resultados.py) · [Salida](../unidad02/resultado_comprobaciones.txt) |
| U03 | Adenda U02-A, pseudoinversa, momentos normales, historia con amplitud común | [Script](../unidad03/comprobar_resultados.py) · [Salida](../unidad03/resultado_comprobaciones.txt) |
| U04 | Nivel y amplitud, fase, normalización, no ergodicidad conjunta y \(h=1\) | [Script](../unidad04/comprobar_resultados.py) · [Salida](../unidad04/resultado_comprobaciones.txt) |
| Consolidación | Inventario de huellas, ampliación de U04 para el cociente y los dos divisores | [Script](comprobar_consolidacion.py) · [Salida](resultados_consolidacion.txt) |

| Figura candidata y condición del pie | SHA-256 PDF | SHA-256 generador |
|---|---|---|
| [Dependencia temporal](../unidad02/ejemplos_dependencia_temporal.pdf). El panel (a) usa desfases de salida y necesita \(kd\delta t\) para convertirlos a tiempo físico. [Generador](../unidad02/generar_figura.py) | 18a2be60dc446462661435194076fb064d5781ed74d25604b51d7190346a4e15 | b1719e8ee06a3b5af987e39a0464e7e10453e9403d642dfda6a54415be267eba |
| [Predicción afín y media condicional](../unidad03/prediccion_afin_condicional.pdf). El ECM usa toda la normal del regresor. [Generador](../unidad03/generar_figura.py) | 29b786306cd57d22dd18057ffc4870b078fed3ac2cde2914bdc2c6a442754d9e | a0189994213553455cebc99c637d9034623811e8ad8cc71a267db18af873985e |

## Pendientes y punto de continuación

Quedan la validación independiente de enunciados y reconstrucciones, el dictamen bibliográfico sobre la frase de Hamilton, la decisión editorial acerca de (2.8), la selección final de ejemplos y la caracterización empírica de protocolo observacional y series de la tesis. El expediente propone módulos autónomos, con preguntas y localizadores para que cada dictamen pueda conservarse aunque la revisión se interrumpa. No se ha formulado todavía el texto definitivo de C1. [Expediente de validación](EXPEDIENTE_VALIDACION_CARBON_C1.md)
