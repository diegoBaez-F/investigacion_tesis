# Encargo para validación independiente · U03

## Fuentes y procedimiento

- Artículo CLEI 2023, `carles2023eaclei`, DOI `10.1109/CLEI60451.2023.10346175`. Copia de biblioteca `/home/dbaez/biblioteca_tesis/inteligencia_artificial/08_evaluacion_y_calidad_aire/Carles2023_CLEI.pdf`. Nueve páginas PDF, SHA-256 `c37fa8c9f1da9c82dbf87db4148f541fa5ed2c574b82679134b1a28bfdede181`. [Registro IEEE](https://doi.org/10.1109/CLEI60451.2023.10346175).
- Póster AMARU 2024, `carles2024eaamaru`, contribución 137. Copia de biblioteca `/home/dbaez/biblioteca_tesis/inteligencia_artificial/08_evaluacion_y_calidad_aire/Carles2024_AMARU.pdf`. Una página PDF, SHA-256 `a7deb5e2c8738ef2ede9489ef8e053c62512d82af1d9903125048de21132d802`. [Registro Indico](https://indico.una.py/event/11/contributions/137/) · [Material publicado](https://indico.una.py/event/11/contributions/137/attachments/275/431/amaru_2024_poster_template_main__Copy_-4.pdf).
- Material adicional para localizar código y distinguir versiones. [Proyecto Respira](https://github.com/ProyectoRespira) · [Estado contemporáneo al póster, agosto 2024](https://github.com/ProyectoRespira/data_retriever/tree/b3540bad023b41f984cfe923112ea0a45fb5082b) · [Estado posterior, enero 2026](https://github.com/ProyectoRespira/data_retriever/tree/144444f3f4941f635a8c02680560d86d2e67d8a6) · [Reseña institucional del TFG](https://www.ing.una.py/FIUNA3/?p=59169).
- Manuscrito en `/home/dbaez/tesis_maestria`, base `ad51a1ceded6776c76a79aa72ae56f841af332af`, archivos `capitulos/03_estado_del_arte.tex` y `bibliografia/referencias.bib`. Tras concluir la primera lectura, consultar `notas/segunda_revision_personal_estado_del_arte.md`, observaciones de p. impresa 174 / PDF 175 del ejemplar revisado. Los fragmentos en la compilación de la base están en pp. impresas 173–174 / PDF 174–175, Tabla 3.1 p. impresa 177 / PDF 178 y §3.5 p. impresa 184 / PDF 185.

## Primera lectura de las obras

Verificar huellas, leer ambas obras completas e inspeccionar visualmente las figuras y tablas. Antes de abrir la propuesta, el informe y la matriz de Codex, preservar una nota de conclusiones independientes con referencias a páginas, secciones, figuras, tablas y código realmente examinado. Documentar qué materiales permiten corroborar una ejecución específica y cuáles ofrecen contexto. No se requieren entrenamientos ni experimentos.

1. ¿Cuál es la población, el objetivo, el soporte temporal y la contribución de cada trabajo? ¿Cuál es la relación que documentan entre las dos fases?
2. ¿Qué procedencia y procesamiento se establecen para concentraciones, meteorología, indicadores y calendario? ¿Qué relación guardan con los materiales de la red FIUNA?
3. ¿Qué evidencias existen sobre los datos usados para estimar los extremos de MinMax, construir las variables y seleccionar las configuraciones? Si se identifica código, distinguir `fit`, `transform` y orden de ejecución.
4. ¿Cómo se construyen las ventanas históricas y las salidas en cada protocolo? ¿Qué frecuencias, horizontes y funciones de pérdida se describen? ¿Qué papeles cumplen las particiones y la validación cruzada?
5. ¿Qué métricas informan por algoritmo, horizonte y población? ¿Cómo se interpretan los porcentajes de la introducción del póster? ¿Qué indican las ecuaciones y las figuras de CLEI sobre el MAPE?
6. ¿Cómo se describen la corrección higroscópica, la calibración, los agregados y el AQI? ¿Qué información añade el código abierto y qué correspondencias pueden acreditarse con la evaluación publicada?
7. ¿Qué conocimiento sería transferible a la predicción horaria de PM₂,₅ y qué evidencia haría falta para comparaciones nuevas?

## Auditoría y contraste posterior

Una vez fijadas las conclusiones independientes, cotejar todas las afirmaciones relevantes del capítulo 3, incluidas tabla y síntesis. Para cada una conservar el fragmento literal, clave, localizadores impreso/PDF, evidencia, interpretación, pertinencia y acción. Usar las seis categorías de las unidades anteriores. Contrastar al final los dictámenes con Codex y documentar desacuerdos y la evidencia necesaria para resolverlos. La redacción del manuscrito requiere discusión y aprobación del investigador.
