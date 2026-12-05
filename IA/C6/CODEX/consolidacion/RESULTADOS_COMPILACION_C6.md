# Compilación y revisión visual de C6 consolidado

La composición se compiló en una exportación temporal del commit edff96613f5bcc4e854e66324a6d36a25d889443. Se añadió el archivo modular de C6 al final del capítulo 2, la Figura 2.26 original y las nueve entradas bibliográficas de la primera prueba. XeLaTeX y Biber 2.17 mediante latexmk terminaron correctamente. [Script de compilación](scripts/compilar_prueba_c6.sh)

| Elemento | Impresas | PDF |
|---|---:|---:|
| §2.5.3 completo | 141–149 | 142–150 |
| (2.197) objetivo de preentrenamiento | 142 | 143 |
| (2.198)–(2.200) adaptación, LoRA y umbral | 143 | 144 |
| (2.201)–(2.202) gradientes LoRA y ley autorregresiva | 144 | 145 |
| (2.203) verosimilitud; Figura 2.26 | 145 | 146 |
| (2.204)–(2.205) reconstrucción y acoplamientos | 146 | 147 |
| (2.206)–(2.207) ponderación y varianza | 148 | 149 |
| (2.208) procedencia | 149 | 150 |
| Referencias nuevas [50]–[58] | 158 | 159 |

El PDF completo tiene **159 páginas**. Su SHA-256 es `2a0ed2a6a7657b59d6eef9b80d9b1e7b4f29c96e779bd5c946658a55ed934861`. La figura conserva el PDF y generador originales. La bibliografía conserva bytes y orden de las entradas originales de C6. Se verificó la continuidad de las ecuaciones (2.197)–(2.208), la numeración de la figura y la resolución de todas las referencias cruzadas y citas.

El registro final no muestra cajas desbordadas ni avisos nuevos. Sólo se repiten los avisos preexistentes de Biber al iniciar (Config.pm, líneas 228 y 307) y del destino @page.1 de xdvipdfmx. Se inspeccionaron las nueve páginas que contienen C6, además de la página con las referencias nuevas. La primera comparte la página impresa 141 con el cierre de C5 y utiliza su espacio inferior; la figura pasa de la impresa 144 en la propuesta inicial a la 145 por el desarrollo añadido. Se ajustó la extensión del cierre para evitar dejar tres líneas solas en una página adicional. Se comprobó la lectura de la figura y del texto al tamaño de inclusión.

Las **234 etiquetas precedentes** conservan número y página. Se verificó por bytes la identidad de las fuentes LaTeX previas, tablas, figuras y las entradas previas de la bibliografía. Las páginas PDF 3–141 coinciden píxel a píxel a 55 ppp con el PDF oficial. En la página PDF 142 compartida, toda la composición hasta la última fila de tinta del cuerpo de C5 es idéntica. El índice y las secciones posteriores al capítulo 2 reflejan la incorporación provisional. [Registro de cotejo](verificacion/cotejo_prueba.txt)
