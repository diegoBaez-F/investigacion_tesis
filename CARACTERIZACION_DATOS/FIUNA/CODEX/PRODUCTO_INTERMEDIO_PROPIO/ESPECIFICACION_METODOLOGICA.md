# Producto intermedio propio FIUNA v1

## Ingestión y tiempo

La población abarca las filas físicas de los 32 CSV originales del depósito FIUNA 2019–2021. La clave de procedencia identifica archivo y línea física. Cada fila apunta al tramo exacto de bytes del CSV, incluidos los terminadores si existen. La huella del inventario permite verificar la copia utilizada y recuperar los tokens, comillas, ID literal y contenido completo. Las 72 filas terminales de diez campos vacíos se registran en A y quedan fuera de las observaciones.

Se reutiliza el lector de la revisión temporal. Cada caso de PM₁₀ se coteja por estación, año, línea, ID, marca candidata previa y texto. La única normalización elimina el primer punto de los 94 tokens archivados, preservando los dos textos en E. Los valores se almacenan como decimales exactos.

La reconstrucción reutiliza los 22 bloques de marzo y las anclas estacionales archivadas. E052 añade el desplazamiento de una hora a seis filas, cotejando las marcas anterior y aceptada. Se conserva la marca de reloj, la UTC candidata y el desplazamiento neto. La UTC candidata sigue siendo una reconstrucción reversible. Los ajustes subhorarios quedan fuera de este producto.

Las rachas M021, M023, M028 y M030 se asignan a cinco minutos por unidad de ID. Se verifica la igualdad de las propuestas de las dos anclas, la ausencia de colisiones externas y el no solapamiento mutuo. En las otras 36 rachas, C conserva filas, mediciones, orden, marca candidata común y ambas propuestas archivadas. La marca asignada permanece nula.

## Igualdad y representación

La igualdad exige la misma estación, la misma marca pertinente, el mismo patrón de disponibilidad, al menos un campo numérico y la igualdad decimal de todos los valores disponibles. En B la marca pertinente es la asignada. En C el cotejo usa la marca candidata y el grupo de racha. La primera aparición representa el contenido numérico repetido. Cada copia apunta a ella. En C se guardan además las mediciones de todas las copias.

Se cotejan los pares completos con DUPLICADOS_IDENTICOS/FILAS_COINCIDENTES.tsv. Las coincidencias parciales exteriores a rachas se cotejan con DUPLICADOS_RESIDUALES/PARES.tsv. Se vinculan las dos copias de la tripleta de Estacion11 a su primera fila. Los tres pares de M032 pertenecen a C y se cotejan con IGUALDADES_PARCIALES.tsv. Los vínculos de M032 son numéricos y ninguna de sus seis filas ocupa una posición de D.

## Retícula

D cubre el intervalo cerrado entre la primera y la última marca asignable de cada estación en UTC candidata, con pasos de cinco minutos. Se construye mediante búsqueda de índices y selección directa de filas de B. El indicador hay_observacion distingue una posición vacía de una observación con mediciones nulas. Antes de construir D se verifica en orden de adquisición, incluidas las fronteras anuales, que las marcas de B son únicas, crecientes y están en retícula.

Se conservan las escalas registradas, los valores extremos y las inversiones granulométricas. Esta fase comprende únicamente organización temporal y procedencia.
