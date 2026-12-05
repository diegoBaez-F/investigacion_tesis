# Informe final de C4

**Aprendizaje supervisado sobre ventanas temporales y ensambles de árboles de decisión · 5 de diciembre de 2026**

## Entrega y trazabilidad

La investigación integra las cuatro unidades en una propuesta de apertura de §2.5. La composición sitúa C4 inmediatamente después de C3, como §2.5.1 para la prueba editorial. La decisión de incorporación queda pendiente de confrontación científica. Se utilizaron como referencia los commits aaa8cada0717d3e90c887af1429b3ed13ce03703 del manuscrito y 62a5868dac046b3cf36208e7405b2c06c258d9b2 de investigación. La planificación identifica la relación con las propuestas originales de Carbon y Codex, especialmente la auditoría A6.

- [Planificación](PLANIFICACION_CIENTIFICA_C4.md), [investigación consolidada](INVESTIGACION_CONSOLIDADA_C4.md) y [registro de 15 afirmaciones](REGISTRO_AFIRMACIONES_C4.tsv).
- [Auditoría matemática y bibliográfica](AUDITORIA_MATEMATICA_BIBLIOGRAFICA_C4.md), con seis ejemplares consultados, páginas originales y PDF, huellas de los ejemplares y preguntas para validación independiente.
- [Composición LaTeX](COMPOSICION_C4.tex), [referencias propuestas](REFERENCIAS_PROPUESTAS_C4.bib) y [prueba de composición](PRUEBA_COMPOSICION_C4.pdf).
- [Control matemático](scripts/verificar_c4.py) y [resultados](RESULTADOS_VERIFICACION_C4.txt), [generador de la figura](scripts/generar_figura_c4.py) y [figura vectorial](figuras/fig_c4_arbol_potenciacion.pdf), [control de compilación](scripts/verificar_compilacion_c4.py) y [resultados](RESULTADOS_COMPILACION_C4.txt).
- [Manifiesto de integridad](SHA256SUMS_C4.txt), verificable desde el directorio del expediente.

## Decisiones científicas

1. **Representación.** Para construir una fila de entrenamiento, se distinguen el origen de las entradas, el corte en que se ajusta la regla y el acceso a la versión de la etiqueta. La retención del óptimo cuadrático se establece por igualdad de medias condicionales. La conservación de una ley predictiva completa y la recuperación del estado atmosférico requieren condiciones adicionales.
2. **Árboles.** La ganancia cuadrática y la acotación de las medias de hoja se incluyen en el cuerpo. La enumeración que refuta la optimalidad global de la división voraz se conserva en el expediente. La figura ilustra el efecto del punto medio sobre la predicción de una entrada nueva después de una transformación estrictamente creciente.
3. **Bosques.** Se conserva la identidad de varianza general, el caso equicorrelacionado y la separación por la ley de varianza total. La omisión de filas por bootstrap se presenta como una propiedad de las remuestras. La validez inferencial de una evaluación bajo dependencia y solapamiento de ventanas queda para C7.
4. **Potenciación.** Se desarrolla el pseudorresiduo y su relación con la corrección de hoja. XGBoost aparece como una formulación específica de segundo orden. La reconstrucción de A6 produce \(1{,}25\) en una entrada de entrenamiento con máximo observado igual a uno. El resultado concierne al rango de respuestas. Con hojas constantes, el ensamble aditivo sigue siendo constante más allá de los umbrales aprendidos en cada coordenada, fijadas las demás.
5. **Alcance empírico.** El inventario de experimentos documentados no permite asignar un estado de ejecución a cada familia de modelos mencionada. Los ejemplos de C4 son sintéticos. La comparación con registros propios, la conveniencia de remuestreo por bloques, la selección de variables e hiperparámetros y el aporte incremental quedan pendientes. La eventual corrección de CHIMERE mediante IA permanece como línea en discusión.

Tres referencias se proponen como altas en la prueba. Breiman [32] y Friedman [33] se citan en sus ediciones de revista. Chen y Guestrin [34] se cita mediante la prepublicación v3 del ejemplar local. Las referencias a Hastie et al. [31] y Lim et al. [27] reutilizan claves existentes. Bergmeir et al. se consultó como contraste de alcance y queda en el expediente.

## Composición y controles

| Elemento | Página impresa | Página PDF completa |
|---|---:|---:|
| Inicio de §2.5 y §2.5.1. Representación, (2.181) | 128 | 129 |
| Modelo de árbol, (2.182) | 129 | 130 |
| Reducción de pérdida, (2.183) | 130 | 131 |
| Varianzas de ensamble, (2.184)–(2.185) | 131 | 132 |
| Descenso funcional y curvatura, (2.186)–(2.187) | 132 | 133 |
| Figura 2.24 y cierre | 133 | 134 |
| Referencias nuevas [32]–[34] | 140 | 141 |

XeLaTeX y Biber mediante latexmk produjeron **141 páginas PDF** en una copia temporal. Se entrega el PDF completo, que permite revisar las **seis páginas de C4** con las citas, el índice y las referencias cruzadas activas. Las **187 ecuaciones** y **24 figuras** del capítulo 2 conservan numeración consecutiva. Las **213 etiquetas previas** conservan número y página. Entre las páginas PDF 1–128 sólo cambia el índice en el cotejo textual. La rasterización de las páginas PDF 3–128 coincide con la del PDF aprobado. Los tres avisos visibles de ejecución son preexistentes y se reprodujeron en la compilación de base. Son dos mensajes de Perl en Biber/Config.pm (líneas 228 y 307) y el aviso de xdvipdfmx por el destino @page.1 repetido. El último log de XeLaTeX y el log de Biber carecen de referencias sin resolver y de avisos nuevos. No se detectaron desbordamientos en la compilación final.

Se revisaron visualmente las seis páginas. La figura tiene dos paneles, utiliza trazos distintos y conserva unidades adimensionales en sus ejemplos sintéticos. El PDF de la figura es vectorial y su generación se reprodujo byte a byte con el mismo entorno. Su huella es 59696e7d4b490af90103b431c638541c6885a515b1199cb243f3ea07144fa143. Las dos ramas principales del caso A6, el ejemplo voraz, el desdoblamiento de varianza y la ganancia regularizada se verificaron con aritmética exacta. El umbral transformado se controló también numéricamente.

### Repetición de la compilación

Exportar el commit de partida a un directorio temporal con git archive. Copiar COMPOSICION_C4.tex a capitulos/02_aprendizaje_supervisado_ensambles.tex y la figura a figuras/. Al final de capitulos/02_marco_teorico.tex añadir la entrada LaTeX relativa al nuevo capítulo parcial, después de 02_generalizacion_modelos_referencia. Añadir las tres entradas de REFERENCIAS_PROPUESTAS_C4.bib a bibliografia/referencias.bib. En la raíz de esa copia, ejecutar latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex. El control en scripts/verificar_compilacion_c4.py recibe el PDF aprobado, su archivo 02_marco_teorico.aux y la ruta de la copia compilada. Las huellas de los PDF compilados en otras ejecuciones pueden variar por metadatos. Los controles comparan páginas, etiquetas y contenido.

## Estado de los repositorios y continuación

La rama main del manuscrito queda en aaa8cada0717d3e90c887af1429b3ed13ce03703 con árbol limpio. El PDF aprobado conserva su SHA-256 546ffac4e1b9effa056da80f77803144855c50d168691fe9d55dbe6cd276c010. La rama main de investigación mantiene 62a5868dac046b3cf36208e7405b2c06c258d9b2 y sólo añade el nuevo directorio de trabajo IA/C4/CODEX/ al conjunto de archivos sin seguimiento. La confrontación independiente tiene sus localizadores y controles en la auditoría. La composición pertenece al expediente científico y queda pendiente de decisión de incorporación.
