# Entrega científica integrada de C3

**5 de diciembre de 2026 · Generalización y modelos estadísticos de referencia**

La investigación de las cuatro unidades, el cotejo bibliográfico dirigido y la propuesta de composición quedaron integrados en una sola entrega. La copia de trabajo de la tesis se mantuvo en modo de consulta. Este expediente queda disponible para confrontación científica y para una decisión posterior de incorporación.

## Documentos

| Entregable | Contenido |
|---|---|
| [Investigación consolidada](INVESTIGACION_CONSOLIDADA_C3.md) | Reconstrucciones, hipótesis, casos límite y selección científica de U1–U4. |
| [Registro de afirmaciones](REGISTRO_AFIRMACIONES_C3.tsv) | 20 entradas con procedencia, localizador, hipótesis, dependencias, destino y verificación. |
| [Auditoría matemática y bibliográfica](AUDITORIA_MATEMATICA_BIBLIOGRAFICA_C3.md) | Cotejo directo de cinco obras en sus ejemplares locales, resolución de H-1–H-9, trazabilidad de antecedentes y preguntas de validación. |
| [Composición LaTeX](COMPOSICION_C3.tex) · [Fundamento bibliográfico adicional](REFERENCIAS_PROPUESTAS_C3.bib) | Borrador en prosa continua con remisiones a C1, C2 y la caja. Una entrada adicional, Hastie, Tibshirani y Friedman, para revisión; las demás claves ya existen en la tesis. |
| [Prueba de composición](PRUEBA_COMPOSICION_C3.pdf) | Extracto de siete páginas de una compilación completa con la plantilla y bibliografía vigentes. |
| [Script de controles](scripts/verificar_c3.py) · [Resultados registrados](RESULTADOS_VERIFICACION_C3.txt) | Cálculo con fracciones, límites, contraejemplos, catálogo ilustrativo y comprobaciones deterministas. |
| [Generador de figuras](scripts/generar_figuras_c3.py) · [Riesgo y dependencia](figuras/fig_c3_riesgo_dependencia.pdf) · [Caja y observación](figuras/fig_c3_caja_observacion.pdf) | Dos PDF vectoriales, con parámetros explícitos y regeneración byte a byte en el entorno de trabajo. |
| [Huellas de la entrega](SHA256SUMS_C3.txt) | Comprobación de identidad de los archivos entregados. |

## Decisiones científicas y editoriales

- **U1.** La ley de evaluación organiza la discusión de generalización. Se distinguen riesgo en copia independiente, continuación temporal, desempeño de una regla ajustada y estimación empírica. Se conserva el ejemplo de la media ajustada, la descomposición cuadrática y ridge afín. El insesgamiento de OLS se restringe a su dominio. La tasa de sesgo sugerida por la simulación original queda retirada como afirmación establecida. El uso literal de la covarianza de la probabilidad ajustada en el optimismo de la entropía de Hastie se refuta con un control binario y queda documentado en la auditoría.
- **U2.** El tamaño efectivo se presenta para la media de un observable determinado. Se conserva el factor finito de AR(1) y se precisa la sensibilidad cerca de ambos extremos; se verifica la diferencia entre errores y pérdidas. La demostración de Bartlett, la interpretación espectral, los errores multihorizonte completos y el contraste inferencial quedan en respaldo o en C7. No se usan en C3 para prescribir un ancho de banda ni para reducir el tamaño de entrenamiento de cualquier algoritmo.
- **U3.** Persistencia y referencia estacional se construyen con registros y versiones admisibles al corte. Se incluyen alternativas por fase, alisamiento y una referencia afín. El contraste ARX distingue la media a un paso bajo innovaciones de media condicional nula y el uso de insumos posteriores para iterar. La comparación de información queda separada de la comparación de familias.
- **U4.** La transición exacta de la caja con coeficientes prescritos se enlaza con la propagación de C2 y con una ecuación de observación. El promedio analítico del estado y el ejemplo de error de observación delimitan la analogía con ARX. Se evita usar la caja como identificación de un modelo de la serie observada o como evidencia del comportamiento de las estaciones.
- Las dos figuras tienen funciones diferentes. La primera muestra el cambio de riesgo por ley de evaluación y la discrepancia entre tamaño efectivo finito y asintótico. La segunda expone por qué difieren un promedio de observación ideal y el estado al cierre, aun bajo una misma transición. Se excluyeron figuras separadas de ridge, Bartlett y calendarios porque los cálculos y controles escritos cubren su función argumental en esta composición.

## Compilación y controles

Se probó la composición en una copia temporal del commit de tesis 4dcdb49e62e07000a778075a681510b00cc96296. En esa copia se incluyó al final de §2.4 el fragmento de C3, se añadieron los dos PDF propios y se agregó la entrada bibliográfica de trabajo. XeLaTeX y Biber, coordinados por latexmk, produjeron **135 páginas PDF** para la prueba completa. C3 queda provisionalmente como **§2.4.2**, pp. impresas **121–127 / PDF 122–128**, con **(2.172)–(2.180)** y Figuras **2.22** (p. impresa 124 / PDF 125) y **2.23** (p. impresa 127 / PDF 128). Biber procesó 31 claves. Se resolvieron citas y referencias. El log final de LaTeX carece de desbordamientos y referencias indefinidas. Se reproducen el aviso de xdvipdfmx y los avisos Perl de Biber documentados para la plantilla. Al extraer la prueba se descartaron enlaces del índice cuyos destinos estaban fuera de las siete páginas. La resolución de referencias se comprobó en la compilación completa.

Se cotejó el texto extraído de las pp. PDF 5–121 contra el manuscrito aprobado y se comprobó el fragmento de C2 en la página compartida, PDF 122. Se revisaron visualmente las páginas de C3 y los paneles al tamaño efectivo. Para evitar ocultar el cruce de curvas, la leyenda del panel de riesgos se trasladó fuera del área de datos. Los archivos propios se regeneraron en otro directorio y se compararon byte a byte. El extracto PDF sirve como prueba de composición y conserva la paginación impresa. Su huella identifica esta entrega, sin exigir una huella idéntica a una futura compilación con distinta fecha o entorno.

Desde CODEX, en el clúster, los controles se reproducen así:

~~~bash
python3 -s scripts/verificar_c3.py
python3 -s scripts/generar_figuras_c3.py --output-dir /tmp/figuras_c3_regeneradas
cmp figuras/fig_c3_riesgo_dependencia.pdf /tmp/figuras_c3_regeneradas/fig_c3_riesgo_dependencia.pdf
cmp figuras/fig_c3_caja_observacion.pdf /tmp/figuras_c3_regeneradas/fig_c3_caja_observacion.pdf
sha256sum -c SHA256SUMS_C3.txt
~~~

El generador utiliza NumPy 1.21.5 y Matplotlib 3.5.1 en Python 3.10. La opción -s excluye una instalación de usuario de Matplotlib incompatible con el NumPy del sistema. Para repetir la compilación, exportar el commit indicado a un directorio de prueba, copiar las dos figuras a figuras/, añadir la entrada de referencia y colocar el fragmento como archivo independiente inmediatamente después de la inclusión de C2. Ejecutar latexmk -xelatex sobre main.tex. Se conserva la numeración automática y las rutas relativas del manuscrito.

## Pendientes delimitados

- Confrontación matemática y bibliográfica focalizada según las preguntas de la auditoría. Las verificaciones de este expediente son internas.
- Recuperar el inventario experimental y documentar horizontes, versiones, latencias, comparadores y condiciones de cada estudio antes de decidir la selección definitiva de referencias o atribuir capacidad predictiva incremental a las variables atmosféricas.
- Aprobación de la composición, su jerarquía y futura incorporación. Los desarrollos de C7 sobre validación, comparaciones pareadas, cambios de régimen, condiciones para inferencia, transferencia y valor de información quedan en su etapa.

La tesis permanece limpia en **4dcdb49e62e07000a778075a681510b00cc96296**. Los entregables nuevos se encuentran en el repositorio de investigación, cuyo HEAD de partida es **93fae3169aaf9c8a0366e272fa40a8e4f6df1c29**. Se preservaron los archivos de Antigravity, ChatGPT y la planificación preliminar. La nueva entrega se deja en el árbol de trabajo para revisión, sin commit ni transferencia. La coincidencia inicial de las referencias locales con GitHub se verificó sin volver a sincronizar.
