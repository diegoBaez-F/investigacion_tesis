# Informe final de consolidación de C3

**Generalización y modelos estadísticos de referencia · 5 de diciembre de 2026**

Se resolvieron los nueve hallazgos y las tres precisiones adicionales. La composición conserva U1–U4 y queda disponible para la decisión de incorporación. La investigación original de Codex y las contribuciones de Antigravity, ChatGPT y DeepSeek se consultaron en modo de solo lectura. Se conservan por separado los dictámenes, matrices, controles y notas que permiten reconstruir qué examinó cada agente.

## Entregables

- [Consolidación científica](CONSOLIDACION_CIENTIFICA_C3.md), con la genealogía de los aportes, las reconstrucciones rectificadas y las ampliaciones que quedan en el expediente.
- [Matriz de resolución](RESOLUCION_HALLAZGOS_C3.tsv), con doce entradas, sus fuentes, verificaciones, decisiones y anclajes de texto.
- [Composición LaTeX](COMPOSICION_C3_FINAL.tex), [entrada bibliográfica](REFERENCIAS_C3_FINAL.bib) y [prueba de composición](PRUEBA_COMPOSICION_C3_FINAL.pdf).
- [Huellas de integridad](SHA256SUMS_C3_FINAL.txt), incluidas las de los dos PDF de figuras y los scripts originales. [Figuras originales](../figuras/fig_c3_riesgo_dependencia.pdf) · [Observación de caja](../figuras/fig_c3_caja_observacion.pdf) · [Generador](../scripts/generar_figuras_c3.py)

## Decisiones y localización

| Hallazgo | Resolución en la composición o el expediente |
|---|---|
| F-01 · Comparabilidad | Párrafo anterior a (2.178). Riesgo condicionado a orígenes de emisión y verificación comunes frente al desempeño de una política en todos los orígenes. La selección puede invertir la clasificación y el efecto de la ausencia del objetivo carece de signo universal. |
| F-02 · Deposición | Pasaje anterior a (2.179). Par de coeficientes explícitos para \(D_f=v_d C_m\). El término de deposición entra una sola vez. |
| F-03 · Subespacio afín | Párrafo posterior a (2.174). Esperanza en el espacio cerrado de funciones de \(L^2(P_X)\), incluso con regresores redundantes. |
| F-04 · Wilks | Pasaje posterior a (2.177). Wilks se cita por el empleo de referencias. La agrupación por fase y la elección del funcional se remiten al desarrollo propio y a C2. |
| F-05 · Optimismo | Expediente, §2. Derivación para respuesta binaria y pérdida afín en el objetivo. La pérdida logarítmica y la devianza usan el logit y difieren por el factor de escala correspondiente. |
| F-06 · Aleatoriedad | Ec. (2.172) y párrafo posterior. Riesgo del artefacto condicionado a datos y aleatoriedad frente al riesgo que integra el procedimiento dado solo los datos. |
| F-07 · Figura de riesgos | Pie de la Figura 2.22. Se aclaran los distintos diseños de evaluación del mínimo marginal y de la continuación. El PDF original de la figura conserva su huella. |
| F-08 · Ridge | Párrafo de ridge posterior a (2.174). Una frase conecta con posible redundancia de predictores. |
| F-09 · OLS | Expediente, §2. Se retira la tasa \(O(N^{-1})\) como afirmación establecida. Permanece el contraejemplo exacto de muestra finita. |
| P-01 · Regla congelada | Expediente, §2. Prueba por convergencia simultánea de momentos finitos. Se corrige la atribución automática de ergodicidad. |
| P-02 · Agregación temporal | Expediente, §5. Se registran las hipótesis, el control ARMA y la distinción entre los residuos OLS y con coeficiente prescrito. |
| P-03 · Error de observación | Último desarrollo de U4. Se enuncian las tres covarianzas nulas suficientes para obtener \(-a\operatorname{Var}(\nu_k)\). |

## Compilación y continuidad

La prueba completa se hizo en una copia temporal del manuscrito aprobado y se comparó con una compilación separada de la referencia, ambas con XeLaTeX y Biber 2.17 mediante latexmk. El PDF completo resultó de **135 páginas**. C3 conserva provisionalmente el número **2.4.2**, en pp. impresas **121–127 / PDF 122–128**, con ecuaciones **(2.172)–(2.180)**. La Figura **2.22** está en p. impresa 124 / PDF 125 y la Figura **2.23**, en p. impresa 127 / PDF 128. Hastie, Tibshirani y Friedman conserva la única alta bibliográfica, clave hastie2009c3 y número [31].

El control de continuidad verificó las **180 ecuaciones y 23 figuras** del capítulo 2. Las 192 etiquetas previas conservan número y página. El texto y la rasterización de las pp. PDF 5–121 coinciden con el PDF aprobado. También coincide el fragmento de C2 de la p. PDF 122, incluido el cotejo de píxeles de su área de texto. Se probaron las 31 entradas bibliográficas y las referencias cruzadas. El último log de XeLaTeX carece de referencias indefinidas y desbordamientos. La compilación base y la de C3 muestran los mismos tres avisos preexistentes, dos de Perl en Biber/Config.pm (líneas 228 y 307) y uno de xdvipdfmx por el destino @page.1 repetido. C3 no introduce avisos de compilación adicionales.

Las dos figuras se incorporaron desde los PDF del commit original de C3. Los archivos originales, sus parámetros y el generador conservan la identidad comprobada con el manifiesto de la primera entrega. Se revisaron todas las páginas de la nueva composición. El comienzo de C3 comparte página con el cierre de C2. Se condensaron la apertura y el cierre de C3 y se permitió colocar la segunda figura en cabeza de página para evitar una página final con pocas líneas. Se mantuvieron intactos el argumento científico, la numeración de ecuaciones y la secuencia hacia C4–C6. En la prueba, la Figura 2.23 abre la p. 127 y queda entre las dos partes del párrafo que comienza al pie de la p. 126. La colocación final de los flotantes se resolverá al fijar la jerarquía y la plantilla editorial.

La prueba PDF contiene solo las páginas que ocupa C3, con su numeración impresa y el final de C2 en la página compartida. Los destinos de índice externos al extracto se descartan al preparar este PDF de revisión. La resolución de citas y enlaces se comprobó en la compilación completa.

Para reproducir la prueba completa, exportar 4dcdb49e62e07000a778075a681510b00cc96296 a un directorio temporal, incorporar el fragmento inmediatamente después de la inclusión de C2 en el capítulo 2, copiar ambos PDF originales a figuras/ y agregar la entrada de REFERENCIAS_C3_FINAL.bib a la bibliografía de esa copia. Compilar con latexmk -xelatex. Desde este directorio, sha256sum -c SHA256SUMS_C3_FINAL.txt verifica tanto la entrega como los insumos de figuras y scripts que conserva el directorio superior. Los controles independientes V0–V6 están enlazados en la consolidación. El cierre se apoyó en sus resultados y en comprobaciones focalizadas de fracciones, ortogonalidades, escalas y autocovarianzas.

## Estado

La tesis y su PDF aprobado permanecen en el estado de **4dcdb49e62e07000a778075a681510b00cc96296**. El repositorio de investigación conserva **ba07935300dba0bbc44c2406e29b94d1e0039c3a**, con el nuevo expediente en el árbol de trabajo. Se preservaron los archivos rastreados y la configuración de ambos repositorios. La incorporación queda pendiente de la decisión del investigador. El desarrollo de cobertura, abstenciones, respaldo, objetivos faltantes e inferencia para comparación permanece en C7.
