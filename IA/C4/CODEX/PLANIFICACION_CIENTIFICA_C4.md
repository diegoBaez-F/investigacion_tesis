# Planificación científica de C4

**Aprendizaje supervisado sobre ventanas temporales y ensambles de árboles de decisión · 5 de diciembre de 2026**

## Antecedentes y objeto

C4 abre §2.5 a partir del manuscrito aprobado en aaa8cada0717d3e90c887af1429b3ed13ce03703 y del expediente científico hasta 62a5868dac046b3cf36208e7405b2c06c258d9b2. Se recuperaron la propuesta y la auditoría de arquitectura archivadas bajo C1, incluida A6. La propuesta de Carbon conecta ventanas, estrategias multihorizonte, árboles y ensambles. Se adopta la corrección de A6 a la acotación del rango de respuestas y se mantienen separadas la identidad de varianza de un promedio y las cotas de generalización de un bosque.

El hilo conductor es el registro procesado de PM₂,₅ con hora de validez, versión y corte informativo explícitos. El objetivo es mostrar cómo pasar de ese registro y de insumos de procedencia conocida a una representación apta para aprender funciones no lineales, y qué propiedades se deducen de los criterios de ajuste. Las propiedades estructurales se prueban bajo sus hipótesis. El desempeño, las configuraciones y la capacidad predictiva incremental quedan como preguntas del diseño experimental.

| Unidad | Núcleo matemático | Fuente principal y contraste | Reservas |
|---|---|---|---|
| U1 | Filtración de registros y representación medible; composición de retardos, diferencias, promedios y términos espaciales; conjunto de orígenes etiquetados; formulaciones multihorizonte. | C1 (2.120)–(2.129), C2 (2.144)–(2.146) y (2.153)–(2.161), C3 (2.172)–(2.178); Lim et al., versión consultada de 2020, pp. 4–6 / PDF 4–6. | Dimensión finita, suficiencia para una pérdida y reconstrucción del estado son cuestiones distintas. Evitar fijar ventanas, datos o algoritmos de validación. |
| U2 | Particiones CART, estimadores constantes y ganancia exacta bajo cuadrados. Optimalidad local y límites de la invariancia a reparametrizaciones. | Hastie et al., 2.ª ed., §9.2.2–9.2.3, pp. 307–310 / PDF 326–329; relación con decisiones de C2. | Los detalles de poda, valores faltantes, empates y discretización ilustran los límites. No se selecciona una implementación. |
| U3 | Promedio aleatorizado, varianza total y cota algebraica de equicorrelación; bootstrap y alcance de OOB temporal. | Hastie et al., §8.7, pp. 282–283 / PDF 301–302 y §§15.2–15.4.1, pp. 587–588, 592 y 597–598 / PDF 606–607, 611 y 616–617. Breiman (2001), §§1.1, 4, 11, pp. 6, 11–12 y 25–26 / PDF 2, 7–8 y 21–22. | Separar correlación marginal de predicciones en un punto y correlación de residuos de Breiman. Inferencia temporal y diseño OOB quedan en C7. |
| U4 | Aproximación del gradiente, búsqueda de paso, contracción y pérdidas. Modelo cuadrático regularizado de XGBoost y reconstrucción exacta de A6. | Friedman (2001), §§2–4, pp. 1191–1196 / PDF 3–8 y §5, p. 1203 / PDF 15. Chen y Guestrin (2016), v3 consultada, §§2.1–2.3, PDF 2–3. Hastie et al., §§10.10 y 10.12.1, pp. 358–361 y 364 / PDF 377–380 y 383. | Selección de hiperparámetros y ejecución quedan abiertas. Pérdida cuantílica y objetivos no lisos se relacionan con C2 y con pseudorresiduos, no con una expansión Hessiana ordinaria. |

## Selección editorial y controles

Se propone una sola subsección, §2.5.1, con la secuencia anterior en prosa continua. Los resultados centrales son la diferencia entre representación e información, la ganancia exacta de una división, la descomposición de varianza y la adición de árboles por gradiente. El caso XGBoost permite precisar qué cambia al introducir curvatura y penalización, y se incluye como formulación publicada específica. El contraejemplo A6 se obtiene a mano y con fracciones exactas. Un segundo contraejemplo de profundidad fija comprueba que una raíz con mayor ganancia puede dejar un árbol final inferior.

Se propone una figura propia de dos paneles. El primero muestra por qué una transformación estrictamente creciente conserva la partición de entrenamiento cuando el corte se elige por rango, aunque un punto nuevo pueda cambiar de hoja si se recalcula un punto medio. El segundo muestra el exceso de rango de A6 en puntos observados. Los casos son analíticos y no contienen datos de la tesis. La notación de apertura recupera \(u_n,e_n,Y_{n,h},\mathcal G_n,\Phi_n\) de C2 y los riesgos de C3.

El registro de ESTADO_TESIS confirma trabajo predictivo realizado y deja pendiente su inventario detallado. En el manuscrito aprobado, Metodología y Resultados no identifican el banco de modelos que permitiría certificar la ejecución de cada familia. La investigación explica los mecanismos de referencia sin seleccionar estimadores finales. Los pasos de validación, purga, comparación pareada, cobertura y ablaciones quedan para C7 y la Metodología. Se conserva la caracterización de la corrección de CHIMERE mediante IA como línea en discusión.

Los documentos históricos se preservan en sus rutas del repositorio de investigación. El trabajo actual utiliza una copia temporal de la tesis para la prueba de composición.
