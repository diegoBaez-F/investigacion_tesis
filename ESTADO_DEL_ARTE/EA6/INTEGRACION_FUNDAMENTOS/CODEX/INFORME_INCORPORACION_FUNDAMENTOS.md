# Incorporación de los fundamentos estadísticos complementarios

**Fecha.** 6 de diciembre de 2026. **Base del manuscrito.** `465178c3265890bb73799322b5bc119badb4a806`. **Propuesta aprobada.** `c2bbb6e2ff868646766e3dac6e01b1ff843fc0ef` de `investigacion_tesis`. Se cotejó el árbol de la propuesta con ese commit y se comprobaron las dos huellas de su manifiesto. Este parte registra modificaciones del árbol de trabajo y verificaciones de Codex. No constituye una nueva aprobación científica ni validación externa.

| Intervención | Destino | Resultado incorporado y procedencia |
|---|---|---|
| IF-01 | C1, entre las leyes finito-dimensionales y la introducción de covariables | Relación entre campo, variable observacional y conjunto disponible. Conserva los operadores y remite a C7 para verificación. |
| IF-02 | C3, antes y después del párrafo ridge | Covarianza de OLS y precisión direccional obtenidas de las ecuaciones normales. La traza ridge recupera Hastie, Tibshirani y Friedman (2009), §3.4.1, ec. (3.50). La varianza transmitida se deriva mediante la covarianza del suavizador, con el centrado explicitado. |
| IF-03 | C3, entre ridge e información muestral | Derivación gaussiana finita en ambos regímenes. El complemento de Schur y el momento recíproco de una chi cuadrado permiten obtener ambos términos de ruido. En el régimen interpolante se separa la proyección de señal por isotropía. Se registra la frontera con esperanza infinita y la deducción \(N_{\min}=\lceil p+1+\sigma^2p/\tau\rceil\) para \(p\ge1\), \(\sigma^2>0\), \(\tau>0\) en el régimen subparametrizado. CM-05 respalda la reconstrucción y el contraejemplo \(p=N^2\), con y sin señal. La referencia nueva sitúa el análisis de alto rango y se distingue de esta deducción de muestra finita. Las curvas de aprendizaje quedan definidas con carácter conceptual. |
| IF-04 | C3, después del tratamiento de pérdidas dependientes | Se explicita qué observable corresponde a cada tamaño efectivo. Se conservan su identidad y la Figura 2.22. |
| IF-05 | C7, después de definir cobertura común y verificación | Se incorpora la mezcla por verificación y el ejemplo de no identificación \([1/4,3/4]\). La recuperación bajo igualdad condicional y positividad se presenta como una posibilidad bajo hipótesis. |
| IF-06 | C7, antes de los costos de alerta | Contraejemplo analítico de CD-05: máximos con CDF \(G^{m+1}\) y \(G^{2m}\) a igualdad de marginal \(G^2\). |
| TR-01 | Cierre de C7 y `AGENTS.md` | Toda decisión metodológica relevante requiere fundamento en teoría, literatura, propiedades verificadas o inferencias justificadas. Si la base es insuficiente, la decisión se formula como hipótesis experimental verificable. |

La entrada nueva es Hastie, Montanari, Rosset y Tibshirani (2022), `hastie2022interpolacion`, The Annals of Statistics 50(2), 949–986, DOI [10.1214/21-AOS2133](https://doi.org/10.1214/21-AOS2133). El expediente CM-05 conserva el cotejo de la versión de autor. En el manuscrito se citan las secciones 2–3. Se conservó el orden relativo y el texto fuente de todas las entradas anteriores.

## Comprobaciones de la versión incorporada

- `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex` completó las pasadas de XeLaTeX, Biber y conversión PDF. En el registro final de LaTeX no quedan citas o referencias indefinidas, desbordamientos ni caracteres ausentes. Durante la compilación se reprodujeron los avisos preexistentes de Biber sobre valores no inicializados y el aviso del conversor `Object @page.1 already defined`.
- Se conservaron las **256 etiquetas** del manuscrito y sus identificadores impresos, incluidas las **214 ecuaciones** y las **27 figuras** del capítulo 2. Las ecuaciones añadidas son locales y sin número. La bibliografía pasa de 71 a 72 entradas. La nueva es [32], en la p. impresa 171 / PDF 172, y las antiguas [32]–[71] pasan a [33]–[72]. Se cotejó el orden relativo mediante el archivo Biber.
- El PDF aumenta de 171 a **175 páginas**. Las páginas PDF 3–90 coinciden en texto, disposición de líneas y rasters a 40 ppp con el PDF de partida. La portada actualiza la fecha automática y el índice refleja la nueva paginación. Se verificó la identidad de las huellas de los archivos de figuras y scripts versionados.
- Se revisaron visualmente los pasajes nuevos, sus transiciones, las páginas repaginadas y la bibliografía. Se ancló la Figura 2.23 dentro de C3 para que acompañe su explicación y evitar que la Figura 2.24 quedara aislada después del inicio de C5. La Figura 2.24 vuelve a quedar junto con su ejemplo y su leyenda antes del comienzo de C5. Los archivos gráficos y el contenido fuente de C2 y C4–C6 se conservaron.

| Pasaje | Páginas impresas | Páginas físicas del PDF |
|---|---:|---:|
| IF-01, ley del registro | 92 | 93 |
| IF-02 e IF-03, precisión, ridge, interpolación y curvas | 123–125 | 124–126 |
| IF-04, alcance del tamaño efectivo | 127 | 128 |
| IF-06, máximos con marginales iguales | 160 | 161 |
| IF-05, verificación incompleta | 162 | 163 |
| TR-01, cierre de C7 | 164 | 165 |
| Referencia nueva | 171 | 172 |

**SHA-256 de `main.pdf`.** `257442ccfe4e7a325e7d5eff1ef76054b70fff82f024d32caeca1cac513b0b12`.

La incorporación queda disponible para revisión del investigador. El manuscrito conserva el mismo HEAD y sus cambios están pendientes de commit. El expediente de investigación incorpora este informe sin reemplazar la propuesta ni su manifiesto.
