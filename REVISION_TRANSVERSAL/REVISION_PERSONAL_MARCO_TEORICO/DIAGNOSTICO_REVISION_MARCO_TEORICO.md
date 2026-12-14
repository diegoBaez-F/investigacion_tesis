# Revisión personal del marco teórico

Recuperación y diagnóstico preliminar de Codex, 13 de diciembre de 2026. Referencia de la memoria en `main`: `be83a680fc872ad959c274a81946f9fe1c2d8728`. El inventario conserva las marcas y las notas del investigador. Las categorías, prioridades y propuestas son de Codex.

## Original y alcance

| Dato | Verificación |
| --- | --- |
| Ejemplar | [main_anotado.pdf](/home/dbaez/tesis_maestria/main_anotado.pdf) |
| Tamaño y extensión | 1 694 548 bytes, 202 páginas, A4, PDF 1.5, sin cifrado |
| SHA-256 antes y después de la lectura | `b17ef7143e600cba17eaa6b14a035a560b3c7cdb7bb4b0696fc769e36aac5fae` |
| Título | Caracterización de contaminantes atmosféricos y predicción horaria de material particulado fino mediante aprendizaje automático |
| Metadatos | Creador: LaTeX with hyperref. Productor: xdvipdfmx (20240305). Creación: 10 de diciembre de 2026, 23:16:03 (UTC−03:00). Campos de autor y modificación ausentes en el documento. |
| Metadatos de las marcas del tramo | Autor de anotación: «Diego Baez». El campo PDF `/M` va de 11:16:59 a 12:55:01 del 11 de diciembre de 2026 (UTC−03:00). |
| Límites por contenido | El capítulo 2 comienza en impresa 5 / PDF 6. «Capítulo 3. Estado del arte» comienza en impresa 166 / PDF 167. |
| Inicio solicitado | La página física 22 es la impresa 21. La impresa 22 es la física 23. Se examinaron ambas posiciones. En PDF 22 y 23 hay texto sobre composición del aerosol y ninguna marca personal. |
| Cobertura efectiva | PDF 22–166, impresas 21–165, 145 páginas. Hay marcas en 104 páginas. Primera marca en impresa 25 / PDF 26 y última en impresa 164 / PDF 165. |

El rango abarca desde parte de §2.2 hasta el cierre de §2.6. En el tramo hay **218 resaltados** `/Highlight` y **3 notas** `/Text`. Los 221 objetos `/Popup` están enlazados a esos 221 padres, sin comentario propio. Sus identificadores se conservan en el inventario. Los 583 objetos `/Link` son enlaces del documento. No se encontraron subrayados, tachados, dibujos ni otros tipos de marca personal en el tramo. Los tipos del PDF completo son `/Link`, `/Highlight`, `/Text` y `/Popup`. La extracción de contenido se detuvo antes del capítulo 3.

Todas las marcas personales del tramo indican amarillo RGB (1,1,0). Al compartir color las citas, las marcas de prosa, los encabezados y las notas, no hay una pauta cromática que permita identificar categorías o prioridades.

## Recuperación y correspondencia

Se leyeron los tipos y cuadriláteros de anotación con pypdf y los glifos y sus coordenadas con MuPDF. El inventario conserva una fila por marca personal, con página doble, objeto PDF, color, autor, fecha, comentario, geometría, texto y contexto. Las notas marginales carecen de selección y su contexto se registra por cercanía. El signo `⏎` separa tramos impresos en líneas diferentes o cuadriláteros independientes. Se conservaron los cortes de palabra visibles y se cotejaron recortes para símbolos, notas y selecciones de borde. En MT-037-04, MT-063-02, MT-068-01 y MT-103-02 algunos cuadriláteros carecen de glifos y el recorte permite leer la parte marcada. MT-127-01 incluye también el pie «126», visible como zona resaltada. La cita continúa en MT-128-01. El pie se preserva como contenido marcado y se excluye de la identificación bibliográfica.

Se cotejó el PDF anotado con una compilación aislada de `be83a68`, en una copia temporal. El texto del capítulo 2 coincide en toda su extensión, y los glifos, su orden de extracción y las coordenadas coinciden en PDF 22–166. Los rangos de fuente se localizaron por el contenido y el contexto, con SyncTeX como remisión inversa y comprobación de las claves citadas. Para una nota se localiza el pasaje cercano, con el vínculo temático aún por confirmar. Las **221 marcas** tienen correspondencia **conservada sin cambios relevantes**. El archivo fuente de los pasajes del capítulo 2 tampoco difiere entre `23bb858` y `be83a68`.

La primera revisión personal consta en el estado de la tesis. Entre sus intervenciones, ya incorporadas en este ejemplar, figuran la separación de las correcciones de Stokes y la reformulación de la explicación de Cunningham. Ese antecedente explica qué redacción vio el investigador. No acredita que una marca de esta lectura se haya resuelto. Con la evidencia actual, hay **cero observaciones nuevas que puedan clasificarse como aparentemente atendidas por un cambio posterior**. [Estado de la tesis](/home/dbaez/tesis_maestria/ESTADO_TESIS.md)

## Distribución

| Sección o subsección | Marcas |
| --- | ---: |
| §2.2 Material particulado atmosférico | 59 |
| §2.3 Meteorología y transporte atmosférico | 79 |
| §2.4 Procesos estocásticos, tramo previo a §2.4.1 | 22 |
| §2.4.1 Formulación matemática del pronóstico y su evaluación | 12 |
| §2.4.2 Generalización y modelos estadísticos de referencia | 7 |
| §2.5.1 Aprendizaje supervisado y ensambles | 8 |
| §2.5.2 Aprendizaje profundo secuencial, atención y Transformers | 11 |
| §2.5.3 Preentrenamiento, transferencia y modelos fundacionales de series temporales | 8 |
| §2.6 Integración físico-computacional y validación predictiva | 15 |
| **Total** | **221** |

| Categoría preliminar | Marcas con la etiqueta |
| --- | ---: |
| A · Didáctica y comprensión | 17 |
| B · Repetición y redundancia | 3 |
| C · Duda científica | 7 |
| D · Desarrollo matemático | 10 |
| E · Redacción y terminología | 29 |
| F · Organización y continuidad | 5 |
| G · Bibliografía y trazabilidad | 188 |
| H · Relevancia para la tesis | 3 |
| I · Posible resaltado de estudio | 5 |
| J · Intención indeterminada | 3 |

Las cuentas por categoría se superponen. En 179 resaltados, la marca se centra en una cita o localizador y lleva únicamente G. La etiqueta identifica el objeto de la marca. Puede ser una solicitud de revisar la presentación de las citas, una indicación de lectura o una marca de consulta. Los cinco encabezados de §2.6 se registran como posibles marcas de estudio y organización. Tres marcas muy breves quedan en J por la ambigüedad entre palabra, puntuación y lectura. Aparte de las notas explícitas, los 218 resaltados carecen de comentario sobre su intención.

## Observaciones para discutir

| Evidencia del PDF | Interpretación y tratamiento preliminares |
| --- | --- |
| MT-045-05, «alguna figura o esquema» (impresa 44 / PDF 45), en el margen al cierre del bloque instrumental. MT-045-04 marca la distinción entre concentración instantánea, media temporal e integración ponderada por caudal. | El vínculo entre las dos marcas se infiere por cercanía. Preguntar si el esquema debe mostrar esas tres magnitudes o el proceso completo de medición. |
| MT-099-02, «ver bibliografia 20» (impresa 98 / PDF 99), junto al localizador de Durrett y la proyección de (L^2) de (2.133). | La consulta es explícita. Queda por aclarar si el interés es estudiar la demostración, revisar el localizador o desarrollar el paso de ortogonalidad. |
| MT-106-02, «ver referencia 27» (impresa 105 / PDF 106), junto a la cita de Lim et al. sobre predictores conocidos por anticipado. | La consulta es explícita. Confirmar si el interés es la taxonomía de variables o la relación entre esa taxonomía y la disponibilidad al emitir. |
| MT-029-03, párrafo completo sobre empuje hidrostático, velocidades terminales, tiempo de relajación y Stokes. MT-037-02/03, marcas de «distribucional» y «distribución». | Merecen una comprobación física y matemática posterior. En el primer caso, separar condición exacta, aproximación y escala. En el segundo, revisar signo, límite de la selección suave y condiciones en el corte. El cotejo no confirmó un error científico. |
| MT-032-01/03/04, delicuescencia e histéresis. MT-054-02, «inestable:». MT-160-02, `(10, 11]`. | Puntos didácticos candidatos. Discutir cómo se lee la curva y su régimen, cómo interpretar los gradientes de estabilidad y qué distingue la validez del intervalo de su hora de publicación. |
| MT-028-01, MT-031-02 y MT-038-01. | La marca corta admite varias lecturas. Pedir confirmación antes de asignar una corrección. |

Hay recurrencias observables que merecen examinarse por función. La misma referencia [21, Secciones 10.1–10.2, p. 93] se marca en MT-094-01, MT-098-02 y MT-107-02, en contextos de filtración, condicionamiento y recuperación de mensajes. «Appendix L» aparece en MT-042-02 y MT-043-02, primero para describir el método y luego para precisar el acondicionamiento. La disponibilidad al emitir se formula en §2.4.1 y reaparece como caso del selector aleatorio (MT-117-01), y como ejemplo cronológico en §2.6 (MT-160-02). La dependencia entre ventanas, el tamaño efectivo y la dependencia de pérdidas también reaparecen con objetos diferentes en §2.4, §2.4.2 y §2.6. La repetición temática está localizada. Determinar qué desarrollo puede consolidarse requiere distinguir los objetos y supuestos de cada pasaje.

[Inventario completo](INVENTARIO_ANOTACIONES_MARCO_TEORICO.tsv) · [Plan de discusión](PROPUESTA_PLAN_REVISION_MARCO_TEORICO.md)
