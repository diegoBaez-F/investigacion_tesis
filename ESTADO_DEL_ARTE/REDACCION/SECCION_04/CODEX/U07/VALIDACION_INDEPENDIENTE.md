# U07 · Encargo de validación independiente para OpenCode

Trabajar desde Debian en modo de revisión. Consultar `/home/dbaez/tesis_maestria/AGENTS.md` y fijar los referentes en la memoria `c90c218d7f17dc89539c325a1148fac9372c3b53` y en el repositorio de investigación `6dad55b32691da7587330de00f6a181a18d7c7bb`. Realizar un dictamen propio a partir de las fuentes primarias antes de abrir los resultados de Codex.

## Fuentes de partida

- [Segunda revisión personal](/home/dbaez/tesis_maestria/notas/segunda_revision_personal_estado_del_arte.md:185), p. histórica 183, y [pasaje de §3.4](/home/dbaez/tesis_maestria/capitulos/03_estado_del_arte.tex:133).
- [Bodnar et al., artículo de Nature](https://doi.org/10.1038/s41586-025-09005-y), bloque de química y calidad del aire, Fig. 2, métodos y [suplemento editorial](https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-025-09005-y/MediaObjects/41586_2025_9005_MOESM1_ESM.pdf). Cotejar con el [arXiv v3 de la biblioteca](/home/dbaez/biblioteca_tesis/inteligencia_artificial/07_fisica_ia/Bodnar2024_Aurora_arXiv.pdf), §3, suplemento B.7, C.2–C.4, D.2–D.4 e I.1.
- [Li et al., artículo de ERL](/home/dbaez/biblioteca_tesis/inteligencia_artificial/08_evaluacion_y_calidad_aire/Li2026_Aurora_PM25_ERL.pdf), §§2–5 y Figs. 1–4, y [anexo de figuras y tabla del editor](https://doi.org/10.1088/1748-9326/ae90c2/data1).
- [Documentación del modelo de calidad del aire de los autores](https://microsoft.github.io/aurora/models.html#aurora-0-4-air-pollution). Limitar el cotejo a la versión de los estudios.
- Expedientes previos EA34-09 y EA34-10, y R34-18 a R34-22, en `ESTADO_DEL_ARTE/REDACCION/SECCION_04/` del repositorio de investigación.

## Preguntas

1. ¿Qué campos predice la versión atmosférica de calidad del aire y dónde lo demuestra cada fuente? Identificar malla, niveles, cadencia y horizonte. Trazar la diferencia entre preentrenamiento, adaptación de corto plazo, ajuste autorregresivo e inferencia de un modelo ajustado.
2. ¿Qué informa cada versión del trabajo de Bodnar sobre el tiempo de inferencia y su estimación frente a CAMS? Identificar el denominador de los porcentajes de RMSE y las fechas del bloque de prueba tal como aparecen en el texto y la tabla correspondiente. Señalar los datos que dependen de una versión.
3. ¿Qué representan en Li las cifras de 12 horas, cinco días, 120 segundos y A6000? Identificar qué se cronometró, condiciones declaradas y qué cálculos adicionales son meras conversiones. ¿Qué respaldan directamente el artículo y el suplemento sobre el desempeño en superficie y las limitaciones por región y episodio?
4. ¿Qué observaciones personales de p. 183 ya recibieron una intervención editorial? ¿Qué precisiones quedan y cuáles aparecen también en Tabla 3.2 o §3.5? Revisar las notas antes de decidir si otros antecedentes tienen alguna observación pendiente dentro de U07.
5. Tras emitir el dictamen, cotejarlo con la matriz de Codex. Registrar textos literales, localizadores impresos y PDF, evidencia, discrepancias de versión, incertidumbres y propuesta puntual. Reservar las decisiones sobre las tablas y la síntesis. La validación no incluye experimentos, edición del manuscrito ni publicación.
