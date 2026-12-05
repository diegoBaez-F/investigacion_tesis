# Informe final de consolidación de C4

**Aprendizaje supervisado sobre ventanas temporales y ensambles de árboles de decisión · 5 de diciembre de 2026**

## Procedencia y alcance

Se tomó el contenido de C4 de f5e33352a1bbcb8f4156ccb8b937468e9952dbc2 y el manuscrito aprobado hasta C3 de aaa8cada0717d3e90c887af1429b3ed13ce03703. El estado de investigación al iniciar fue c8a3d835096650251cbf2d0e17e99cb922e04382, que agrega la validación parcial de DeepSeek a la entrega original. Se verificaron las 14 huellas del manifiesto inicial, la concordancia de los archivos de esa entrega con el commit y la salida de la comprobación independiente archivada. La confrontación de ChatGPT se recuperó mediante H-01–H-06, que el investigador comunicó en la instrucción de consolidación. Se preservaron los expedientes originales.

La arquitectura de C4 se conserva como apertura de §2.5, en §2.5.1 provisional de la prueba. Las cuatro unidades y los quince identificadores iniciales se reúnen en una exposición continua. La composición extiende el tratamiento de los riesgos de C3 y usa la información, los objetivos y las pérdidas de C2. Los desarrollos sobre descenso, casos límite de curvatura, validación temporal y cambio de representación quedan reunidos en la consolidación y su registro de hallazgos según su función científica.

## Resoluciones

| Hallazgo | Resolución incorporada |
|---|---|
| H-01 | Se usa \(L(a,y)\) en toda la composición. Se verifican ambos signos de pinball y el intervalo de pseudorresiduos en el empate a partir de C2. |
| H-02 | La entrada base conserva los mensajes y versiones de su propio origen. El ajuste puede estimar una transformación posterior con datos admisibles a su corte. Cada emisión evaluada utiliza la regla y las transformaciones que podían aplicarse en ese momento. |
| H-03 | Se deriva la descomposición de riesgo del bosque finito. El término \(\mathbb E[v_{\mathcal D}(X)]/B\) resulta de los momentos al condicionar en \((\mathcal D,X,Y)\). Se distingue la variación de las semillas de la variación de la muestra y se admite una evaluación temporal dependiente de esta última bajo las condiciones indicadas. |
| H-04 | Dos trayectorias de registros iid con igual información al origen producen salidas OOB distintas, 1 y \(2/3\), al cambiar una etiqueta omitida que reaparece como entrada retardada posterior. El ejemplo distingue dependencia, reutilización de un registro y acceso posterior a la información. |
| H-05 | Se precisan la existencia del mínimo sobre el dominio de pasos, la comparación con cero, el caso de dirección nula y la condición de convexidad sobre el recorrido de contracción. El contraejemplo no convexo preserva el descenso local y el mínimo de paso completo, pero el paso contraído eleva la pérdida de 1 a \(11/8\). |
| H-06 | Se clasifican las curvaturas de hoja y se delimita el caso negativo fuera de la hipótesis convexa de Chen y Guestrin. Un ejemplo incluso convexo reduce el criterio aproximado en \(1/4\) y eleva el objetivo original regularizado de 1 a \(7/4\). |

Se revisaron los cálculos originales de la ganancia de corte, los dos desempates de A6, la identidad de varianza, el límite inferior admisible de la equicorrelación y la ganancia regularizada. Los dos paneles de la Figura 2.24 siguen cumpliendo su función. Se reproducen los umbrales 1 y aproximadamente 1,433780830, y la salida \(5/4\) que excede el máximo de entrenamiento en ambos desempates. Tal exceso se obtiene en una entrada observada. La figura conserva su archivo vectorial y se regeneró byte a byte con Matplotlib del entorno disponible. El PDF original se encuentra en [figuras/fig_c4_arbol_potenciacion.pdf](../figuras/fig_c4_arbol_potenciacion.pdf), SHA-256 59696e7d4b490af90103b431c638541c6885a515b1199cb243f3ea07144fa143. Su [generador original](../scripts/generar_figura_c4.py) tiene SHA-256 76a0f25bb249bbdd38ad4148912155db951a8c45dd94680e94acabef243cb7ee.

El cotejo primario utilizó los ejemplares locales de Hastie et al., Breiman, Friedman y Chen–Guestrin. Se revisaron los pasajes complementarios de Lim et al., Bergmeir et al. y Gneiting. La [auditoría](AUDITORIA_MATEMATICA_BIBLIOGRAFICA_C4.md) identifica versiones, páginas impresas y físicas, huellas y atribuciones. No cambian las entradas propuestas. En la prueba aparecen Breiman [32], Friedman [33] y la prepublicación v3 consultada de Chen–Guestrin [34]. Hastie [31] y Lim [27] mantienen las claves existentes. Bergmeir permanece como contraste documental.

## Compilación y verificación

La prueba se compiló en una exportación limpia del commit aprobado con XeLaTeX y Biber mediante latexmk. Se entrega el PDF de las **142 páginas completas**, SHA-256 ed2737f71947e3253af1f3702b4026f8648497b555556daed4caf34c40d40efa. C4 ocupa **siete páginas**, de la **128 a la 134 impresas**, **129 a 135 del PDF**. Se revisaron visualmente esas páginas y las entradas bibliográficas nuevas. Las separaciones de página preservan la lectura de la ganancia y del riesgo del bosque. La Figura 2.24 se ubica en la p. 134 impresa / 135 PDF.

| Elemento | Página impresa / PDF |
|---|---|
| (2.181), representación | 128 / 129 |
| (2.182)–(2.183), hojas y ganancia | 130 / 131 |
| (2.184)–(2.186), varianzas y riesgo del bosque | 131 / 132 |
| (2.187), actualización de boosting | 132 / 133 |
| (2.188), objetivo cuadrático regularizado | 133 / 134 |
| Figura 2.24, cierre | 134 / 135 |
| Referencias [32]–[34] | 141 / 142 |

Se resolvieron las referencias cruzadas y las 34 citas bibliográficas. Persisten los tres avisos técnicos preexistentes, dos de Perl en Biber/Config.pm y uno del destino @page.1 duplicado en xdvipdfmx. La última pasada de XeLaTeX y el log de Biber no muestran avisos nuevos ni desbordamientos. Las **188 ecuaciones** y **24 figuras** conservan secuencia. Se preservaron las **213 etiquetas anteriores**, el orden de las referencias [1]–[31] y los archivos aprobados. Entre las páginas PDF 1–128, el cotejo de texto sólo detectó el índice ampliado. Los rasters a 96 ppp coincidieron en las páginas PDF 3–128, incluidos los fundamentos atmosféricos y C1–C3. Los [resultados de compilación](RESULTADOS_COMPILACION_C4_FINAL.txt) registran los controles.

### Reproducción

En una exportación temporal de aaa8cada0717d3e90c887af1429b3ed13ce03703, copiar [COMPOSICION_C4_FINAL.tex](COMPOSICION_C4_FINAL.tex) a capitulos/02_aprendizaje_supervisado_ensambles.tex y la figura original a figuras/. Añadir al final de capitulos/02_marco_teorico.tex la entrada LaTeX relativa a ese archivo. Anexar [REFERENCIAS_C4_FINAL.bib](REFERENCIAS_C4_FINAL.bib) a bibliografia/referencias.bib. Compilar con latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex. Para reproducir el cotejo de avisos, compilar también una exportación limpia de la base y conservar ambas salidas completas. El verificador de compilación recibe las rutas del manuscrito aprobado, la prueba, el expediente consolidado, el expediente original y los dos logs de ejecución. Para verificar el PDF archivado y los demás entregables, usar sha256sum -c SHA256SUMS_C4_FINAL.txt.

## Validación y estado

- El [registro de quince afirmaciones](REGISTRO_AFIRMACIONES_C4.tsv) preserva los identificadores y declara qué se comprobó realmente en el expediente de DeepSeek. Su validación consistió en inventario, lectura inicial y controles numéricos limitados a casos de la entrega original. El dictamen integral y la validación externa de H-01–H-06 siguen pendientes y diferidos.
- La [consolidación científica](CONSOLIDACION_CIENTIFICA_C4.md), la [resolución de hallazgos](RESOLUCION_HALLAZGOS_C4.tsv) y los [resultados de los controles](RESULTADOS_VERIFICACION_C4_FINAL.txt) distinguen las demostraciones propias, los contraejemplos y los resultados respaldados en las fuentes. Los ejemplos son sintéticos. La selección de modelos y representación, y el diseño inferencial temporal de C7 siguen abiertos. La composición queda disponible para decisión de incorporación.
- El manuscrito oficial queda con árbol limpio en aaa8cada0717d3e90c887af1429b3ed13ce03703. La huella de su PDF aprobado se conserva. El repositorio de investigación conserva c8a3d835096650251cbf2d0e17e99cb922e04382. Los únicos archivos nuevos sin seguimiento pertenecen a IA/C4/CODEX/consolidacion/.
