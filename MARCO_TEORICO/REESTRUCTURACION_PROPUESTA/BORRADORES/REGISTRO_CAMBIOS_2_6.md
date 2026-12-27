# Registro de la propuesta §2.6 · Evaluación y validación de pronósticos

Base del manuscrito **3fd95028b3d006fac7286e9d51909afdd378312e**. [Propuesta LaTeX](BORRADOR_2_6_EVALUACION_VALIDACION.tex), redactada por Claude Sonnet 5.6 el 27 de diciembre de 2026 y pendiente de revisión del autor. Sigue el [mapa](../MAPA_CORRESPONDENCIA.md) y las fichas S10, S12, S13 y S16 de [PROPUESTAS_SINTESIS.md](../PROPUESTAS_SINTESIS.md).

«Anexo» indica un desarrollo que permanece en la base y cuyo traslado está por decidir.

| Bloque de origen | Recuperado en el borrador | Fuera del cuerpo |
|---|---|---|
| I04, cronología y pérdidas pareadas | §2.6.1 con casos elegibles, origen móvil, separación entre selección y prueba y solapamiento. §2.6.2 con diferencia pareada, soporte común, varianza y contraste de Diebold–Mariano. | Ejemplos de la caminata aleatoria, de los productos de innovaciones y de la cadena de signos, anexo. |
| G01, riesgo ajustado | Optimismo de la pérdida de ajuste y regularización, reunidos en §2.6.1. | Descomposición de sesgo y varianza, diseño fijo, grados de libertad e interpolación gaussiana, anexo. |
| G02 y P04, dependencia | Pérdidas cuadráticas gaussianas, equicorrelación entre estaciones y alcance del tamaño efectivo. La media temporal se referencia en §2.4.1. | Deducción AR(1), factor de tamaño efectivo, figura de dependencia y contraejemplos de ergodicidad, anexo. |
| G03, referencias | Función de cada comparador. Las fórmulas de persistencia, homólogo y AR ya están en §2.4.3. | — |
| T03, cambio de dominio | Adaptación como regla nueva en §2.6.3. El ejemplo de cambio de ley ya está en §2.5.2. | Ponderación por importancia, anexo. |
| F03–F04 e I05, eventos y probabilidades | Selección de casos por el desenlace y mención condicional de las reglas propias. | Brier y CRPS desarrollados, KL, CRPS ponderado, descomposición de fiabilidad, máximos por bloque y umbrales de alerta, expediente para una eventual salida probabilística (S13). |
| I06, ablación | Interacción entre grupos, reajuste frente a perturbación y alcance no causal. | Ejemplos de permutación e identificación con verificación incompleta, anexo. |
| I07, cierre | Alcance y generalización en §2.6.3. | Las hipótesis permanecen en la Metodología y en este expediente. |

## Elementos nuevos respecto del texto base

- La cota \(\operatorname{Var}(\bar\Delta)\ge\tau^2/K\) para pocos episodios es una **derivación propia** sobre un modelo de efectos aleatorios por episodio (ecuación `eq:c7_varianza_episodios`). Supone efectos de episodio incorrelacionados, de varianza común y sin correlación con los términos internos.
- La varianza del promedio de estaciones equicorrelacionadas, \(\sigma^2[1+(m-1)\rho]/m\), es un cálculo elemental propio.
- La desigualdad \(\mathbb E\widehat R\le R^*_{\mathcal F}\le\mathbb E R\) toma la primera parte del texto base y añade la segunda para un caso nuevo independiente.

## Decisiones de redacción

- No se fijan particiones, métricas ni métodos de remuestreo. Las reglas propias, el contraste de Diebold–Mariano y la corrección para modelos anidados aparecen como fundamentos, sin adoptarse como protocolo.
- No se nombran H1–H3. El mapa preveía en §2.6.3 un puente hacia ellas. Por instrucción del autor la subsección trata sólo el alcance inferencial y la generalización. La correspondencia se conserva aquí: la ablación y las diferencias pareadas sostienen el contraste de información admisible (H2), y la generalización a episodios separados del ajuste, el de la estimación retrospectiva (H3).

## Cotejo de fuentes

Se consultaron en la biblioteca local, sólo en los pasajes pertinentes: Tashman (2000), resumen y §4; Diebold y Mariano (1995), §1.1; Clark y West (2005), resumen e introducción de la versión de trabajo RWP 05-05 disponible localmente; Lerch et al. (2017), resumen y pasajes sobre condicionamiento en el resultado; Bergmeir et al., resumen de la versión de autor (julio de 2017); Strobl et al. (2008), pasajes sobre permutación condicionada.

Las citas de `hastie2009c3`, `gneitingraftery2007`, `thorarinschuhen2018c7`, `shmueli2010c7` y `wilks2006` proceden del texto base y **no se volvieron a cotejar**. Antes de aprobar conviene comprobar que la versión citada en `referencias.bib` de Clark–West y Bergmeir coincide con lo consultado.

## Compilación

XeLaTeX y Biber sobre las §§2.1–2.6, con la bibliografía y las figuras de la base y las figuras propias de `figuras/`: 56 páginas, §2.6 desde la p. 43, ecuaciones 2.78–2.83 (recompilado tras incorporar el cálculo de HYSPLIT en §2.2). Sin advertencias, referencias indefinidas ni desbordamientos en el registro final. Salida: [REVISION_CAPITULO_2.pdf](REVISION_CAPITULO_2.pdf). La numeración es la de la compilación aislada.

## Decisiones para el autor

1. Permanencia de la cota para pocos episodios y de su modelo ilustrativo.
2. Extensión del pasaje sobre eventos y salida probabilística, según se defina la tarea.
3. Traslado efectivo a anexo de los desarrollos listados.
