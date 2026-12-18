# Consolidación científica y editorial de §4.1

18 de diciembre de 2026. Aceptación del investigador del dictamen independiente, de las ocho secciones y 38 unidades internas de desarrollo del capítulo 4 y de las formulaciones definitivas para esta incorporación de H1–H3. La estructura interna queda como guía de redacción. §4.1 se presenta como sección continua con las hipótesis enumeradas.

## Alcance efectivo del dictamen independiente

El dictamen examina expresamente, en su §1, los párrafos «Hipótesis por contrastar» de CONSOLIDACION_FINAL_BRECHAS.md y la estructura de PROPUESTA_ESTRUCTURA_CAPITULO_4.md. Las versiones examinadas son las ampliadas de los expedientes previos, no las tres hipótesis breves aprobadas en el turno actual. La revisión se conserva íntegra con su alcance original.

El investigador resuelve las precisiones del dictamen mediante los nuevos enunciados. Se incorpora el objetivo de caracterización atmosférica como componente científico explícito, se adopta la estación-hora como unidad primaria de evaluación para cada horizonte, y se distingue la concentración horaria de PM₂,₅ de las variables auxiliares y fracciones consideradas en caracterización. H1 mantiene la asociación física y el examen de mezcla vertical según evidencia disponible. H2 explicita información al momento de emisión y dependencia respecto de horizonte y condiciones atmosféricas. H3 exige estimación de concentraciones en episodios diferentes de los utilizados para el ajuste y se refiere expresamente a reconstrucciones. La evaluación predictiva se realiza con observaciones reservadas, y comprende la población evaluable y las fases de episodios. La estratificación física se aplica cuando los datos permiten caracterizar las condiciones.

El esquema metodológico muestra los tres ejes y el servicio compartido de WRF–CHIMERE a la caracterización física y a la integración. Reproduce un diseño conceptual, sin atribuir ejecución a la futura corrección supervisada ni comprometer simulaciones nuevas. El eje predictivo conserva la concentración horaria como objetivo principal.

## Redacción incorporada

~~~latex
\chapter{Metodología}

\section{Diseño de la investigación}
\label{sec:diseno_investigacion}

La investigación tiene por objeto caracterizar la contaminación atmosférica en Paraguay y desarrollar y evaluar métodos de predicción horaria de las concentraciones superficiales de material particulado fino mediante aprendizaje automático. Se adopta un diseño empírico basado en el análisis de observaciones, simulaciones atmosféricas y experimentos computacionales. El ámbito geográfico comprende el área metropolitana de Asunción y otros emplazamientos paraguayos para los cuales se dispone de información pertinente.

El estudio se organiza en tres ejes complementarios (Figura~\ref{fig:diseno_investigacion}). El primero aborda la caracterización de la variabilidad temporal y espacial de las concentraciones observadas, la consistencia de los registros y su relación con los procesos atmosféricos. El segundo comprende el desarrollo y la evaluación de modelos de predicción horaria mediante aprendizaje automático. El tercero estudia la integración de estos métodos con las simulaciones WRF--CHIMERE, utilizadas también en la caracterización física de los episodios de contaminación.

Las observaciones de las redes FIUNA y MADES constituyen la base del análisis superficial. Sus características instrumentales, cobertura y distribución espacial permiten estudiar las poblaciones correspondientes a cada red. Para la caracterización se consideran las fracciones de material particulado y las demás variables pertinentes para interpretar su evolución. La variable objetivo principal de los experimentos predictivos es la concentración media horaria de \(\mathrm{PM}_{2{,}5}\), expresada en \(\mu\mathrm{g}\,\mathrm{m}^{-3}\). La estación-hora constituye la unidad primaria de evaluación predictiva para cada horizonte de pronóstico. Las celdas de simulación, los conjuntos de estaciones y los episodios proporcionan unidades adicionales de análisis físico y espacial.

\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.98\textwidth]{figuras/fig_04_diseno_investigacion.pdf}
  \caption{Articulación de los tres ejes de investigación. Las simulaciones WRF--CHIMERE contribuyen a la caracterización física y proporcionan información para la integración con aprendizaje automático. La capacidad de pronóstico se evalúa según la disponibilidad temporal de los predictores. Elaboración propia.}
  \label{fig:diseno_investigacion}
\end{figure}

\begin{samepage}
De acuerdo con los problemas planteados en el estado del arte, se formulan las siguientes hipótesis de trabajo.

\begin{enumerate}
  \item[\textbf{H1.}] La evolución temporal y espacial de las concentraciones superficiales durante los episodios de contaminación estudiados presenta patrones asociados a las condiciones de transporte regional, acumulación local, mezcla y remoción atmosférica.
  \item[\textbf{H2.}] La incorporación de información meteorológica y de indicadores de incendios y transporte atmosférico disponibles al momento de emisión aporta información predictiva adicional respecto de la historia de las concentraciones de \(\mathrm{PM}_{2{,}5}\), con una contribución que depende del horizonte de predicción y de las condiciones atmosféricas.
  \item[\textbf{H3.}] Las reconstrucciones atmosféricas contienen información física y temporal aprovechable mediante aprendizaje automático para mejorar la estimación de las concentraciones superficiales en episodios distintos de aquellos utilizados para el ajuste de los modelos.
\end{enumerate}
\end{samepage}

La caracterización física de los episodios permite examinar las relaciones planteadas en H1. El estudio de los mecanismos de mezcla vertical se adecua a la evidencia disponible sobre la estructura atmosférica y la distribución del aerosol. Los experimentos predictivos se evalúan sobre observaciones reservadas para ese propósito, mediante comparaciones para distintos horizontes de pronóstico. Se examina el desempeño tanto sobre el conjunto de casos evaluables como durante el inicio, permanencia y disipación de episodios, y se analizan las diferencias según las condiciones atmosféricas cuando la caracterización física lo permite.

Las reconstrucciones atmosféricas retrospectivas permiten caracterizar la evolución de los episodios, evaluar su correspondencia con las observaciones y estudiar métodos de estimación y corrección estadística de las concentraciones simuladas. Su utilización en experimentos de pronóstico exige establecer la disponibilidad de los insumos al momento de emisión. El alcance de las conclusiones se determina a partir de los receptores, períodos y condiciones atmosféricas examinados. Los procedimientos empleados se documentan mediante registros de procedencia, versiones de datos, configuraciones de simulación y experimentos computacionales, de forma que los resultados puedan reproducirse y vincularse con las condiciones en las que fueron obtenidos.
~~~

## Figura 4.1

PDF vectorial en la memoria: `figuras/fig_04_diseno_investigacion.pdf`. Generador: `scripts/generar_fig_04_diseno_investigacion.py` (Python y Matplotlib; opción --output para generar una copia en un destino nuevo). La reproducción produjo el mismo PDF byte a byte. El archivo no contiene imágenes rasterizadas, comprobado mediante pdfimages -list. Inspeccionado en color y en el contexto de la página impresa. SHA-256: 1d3fde42e3555d17558d7abc93ffd192d001a1b46df0aff91b3ef2245799b61f.

## Preservación de los expedientes

| Archivo original | SHA-256 |
|---|---|
| DICTAMEN_4_1_Y_HIPOTESIS.md | 9143708e1ab946c7327d6418229c7e1d6a8b477dc2d47e4a890ffcca7df347e3 |
| PROPUESTA_ESTRUCTURA_CAPITULO_4.md | 5d8aa9a6be50875ed5dd9488f3f05912232502da00f831d260a9c649b4349168 |

Los expedientes se copian íntegros desde el directorio permanente de investigación al worktree de main. La rama infraestructura-colab conserva su HEAD.

## Verificación de compilación

XeLaTeX + Biber en copia aislada mediante latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex. La memoria pasa de 200 a 202 páginas. Se conservan las 129 referencias y sus números, con archivo main.bbl idéntico al de la compilación anterior. El pase final conserva los 5 avisos Overfull, 69 Underfull y el aviso preexistente de xdvipdfmx. Sin referencias indefinidas ni nuevas advertencias relevantes. Inspección visual de PDF 185–187 (páginas impresas 184–186). La figura permite mantener juntas H1–H3 en la p. impresa 185. La página final dispone de espacio para el futuro desarrollo de §4.2.

PDF final SHA-256 99c772490c670194a7fd6e52fbe7a34813caf8fd42800bf1f76a75200274880c. PDF anotado personal SHA-256 b17ef7143e600cba17eaa6b14a035a560b3c7cdb7bb4b0696fc769e36aac5fae. Sin experimentos nuevos ni revisión de otras secciones. Queda pendiente la revisión del investigador de §4.1 antes de iniciar §4.2. Sincronización con cluster pendiente.
