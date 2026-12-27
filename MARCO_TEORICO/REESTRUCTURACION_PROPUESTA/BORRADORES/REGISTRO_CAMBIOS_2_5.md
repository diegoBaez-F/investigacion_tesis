# Registro de la propuesta §2.5 · Aprendizaje automático, modelos temporales e información física

Base del manuscrito **3fd95028b3d006fac7286e9d51909afdd378312e**. [Propuesta LaTeX](BORRADOR_2_5_MODELOS_APRENDIZAJE_INFORMACION_FISICA.tex), redactada por Claude Sonnet 5.6 el 27 de diciembre de 2026 y pendiente de revisión del autor. Al retomar el trabajo no había archivos parciales de la §2.5 en esta carpeta. El último punto verificable era la entrega de §§2.3 revisada y 2.4. La jerarquía sigue el [mapa](../MAPA_CORRESPONDENCIA.md). Las §§2.1–2.4 y sus registros no se modificaron.

El [archivo de restauración](../preservacion/tesis_3fd9502.tar.gz) conserva las fuentes completas. «Anexo» indica un desarrollo que permanece en la base y cuyo traslado está por decidir.

| Bloque de origen | Recuperado en el borrador | Fuera del cuerpo |
|---|---|---|
| S01, ventanas | §2.5.1 conserva admisibilidad al corte, media con indicador de disponibilidad, pérdida de orden al resumir, transformaciones estimadas y estrategias multihorizonte. | La discusión de medibilidad se remite a §2.4.2. Suficiencia de la representación para la media condicional y agregados espaciales, anexo. |
| S02, árboles y bagging | Árbol de hojas constantes, óptimo por pérdida, búsqueda voraz, varianza del bosque y límite de la evaluación fuera de bolsa. | Ganancia del corte, invariancia ante transformaciones, riesgo del bosque finito y contraejemplo Bernoulli, anexo. |
| S03, potenciación | Iteración funcional, pseudorresiduos, objetivo de segundo orden y falta de extrapolación. Figura de árboles reutilizada con pie abreviado. | Condiciones de descenso, casos de curvatura nula o negativa, anexo. |
| D01, redes secuenciales | Recurrencia, LSTM, GRU y campo receptivo. | Gradientes temporales y de parámetros, contraejemplo de matrices, anexo. |
| D02, atención | Atención, máscara y procedencia, Transformer, familias arquitectónicas y normalización reversible. | Multicabeza, jacobianos, costos, equivariancia, cuantiles bajo inversión y figura de máscara, anexo. |
| T01, adaptación | Cambio de ley condicional, adaptación regularizada y LoRA. | Objetivo de preentrenamiento, conteos y gradientes de LoRA, anexo. |
| T02, modelos preentrenados | Un párrafo con unidad de entrada, salida y covariables de cada familia, y límites de las marginales y del soporte. | Cuantización y su figura, verosimilitud autorregresiva, reconstrucción enmascarada y mezclas, anexo o ficha del candidato. |
| T03, cambio de dominio y procedencia | Procedencia del artefacto y exposición no auditable del corpus. | Ponderación por importancia, varianza y autonormalización, anexo. |
| I02, integración | Cadena WRF–CHIMERE, posprocesamiento residual, emulación y redes informadas por física. | Pérdida física, descomposición del emulador y ejemplo de no identificabilidad, anexo. |
| P03, proyección afín | Brecha afín con el ejemplo de Brockwell y Davis. | Ecuaciones normales, pseudoinversa y figura, anexo probabilístico. |
| I03, valor de información | Contraste entre intercepto y recta, con su figura, y alcance para H2 y H3. | La identidad ideal ya está en §2.4.3 y se referencia. Reglas propias y divergencias, §2.6. |

## Cambios respecto del texto base

- La notación pasa a la de §2.4, con estación, origen y horizonte. La historia admisible de la cadena física es \(\mathcal H_{s,n}\), los diagnósticos \(\Psi\) y el indicador de disponibilidad \(R_i\).
- El argumento de la pérdida en los árboles y la potenciación es \(L(y,a)\), como en §2.4.
- Las remisiones a ecuaciones de secciones antiguas apuntan a etiquetas de los borradores §§2.3 y 2.4.
- Se suprime la frase sobre el posprocesamiento de CHIMERE con IA como asunto en discusión. Esa decisión **sigue abierta** y corresponde a Metodología.
- H2 y H3 se vinculan como contrastes distintos. No se eligen familias, variables, pérdidas ni particiones.
- Las etiquetas heredadas conservan su nombre cuando la ecuación mantiene su significado.

## Alcance de las verificaciones

- Las afirmaciones y citas proceden de los desarrollos de la base, condensados. **No se volvieron a cotejar las publicaciones originales** en esta redacción ni se añadieron referencias.
- Compilación aislada de §§2.1–2.5 con XeLaTeX y Biber, con el preámbulo y la bibliografía usados para §2.4: 48 páginas, §2.5 desde la p. 33, ecuaciones 2.60–2.72 y Figuras 2.8–2.9. Sin referencias indefinidas ni desbordamientos. Inspección visual de las páginas de la sección.

## Decisiones para el autor

1. Extensión del párrafo de modelos preentrenados, o fichas solo para los que se vayan a ensayar.
2. Permanencia de la brecha afín y del ejemplo de riesgo ajustado.
3. Traslado efectivo a anexo de los desarrollos listados.
4. Cotejo bibliográfico antes de aprobar, en particular las versiones de los modelos preentrenados.

## Continuidad

La siguiente es la §2.6, con diseño cronológico, comparadores, dependencia de las pérdidas, ablación, episodios y puente a H1–H3 (bloques G01–G04, P04, F03–F04 e I04–I07 del mapa).

## Revisión del 27 de diciembre de 2026 (por instrucción del autor)

- Se condensan los párrafos de recurrencia, de arquitecturas particulares y de modelos preentrenados en los principios que los diferencian. Las descripciones individuales, con la ecuación de LSTM, pasan a [FICHAS_MODELOS.md](FICHAS_MODELOS.md). La etiqueta de esa ecuación deja de existir en el borrador.
- Los párrafos de convolución, atención, normalización reversible, adaptación y procedencia se mantienen.
- Se eliminan las menciones a H2 y H3, incluida la alusión a sus hipótesis en la introducción. El cierre distingue pronóstico y estimación retrospectiva. La correspondencia con las hipótesis permanece en este registro.
- La compilación y la numeración indicadas arriba corresponden a la versión anterior (commit `5c01718`).

## Restitución de la ecuación de LSTM (27 de diciembre de 2026, por instrucción del autor)

- La ecuación `eq:c5_lstm` y su explicación vuelven a §2.5.2 (ecuación 2.69 en la compilación de §§2.1–2.6 con la §2.2 ampliada). Se recupera el texto publicado en `5c01718` y se nombran las compuertas y los símbolos. Las demás condensaciones se mantienen.
- La ficha de LSTM en [FICHAS_MODELOS.md](FICHAS_MODELOS.md) remite ahora al borrador para evitar duplicar la ecuación.
- No se volvieron a cotejar las publicaciones originales de LSTM y GRU.
