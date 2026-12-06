# Apertura del Estado del arte y sección 3.1

La composición sigue la estructura de investigación de `1f7cba2e74e6c0dd93a29c77c7aafabf38790d13` y utiliza como base el manuscrito `463eae4244a5a74301e96f73eb7ca85d2b9d726e`. La apertura distingue las cuatro preguntas del capítulo. La sección parte de las campañas paraguayas, examina la evidencia de transporte y estructura vertical y concluye con los límites de representatividad, medición y cobertura que condicionan el cotejo con una simulación.

## Cotejo bibliográfico y decisiones de redacción

- Se consultaron directamente los pasajes utilizados de doce ejemplares PDF y el texto completo HTML del manuscrito de autor de Prox et al. Las páginas y figuras cuantitativamente decisivas se comprobaron en los originales. El [registro](REGISTRO_AFIRMACIONES_EA_03_01.tsv) identifica el pasaje, el tipo de afirmación, la página impresa, la página física del PDF y el ejemplar. Las rutas bibliográficas relativas se resuelven desde `/home/dbaez/biblioteca_tesis/`. La [bibliografía propuesta](REFERENCIAS_PROPUESTAS_EA_03_01.bib) contiene las 13 referencias utilizadas.
- La ponencia de Recalde et al. de 2021 y el artículo de datos de 2026 cubren períodos solapados de la red FIUNA. La tesis fotoquímica de Recalde Acosta se reserva para 3.2. Se distingue Aire Paraguay, la red del estudio de Prox et al., de FIUNA. Se conserva para Prox el localizador por apartado y figura, correspondiente a la versión de autor, con fecha editorial de julio de 2022.
- El episodio de Crinó et al. se conserva por el cotejo de mapas, observaciones ópticas y retrotrayectorias. Las magnitudes discordantes identificadas por EA1 se dejaron fuera. Para López Rojas se verificó el localizador de resultados y conclusiones, pp. impresas 59–61, 65 y 69–70 / PDF 61–63, 67 y 71–72. Los argumentos de atribución se limitan a lo que permiten los observables de cada estudio.
- EA3 y EA6 sitúan la transición hacia la evaluación de modelos atmosféricos. Los resultados de habilidad e integración de EA4–EA5 se reservan para sus secciones. La composición usa texto continuo y las referencias cruzadas al capítulo 2. Se reservó para más adelante la tabla comparativa transversal prevista por la estructura.

## Refinamiento sobre `1ec24f2`

- La apertura declara el carácter focalizado de la revisión. Se abreviaron las reservas repetidas y se conservó, junto al resultado pertinente, el límite de inferencia sobre fuentes, soporte y cobertura.
- **Crilley et al.** Para 2018 se cotejaron las tablas 2–3 y la ecuación (5), pp. impresas 716–717 / PDF 8–9. Se distinguen el conjunto sin corregir, el subconjunto con humedad relativa inferior al 85 % y la corrección higroscópica aplicada al conjunto completo en Tyburn. Para 2020 se usó el cotejo local–común de la tabla 4, p. impresa 1190 / PDF 10, con la identificación de las referencias en la tabla 1, p. impresa 1184 / PDF 4. Los valores son pendientes de regresión en las campañas respectivas.
- **Gonzalez-Alonso et al.** Se cotejaron las alturas de MISR y los porcentajes de plumas por criterio de la tabla 2, p. impresa 1691 / PDF 7, con la definición de §3.3 y la figura 6, pp. impresas 1693–1695 / PDF 9–11. Las alturas de CALIOP proceden del promedio de medianas por bioma, §3.5, p. impresa 1697 / PDF 13, con métodos y contraste instrumental en §2.6 y §4. Se conservaron las proporciones desagregadas de bosque tropical y pastizales para explicitar sus denominadores y la sensibilidad al criterio. El desfase horario y el soporte de los sensores impiden leer la diferencia como evolución de una única pluma.
- El registro conserva los 17 identificadores previos y añade `EA31-12a` para CALIOP y `EA31-15a` para Crilley et al. (2020). Las 13 referencias propuestas conservan su contenido. El alcance y el orden argumental del borrador se mantienen.

## Prueba de composición

La [prueba PDF](PRUEBA_ESTADO_DEL_ARTE_03_01.pdf) se compiló con `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex`, usando XeLaTeX y Biber sobre una copia del commit aprobado. La copia incorporó el nuevo módulo entre el capítulo 2 y Metodología, y añadió la bibliografía al final del archivo existente. Los capítulos siguientes se renumeran únicamente en esa copia.

| Control | Resultado |
|---|---|
| PDF completo | 181 páginas |
| Apertura y §3.1 | Impresas 165–168 / PDF 166–169 |
| Referencias añadidas | [73]–[85], impresas 179–180 / PDF 180–181 |
| Etiquetas anteriores | 256 entradas del capítulo 2 idénticas, con remisiones resueltas a (2.120) y (2.123) |
| Preservación | Texto extraído con disposición idéntica en PDF 3–165, incluidas todas las páginas del capítulo 2. El índice de PDF 2 refleja el capítulo nuevo. Las entradas [1]–[72] se conservan. El cotejo con la prueba publicada en 1ec24f2 sólo mostró diferencias de texto y disposición en PDF 166–169 |
| Avisos | Sin citas o referencias indefinidas, desbordamientos ni caracteres ausentes en el registro final. Se reprodujo el aviso conocido del conversor `Object @page.1 already defined` |
| Inspección visual | Cuatro páginas revisadas en esta versión. Las dos páginas de referencias nuevas conservan su texto y disposición de la prueba anterior |

El archivo modular queda como borrador para revisión del investigador. El repositorio del manuscrito conserva su HEAD y su árbol limpio. El repositorio de investigación conserva el directorio ajeno de trabajo de EA5 que ya estaba presente.
