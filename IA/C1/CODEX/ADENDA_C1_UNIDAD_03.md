# Adenda a C1 · Unidad 03

La Unidad 03 cuenta con aceptación provisional del investigador. Esta adenda documenta las precisiones comprobadas para la validación independiente. [Informe original](INVESTIGACION_C1_UNIDAD_03.md)

## A · Cerradura de \(L^2(\mathscr G)\) sin completar la σ-álgebra

Sea \(V_n\to V\) en \(L^2(\mathscr F)\) y supóngase que cada \(V_n\) admite un representante \(\mathscr G\)-medible. Se eligen esos representantes y uno \(\mathscr F\)-medible para \(V\). La convergencia permite escoger índices estrictamente crecientes \(n_j\) tales que
\[
  \mathbb E[|V_{n_j}-V|^2]\le 2^{-j},\qquad j\ge1.
\]
Para cada entero fijo \(r\ge1\), Markov aplicado al cuadrado da
\[
 \sum_{j=1}^{\infty}
   \mathbb P\bigl(|V_{n_j}-V|>1/r\bigr)
 \le r^2\sum_{j=1}^{\infty}2^{-j}<\infty .
\]
Por el primer lema de Borel–Cantelli, con probabilidad uno solo hay un número finito de superaciones de \(1/r\). La intersección de esos eventos sobre \(r\in\mathbb N\) tiene probabilidad uno. En esa intersección, cualquier tolerancia positiva supera a algún \(1/r\), de modo que \(V_{n_j}\to V\) punto a punto. Esta aplicación del lema no requiere independencia.

El evento \(D\) donde los \(V_{n_j}\) convergen a un valor real finito es \(\mathscr G\)-medible por el criterio numerable de Cauchy, que usa solo diferencias de los \(V_{n_j}\). Allí se define \(V^\star=\lim_j V_{n_j}\) y en \(D^\mathrm c\) se fija \(V^\star=0\). Esta función es \(\mathscr G\)-medible y coincide con \(V\) casi seguramente. El evento que certifica coincidencia con \(V\) pudo haberse construido en \(\mathscr F\). Para obtener el representante basta usar \(D\), que pertenece a \(\mathscr G\). Así se comprueba la cerradura del subespacio de clases con representante \(\mathscr G\)-medible sin completar \(\mathscr G\).

La precisión desarrolla el argumento de C1-U03-05. Durrett, 5.ª ed., §4.1.2, p. **213 / PDF 221**, usa la cerradura en la interpretación del teorema 4.1.15. Shumway–Stoffer, 3.ª ed., §B.1, pp. **527–528 / PDF 538–539**, da el marco de Hilbert y el teorema B.1. [Durrett](unidad03/evidencia/Durrett2019_PDF221.png) · [Shumway–Stoffer](unidad03/evidencia/Shumway2011_PDF539.png)

## B · Dominio de representación y dominio de integración de la figura

Se mantiene como candidata la figura [prediccion_afin_condicional.pdf](unidad03/prediccion_afin_condicional.pdf). Su SHA-256 es **29b786306cd57d22dd18057ffc4870b078fed3ac2cde2914bdc2c6a442754d9e**. El panel (a) muestra \(x^2\) y \(1\) en un intervalo acotado de valores de \(x\). Para el panel (b), el promedio del error condicional al regresor se integra sobre **toda** la ley \(N(0,1)\) de \(X\), con el ruido estándar normal independiente de Brockwell–Davis. En efecto,
\[
 \mathbb E[(Y-X^2)^2\mid X=x]=1,\qquad
 \mathbb E[(Y-1)^2\mid X=x]=1+(x^2-1)^2 .
\]
Al integrar, \(\mathbb E[(X^2-1)^2]=3-2+1=2\). Los errores cuadráticos medios son 1 y 3. Los límites del eje del panel (a) no truncan ni renormalizan esa integral. La precisión corresponde al pie si se incluye la figura. No se identificó un error gráfico o numérico. [Brockwell–Davis, 1.ª ed., §2.7, ejemplo 2.7.1, p. 65 / PDF 76](unidad03/evidencia/Brockwell1987_PDF076.png) · [Generador existente](unidad03/generar_figura.py)

## C · Continuidad hacia C2, C3 y C7

- **C2.** Recuperar la distinción entre información sobre la media condicional e información sobre la ley condicional al formular el objeto predictivo y las σ-álgebras de información. C1-U03-08 muestra dependencia detectable en la ley condicional con la media intacta.
- **C3.** Mantener separadas la capacidad de una familia para representar el predictor poblacional y la calidad de un predictor estimado con datos finitos. La brecha entre predicción afín y media condicional en C1-U03-07 se obtiene con la misma información y la ley poblacional.
- **C7.** Retomar la comparación entre conjuntos de información, distinguiendo aporte a la media, aporte a la distribución, capacidad de representación y rendimiento estimado fuera de muestra. Corresponde desarrollar allí las garantías y condiciones de alcance del aporte incremental.

Para la validación independiente de esta adenda se priorizan la intersección numerable de A, la medibilidad de \(D\) en la σ-álgebra original y el dominio de la integral en B.
