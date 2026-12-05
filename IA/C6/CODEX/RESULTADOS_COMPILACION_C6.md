# Compilación y cotejo de la prueba de C6

Se exportó el commit edff96613f5bcc4e854e66324a6d36a25d889443 mediante git archive. La copia temporal recibió la composición de C6, una inclusión al final del capítulo 2, su figura vectorial y las nuevas entradas bibliográficas. La compilación con latexmk, XeLaTeX y Biber 2.17 terminó correctamente. El script scripts/compilar_prueba_c6.sh reproduce la preparación y el comando. La verificación compara los PDF y los auxiliares de la prueba y del manuscrito base.

| Elemento | Paginación y numeración en la prueba |
|---|---|
| PDF completo | 157 páginas |
| §2.5.3 | impresas 141–147 / PDF 142–148 |
| (2.197), objetivo de preentrenamiento | impresa 142 / PDF 143 |
| (2.198)–(2.200), adaptación, factorización y gradientes LoRA | impresa 143 / PDF 144 |
| (2.201), ley autorregresiva | impresa 145 / PDF 146 |
| (2.202), ponderación por importancia | impresa 146 / PDF 147 |
| Figura 2.26 | impresa 144 / PDF 145 |
| Referencias [50]–[58] | impresa 156 / PDF 157 |

[50] Pan–Yang, [51] Hu et al., [52] Ansari et al. (Chronos), [53] Goswami et al., [54] Ansari et al. (Chronos-2), [55] Das et al., [56] tarjeta TimesFM 1.0 de Google Research, [57] Woo et al. y [58] Ekambaram et al.

El registro final de XeLaTeX no mostró cajas desbordadas ni citas o referencias sin resolver. Se observaron solamente avisos ya presentes en la base: dos del inicio de Biber en Biber/Config.pm (líneas 228 y 307) y el identificador de destino repetido @page.1 de xdvipdfmx. Durante la preparación se sustituyó el enlace largo de la tarjeta en la bibliografía por su URL corta, dejando la revisión exacta en la matriz. También se eliminó la repetición del editor PMLR tras el nombre de la serie en las entradas nuevas. Esto resolvió los avisos preliminares de ancho sin tocar información bibliográfica anterior.

Los auxiliares conservan número y página de las 234 etiquetas previas. Las páginas PDF 3–141 son idénticas en raster a 55 ppp. La PDF 142 inicia C6 debajo de C5, cuyo cuerpo se verificó píxel a píxel hasta su última fila impresa. Las páginas del índice y las secciones que siguen al capítulo 2 reflejan la adición. Se comprobó por bytes el contenido anterior de fuentes, tablas, figuras y el prefijo bibliográfico. No se modificó el PDF oficial.

Se inspeccionaron visualmente las páginas PDF 142–148 y la bibliografía nueva de la 157. Se conserva la continuidad de C5 en la p. impresa 141, se evitó una línea aislada después de la figura y se revisaron la escala, el pie y la legibilidad de ambos paneles. Consta el control íntegro en verificacion/cotejo_prueba.txt. La figura se regeneró dos veces byte a byte con Python 3.10, NumPy 1.21.5 y Matplotlib 3.5.1 del sistema (usar python3 -s, configurando MPLCONFIGDIR en un directorio temporal del usuario).
