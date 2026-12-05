# Continuidad científica hacia C6

El punto de partida es el manuscrito consolidado hasta C5. Las reglas vigentes se encuentran en AGENTS.md y ESTADO_TESIS.md del repositorio de tesis. El expediente científico de C5 y la confrontación de H-01–H-05 se conservan en IA/C5/CODEX/consolidacion, commit d516823572b003c973c231508abc801b4363dcf1.

## Alcance y decisiones rectoras

C6 trata **preentrenamiento, transferencia de aprendizaje y modelos fundacionales para series temporales** dentro de §2.5, después de los fundamentos de atención y de modelos de secuencia de C5. La propuesta de Carbon y A8, la tabla por versión y la delimitación de la arquitectura revisada en la auditoría de Codex son los antecedentes que deben leerse juntos. [Propuesta de Carbon](C1/CODEX/confrontacion/arquitectura/PROPUESTA_CARBON_FUNDAMENTOS_IA.md) · [Auditoría de Codex, A8 y §§5–6](C1/CODEX/confrontacion/arquitectura/AUDITORIA_CODEX_FUNDAMENTOS_IA.md)

- Separar objetivo y corpus de preentrenamiento, arquitectura, versión del artefacto y régimen de inferencia o adaptación. El caso TTM permite estudiar la transferencia en una arquitectura sin atención Transformer.
- Distinguir zero-shot con pesos fijos y condiciones de acceso al contexto, few-shot como régimen de pocos ejemplos, adaptación de cabezal o parcial, ajuste completo y LoRA como modificación de matrices seleccionadas. Declarar qué etiquetas y ejemplos se usan y en qué momento.
- Retomar de C2 la información disponible por origen y horizonte. Distinguir salida puntual, cuantiles marginales, muestras conjuntas y ejecución paralela de series independientes. Verificar por versión qué covariables pueden estar presentes en la historia y cuáles deben estar disponibles para el horizonte. Distinguir el núcleo de un envoltorio de software.
- Documentar checkpoint, procedencia del corpus, licencias, condiciones de acceso al código y a los pesos, y posibles cruces con el objetivo experimental. Las conclusiones inferenciales y la evaluación de ganancia incremental pertenecen a C7.

## Fuentes disponibles

La biblioteca local de inteligencia artificial, carpeta 06_modelos_fundacionales_ts, conserva:

| Uso inicial | Ejemplares disponibles |
|---|---|
| Definiciones de transferencia y adaptación | Pan2010.pdf y Hu2022.pdf para taxonomía de transferencia y formulación de LoRA. |
| Panorama para orientar la búsqueda | Liang2024.pdf. Los supuestos de modelos concretos se recuperan en sus fuentes originales. |
| Diseños de pronóstico fundacional | Ansari2024.pdf y Ansari2025.pdf para Chronos y Chronos-2; Das2024.pdf para TimesFM; Woo2024.pdf para Moirai; Ekambaram2024.pdf para TTM. |
| Contrastes complementarios | Rasul2024.pdf (Lag-Llama), Shi2025.pdf (Time-MoE), Goswami2024.pdf (MOMENT) y Garza2024.pdf (TimeGPT-1, ejemplar arXiv v3). |

Este inventario confirma presencia documental. La tabla histórica de la auditoría no certifica las capacidades de versiones instaladas ni la disponibilidad actual de servicios. [Reconocimiento de la biblioteca IA](/home/dbaez/biblioteca_tesis/inteligencia_artificial/RECONOCIMIENTO_DOCUMENTAL_BIBLIOTECA_IA.md)

## Punto exacto de continuación

Abrir la planificación de C6 con Pan–Yang y la distinción de A8 entre régimen de inferencia, uso de etiquetas objetivo y actualización efectiva de parámetros. Recuperar después el inventario de experimentos de la tesis y seleccionar sólo las familias pertinentes. Para la primera comparación conceptual, cotejar un original de tokenización discreta (Chronos), uno por parches (TimesFM o Moirai) y el mezclador TTM. Fijar por escrito edición, checkpoint, disponibilidad de covariables y significado de las salidas, antes de redactar o comparar resultados. Esto es un traspaso documental.
