# C2-U01 — Adenda de rectificaciones científicas

El investigador acepta provisionalmente los cinco desarrollos de U01, sujetos a estas precisiones. La adenda complementa el informe original. [Investigación de U01](INVESTIGACION_C2_U01.md)

## CE14. Una instantánea binaria puede perder información

Sea \(\Omega=\{\omega_0,\omega_2\}\), con \(\mathscr F=\mathcal P(\Omega)\) y probabilidad \(1/2\) para cada realización. En ambas, \(D=7\), y \(A(\omega_0)=0\), \(A(\omega_2)=2\). Escribimos \(M(u)=\mathbf1_{\{A\le u\}}\) y \(V(u)=(M(u),M(u)D)\).

| Realización | \(V(1)\) | \(V(2)\) | \(W(1)\) | \(W(2)\) |
|---|---|---|---|---|
| \(\omega_0\) | \((1,7)\) | \((1,7)\) | \((0,7)\) | \((0,7)\) |
| \(\omega_2\) | \((0,0)\) | \((1,7)\) | \(\bot\) | \((2,7)\) |

Así, \(\sigma(V(1))=\mathcal P(\Omega)\) y \(\sigma(V(2))=\{\varnothing,\Omega\}\). En particular, \(\{\omega_0\}\) es observable en la primera instantánea y no en la segunda. Tampoco puede recuperarse casi seguramente de \(V(2)\), pues ambas realizaciones tienen probabilidad positiva. La pérdida se debe a omitir la marca de llegada en una instantánea, incluso con un solo dato, sin revisiones (CE03) ni ventanas deslizantes (CE04). La historia acumulada de los mensajes binarios sí genera una filtración. En la representación \(W\), ambos cortes distinguen las dos realizaciones y la primera vista se recupera truncando la segunda al tiempo 1.

## Marcas observables y selección por hora de recepción

Para interpretar \(W_i(u)\) como información operativa, \(A_i\) debe quedar registrado y ser efectivamente observable en ese corte cuando el dato ya llegó. Una marca reconstruida con posterioridad puede servir como evidencia para un ensayo retrospectivo, con procedencia y justificación de equivalencia documentadas. Su reconstrucción no acredita por sí sola que la marca se conocía al emitir. Si se conservaron los mensajes binarios sucesivos, se puede trabajar con su historial acumulado sin introducir una marca exacta que no fue observada.

La regla que elige por último tiempo de recepción requiere que exista un máximo entre las recepciones elegibles o que se defina una alternativa medible para su ausencia, además de resolver empates. En \(A_i=1-1/i\), \(i\ge2\), todos los candidatos han llegado al corte 1 y las marcas tienen supremo 1, que ninguna alcanza. Para cada \(i\), \(A_{i+1}>A_i\). La regla literal «última recepción» queda indefinida. Una política que selecciona sobre un conjunto finito de versiones declarado con antelación permite definir un máximo cuando ese conjunto contiene recepciones elegibles.

## Normalización y alcance de los contraejemplos

Un estadístico calculado sobre el archivo final puede depender de datos posteriores. La medibilidad de la salida se comprueba para el caso concreto, porque una dependencia del procedimiento puede desaparecer en la salida, como ocurre en CE06. La admisibilidad de la ejecución se comprueba por separado mediante la procedencia y los cortes de sus insumos.

Si dos historias tienen la misma vista y producen salidas distintas, ninguna función de la vista representa la salida en **ambas** historias. Para refutar una representación **casi segura** en ese modelo, ambas realizaciones deben tener probabilidad positiva. En CE10 se puede asignar \(1/2\) a cada continuación: la vista al corte es \((1,3)\) en las dos, y el primer valor centrado con la media final es \(-2/3\) o \(-2\). Cualquier función de la vista falla con probabilidad al menos \(1/2\). CE14 ya fija su ley. CE03, CE08, CE09 y CE11 conservan su función ilustrativa punto a punto en el registro.

## Interpretación del régimen retrospectivo

Si la información retrospectiva incluye el objetivo \(Y\) o permite recuperarlo trivialmente, la regla que devuelve \(Y\) es admisible para ese conjunto de información. Su acierto corresponde a una referencia oracular o a una reconstrucción y no demuestra capacidad de anticipación. Un estudio condicionado a campos retrospectivos conserva su validez para el objetivo que declara. Debe identificar si esos campos aportan covariables o revelan directamente el objetivo, y qué interpretación admite cada caso.

**Consecuencia para el cierre de U01.** La prueba de filtración corresponde al historial retenido o a una representación que permite reconstruirlo. La selección exige una política definida incluso cuando no se alcanza el supremo. La evaluación retrospectiva debe declarar la información adicional y la procedencia efectiva del cálculo.
