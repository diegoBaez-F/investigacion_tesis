# Incorporación de §4.4.1 y corrección de §4.5.1

23 de diciembre de 2026. Incorporación autorizada por el investigador en esta sesión.

## Decisiones editoriales y trazabilidad

- §4.4.1, «Selección y delimitación temporal de episodios», sintetiza la propuesta original `PROPUESTA_4_4_1_EPISODIOS.md` (SHA-256 `e8b0a5e82b9d2feec5b2aee423795fb939b7bd9803c976a6c6b537fc00c3c93c`). Se conserva íntegra en el commit `f5270a0602b6c76c5ba88b929aba5aedfe07fdd4`, junto con el expediente de 70 archivos.
- El segundo párrafo presenta las reconstrucciones episódicas de 2019–2020 como etapa inicial del planteamiento de simulación continua y documenta el recurso a reportes de humo y METAR. Las fuentes recuperadas y sus límites de atribución constan en `EPISODIOS_4_4_1/FUENTES_HUMO/REFERENCIAS_DOCUMENTALES.md`.
- Se distinguen selección histórica, delimitación temporal y caracterización estadística complementaria con la serie regional FIUNA histórica. Los criterios de elegibilidad históricos, las sensibilidades, los resultados y las cuestiones de formalización se preservan en el expediente original.
- Las restricciones de almacenamiento y procesamiento se mantienen como antecedentes del alcance experimental en la propuesta y en `INCORPORACION_4_5_1.md`, junto con la documentación de la simulación continua. No se atribuye una causa al fallo específico de WRF.
- §4.5.1 remite a §4.4.1 y conserva la configuración, figura del dominio y tabla de períodos. Se retiró la oración sobre almacenamiento. Se mantuvo la referencia de ARGENCON y se incorporaron cinco fuentes documentales (`iemmetarsgas`, `awcmetar`, `mades2019humoagosto`, `mades2019humoseptiembre`, `mades2020humoagosto`), numeradas [144]–[148].

## Verificación de incorporación

- XeLaTeX y Biber mediante `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex`: 233 páginas, 148 entradas bibliográficas, sin errores ni referencias indefinidas. Se conservan los avisos tipográficos y de xdvipdfmx; seis avisos Overfull hbox en la compilación final.
- Inspección visual de las páginas PDF 207–210 (impresas 206–209), incluida la nueva sección, transición a §4.5.1, figura del dominio y tabla de períodos. La tabla queda en la página impresa 209. Las nuevas citas aparecen en el texto y la bibliografía.
- SHA-256 de `capitulos/03_metodologia.tex`: `869f26da46d4a90489913e5592473996bb3f7a163fe2566cd068803ed0a1102e`.
- SHA-256 de `bibliografia/referencias.bib`: `afe520e3c8dbb04de91ca1550e6be3539dc4cc289ed0a0a3c0cd25826a198c5c`.
- SHA-256 del PDF compilado: `eb73a7db672b1d04d8f4aead36bb98ef84a1408e241c38cd812271ee9aae1b02`.
- Verificación de los manifiestos SHA-256 del expediente y fuentes de humo. Validación científica independiente y revisión personal del PDF pendientes. No se realizaron nuevos análisis ni se iniciaron otras subsecciones.
