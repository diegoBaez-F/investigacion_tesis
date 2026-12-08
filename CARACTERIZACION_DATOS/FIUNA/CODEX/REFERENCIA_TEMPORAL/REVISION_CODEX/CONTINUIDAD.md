# Continuidad de la revisión temporal FIUNA

El manifiesto original de Carbon pasó las 27 comprobaciones. Se conserva el expediente original. La lectura del cálculo subhorario detectó que la fase de FIUNA cambia con cada candidato frente a las referencias horarias. La tabla conserva únicamente el óptimo y no permite evaluar anchura o incertidumbre. La revisión añade perfiles completos y soportes explícitos, sin transformar los CSV.

En ejecución: auditoría independiente de las líneas y consecuencias de los cortes horarios, y perfiles de sensibilidad. Se actualizará este registro conforme queden verificados.

Verificados los 67 insumos de Carbon por huella. La auditoría estructural confirmó 22 bloques, 528 filas, 264 colisiones y 264 vacíos locales resueltos en esas ventanas. Confirmó 11 pares +5 min/+13 ID el 23/03/2020 y 33 adelantos de octubre, de los cuales 32 corresponden a cortes estacionales seleccionados. Los 94 textos ambiguos corresponden al patrón previsto y al intervalo candidato 1006,659–3795,760. Las tablas estructurales quedan archivadas.

Hallazgo de implementación: el índice de la serie DINAC sin modelo es UTC con zona y las hipótesis horarias usan UTC sin etiqueta de zona. La ruta original pierde todos los emparejamientos en ese contraste. Tampoco figura la sensibilidad a horas múltiplos de tres en el TSV global. El barrido nuevo normaliza explícitamente a UTC sin etiqueta antes de alinear, sin cambiar la hora física.

Revisión completada. El README integra procedencia, pruebas, interpretación de figuras y propuesta metodológica. Resultado para continuar: conservar el desfase subhorario como incertidumbre, usar el mapa entero como candidato reversible, preservar los textos raros de PM10 y las marcas crudas. Quedan por decidir la política definitiva de duplicados y el uso operacional del candidato. Las causas instrumentales y el reloj de recepción permanecen abiertos. No se generó un intermedio.
