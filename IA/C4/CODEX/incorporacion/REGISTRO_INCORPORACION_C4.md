# Incorporación de C4 al manuscrito

**5 de diciembre de 2026 · cluster**

El investigador autorizó la incorporación oficial tras la confrontación científica favorable de ChatGPT sobre b7af15ce101151019c1e90b74cdbf59d7a620268. El manuscrito de partida fue aaa8cada0717d3e90c887af1429b3ed13ce03703 y el commit de incorporación es **6f2c5c047a678b625b981e951e0780e9bccc81bb**. Se verificaron las 13 entradas de [SHA256SUMS_C4_FINAL.txt](../consolidacion/SHA256SUMS_C4_FINAL.txt). La composición base y sus comprobaciones conservan su procedencia. DeepSeek/OpenCode realizó la validación parcial registrada en c8a3d835096650251cbf2d0e17e99cb922e04382. La validación externa integral permanece diferida.

## Precisión de incorporación vinculada a H-06

Para \(L_\tau(a,y)=\rho_\tau(y-a)\) con \(0<\tau<1\), la derivada respecto de la acción \(a\) es \(-\tau\) en \(a<y\) y \(1-\tau\) en \(a>y\). La segunda derivada ordinaria es cero en cada uno de estos tramos e indefinida en \(a=y\). Una expansión cuadrática ordinaria en un tramo se reduce a su aproximación afín y conserva la pendiente de ese tramo. Si el paso atraviesa \(a=y\), la pendiente cambia en una unidad y la aproximación local no representa ese cambio. La referencia matemática es (2.157) de C2. La intervención se limita al párrafo posterior a (2.188) y queda registrada en [precision_pinball.diff](precision_pinball.diff), respecto de COMPOSICION_C4_FINAL.tex. Se conserva la derivación original del objetivo regularizado y el análisis de H-01–H-06.

## Verificación de incorporación

C4 ocupa §2.5.1 en las pp. impresas 128–134 / PDF 129–135. Incluye (2.181)–(2.188), la Figura 2.24 en p. 134 / PDF 135 y las referencias [32]–[34] en p. 141 / PDF 142. El PDF oficial contiene 142 páginas y tiene SHA-256 cb3c6b8757d789883cd436b7d9fff531660a35c2108c867bb70599fa5680f61d. La huella del PDF de la figura es 59696e7d4b490af90103b431c638541c6885a515b1199cb243f3ea07144fa143.

La comparación del PDF oficial con la prueba de b7af15c deja el cambio localizado en las pp. PDF 134–135, donde cae el párrafo rectificado. Se revisaron las siete páginas de C4 y la página de las citas nuevas. Las pp. PDF 3–128 coinciden con el manuscrito aprobado previo en texto y raster. Se añadieron los dos títulos al índice. Se mantuvo la numeración de las 213 etiquetas anteriores y el orden de las primeras 31 referencias. La compilación con XeLaTeX y Biber mediante latexmk resolvió citas y remisiones, sin desbordamientos ni avisos nuevos. [Controles de la compilación](VERIFICACION_INCORPORACION_C4.txt) · [Informe en el manuscrito](/home/dbaez/tesis_maestria/notas/informe_incorporacion_c4.md)
