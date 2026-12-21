# §4.3.5. Construcción del producto horario y admisibilidad de observaciones — revisión editorial

21 de diciembre de 2026. Versión abreviada aprobada para continuar la revisión por el investigador. Se preserva intacta la [propuesta original](PROPUESTA_REDACCION_4_3_5.md). Validación independiente diferida; incorporación y compilación del manuscrito pendientes. No establece exclusiones nuevas.

## Texto

Las series horarias se construyeron a partir del producto intermedio descrito en la Sección 4.3.2, mediante la agregación de las observaciones correspondientes a intervalos de una hora en tiempo UTC. Cada intervalo comprende hasta doce posiciones de la retícula de cinco minutos. La media horaria de cada variable se calculó a partir de los valores numéricos finitos disponibles, utilizando un denominador independiente para cada variable.

Sea \(O_{s,t,j}\) el conjunto de posiciones observadas con valor finito de la variable \(j\) en la estación \(s\) y el intervalo \([t-\Delta t,t)\), con \(\Delta t=1\,\mathrm{h}\), marca de cierre \(t\), y \(n_{s,t,j}=|O_{s,t,j}|\). La marca almacenada \(\texttt{hora\_utc}\) identifica el inicio del intervalo, \(t-\Delta t\). Se define, para \(n_{s,t,j}>0\),

\[
\bar c_{s,t,j}=\frac{1}{n_{s,t,j}}\sum_{i\in O_{s,t,j}}v_{i,j},
\qquad \omega^{(m)}_{s,t,j}=\mathbf{1}\{n_{s,t,j}\ge m\}.
\]

El indicador \(\omega^{(m)}\) se define incluso cuando no hay lecturas; la media con soporte mínimo \(m\) permanece ausente si el indicador vale cero. En adelante \(c_{s,t}\) designa la serie horaria de PM₂,₅ con \(m=6\). Etiqueta LaTeX prevista: \(\texttt{eq:media\_horaria\_cobertura\_fiuna}\).

El producto conserva el número de observaciones utilizadas, su distribución temporal dentro de cada intervalo y los indicadores de calidad y procedencia derivados de las etapas anteriores. No se interpolaron las observaciones ausentes ni se aplicaron correcciones instrumentales adicionales. La asignación temporal corresponde a las marcas de observación reconstruidas y no al instante de recepción de los registros, cuya información no se encuentra disponible.

Para determinar el número mínimo de observaciones necesario para representar cada intervalo horario, se evaluó la sensibilidad de las concentraciones medias de PM₂,₅ a las ausencias. Sobre las horas con doce observaciones se reprodujeron los patrones de ausencia identificados en los registros de cada estación, tomando como referencia la media horaria completa del propio instrumento.

\[
e_{s,t}(\mathcal M)=\frac{1}{|\mathcal M|}\sum_{i\in\mathcal M}v_i-\frac{1}{12}\sum_{i=1}^{12}v_i,
\]

donde \(\mathcal M\) es el conjunto no vacío de posiciones conservadas por la máscara. Etiqueta LaTeX prevista: \(\texttt{eq:error\_submuestreo\_horario\_fiuna}\).

Las horas se clasificaron según su variabilidad interna mediante el máximo cambio absoluto entre observaciones consecutivas. Se evaluaron diferentes requisitos de cobertura, considerando tanto el número de observaciones disponibles como su distribución temporal dentro de la hora. El análisis de las concentraciones se restringió al período de desarrollo, mientras que los metadatos posteriores permitieron identificar los patrones de ausencia estudiados.

A partir de esta evaluación se adoptó un mínimo de seis observaciones por hora, sin imponer una extensión temporal mínima entre la primera y la última lectura. Las alternativas de nueve y doce observaciones se conservaron para análisis de sensibilidad. Este criterio establece el soporte requerido para el cálculo de la media y no garantiza por sí mismo la validez física de la concentración estimada.

El período principal de estudio comprende desde abril de 2019 hasta diciembre de 2020, respetando el inicio efectivo de los registros de cada estación. Los indicadores de estabilidad instrumental se conservaron para evaluar la admisibilidad de las observaciones en las distintas configuraciones experimentales. Los registros de 2021 se reservaron para posibles análisis complementarios de estabilidad y generalización, considerando las alteraciones documentadas en la Sección 4.3.3.

## Decisiones editoriales

- Conservar las dos ecuaciones originales, con precisión del dominio de la media y de la marca temporal.
- Suprimir la tabla de inventario de campos; su detalle queda en el expediente.
- Reservar cifras y figuras para Resultados.
- Mantener la regla de seis lecturas como aceptación preliminar; la admisibilidad física y la disponibilidad al emitir siguen pendientes.
- Conservar las referencias internas y verificar sus etiquetas al incorporar la sección.
- No modificar la propuesta original ni el manuscrito.
