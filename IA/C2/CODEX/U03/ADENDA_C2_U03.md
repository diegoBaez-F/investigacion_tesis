# Adenda a C2-U03 — Rectificaciones y preparación del cierre científico

La revisión del investigador fue favorable. Esta adenda incorpora CE33 y precisa la aleatorización en empates y la selección medible con restricciones conjuntas. La validación independiente mediante Carbon u otros modelos queda diferida como control complementario. Su realización no condiciona la continuación de la investigación. El informe y sus preguntas de revisión quedan disponibles para ese cotejo. [Informe original de U03](INVESTIGACION_C2_U03.md)

## 1. CE33 — Óptimo condicionado único y riesgo poblacional infinito

Sea \(\mathbb P(N=k)=3/4^k\), \(k\ge1\), y \(B\sim\mathrm{Bernoulli}(1/2)\) independiente de \(N\). Defínanse \(Y=2^{N+1}B\) y \(\mathcal G=\sigma(N)\). Se consideran acciones reales finitas y \(\mathcal G\)-medibles, con pérdida cuadrática.

### Momentos globales y condicionados

La serie geométrica \(\sum_{k\ge1}3/4^k=1\) normaliza la ley de \(N\). Dado \(N=k\), \(Y\) toma los valores \(0\) y \(2^{k+1}\) con probabilidades iguales. Por tanto,
\[
m_{\mathcal G}=\mathbb E[Y\mid\mathcal G]=2^N,\qquad
\mathbb E[Y^2\mid\mathcal G]=2\,4^N,\qquad
\operatorname{Var}(Y\mid\mathcal G)=4^N .
\]
Aquí \(\mathbb E[Y^2\mid\mathcal G]\) es la esperanza condicional extendida de una variable no negativa. Es finita casi seguramente. La varianza condicionada es el segundo momento del residuo bajo cada ley condicional, cuya diferencia de momentos está bien definida. Globalmente,
\[
\mathbb E Y=\sum_{k=1}^{\infty}\frac{3}{2^k}=3,\qquad
\mathbb E Y^2=\sum_{k=1}^{\infty}6=+\infty .
\]
La primera identidad da integrabilidad de \(Y\), dado que \(Y\ge0\).

### Optimización y comparación con CE25

Si \(\delta\) es una acción admisible, la media de las dos pérdidas cuadráticas dado \(N=k\) da
\[
r_{\mathcal G}(\delta)=4^N+(\delta-2^N)^2.
\]
El riesgo condicionado es finito casi seguramente para toda acción real finita. Su mínimo se alcanza únicamente en \(\delta^\star=2^N\), que es medible respecto de \(\mathcal G\). La unicidad condicionada es casi segura, como en U03-02. Al integrar pérdidas no negativas,
\[
R(\delta)\ge R(\delta^\star)=\mathbb E[4^N]
=\sum_{k=1}^{\infty}3=+\infty .
\]
Si se permite \(+\infty\) como valor del objetivo poblacional, todas las reglas admisibles tienen el mismo riesgo y realizan formalmente el ínfimo extendido. Por ejemplo, las reglas \(0\) y \(2^N\) difieren en todas las realizaciones y ambas tienen riesgo poblacional infinito. Por tanto, no hay unicidad en ese sentido. Si se exige riesgo poblacional finito para hablar de una solución, no hay una regla admisible de ese tipo. La comparación de excesos poblacionales mediante una resta es indeterminada. El exceso condicionado \((\delta-2^N)^2\) sí está definido y puede distinguirlas. La implicación inversa de U03-01, desde la optimalidad poblacional a la condicionada, usa la finitud del riesgo óptimo de referencia.

| Propiedad | CE25, \(Y=2^N+B\) | CE33, \(Y=2^{N+1}B\) |
| --- | --- | --- |
| Media global | \(7/2\) | \(3\) |
| Segundo momento global | \(+\infty\) | \(+\infty\) |
| Media dada \(\sigma(N)\) | \(2^N+1/2\) | \(2^N\) |
| Residuo dado \(N\) | \(B-1/2\) | \(2^N(2B-1)\) |
| Varianza dada \(\sigma(N)\) | \(1/4\) | \(4^N\) |
| Riesgo poblacional mínimo con \(\sigma(N)\) | \(1/4\), con regla óptima única casi seguramente | \(+\infty\), común a todas las reglas admisibles |

En CE25, conocer \(N\) permite centrar el objetivo y deja un residuo acotado. En CE33, aun con el centrado óptimo, la dispersión del residuo crece con \(N\). Ambos tienen segundo momento condicional finito casi seguramente. Lo que cambia es la integrabilidad de la varianza condicionada. El cálculo usa las identidades de U03-01–02 para pérdidas no negativas. [C1, (2.130)–(2.133)](/home/dbaez/tesis_maestria/capitulos/02_procesos_estocasticos.tex) · [CE25 en el informe original](INVESTIGACION_C2_U03.md)

### Controles exactos reproducibles

Para \(M\ge1\), las sumas parciales de \(\mathbb E[Y\mathbf1_{\{N\le M\}}]\), \(\mathbb E[Y^2\mathbf1_{\{N\le M\}}]\) y \(\mathbb E[r_{\mathcal G}(\delta^\star)\mathbf1_{\{N\le M\}}]\) son \(3(1-2^{-M})\), \(6M\) y \(3M\). El código comprueba estas fórmulas para varios cortes y verifica que la contribución de cada clase a las dos últimas sumas es constante. La demostración de divergencia corresponde a las series, mediante convergencia monótona. El control de CE25 usa las mismas masas de \(N\).

```python
from fractions import Fraction as Q

for size in (1, 2, 8, 16):
    mass = Q(0)
    mean_33 = second_33 = risk_33 = Q(0)
    mean_25 = risk_25 = Q(0)
    for k in range(1, size + 1):
        weight, scale = Q(3, 4**k), 2**k
        mass += weight
        values_33 = (0, 2 * scale)
        mean = Q(sum(values_33), 2)
        second = Q(sum(y*y for y in values_33), 2)
        risk = sum((y - mean)**2 for y in values_33) / 2
        assert mean == scale and second == 2*scale**2
        assert risk == second - mean**2 == scale**2
        assert weight * second == 6 and weight * risk == 3
        mean_33 += weight * mean
        second_33 += weight * second
        risk_33 += weight * risk

        values_25 = (scale, scale + 1)
        mean = Q(sum(values_25), 2)
        risk_25 += weight * sum((y - mean)**2 for y in values_25) / 2
        mean_25 += weight * mean

    assert mass == 1 - Q(1, 4**size)
    assert mean_33 == 3 * (1 - Q(1, 2**size))
    assert second_33 == 6 * size and risk_33 == 3 * size
    assert mean_25 == mean_33 + mass / 2
    assert risk_25 == mass / 4
```

## 2. Aleatorización en el empate binario

Se conserva el esquema de U01. \(\mathcal G_n\) representa la información de partida y \(U\) la aleatoriedad interna autorizada disponible al corte. Se escribe \(\widetilde{\mathcal G}_n=\mathcal G_n\vee\sigma(U)\), levantando \(\mathcal G_n\) al espacio producto si se incorpora una semilla externa independiente. La decisión \(D\in\{0,1\}\) es \(\widetilde{\mathcal G}_n\)-medible. Con \(J\) el indicador de excedencia, los costos de las acciones fijas son \(Z_0=C_{\mathrm{FN}}J\) y \(Z_1=C_{\mathrm{FP}}(1-J)\). Se supone que el sorteo interviene en la decisión y que estas dos variables especifican las pérdidas realizadas de las acciones. Sean \(r_i=\mathbb E[Z_i\mid\mathcal G_n]\), \(q=\mathbb E[D\mid\mathcal G_n]\) y \(T=\{r_0=r_1<\infty\}\).

Una **condición suficiente** es que \(U\) sea condicionalmente independiente de \((J,C_{\mathrm{FP}},C_{\mathrm{FN}})\) dada \(\mathcal G_n\). El diseño en producto de U01, con una semilla independiente de la información y de los datos que determinan el objetivo y los costos, proporciona esta condición. Si los costos son \(\mathcal G_n\)-medibles, basta independencia condicional respecto de \(J\). Para costos futuros aleatorios importa la relación con los productos que forman \(Z_0\) y \(Z_1\). Independencia por separado de sus componentes puede ser insuficiente para factorizar esos productos. La condición más débil \(\mathbb E[Z_i\mid\widetilde{\mathcal G}_n]=r_i\) para \(i=0,1\), en la región que interesa, también basta. Por extracción de los indicadores de decisión y torre,
\[
\mathbb E[(1-D)Z_0+DZ_1\mid\mathcal G_n]=(1-q)r_0+qr_1
\]
donde se cumple esa condición y los riesgos son finitos. En \(T\) la mezcla conserva el mínimo. Para realizar cualquier probabilidad \(q\) elegida al corte, puede usarse \(D=\mathbf1_{\{U\le q\}}\) con una semilla uniforme independiente del proceso y de los costos. [U01, §03, «Semillas autorizadas»](../U01/INVESTIGACION_C2_U01.md)

Para una **regla dada**, en \(T\) la condición necesaria y suficiente para conservar el mínimo es
\[
\mathbb E[DZ_1\mid\mathcal G_n]=\mathbb E[DZ_0\mid\mathcal G_n].
\]
En efecto, el riesgo de la mezcla es \(r_0+\mathbb E[DZ_1\mid\mathcal G_n]-\mathbb E[DZ_0\mid\mathcal G_n]\) allí, y las dos últimas cantidades son finitas por \(0\le D\le1\). La igualdad exige que se cancele el efecto neto de la dependencia. También se cumple si la media condicionada de \(Z_1-Z_0\) dada \(\widetilde{\mathcal G}_n\) es cero en \(T\), aun si las dos medias por separado cambian al ampliar la información. En este enunciado se representa la media de la diferencia por la diferencia de las dos esperanzas de costos no negativos, finitas casi seguramente en \(T\). Si se permite cualquier selector binario de \(\widetilde{\mathcal G}_n\), esa condición sobre la diferencia es necesaria para que todos conserven el empate. En caso contrario, el selector del signo positivo o el del signo negativo produce una diferencia de riesgo en un conjunto de probabilidad positiva en \(T\).

Para comprobar que la independencia conjunta es suficiente y puede relajarse, sean \(U,J\) bits equiprobables independientes con \(\mathcal G_n\) trivial y costos \(C_{\mathrm{FP}}=C_{\mathrm{FN}}=1+U\). Dado \(U\), ambos riesgos son \((1+U)/2\) y cambian con \(U\). Elegir \(D=U\) conserva el valor \(3/4\) de ambos riesgos fijos, aunque \(U\) está asociado a los costos. Este cálculo ilustra la cancelación común; su admisibilidad requiere que \(U\) esté disponible y permitido al corte. En cambio, con \(J\) equiprobable y costos unitarios, el empate inicial es \(1/2\) y elegir \(D=J\) da costo cero. Esa supuesta semilla revela el resultado futuro y sería una ampliación oracular según U01. La coincidencia de probabilidades marginales de alerta, por sí sola, no asegura la coincidencia de riesgos.

## 3. Restricciones conjuntas y selección medible

Para una pérdida separable por horizonte, sean \(w_j\ge0\) finitos y \(\mathcal G_n\)-medibles, \(A_j\) los espacios de acciones marginales y \(A_{\mathrm{cj}}\subseteq\prod_j A_j\) el conjunto de acciones conjuntas admisibles. Se mantienen las hipótesis de U03-05 sobre mínimos marginales finitos en los horizontes activos. Sea \(M_j(\omega)\) el conjunto de óptimos marginales cuando \(w_j(\omega)>0\), y todo \(A_j\) cuando ese peso es cero. La cota inferior del riesgo condicionado sobre el conjunto restringido es la suma ponderada de los mínimos marginales en horizontes activos. Para cada \(\omega\), un vector factible realiza esa cota si y solo si pertenece a
\[
M_{\mathrm{cj}}(\omega)=A_{\mathrm{cj}}\cap\prod_j M_j(\omega).
\]
La equivalencia sigue porque, al restar los mínimos finitos, cada diferencia ponderada en los horizontes activos es no negativa y una suma finita de términos no negativos vale cero exactamente cuando todos son cero.

Que \(M_{\mathrm{cj}}(\omega)\) sea no vacío casi seguramente prueba que la cota es alcanzable punto a punto. Para obtener una **regla admisible** que la alcance se necesita además una selección \(\mathcal G_n\)-medible de \(M_{\mathrm{cj}}\) casi seguramente, conforme a U03-01. Con acciones conjuntas finitas o numerables y ordenadas por una enumeración fija, puede elegirse la primera candidata que pertenezca a \(M_{\mathrm{cj}}\), si los valores óptimos marginales son medibles, por ejemplo mediante las selecciones ya construidas. En efecto, para cada candidata fija se comprueban las igualdades con los mínimos de los horizontes de peso positivo mediante eventos \(\mathcal G_n\)-medibles. Restar la unión de los eventos de las candidatas previas produce los eventos medibles de selección. Este argumento no requiere una selección arbitraria en un conjunto no numerable.

Si la intersección queda vacía, la cota marginal no se alcanza en ese estado. El problema restringido entonces requiere estudiar separadamente la existencia de un minimizador y de una regla medible que lo elija. En CE31, la intersección es vacía porque el único óptimo marginal conjunto es \((0,2)\) y la restricción exige \(a_1=a_2\). El cálculo directo da la regla constante \((1,1)\), que ya es medible. [U03-01 y U03-05, incluido CE31](INVESTIGACION_C2_U03.md)
