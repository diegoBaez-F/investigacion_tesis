# Adenda a C1 · Unidad 01

**Estado.** Precisiones comprobadas tras la aceptación provisional de la Unidad 01. El informe original se conserva íntegro. Se adopta \(Y_k\) como variable aleatoria escalar correspondiente al registro procesado de concentración de PM₂,₅ de un receptor y un intervalo especificado. La identificación del instrumento, las duraciones, los pesos efectivos y la cronología real permanecen simbólicos hasta documentar los productos de datos. [Informe original](/home/dbaez/investigacion_tesis/IA/C1/CODEX/INVESTIGACION_C1_UNIDAD_01.md)

## A01 · Integrabilidad del cociente gravimétrico

Se confirma la precisión del investigador. En C1-U01-02 y en la formalización aleatoria de C1-U01-04 deben figurar por separado \(q_a\ge 0\) medible, \(0<V_a=\int_I q_a(s)\,\mathrm ds<\infty\) y \(\int_I q_a(s)|c(s)|\,\mathrm ds<\infty\), donde \(c\) es la concentración seleccionada. La última condición hace finito el numerador de (2.36) y es necesaria para tratar el promedio como una magnitud absoluta integrable en el intervalo. Para una salida estrictamente no negativa equivale a la finitud de \(\int_I q_a c\,\mathrm ds\). Las condiciones se entienden trayectoria por trayectoria, o casi seguramente bajo la formulación aleatoria y con integrandos conjuntamente medibles. La integrabilidad del cociente bajo \(\mathbb P\), y por tanto la existencia de su esperanza, es una condición adicional. El caso de volumen nulo requiere un tratamiento de invalidez o ausencia.

Como contraejemplo, en \((0,1)\) tome \(q_a(s)=c(s)=s^{-1/2}\) en unidades ilustrativas. Las dos integrales individuales son 2 y la del producto \(\int_0^1s^{-1}\mathrm ds\) diverge. Exigir que ambos factores estén en \(L^2(\mathrm ds)\) o que \(c\) sea esencialmente acotada con \(q_a\in L^1(\mathrm ds)\) daría condiciones suficientes. Se prefiere declarar directamente la hipótesis sobre el producto. Los mecanismos físicos y las condiciones para identificar la masa captada con ese numerador siguen siendo los de 2.2. [Manuscrito, p. 39 / PDF 40, ecs. (2.34)–(2.36)](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Tesis_PDF040.png)

## A02 · Cotas con la medida de caudal normalizado

Se confirma la extensión. Con \(q_a\ge 0\) y \(0<V_a<\infty\), \( \nu_q(B)=V_a^{-1}\int_{B\cap I}q_a(s)\,\mathrm ds\) es una medida de probabilidad. La hipótesis de A01 equivale a \(c\in L^1(\nu_q)\) y por monotonía de la integral

\[
 \operatorname{ess\,inf}_{\nu_q}c
 \;\leq\; \int_I c\,\mathrm d\nu_q
 \;\leq\; \operatorname{ess\,sup}_{\nu_q}c .
\]

Las cotas pueden ser extendidas. Hay igualdad con un extremo finito solo si \(c\) coincide con ese extremo \(\nu_q\)-casi seguramente. Un tramo sin caudal carece de peso aunque ocupe tiempo de calendario. Con \(I\) dividido en dos mitades, \(c=10\) en la primera y 100 en la segunda, y \(q_a\) positivo solo en la primera, ambos extremos esenciales según \(\nu_q\) son 10. Los extremos esenciales según el tiempo son 10 y 100. Si \(q_a>0\) casi en todas partes respecto del tiempo, ambas medidas tienen los mismos conjuntos nulos y dan los mismos extremos esenciales, aunque sus medias puedan diferir. Para una partición en subintervalos, el agregado pondera cada media válida por su volumen relativo; un subintervalo de volumen cero se excluye del cociente. Estas afirmaciones son deducciones, no conversiones instrumentales adicionales. [Manuscrito, pp. 39–40 / PDF 40–41, ecs. (2.36)–(2.37)](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Tesis_PDF040.png)

## A03 · Alcance original de (2.8)

Verifiqué el párrafo y las ecuaciones (2.6)–(2.8) en la sección 2.1, pp. **11–12 / PDF 12–13**. La cadena de (2.8) compara el promedio temporal uniforme del intervalo con promedios continuos de una partición completa, alineada y de subintervalos de igual amplitud. Las cotas exteriores se escriben como mínimo y máximo de la trayectoria; para interpretarlas literalmente deben existir esos extremos. La continuidad en el intervalo compacto sería suficiente y el texto local no la declara como hipótesis general. Para ampliar la identidad a trayectorias meramente integrables se usan las cotas esenciales de la medida temporal. Si hay una extrema alteración en un conjunto de tiempo nulo, el promedio continuo no cambia, mientras que una muestra puntual puede captarla. La precisión contextual no afecta al ejemplo sintético de la memoria ni exige cambiar la ecuación dentro de esta tarea. [Manuscrito, p. 12 / PDF 13](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Tesis_PDF013.png)

## A04 · Medibilidad de reglas de alineación, selección e imputación

Se confirma y explicita la hipótesis en C1-U01-06. Si las filas y sus metadatos se modelan como elementos aleatorios, la regla de alineación, elección de fuente o imputación debe ser una aplicación medible del conjunto de entradas que efectivamente usa. Una forma suficiente es que opere mediante comparaciones borelianas, máscaras observables y un desempate medible, con una salida declarada cuando no se puede seleccionar o imputar. Si se aprende un parámetro o una regla de imputación, la aplicación de ajuste y la de transformación deben ser medibles en los datos y en la aleatoriedad auxiliar que empleen. Para un índice seleccionable \(J\) con valores en un conjunto numerable, \(\{X_J\in B\}=\bigcup_j(\{J=j\}\cap\{X_j\in B\})\), que es medible si \(J\) y cada \(X_j\) lo son. Si se evalúa en un tiempo aleatorio de valores no numerables, es suficiente una aplicación \((t,\omega)\mapsto X_t(\omega)\) conjuntamente medible junto con el tiempo aleatorio medible. La medibilidad de cada evaluación a tiempo fijo, por sí sola, no justifica esa regla. La derivación es propia y complementa la noción de historia de Williams, §§10.1–10.2, p. **93 / PDF 107**. [Williams](/home/dbaez/investigacion_tesis/IA/C1/CODEX/unidad01/evidencia/Williams1991_PDF107.png)

La medibilidad respecto de la σ-álgebra global no garantiza acceso al emitir. Por ejemplo, completar un hueco con el valor siguiente define una transformación medible del archivo retrospectivo; ese valor puede faltar en la historia disponible al instante evaluado. Para un uso operacional se requiere justificar la dependencia de las entradas, marcas, versiones y parámetros de ajuste respecto de la información admisible en ese instante, y documentar esa procedencia. Es una cuestión separada de que la regla esté bien definida como transformación matemática. En un análisis retrospectivo debe declararse la información utilizada. [Unidad 01, ficha C1-U01-07](/home/dbaez/investigacion_tesis/IA/C1/CODEX/INVESTIGACION_C1_UNIDAD_01.md)

## Verificaciones para el dictamen independiente

| Prioridad | Resultado y localizador |
|---|---|
| Alta | Finitud de \(V_a\), integrabilidad del producto, y diferencia entre integrabilidad en el tiempo y bajo la ley del registro. Manuscrito, pp. **39–40 / PDF 40–41**, (2.34)–(2.37). Revisar el contraejemplo \(s^{-1/2}\). |
| Alta | Cotas esenciales con la medida correcta y caso de caudal nulo por tramos. Contrastar el promedio uniforme de p. **12 / PDF 13**, (2.6)–(2.8), con el ponderado de p. **39 / PDF 40**, (2.36). |
| Alta | Medibilidad del selector numerable, diferencia frente a la evaluación en tiempo aleatorio y procedencia de la información en la imputación. Williams, pp. **93 / PDF 107**, y fichas C1-U01-06–07. |
