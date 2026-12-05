# Auditoría matemática y bibliográfica de C5

Los números PDF cuentan desde 1. Se localizaron y cotejaron pasajes en los ejemplares de la biblioteca, sin trasladar la paginación de otra edición. Las fuentes externas cubren ausencias puntuales. La consulta científica se limitó a los mecanismos utilizados.

| Fuente y ejemplar | Localizador | Resultado utilizado y límites |
|---|---|---|
| Goodfellow, Bengio y Courville, Deep Learning (MIT Press, 2016), Goodfellow2016.pdf | §10.2 desde p. 375 / PDF 391, §10.7 p. 401 / PDF 417 y §10.10 pp. 408–410 / PDF 424–426 | Grafo recurrente, dificultades de propagación y celda moderna. La desigualdad estocástica y los ejemplos de matrices de C5 son propios. |
| Prince, Understanding Deep Learning, copia de autor del 23-10-2023, Prince2023.pdf | §7.4, p. 103 y ss. / PDF 117 y ss.; §12.2 p. 208 y ss. / PDF 222 y ss. | Derivación inversa y atención. Se identifica la versión previa en la bibliografía. |
| Bengio, Simard y Frasconi, IEEE TNN 5(2), 157–166 (1994), Bengio1994.pdf | PDF 1–3, pp. 157–159, planteamiento de dependencias largas | Antecedente conceptual. DOI 10.1109/72.279181. El resultado de matrices variables no se atribuye al artículo. Referencia complementaria, fuera de la bibliografía que ingresa a la prueba. |
| Hochreiter y Schmidhuber, Neural Computation 9(8), 1735–1780 (1997), Hochreiter1997.pdf | PDF 1 y 8–9. Ejemplar de autor sin folios editoriales visibles en esos pasajes | Ruta de error constante, no atribuirle la forma moderna íntegra de LSTM. DOI 10.1162/neco.1997.9.8.1735. |
| Cho et al., actas EMNLP 2014 | §2.3 p. 1726 / PDF 3, ecs. (5)–(8), Fig. 2 | Convención de retención y reinicio antes de U. Se usa el ejemplar editorial. Contraste con la descripción y la nota 1 de Chung et al., §3.2, arXiv:1412.3555v1. [Cho](https://aclanthology.org/D14-1179.pdf) · [Chung](https://arxiv.org/html/1412.3555) |
| Bai, Kolter y Koltun, Bai2018.pdf, arXiv:1803.01271v2, 19-04-2018 | §§3.2–3.4 PDF 3–4, ec. (2), Fig. 1 | Modelo causal/dilatado y bloque con dos convoluciones. Generalización del soporte y casos con huecos propios. |
| Bahdanau, Cho y Bengio, Bahdanau2015.pdf, ICLR 2015 | §3.1 p./PDF 3, ecs. (4)–(6); apéndice A.1.2, PDF 12 | Agregación alineada y función de puntuación. Se diferencia de la atención por producto escalar. |
| Vaswani et al., NIPS 2017, Vaswani2017.pdf | §§3.1–3.5, pp./PDF 2–5, ecs. (1)–(3), Figs. 1–2; §4, p./PDF 6, tabla 1 | Proyecciones, cabezas, residual seguido de normalización, máscara y alineación. La fórmula de traza, las simetrías y el desglose de costo se deducen. |
| Nie et al., ICLR 2023, Nie2023.pdf | §3.1 p./PDF 4, fig. 1 y descripción del relleno | El S adicional hace aparecer un parche más. El costo depende del modo de atender y del ancho. |
| Liu et al., ICLR 2024, Liu2024.pdf | §§3.1–3.2 pp./PDF 3–5, ec. (1), Fig. 2 | Token por variable e interacciones entre variables. Los pesos no son prueba causal. |
| Kim et al., ICLR 2022, Kim2022.pdf | §§3.1–3.2 pp./PDF 4–5, ecs. (1)–(3), ap. A.8, p./PDF 21, Alg. 1 | Media y varianza con divisor de longitud, épsilon y reversión. Condiciones de inyectividad y extensiones con ausencia propias. |
| Lim et al., Lim2021.pdf, arXiv:1912.09363v3, 27-09-2020 | §3 pp./PDF 5–6, ec. (1), §4 pp./PDF 6–11, ecs. (9)–(16), §§4.6–5 pp./PDF 11–12, ecs. (23)–(25) | Cuantiles marginales. Se conserva la clave ya aprobada en C2, lim2020tft. La procedencia de covariables recupera C2. |
| Zeng et al., actas AAAI 2023, Zeng2023.pdf | P. 11124 / PDF 4, pasaje de DLinear | Descomposición fijo-lineal y proyecciones. La equivalencia afín es reconstrucción propia. |
| Oreshkin et al., ICLR 2020 | §3.2 PDF 3–4, ap. B.3 PDF 15 | Reinserción del residuo de reconstrucción y agregación de pronósticos parciales. [Ejemplar de autores](https://arxiv.org/pdf/1905.10437) |
| Challu et al., N-HiTS, AAAI 2023, copia de autores en arXiv:2201.12886 | PDF 3–4, sección de arquitectura e interpolación | Agregación multiescala e interpolación. El contraste no usa métricas empíricas del artículo. [Ejemplar de autores](https://arxiv.org/pdf/2201.12886) |

## Comprobaciones prioritarias para confrontación ulterior

1. Verificar el orden del producto transpuesto, la suma por pérdidas intermedias y la distinción entre gradiente de celda y derivada a lo largo de una trayectoria. El control finito no sustituye la prueba para grafos generales.
2. Contrastar las dos convenciones de GRU y el sitio de la multiplicación componente a componente. El texto del artículo de Chung no reemplaza el cotejo de la ecuación (8) de Cho.
3. Distinguir amplitud de soporte, posibles huecos y entradas rellenadas. Validar los dos paneles contra los arreglos del generador.
4. Comprobar la equivariancia con permutación de máscara y el denominador nulo en una fila excluida. Auditar la disponibilidad y el desplazamiento de etiquetas por separado.
5. Contrastar la fórmula sin relleno con el parche adicional y el cálculo de complejidad por ejes. En RevIN, distinguir el caso de \(\gamma\) negativo en el mapeo de cuantiles. En TFT, verificar valores compartidos y pérdida marginal.
6. Mantener separadas las afirmaciones estructurales de los resultados empíricos de cada fuente. La validación independiente queda pendiente.


## Cotejo focalizado H-01–H-05

| Hallazgo | Documento cotejado | Decisión científica |
|---|---|---|
| H-01 | Goodfellow cap. 10, §10.2, ejemplar local y desarrollo anterior de C5 | Derivación propia del adjunto y telescopado, con estado inicial y términos explícitos. No se confunden derivadas locales con sensibilidades que ya acumulan pasos. |
| H-02 | Vaswani2017.pdf, §3.2.2, pp. impresas/PDF 4–5; Fig. 2 y fórmula MultiHead, cotejadas directamente | La fuente usa ancho común de modelo. La formulación con anchos de origen distintos se identifica como generalización dimensional. |
| H-03 | Vaswani2017.pdf, §3.1, PDF 2–3; C2 (2.146) y A7 | El desplazamiento está documentado en el decodificador original. La propagación por dependencias de índices, la fuga a través de la consulta y el control de valores repetidos son propios. |
| H-04 | C2, eq:c2_cuantil_transformado y eq:c2_extremos_cuantiles; Kim2022.pdf, pp./PDF 4–5 y 21; RevIN.py, rama master recuperada el 5-12-2026, métodos de estadísticos y desnormalización | Se prueban los extremos con ambos signos y se separa la inversión ideal de la división por \(\gamma+\epsilon^2\) del código consultado. Se deja documentado el carácter mutable de esa ruta de código. [Implementación de los autores](https://raw.githubusercontent.com/ts-kim/RevIN/master/RevIN.py) |
| H-05 | Ba, Kiros y Hinton, arXiv:1607.06450, §3 p./PDF 2 (3) y §3.1 p./PDF 3 (4); Xiong et al., PMLR 119, pp. 10524–10533 / PDF 1–10, Fig. 1 p. 10525 / PDF 2 y §§2–3 | Fuentes primarias para el eje de momentos y la colocación. El modelo del Jacobiano, \(\epsilon>0\), las direcciones degeneradas y el ejemplo de cancelación se derivan aquí. Separar las conclusiones sobre la inicialización de Xiong de las propiedades locales de una subcapa. [Ba et al.](https://arxiv.org/pdf/1607.06450) · [Xiong et al.](https://proceedings.mlr.press/v119/xiong20b/xiong20b.pdf) |

Las dos nuevas entradas bibliográficas corresponden a las fuentes primarias de H-05. Para H-04 se documenta el código con su URL, sin generalizar a otras implementaciones. Los controles sintéticos sustentan ejemplos concretos y no constituyen una validación externa independiente. La fuente de TFT conserva su clave previa. No se requiere una figura nueva.
