# Consolidación e incorporación de la síntesis del estado del arte

18 de diciembre de 2026. Aceptación preliminar del investigador de los tres ejes y de la redacción revisada de §3.5. Base de memoria 0c056455b0bbbd415f8de9e48c98229bac565658 e investigación c4ef7d3a4793c1e507aa72c84ad115f4fe583a9d.

Se aprueba el título «Síntesis del estado del arte». El Eje I conserva el valor científico autónomo de B02 y B03. El Eje II mantiene la concentración horaria como objetivo principal y B05 como dimensión de evaluación de transiciones. B01 queda como comparación experimental del valor incremental de fuentes de información. El Eje III aprovecha las simulaciones existentes mediante B06, con alcance diferenciado para reconstrucción retrospectiva, corrección estadística y pronóstico genuino. No se compromete una campaña nueva. B04 queda como contraste espacial complementario.

Se incorpora la redacción aprobada con tres precisiones interpretadas a partir de la discusión: Recalde y Rincón (2024) se identifica como comunicación científica en formato de póster, sin atribuirle métricas o validación cuantitativa no comprobadas. Dong et al. se sitúa en Alaska y se precisa que su variable objetivo es la concentración media diaria, estimada con salidas horarias del modelo. La cuestión geográfica se delimita a los receptores del área metropolitana de Asunción y otros emplazamientos paraguayos estudiados.

## Referencias nuevas y alcance

| Clave | Ubicación principal | Evidencia |
|---|---|---|
| recalde2024eaposter | §3.2, §3.5 | R01-01, comunicación CTBTO de 2024, [registro institucional](https://repositorio.conacyt.gov.py/handle/20.500.14066/4437). Alcance documental parcial. |
| liou2020eatransiciones | §3.3, §3.5 | R02-02, manuscrito aceptado, §III, figuras 5–6 y tabla 1. [DOI](https://doi.org/10.1109/ACCESS.2019.2963341). |
| perezcarrasquilla2023eaprediccion | §3.4, §3.5 | R02-01, §§2–4, figs. 6–8. [DOI](https://doi.org/10.5194/ascmo-9-121-2023). |
| dong2026eahrrrsmoke | §3.4, §3.5 | R03-02, manuscrito aceptado NOAA, PDF 4–5, 8–14, tablas 2–3, figs. 4–6. [DOI](https://doi.org/10.1021/acsestair.5c00409). |

Reservadas para Metodología: Yang, Duan y Wang (2023), [DOI](https://doi.org/10.5194/gmd-16-3827-2023), R02-03, sensibilidad meteorológica de acumulación y disipación en experimento de simulación de sistemas de observación. Pappa y Kioutsioukis (2021), [DOI](https://doi.org/10.3390/atmos12070881), R03-03, ensamble de análogos y LSTM posprocesando CAMS con prueba anual. También se conserva la referencia metodológica de Loughe et al. para verificación por eventos en R02.

## Texto incorporado de §3.5

~~~latex
\section{Síntesis del estado del arte}
\label{sec:ea_sintesis_brechas}

Las investigaciones realizadas en Paraguay han documentado la variabilidad espacial y temporal de las concentraciones de material particulado, así como episodios de contaminación que afectan simultáneamente a distintos emplazamientos \cite{recalde2021eamono,recalde2026eadatos,prox2022eaasuncion}. Los estudios de transporte atmosférico hacia Asunción aportan evidencia de la influencia potencial de fuentes regionales \cite{crino2014eacl,lopezrojas2021eaaod}. Sin embargo, la relación entre estos aportes, las condiciones locales de dispersión y la evolución horaria de las concentraciones superficiales permanece insuficientemente caracterizada en los receptores del área metropolitana de Asunción y otros emplazamientos paraguayos estudiados. Su comprensión requiere examinar conjuntamente los procesos atmosféricos y las características de las observaciones, particularmente la consistencia temporal, la respuesta instrumental y la representatividad espacial de los registros.

En el ámbito predictivo, Carlés et al. desarrollaron modelos de aprendizaje automático para pronosticar el índice de calidad del aire asociado al \(\mathrm{PM}_{2{,}5}\) en Asunción. Sus investigaciones evaluaron diferentes configuraciones de predictores e incorporaron información meteorológica en pronósticos de hasta 24 horas \cite{carles2023eaclei,carles2024eaamaru}. Estos trabajos constituyen un antecedente nacional directo para el desarrollo de modelos predictivos. La predicción de concentraciones horarias de \(\mathrm{PM}_{2{,}5}\) plantea una cuestión diferente, cuyo desempeño depende tanto de la información disponible como de la dinámica de los procesos atmosféricos. Estudios internacionales han mostrado la utilidad de incorporar información sobre incendios y transporte regional \cite{perezcarrasquilla2023eaprediccion}, así como las dificultades de los modelos para responder oportunamente a cambios bruscos de concentración \cite{liou2020eatransiciones}. En los receptores paraguayos estudiados permanece abierta la determinación de la capacidad predictiva alcanzable, del valor adicional de la información atmosférica y de su contribución a la anticipación del inicio, permanencia y disipación de episodios de contaminación.

La implementación de modelos de transporte químico constituye otra línea de investigación desarrollada en Paraguay. Recalde Acosta estudió la aplicación de la cadena WRF--SMOKE--CMAQ en Asunción \cite{recaldeacosta2021eacmaq}. En una comunicación científica en formato de póster, Recalde y Rincón presentaron en 2024 trabajos de modelización de la dispersión de material particulado en la ciudad \cite{recalde2024eaposter}. En el ámbito internacional, se ha demostrado que el aprendizaje automático puede mejorar la concordancia de las concentraciones pronosticadas por estos modelos con las observaciones superficiales \cite{bertrand2023eacams}. Dong et al. mostraron además que la información del humo integrado en columna, junto con la simulada en superficie, contribuye a corregir pronósticos de concentraciones medias diarias de \(\mathrm{PM}_{2{,}5}\) durante episodios de incendios en Alaska \cite{dong2026eahrrrsmoke}. Estos antecedentes motivan el estudio de la información física y temporal contenida en las simulaciones WRF--CHIMERE disponibles para los episodios estudiados en Paraguay, particularmente cuando existen discrepancias entre las concentraciones simuladas y observadas. Su integración con métodos de aprendizaje automático permitirá investigar la capacidad de mejorar las estimaciones superficiales y la estabilidad de las relaciones aprendidas en diferentes episodios. El aprovechamiento predictivo de estas relaciones dependerá de la disponibilidad temporal de los campos atmosféricos empleados.
~~~

## Preservación

Los expedientes existentes de Codex, OpenCode y Antigravity y las rondas R01–R03 se copian íntegramente al worktree de main. Se recuperan ANALISIS_CRITICO_BRECHAS.md y TERCERA_RONDA_BRECHAS.md desde Descargas. La primera PROPUESTA_BRECHAS_CANDIDATAS.md no se ha localizado en disco tras la pérdida del directorio temporal en diciembre. Su contenido queda registrado en la conversación y resumido en las rondas posteriores; su huella histórica conocida es 908179120e851cc7cd75557ee05d6f48152ea4633185041e820a385f03567f39. No se fabrica una copia identificada como original. La rama infraestructura-colab conserva su contenido y HEAD.

| Expediente original | SHA-256 |
|---|---|
| ANALISIS_CRITICO_BRECHAS.md | 8f527652f79d6f0aebed8fd33f18dd3f429264290208cb1670588eb233e03748 |
| CONSOLIDACION_FINAL_BRECHAS.md | 20b654f449f6b608efa134097f8a17edfa7b55f348d878eeb389ebffdae5f6aa |
| CUARTA_RONDA_CONEXION_IA.md | 1786ab0411953c70c48c1f101b920fa9c74358cbf1f9022c9b63d9b1abd1430d |
| EVALUACION_ADVERSARIAL_B05_B06.md | 423b3ed1795c53ec32c5a84cb06b799ba094e79eb87dfa901438604a94333977 |
| EVALUACION_ANTIGRAVITY_BRECHAS.md | b20475d05f706488e8745129922f2b2befcaf63d601775a354d053743fe00e31 |
| EVALUACION_FISICA_B04.md | d89f77876c50bf670647c97d91be069871514b30f785ff293ce962f07d690c66 |
| EVALUACION_INDEPENDIENTE_BRECHAS.md | 21f7de11695d04a8b8cc4f9da364e76e022e207c78b67a75c33e937e17498487 |
| R01_CIERRE_PRELIMINAR_PARAGUAY.md | 370bd0621a958d9a6d3307f69a388837936332d2c85523235034b576a363e240 |
| R02_PREDICTIBILIDAD_EPISODIOS/INFORME_R02.md | b76121efce94c014a8fa0c4a804916c3d89b41128c7841eb604069c3af84f8c6 |
| R02_PREDICTIBILIDAD_EPISODIOS/REGISTRO_BUSQUEDA.md | 156609f9971b87459f3faf812e1c095b759f1950151b700085ec30a101135063 |
| R03_INTEGRACION_FISICA_IA/INFORME_R03.md | c05edfd3ea6f551e05bf8265301b74fc6aece4343b2b4212b7a9e796bdb537d2 |
| R03_INTEGRACION_FISICA_IA/REGISTRO_BUSQUEDA.md | 060da60d613afb5508ff431186ee7bbec757a11728bda3f8d7b6750f48126d3f |
| TERCERA_RONDA_BRECHAS.md | df1b248834c0d3f982c646e16c1627c5bd1b67e1c7d4c21a1cfc5f2c8b85db52 |

## Verificación editorial y de compilación

El ajuste tipográfico localizado «Posteriormente» en §3.3 conserva el contenido del párrafo de Carlés de 2024 y evita el desbordamiento debido al nuevo número de cita de tres dígitos. Se preservan las tablas 3.1 y 3.2 byte a byte y el marco teórico. Se compararon dos compilaciones aisladas (base y versión revisada) con XeLaTeX y Biber usando `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex`. El PDF pasa de 201 a 200 páginas. Se resuelven automáticamente 129 referencias, incluidas las 125 originales con metadatos idénticos salvo campos auxiliares de ordenación de Biber y el mismo orden relativo. Las nuevas citas son [87] Recalde y Rincón, [110] Liou, [111] Pérez-Carrasquilla y [116] Dong. El pase final conserva 5 avisos Overfull y 69 Underfull del original, y el aviso preexistente de xdvipdfmx. No hay referencias indefinidas ni nuevas advertencias relevantes. Inspeccionadas páginas PDF 169, 176–177, 179, 183–184, 196, 198–199. Se acepta provisionalmente el reflujo de la síntesis a dos páginas.

SHA-256 de la compilación: d2d738acd52c85d9f27b3f0f6d752d04cb126627860256b069a7aa0bb1c63bbc. El PDF personal anotado conserva b17ef7143e600cba17eaa6b14a035a560b3c7cdb7bb4b0696fc769e36aac5fae. La sincronización con cluster sigue pendiente. La aprobación definitiva queda reservada a la revisión personal.
