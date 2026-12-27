# Correspondencia entre el capítulo 2 vigente y la estructura propuesta

Base congelada `3fd95028b3d006fac7286e9d51909afdd378312e`, pp. impresas 6–164. Se adopta como referencia de trabajo la jerarquía de la §6 de la [auditoría original](../AUDITORIA_ESTRUCTURAL.md). La aprobación preliminar abarca esa jerarquía. La extensión, la redacción y el destino editorial de cada desarrollo quedan para consideración del investigador.

## Estructura de origen y destino de sus piezas

| Origen vigente | Bloques y destino | Razón de la reorganización |
|---|---|---|
| §2.1 Calidad del aire, pp. 6–16 | M00–M03 → 2.1.1, 2.1.3, 2.2.2 y 2.4.1. | Presentar primero magnitudes y balance. Llevar la escala de circulación al bloque meteorológico y el soporte de muestreo a observación y series. |
| §2.2 Material particulado, pp. 17–44 | M04–M08 → 2.1.2–2.1.3; M04 → 2.2.3, M05 → 2.2.4 y M06 → 2.3.2 en sus aplicaciones físicas. | Reunir fracciones, selección y métodos según la magnitud que sustentan. Ubicar cada transformación en su conexión con humo, remoción o química. |
| §2.3 Meteorología y transporte, pp. 45–90 | M09–M15 → 2.1.1 y 2.2.1–2.2.4; M09, M11, M12 y M15 → 2.3.1–2.3.3 en los pasajes que fundamentan el modelo. M16 mantiene el orden de llamadas del original en el respaldo. | Conectar estabilidad y mezcla con circulación, trayectorias e inyección. Transferir el balance de trazador y las hipótesis de discretización a su aplicación en el modelo. |
| §2.4 Procesos estocásticos, pp. 91–103 hasta §2.4.1 | P01–P04 → 2.1.3, 2.4.1–2.4.3, 2.5.3 y 2.6.2. | Conservar registro, dependencia y riesgo donde hacen falta para interpretar estimandos o estimadores. |
| §2.4.1 Formulación matemática, pp. 104–121 | F01–F04 → 2.4.1–2.4.3 y 2.6.2. | Separar admisibilidad temporal, objetivo y regla de evaluación. Conservar las reglas probabilísticas según el objetivo que se adopte. |
| §2.4.2 Generalización y referencias, pp. 122–130 | G01–G04 → 2.2.1, 2.4.3 y 2.6.1–2.6.2. | Exponer referencias junto al estimando y volver al riesgo de ajuste en el diseño de validación. La caja física remite a su balance. |
| §2.5.1 Árboles y ensambles, pp. 131–137 | S01–S03 → 2.4.2 y 2.5.1. | La información disponible precede a cualquier familia de modelos. Mantener una explicación proporcional a las familias ensayadas. |
| §2.5.2 Redes secuenciales, pp. 138–143 | D01–D02 → 2.4.2 y 2.5.2. | Referir máscara y soporte al fundamento temporal, y vincular memoria/campo receptivo a una comparación explícita. |
| §2.5.3 Transferencia, pp. 144–152 | T01–T03 → 2.4.3, 2.5.2 y 2.6.1. | Distinguir soporte del objetivo, modalidad de adaptación y procedencia del entrenamiento. |
| §2.6 Integración y validación, pp. 153–164 | I01–I07 → 2.3.3–2.3.4, 2.5.3 y 2.6.1–2.6.3. | Situar la descripción de la cadena con el acoplamiento. Conservar el valor de la información, la evaluación y la ablación como fundamentos de las comparaciones. |

## Lectura desde la estructura propuesta

| Destino propuesto | Núcleo del material de origen | Incorporación propuesta y vínculo con la investigación |
|---|---|---|
| **2.1.1 Fuentes, composición y balance** | M01, M02, M09 | Un balance abierto coherente en unidades, con condiciones para pasar a concentración. Sostiene la lectura de los tres ejes. |
| **2.1.2 Tamaño aerodinámico y fracciones** | M04–M07 | Distinguir masa, número y respuesta de selección. Sustenta cocientes granulométricos en §§5.1–5.2. |
| **2.1.3 Medición, unidad, soporte y representatividad** | M03, M07, M08, P01 | Incorporar principio óptico, inferencia de masa y humedad. Las reglas efectivas, las convenciones de tiempo y las unidades inciertas de series concretas se tratan en §§4.2–4.3 y §§5.1–5.2. |
| **2.2.1 Estabilidad, turbulencia, ciclo y mezcla** | M10, M12, M13, G04 | Unir capa estable, residual y convectiva con balance de incorporación. Para H1, sustenta los diagnósticos de §4.4 y la interpretación de §§5.5–5.6. |
| **2.2.2 Circulación, frentes y trayectorias** | M02, M11, M14 | Fundamento y límites de HYSPLIT. Explica la conectividad descrita en §5.4 con sus supuestos de viento, duración y altura. |
| **2.2.3 Actividad del fuego, FRP e inventarios** | M04, puente con M15 | Incorporar detección, potencia y estimación de flujo o masa como magnitudes diferenciadas. Ancla §§4.4.2 y 5.3. |
| **2.2.4 Inyección, transporte por altura y remoción** | M05, M13, M15 | Dar condiciones de solapamiento y remoción por tamaño. Vincular §§5.3.3, 5.4 y 5.6.4 sin atribución a partir de la localización sola. |
| **2.3.1 WRF, estado meteorológico y procesos submalla** | M12 y conexiones con M10–M11 | Incorporar sistema ARW, coordenadas, malla, integración y cierres activos. Principios para leer §§4.5.1–4.5.2 y 5.6.1. |
| **2.3.2 CHIMERE, transporte reactivo y aerosoles seccionales** | M06, M09, M12, M15 | Incorporar balance de especie, advección, difusión, química, aerosol y fuentes. Vincular §§4.5.2–4.5.3 y §§5.6.2–5.6.4. |
| **2.3.3 Enlace fuera de línea y propagación de discrepancias** | M11, I02 | Incorporar coordenadas y conversiones de interfaz, condiciones iniciales y de contorno, relojes y propagación. Mantener parámetros y cronología en §4.5. |
| **2.3.4 Operadores de observación** | I02; conexiones con M03 y M08 | Incorporar estación/celda, estado/media y perfil/columna. Comparar PM superficial y productos satelitales bajo operadores y soportes propios. |
| **2.4.1 Dependencia, ciclos, regímenes y soporte** | M03, P02, P04, F02 | Anclar §5.1 a mecanismos estadísticos y distinguir dependencia, solapamiento y cobertura. |
| **2.4.2 Origen, emisión, disponibilidad y procedencia** | P01, F01, S01, D02 | Definir información admisible para H2. Los criterios de uso de productos y sus marcas corresponden a §§4.6–4.8 y al protocolo pendiente. |
| **2.4.3 Estimando, pérdidas y referencias** | P03, F02–F03, G01, G03–G04, T02 | Derivar la relación entre objetivo, horizonte, pérdida y comparador. Separar el estudio de estimación retrospectiva para H3 de un eventual pronóstico operativo. |
| **2.5.1 Ventanas, árboles y ensambles** | S01–S03 | Conservar principios comparables de supervisión y ensamble. La elección experimental se mantiene abierta. |
| **2.5.2 Modelos secuenciales y preentrenados** | D01–D02, T01–T03 | Exponer memoria, atención y transferencia en función del protocolo que se diseñe. |
| **2.5.3 Corrección estadística e información física** | P03, I02–I03 | Precisar reconstrucción, posprocesamiento e información incremental. H3 requiere evaluar episodios distintos de ajuste; la caracterización de §5.6 aporta contexto físico. |
| **2.6.1 Diseño cronológico, comparadores y orígenes** | G01, T03, I04 | Formular validación, riesgo de cambio de dominio y comparabilidad sin reutilizar corridas exploratorias como evidencia. |
| **2.6.2 Dependencia, ablación, incertidumbre y episodios** | P04, F03–F04, G02, I04–I06 | Calcular diferencias pareadas en un soporte común, mostrar cobertura y definir fase y horizonte. La unidad de incertidumbre y los métodos de remuestreo se decidirán en el protocolo. |
| **2.6.3 Puente a H1–H3 y generalización** | I07 | Remitir a las hipótesis de §4.1 y a los límites por receptor, período y régimen. La evidencia de H1 y los contrastes pendientes de H2/H3 conservan su alcance propio. |

## Localizadores y verificación previa a una futura mudanza

- [Inventario de bloques](inventario_bloques.tsv) contiene el destino principal y complementario, el intervalo de líneas, las condiciones y el recuento por bloque. Los 44 bloques cubren las 3.156 líneas de ocho fuentes exactamente una vez. La columna de páginas refleja las anclas compiladas contenidas en cada bloque. En encabezados y párrafos sin etiqueta se usa la línea de fuente como localizador. Los flotantes pueden aparecer después de su lugar en el código.
- [Elementos numerados](inventario_elementos.tsv) localiza 214 ecuaciones, 27 figuras, tres tablas y las etiquetas de estructura. [Citas](inventario_citas.tsv) contiene cada combinación de ocurrencia y clave, con sus calificadores y líneas de bibliografía. [Dependencias](inventario_dependencias.tsv) inventaría las llamadas directas a fuentes y figuras. El archivo completo preserva también preámbulo, bibliografía y recursos transitivos.
- [Referencias cruzadas](inventario_referencias_cruzadas.tsv) registra las referencias por etiqueta y candidatos impresos de la forma `(2.n)`. Prioridad para `2.156` en generalización, la referencia externa desde §3.2 a `eq:c7_cadena_fisica` y el puente entre I02 y el esquema de solapamiento vertical. Una mudanza necesita comprobar también referencias escritas en prosa y permisos de las figuras reproducidas. Un número literal puede corresponder a una ecuación de otra obra.
- En una futura versión de trabajo, conservar las etiquetas cuyo significado se mantiene, registrar la equivalencia de las que se desdoblen y ubicar cada prueba junto a su enunciado o con un enlace explícito. La consulta de la edición original permanece posible mediante las páginas y los archivos archivados.
