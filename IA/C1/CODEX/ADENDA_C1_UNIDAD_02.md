# Adenda a C1 · Unidad 02

La Unidad 02 queda aceptada provisionalmente, pendiente de validación independiente. Esta adenda registra las precisiones del investigador y sus comprobaciones. [Informe original](/home/dbaez/investigacion_tesis/IA/C1/CODEX/INVESTIGACION_C1_UNIDAD_02.md)

## A · Independencia de promedios disjuntos

**Contraejemplo confirmado.** Sea \(A\) equiprobable en \(\{1,2\}\), \((\varepsilon_j)\) una secuencia iid de signos simétricos, y \((B_j)\) una secuencia iid centrada de varianza \(5/2\). Supóngase independencia mutua entre \(A\), la secuencia de signos y la secuencia \((B_j)\). Póngase \(D_j=A\varepsilon_j\), \(U_{2j}=B_j+D_j\) y \(U_{2j+1}=B_j-D_j\).

- \(\mathbb E D_j=0\) y \(\operatorname{Var}(D_j)=\mathbb E A^2=5/2\). Para \(j\ne l\), \(\mathbb E[D_jD_l]=\mathbb E A^2\,\mathbb E[\varepsilon_j\varepsilon_l]=0\). Las covarianzas entre cualquier \(B_j\) y \(D_l\) son nulas por independencia. En cada bloque ambos valores de \(U\) tienen media cero y varianza 5. Su covarianza interior es \(\operatorname{Var}(B_j)-\operatorname{Var}(D_j)=0\). Todas las covarianzas entre bloques distintos son nulas por las identidades anteriores. Por tanto \(U\) es ruido blanco **de segundo orden** con varianza 5.
- Cada bloque revela \(A=\lvert U_{2j}-U_{2j+1}\rvert/2\). El evento \(\{A=2\}\) es medible respecto de cada bloque, tiene probabilidad \(1/2\) y su coincidencia en dos bloques también tiene probabilidad \(1/2\), frente al producto \(1/4\). Los bloques no son independientes.
- Cada promedio disjunto cumple \(W_j=(U_{2j}+U_{2j+1})/2=B_j\). Los \(W_j\) son iid por construcción, con \(\operatorname{Var}(W_j)=\sigma_U^2/M=5/2\), pues \(\sigma_U^2=5\) y \(M=2\).

**Corrección lógica de C1-U02-07.** En ruido blanco de segundo orden, ventanas disjuntas dan promedios incorrelacionados. La independencia de sus bloques base es **suficiente** para la independencia de los promedios. Es **innecesaria**, como muestra esta construcción. La independencia se debe verificar para las variables que resultan del operador. La Unidad 02 ya contiene el caso complementario de bloques disjuntos cuyos promedios sí son dependientes. El cálculo exacto de esta adenda usa \(B_j\) uniforme sobre \(\{-2,-1,1,2\}\), con los momentos requeridos. [Control exacto](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad03/resultado_comprobaciones.txt)

## B · Momentos e integral de supervivencia

Para \(p>0\) y \(Y\ge0\) medible,

\[
 \mathbb E[Y^p]
 =p\int_0^\infty y^{p-1}\mathbb P(Y>y)\,\mathrm dy .
\]

La igualdad vale en \([0,\infty]\). Se obtiene al integrar \(p y^{p-1}\mathbf 1_{\{0<y<Y\}}\) por Tonelli. El extremo \(y=Y\) no afecta a la integral en \(y\); se admiten átomos en la ley de \(Y\). Para una variable con signo, la identidad correspondiente a un momento absoluto se aplica a \(\lvert Y\rvert\). Se mantiene el ejemplo Pareto de C1-U02-01 para distinguir primer y segundo momento.

## C · Trazabilidad editorial

- **Ecuación (2.8).** Su formulación original compara promedios temporales uniformes de una partición completa y alineada. Para escribir las cotas exteriores como mínimo y máximo se requiere que esos extremos se alcancen; la continuidad en el intervalo compacto sería suficiente. Para trayectorias únicamente integrables se aplican ínfimo y supremo esenciales respecto de la medida temporal, como se documenta en A03 de la adenda de la Unidad 01. Se conserva (2.8) y queda pendiente decidir si se precisa su regularidad en una revisión autorizada del manuscrito. [Manuscrito, p. 12 / PDF 13](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Tesis_PDF013.png) · [Adenda de la Unidad 01](/home/dbaez/investigacion_tesis/IA/C1/CODEX/ADENDA_C1_UNIDAD_01.md)
- **Hamilton, p. 279 / PDF 293.** La frase inmediatamente posterior a (10.5.5) atribuye decaimiento a la estacionariedad en covarianza. El contraejemplo de (3.1.16), p. 47 / PDF 61, delimita esa afirmación. La Proposición 10.5 sí exige sumabilidad absoluta y no se impugna. Se registra como discrepancia expositiva detectada por Codex, pendiente de cotejo independiente. Su clasificación como errata queda abierta. [Hamilton, p. 279](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/Hamilton1994_PDF293.png) · [Hamilton, p. 47](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/evidencia/Hamilton1994_PDF061.png)
- **Figura candidata para el manuscrito.** Se conserva el PDF existente, SHA-256 **18a2be60dc446462661435194076fb064d5781ed74d25604b51d7190346a4e15**. En el panel (a), \(k\) se mide en registros de salida. Si \(\delta t\) es la separación uniforme entre muestras base y el avance es \(d\) muestras, el desfase temporal firmado es \(kd\,\delta t\), y la separación no negativa es \(\lvert k\rvert d\,\delta t\). Las series de símbolos comparten desfases de salida y sus separaciones físicas pueden diferir entre avances. Esta precisión se incorporaría al pie si se aprueba incluir la figura. No hubo necesidad de regenerarla. [PDF candidato](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad02/ejemplos_dependencia_temporal.pdf)

Para la validación independiente, priorizar el contraejemplo de A, el dominio y los valores extendidos en B y la lectura conjunta de las pp. 47 y 279 de Hamilton. El informe de la Unidad 02 y los archivos originales se mantienen íntegros.
