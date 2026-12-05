# Informe final de consolidación de C5

La composición consolidada desarrolla H-01–H-05 conservando las 17 afirmaciones originales y sus identificadores. La base de investigación es 650cb67a65f6acc9813565174ab92f937a8d31ca y la base del manuscrito es 6f2c5c047a678b625b981e951e0780e9bccc81bb. Las 16 huellas del expediente original se comprobaron. La evaluación favorable de ChatGPT se toma de la instrucción del investigador. Se conserva como antecedente distinto de las derivaciones y los controles de esta consolidación.

- [Investigación consolidada](INVESTIGACION_CONSOLIDADA_C5.md), [resolución por hallazgo](RESOLUCION_HALLAZGOS_C5.tsv), [registro de afirmaciones](REGISTRO_AFIRMACIONES_C5.tsv) y [auditoría bibliográfica](AUDITORIA_MATEMATICA_BIBLIOGRAFICA_C5.md).
- [Composición consolidada](COMPOSICION_C5_FINAL.tex), [referencias definitivas propuestas](REFERENCIAS_C5_FINAL.bib), [PDF completo](PRUEBA_COMPOSICION_C5_FINAL.pdf) y [manifiesto](SHA256SUMS_C5_FINAL.txt).
- [Controles de H-01–H-05](RESULTADOS_VERIFICACION_C5_FINAL.txt), [controles originales repetidos](RESULTADOS_BASE_REPETIDOS_C5.txt) y [cotejo de compilación](RESULTADOS_COMPILACION_C5_FINAL.txt).

## Resoluciones

1. **H-01.** Se incorporó la suma de contribuciones al gradiente de parámetros compartidos, con adjuntos de estado, derivadas explícitas y estado inicial paramétrico. El ejemplo exacto da gradiente \(3\), que coincide por derivación polinómica, sensibilidad hacia delante y BPTT.
2. **H-02.** Se formuló la atención multicabeza, incluida la proyección de salida, para consulta y memoria de anchos potencialmente distintos. El control utiliza longitudes diferentes y verifica la equivalencia de la proyección concatenada y la suma por bloques.
3. **H-03.** El control por valores se sustituyó, en la copia consolidada, por propagación de identidades en dos capas. El ejemplo con blancos repetidos distingue el desplazamiento correcto y la consulta o el residual que contienen el blanco aunque se excluya la diagonal.
4. **H-04.** Una desnormalización decreciente lleva el cuantil superior complementario al extremo inferior. Con ganancias positivas se conserva el extremo al mismo nivel. Se distinguieron la ganancia nula, la reversibilidad ideal y el denominador estabilizado de la implementación oficial consultada.
5. **H-05.** Se incorporaron los momentos por token y los jacobianos de Pre-LN y Post-LN al texto. La derivación base, los casos degenerados y la cancelación del gradiente en determinadas direcciones quedan en el expediente. Se añadieron las fuentes primarias de Ba et al. y Xiong et al.

## Prueba y composición

Se compiló con XeLaTeX y Biber mediante latexmk en una exportación temporal. El resultado tiene **150 páginas PDF**. C5 ocupa **pp. impresas 135–141 / PDF 136–142** en §2.5.2.

| Contenido | Impresa / PDF |
|---|---|
| (2.189), gradiente temporal | 135 / 136 |
| (2.190)–(2.191), gradiente de parámetros y LSTM | 136 / 137 |
| (2.192)–(2.193), campo receptivo y atención | 137 / 138 |
| (2.194), atención multicabeza | 138 / 139 |
| (2.195) y Figura 2.25, Jacobianos residuales y soportes | 139 / 140 |
| (2.196), RevIN | 140 / 141 |
| TFT, modelos alternativos y cierre | 141 / 142 |

Se inspeccionaron las siete páginas de C5 y las referencias nuevas. El párrafo de TFT se presenta completo al comienzo de la última página. La figura se reutiliza del [archivo original](../figuras/fig_c5_soporte_mascara.pdf) con los mismos bytes y [generador](../scripts/generar_figura_c5.py). Se resolvieron las referencias [1]–[49], con las primeras 34 en el mismo orden. Los 224 rótulos previos conservan su numeración y página. Respecto de la base, sólo se actualiza el índice en las primeras 135 páginas PDF. La comparación de rasters a 72 ppp confirmó identidad en las pp. PDF 3–135. Las fuentes y figuras incorporadas hasta C4 se preservaron. El último log carece de referencias sin resolver y desbordamientos. Persisten los avisos preexistentes de inicialización de Biber y de destino repetido en xdvipdfmx.

### Reproducción

Exportar temporalmente el commit de tesis. Incorporar la composición como capitulos/02_aprendizaje_profundo_secuencial.tex e incluirla al final del capítulo 2. Copiar la figura original a figuras/ y anexar las 15 entradas de REFERENCIAS_C5_FINAL.bib al archivo bibliográfico. Compilar con latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex. Los controles se ejecutan con Python y NumPy del entorno del clúster. El verificador PDF recibe, por orden, la raíz oficial, la copia compilada, este expediente y la ruta del expediente original.

La validación externa integral permanece diferida. El manuscrito oficial se conserva limpio y la rama de investigación sólo recibe los archivos de esta consolidación sin seguimiento.
