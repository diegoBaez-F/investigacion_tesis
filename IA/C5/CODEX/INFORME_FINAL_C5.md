# Informe final de C5

La propuesta científica y editorial de **Aprendizaje profundo secuencial, mecanismos de atención y Transformers para series temporales** se prepara como §2.5.2 sobre el manuscrito 6f2c5c047a678b625b981e951e0780e9bccc81bb. El repositorio de investigación parte de 08661ba7fc221eea7ae17fb89078e18f8f249fd2. La arquitectura recoge la propuesta de Carbon con las correcciones metodológicas de A7. La validación científica independiente queda pendiente.

## Entrega

- [Planificación](PLANIFICACION_CIENTIFICA_C5.md), [investigación consolidada](INVESTIGACION_CONSOLIDADA_C5.md), [registro de 17 afirmaciones](REGISTRO_AFIRMACIONES_C5.tsv) y [auditoría de fuentes](AUDITORIA_MATEMATICA_BIBLIOGRAFICA_C5.md).
- [Composición LaTeX](COMPOSICION_C5.tex), [referencias propuestas](REFERENCIAS_PROPUESTAS_C5.bib), [figura](figuras/fig_c5_soporte_mascara.pdf) y [prueba PDF completa](PRUEBA_COMPOSICION_C5.pdf).
- [Controles científicos](RESULTADOS_VERIFICACION_C5.txt), [controles de compilación](RESULTADOS_COMPILACION_C5.txt), [huellas de los ejemplares locales](HUELLAS_FUENTES_LOCALES_C5.txt) y [manifiesto de entrega](SHA256SUMS_C5.txt).

## Decisiones y discrepancias

La composición da prioridad a la regla de la cadena temporal, la ruta directa de memoria, la amplitud del campo receptivo, la atención y RevIN. Las condiciones para el descenso estocástico, los contraejemplos de Jacobianos, las simetrías por permutación y los casos degenerados reciben pruebas y controles en el expediente. La figura empareja dos estructuras de acceso, el soporte convolucional con huecos y la máscara diagonal válida con blancos desplazados. Se generó con Python, NumPy y Matplotlib del clúster y se reprodujo byte a byte. El PDF no contiene imágenes rasterizadas.

La GRU se escribe según la ecuación (8) de Cho, que aplica reinicio antes de la matriz recurrente. Se registra la divergencia con la nota de Chung. El conteo general de PatchTST se distingue de su implementación descrita con un parche final adicional. El costo de la atención se separa de las proyecciones, la FFN y el almacenamiento real. La reversión de RevIN conserva los momentos de entrada y requiere ganancia afín no nula; con ganancia negativa debe considerarse el orden de cuantiles. En TFT el interés se centra en la disponibilidad, la atención compartida y los cuantiles marginales. Se conservó la cita [27] de TFT ya vigente en C2. Para contrastar N-BEATS, N-HiTS y Cho se usaron versiones legítimas en línea identificadas en la auditoría. No se caracterizan como ejemplares archivados localmente.

## Compilación y composición

XeLaTeX y Biber mediante latexmk generaron **149 páginas PDF**. C5 ocupa las pp. impresas **135–140 / PDF 136–141**. El índice se amplía en PDF 2. Las **224 etiquetas** previas mantienen número y página, el texto anterior coincide salvo el índice y el cotejo a 72 ppp confirma identidad de las pp. PDF 3–135. Se revisaron visualmente las seis páginas de C5 y las dos de las nuevas referencias. El párrafo final de TFT continúa en la primera línea de la última página de C5, para evaluación editorial conjunta.

| Elemento | Páginas impresas / PDF |
|---|---|
| (2.189), gradiente temporal | 135 / 136 |
| (2.190) y (2.191), LSTM y campo receptivo | 136 / 137 |
| (2.192), atención | 137 / 138 |
| Figura 2.25, soporte convolucional y máscara | 138 / 139 |
| (2.193), RevIN | 139 / 140 |
| Nuevas referencias [35]–[47] | 147–148 / 148–149 |

El cotejo de los registros finales no encontró citas o remisiones indefinidas ni desbordamientos. Se reproducen los avisos técnicos preexistentes, dos de Biber/Config.pm y uno del conversor xdvipdfmx por @page.1. Para evitar un desbordamiento bibliográfico de la prueba inicial se empleó la abreviatura de la publicación de AAAI en dos entradas.

## Reproducción y continuidad

Exportar el commit de partida con git archive a un directorio temporal. Copiar la composición como capitulos/02_aprendizaje_profundo_secuencial.tex y añadir su inclusión al final del capítulo 2. Copiar la figura y anexar únicamente las entradas propuestas al archivo bibliográfico. Ejecutar latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex. El verificador de compilación recibe la ruta del repositorio oficial con su PDF y archivos auxiliares vigentes, la de la copia compilada y la del expediente. Los controles numéricos se ejecutan con python3 -s scripts/verificar_c5.py y la figura se regenera con python3 -s scripts/generar_figura_c5.py en el entorno del clúster.

El punto de continuación es el cotejo independiente de los resultados señalados en la auditoría y la revisión de la composición de C5. No se incorporaron cambios al manuscrito oficial. El repositorio de investigación recibe únicamente este expediente como archivos nuevos sin seguimiento.
