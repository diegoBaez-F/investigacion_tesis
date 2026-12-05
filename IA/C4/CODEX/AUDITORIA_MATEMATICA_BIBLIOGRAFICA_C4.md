# Auditoría matemática y bibliográfica de C4

## Procedencia y método

Se recuperaron la propuesta de Carbon y la auditoría de Codex archivadas en IA/C1/CODEX/confrontacion/arquitectura/. Se cotejaron la propuesta original de C4, el apartado A6 y la organización revisada de C1–C7 con C1–C3 del manuscrito aprobado. AGENTS.md fija los criterios de composición y ESTADO_TESIS.md distingue antecedentes experimentales de líneas propuestas. En los puntos científicos utilizados se revisaron pasajes del ejemplar local mediante extracción por páginas y, para notación sensible, cotejo de los renderizados de las ecuaciones de partición, equicorrelación, descenso funcional, residuos de bosque y ganancia regularizada. Los números PDF en esta auditoría cuentan desde 1.

## Fuentes y localizadores

| Ejemplar y versión | Localizadores impresos / PDF | Cobertura y límites |
|---|---|---|
| Hastie, Tibshirani y Friedman, *The Elements of Statistical Learning*, 2.ª ed., Springer, 2009. Hastie2009.pdf, 764 páginas físicas | §8.7 pp. 282–283 / 301–302. §9.2.2 pp. 307–308 / 326–327, ecs. (9.10)–(9.14), en p. 307. §9.2.3 pp. 308–310 / 327–329. §10.10.2 pp. 359–361 / 378–380, Alg. 10.3. §10.12.1 p. 364 / 383. §15.2 pp. 587–588 / 606–607, Alg. 15.1 y ec. (15.1). §15.3.1 p. 592 / 611. §15.4.1 pp. 597–598 / 616–617 | Bagging, partición y crecimiento voraz, clasificación, árbol de gradiente, contracción, bosque, fuera de bolsa y varianza de promedios equicorrelacionados. §9.2.2 sustenta la media para pesos uniformes. La extensión ponderada, el álgebra de ganancia y los contraejemplos se reconstruyeron. Se conserva la clave ya consolidada en C3. |
| Breiman, *Random Forests*, Machine Learning 45(1), 5–32, 2001. DOI 10.1023/A:1010933404324. Breiman2001.pdf, 28 páginas | §1.1 p. 6 / 2, Def. 1.1. §3.1 p. 11 / 7. §4 pp. 11–12 / 7–8. §11 pp. 25–26 / 21–22, ecs. (11)–(14), teoremas 11.1–11.2 | Definición con aleatorizaciones iid, variantes y OOB, promedio de árboles para regresión. La correlación de §11 es entre residuos bajo la ley de los casos \((X,Y)\), y el teorema 11.2 exige \(E Y=E_X h(X,\Theta)\) para cada realización del parámetro del árbol. El texto plantea una muestra de entrenamiento extraída independientemente. No trasladar esa cota a árboles entrenados sobre ventanas dependientes ni identificarla con la covarianza marginal de predicciones en \(x\) fijo. |
| Friedman, *Greedy Function Approximation: A Gradient Boosting Machine*, The Annals of Statistics 29(5), 1189–1232, 2001. DOI 10.1214/aos/1013203451. Friedman2001.pdf, 44 páginas | §§2–3 pp. 1191–1193 / 3–5, Alg. 1. §4.1 p. 1194 / 6, Alg. 2. §4.2 pp. 1194–1196 / 6–8, Alg. 3. §4.3 p. 1197 / 9. §5 p. 1203 / 15, ec. (36) | Descenso por pseudorresiduos, paso, situación cuadrática y absoluta, ejemplo de otra pérdida robusta y contracción. El caso pinball y sus condiciones de hoja proceden de C2 y de una reconstrucción. |
| Chen y Guestrin, *XGBoost: A Scalable Tree Boosting System*. Chen2016.pdf, arXiv:1603.02754v3, 10 de junio de 2016, 13 páginas | §§2.1–2.3, PDF 2–3, ecs. (1)–(7), Fig. 2. Ejemplar de arXiv sin numeración editorial del volumen | Se verifican signos, agregación de \(g_i,h_i\), término de una hoja adicional y convenciones. El registro bibliográfico propuesto identifica la versión leída. La propuesta de arquitectura remite también a la edición de KDD (pp. 785–794, DOI 10.1145/2939672.2939785). No se atribuye a la consulta de esa edición la verificación de páginas o ecuaciones. |
| Lim, Arık, Loeff y Pfister, *Temporal Fusion Transformers for Interpretable Multi-horizon Time Series Forecasting*. Lim2021.pdf, arXiv:1912.09363v3, 27 de septiembre de 2020 | §2 p. 4 / 4 (directa e iterada). §3 pp. 5–6 / 5–6, ec. (1) (tipos de entrada y objetivo) | Apoyo localizado sobre formulaciones multihorizonte y papeles temporales de las entradas. Se conserva lim2020tft de C2. La versión en el nombre del archivo no sustituye su portada. Composición híbrida y consecuencias de C2 son síntesis propias. |
| Bergmeir, Hyndman y Koo, *A note on the validity of cross-validation for evaluating autoregressive time series prediction*. Bergmeir2018.pdf, copia de autor con fecha 2017 en el ejemplar | §§2–3 pp. 3–5 / 3–5, en especial hipótesis de §3, p. 4 / 4, y discusión p. 5 / 5 | Contraste sobre validación cruzada para un escenario autorregresivo con condiciones específicas de error. El contexto no justifica la evaluación OOB genérica con ventanas que se solapan. Lectura de apoyo en el expediente, sin nueva entrada bibliográfica en C4. |

### Huellas de los ejemplares para reproducir el cotejo

| Archivo | SHA-256 |
|---|---|
| Hastie2009.pdf | 1da55e44889d3c45c0e0068b8b953ba71a95a85784485b0d14f52f34bb7f9eca |
| Breiman2001.pdf | 3ad0f6182280e8c0f763527be85d41bce08f6e4d1de3f8c674098f0de31138ce |
| Friedman2001.pdf | a7b4b5cdf34b8e1f31173a938dbdde8471b8ccf7cc4bdab14827789a25cc636d |
| Chen2016.pdf | 52bc282c922a239134ee4d6f4367c58bf920a9bdd53acbb3b2aa3342e2bb7214 |
| Lim2021.pdf | 79580118987a028db9c83c9bfedbc5b8bc126d40c357bf0284dcf044299db5b5 |
| Bergmeir2018.pdf | fc083acb269cb22e7a533572b46b64f5b88831ead50f3232b20c4d5016960dd7 |

## Resolución de las cuestiones históricas

1. **Rango y extrapolación.** El principio de acotación de la propuesta original se limita a hojas de medias y combinaciones convexas. Se verificó el contraejemplo de A6 con ambos desempates posibles de la primera división. Superar el rango de las respuestas ocurre dentro de la muestra. La forma constante por regiones y la incapacidad de continuar pendientes en colas se fundamentan por refinación común de las particiones, incluso cuando hay salidas fuera del rango. Aplicaciones con extrapoladores en hojas, transformaciones, restricciones de rango o composiciones distintas requieren precisar su forma.
2. **Invariancia.** El orden preserva las particiones de entrenamiento bajo búsqueda y empate compatibles. El umbral numérico y su interpolación deben estudiarse por separado. Se contrasta con un caso nuevo situado estrictamente entre ambos umbrales. Las simplificaciones de un programa concreto no son hipótesis generales.
3. **Correlación de árboles.** La equicorrelación es una hipótesis para un caso particular de la identidad general. Sus cotas se derivan por semidefinición positiva. Se retienen dos leyes distintas, la condicional dada la muestra y decisiones comunes y la marginal que también varía la muestra. La correlación entre residuos citada por Breiman no sustituye ninguna de las dos. C3 proporciona la escala para la descomposición del riesgo del artefacto.
4. **Comparación empírica.** La probabilidad OOB es combinatoria. La validez del estimador, el tratamiento de solapamientos y el diseño que respeta el origen requieren otras condiciones. Los resultados de los artículos sobre sus experimentos no se extrapolan al problema de la tesis. El tamaño efectivo de la media en C3 permanece circunscrito a ese estimador.
5. **Descenso y curvatura.** Se distingue primero el caso diferenciable en predicción, luego el signo o subgradiente para pérdidas no diferenciables, y por último la expansión cuadrática de una pérdida suave con regularización de la hoja. El óptimo del objetivo aproximado exige \(H_j+\lambda>0\). El tratamiento pinball de C2 respalda el funcional de la actualización, sin atribuirlo como algoritmo de Friedman o implementación particular.
6. **Representación y disponibilidad.** Se preservan los relojes y versiones de C2. La fecha de validez sola no acredita el acceso al predictor ni a la etiqueta. El objetivo remoto, los datos retrospectivos, la ley conjunta y la reconstrucción del estado se distinguen. El ajuste de una representación y el protocolo final de comparación siguen siendo decisiones diferentes.

## Controles y confrontación posterior

Los resultados reproducibles calculan casos finitos por aritmética exacta excepto la transformación exponencial del umbral. Las dos curvas del panel (a) son escalones. Las líneas del panel (b) conectan categorías para facilitar lectura. Los controles sintéticos no validan modelos o predictores empíricos. Las fórmulas y su correspondencia con sus fuentes se ofrecen para validación independiente posterior.

| Prioridad | Pregunta refutable | Localizador primario |
|---|---|---|
| Alta | ¿Bastan las hipótesis de medibilidad, procedencia y etiquetado para construir cada fila en el régimen declarado? ¿La igualdad condicional formulada expresa exactamente la retención del óptimo cuadrático? | C1 (2.133), C2 (2.144)–(2.146), Lim v3 §3 pp. 5–6 / 5–6. C4-U1-01–03 |
| Alta | ¿Coinciden la expresión de ganancia ponderada, las seis SSE del contraejemplo y las condiciones de invariancia para casos nuevos? | Hastie §9.2.2 p. 307 / 326. C4-U2-02–03, script |
| Alta | ¿Se separan correctamente las leyes de aleatorización y muestra? ¿El caso equicorrelacionado es admisible en todo el intervalo declarado? | Hastie §15.4.1 pp. 597–598 / 616–617. Breiman §11 pp. 25–26 / 21–22. C4-U3-02–03 |
| Alta | ¿La selección por OOB satisface el corte y la elegibilidad de etiquetas para la tarea realmente evaluada? | Breiman §3.1 p. 11 / 7, (2.144)–(2.146), C4-U3-04. Pendiente de diseño empírico |
| Alta | ¿Los mínimos de hoja y los pseudorresiduos siguen siendo los declarados en presencia de empates y ceros de curvatura? ¿El costo marginal de hoja usa el signo correcto? | Friedman §§2–4 pp. 1191–1196 / 3–8, Chen v3 §2 PDF 2–3, C2 (2.157), C4-U4-01–03 |
| Alta | ¿El ejemplo A6 sigue excediendo el rango con ambos desempates, y lo hace en una entrada observada? | Auditoría Codex A6, C4-U4-04, script y figura |
| Complementaria | ¿Conviene conservar en el cuerpo una ecuación adicional para los estadísticos de ventanas, un ejemplo voraz de profundidad dos o el cálculo de la ganancia regularizada? | C4-U1-02, U2-02 y U4-03. Decisión de composición |

## Reproducción de los cálculos y de la figura

Desde el directorio del expediente, ejecutar scripts/verificar_c4.py con Python 3, volcar la salida y cotejar con RESULTADOS_VERIFICACION_C4.txt. El generador scripts/generar_figura_c4.py acepta --output para reproducir el PDF en otra carpeta. La versión de referencia se generó con NumPy 1.21.5 y Matplotlib 3.5.1 usando Python 3 con carga de paquetes del sistema. La comparación byte a byte requiere el mismo entorno de fuentes y renderización. El manifiesto identifica la versión entregada.
