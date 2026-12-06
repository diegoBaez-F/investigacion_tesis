# Apertura del Estado del arte y sección 3.1

La composición sigue la estructura de investigación de `1f7cba2e74e6c0dd93a29c77c7aafabf38790d13` y utiliza como base el manuscrito `463eae4244a5a74301e96f73eb7ca85d2b9d726e`. La apertura distingue las cuatro preguntas del capítulo. La sección parte de las campañas paraguayas, examina la evidencia de transporte y estructura vertical y concluye con los límites de representatividad, medición y cobertura que condicionan el cotejo con una simulación.

## Cotejo bibliográfico y decisiones de redacción

- Se consultaron directamente los pasajes utilizados de doce ejemplares PDF y el texto completo HTML del manuscrito de autor de Prox et al. Las páginas y figuras cuantitativamente decisivas se comprobaron en los originales. El [registro](REGISTRO_AFIRMACIONES_EA_03_01.tsv) identifica el pasaje, el tipo de afirmación, la página impresa, la página física del PDF y el ejemplar. Las rutas bibliográficas relativas se resuelven desde `/home/dbaez/biblioteca_tesis/`. La [bibliografía propuesta](REFERENCIAS_PROPUESTAS_EA_03_01.bib) contiene las 13 referencias utilizadas.
- La ponencia de Recalde et al. de 2021 y el artículo de datos de 2026 cubren períodos solapados de la red FIUNA. La tesis fotoquímica de Recalde Acosta se reserva para 3.2. Se distingue Aire Paraguay, la red del estudio de Prox et al., de FIUNA. Se conserva para Prox el localizador por apartado y figura, correspondiente a la versión de autor, con fecha editorial de julio de 2022.
- El episodio de Crinó et al. se conserva por el cotejo de mapas, observaciones ópticas y retrotrayectorias. Las magnitudes discordantes identificadas por EA1 se dejaron fuera. Para López Rojas se verificó el localizador de resultados y conclusiones, pp. impresas 59–61, 65 y 69–70 / PDF 61–63, 67 y 71–72. Los argumentos de atribución se limitan a lo que permiten los observables de cada estudio.
- EA3 y EA6 sitúan la transición hacia la evaluación de modelos atmosféricos. Los resultados de habilidad e integración de EA4–EA5 se reservan para sus secciones. La composición usa texto continuo y las referencias cruzadas al capítulo 2. Se reservó para más adelante la tabla comparativa transversal prevista por la estructura.

## Prueba de composición

La [prueba PDF](PRUEBA_ESTADO_DEL_ARTE_03_01.pdf) se compiló con `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex`, usando XeLaTeX y Biber sobre una copia del commit aprobado. La copia incorporó el nuevo módulo entre el capítulo 2 y Metodología, y añadió la bibliografía al final del archivo existente. Los capítulos siguientes se renumeran únicamente en esa copia.

| Control | Resultado |
|---|---|
| PDF completo | 181 páginas |
| Apertura y §3.1 | Impresas 165–168 / PDF 166–169 |
| Referencias añadidas | [73]–[85], impresas 179–180 / PDF 180–181 |
| Etiquetas anteriores | 256 entradas del capítulo 2 idénticas, con remisiones resueltas a (2.120) y (2.123) |
| Preservación | Texto extraído con disposición idéntica en PDF 3–165, incluidas todas las páginas del capítulo 2. El índice de PDF 2 refleja el capítulo nuevo. Las entradas [1]–[72] se conservan |
| Avisos | Sin citas o referencias indefinidas, desbordamientos ni caracteres ausentes en el registro final. Se reprodujo el aviso conocido del conversor `Object @page.1 already defined` |
| Inspección visual | Cuatro páginas de la apertura y §3.1 y dos páginas con referencias nuevas |

El archivo modular queda como borrador para revisión del investigador. El repositorio del manuscrito conserva su HEAD y su árbol limpio. El repositorio de investigación conserva el directorio ajeno de trabajo de EA5 que ya estaba presente.
