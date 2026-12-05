# Versiones y procedencia · C6

El [registro de revisiones](verificacion/VERSIONES_ARTEFACTOS_C6.tsv) contrasta las siete fichas identificadas en la matriz original. Documenta revisiones de fichas y checkpoints a partir del cotejo original. Estos identificadores no certifican fecha de recepción histórica ni cubren por sí solos todas las versiones software compatibles. Las otras tres filas siguen siendo contrastes de publicaciones, con nivel de verificación menor para artefactos ejecutables. Se preservaron los campos de corpus, licencias y límites de reproducibilidad.

## Ruta delimitada de Moirai 1.0 R

Checkpoint `Salesforce/moirai-1.0-R-small`, revisión `f5bd5d01f0d67de856107d43abdd637380aae0a3`. Código `SalesforceAIResearch/uni2ts` revisión `cfd46d4510ed8896f263116f32928eede05b0a75`. Se verificaron otra vez las cinco huellas del cotejo original y se incorporaron cuatro clases de distribución de esa misma revisión. [Fuentes y huellas](verificacion/COTEJO_CODIGO_C6.tsv)

- `module.py:188–198` procesa contexto, proyecta parámetros y construye la distribución. `config.json` fija los cuatro componentes. `student_t.py`, `normal.py` y `log_normal.py` usan distribuciones escalares de PyTorch. La binomial negativa de `negative_binomial.py` declara dimensiones de lote a partir de los logits, forma de evento escalar y muestrea Gamma–Poisson en esas dimensiones.
- `mixture.py:44–66,127–140,179–187` separa los ejes de lote, evento y componente. La elección categórica se muestrea por entrada del lote y réplica. El sorteo de componentes es distinto del sorteo categórico. Con la semántica de sorteos independientes de las entradas de lote y de ambas operaciones de muestreo, la ley condicionada a entradas, parámetros y preprocesamiento es producto por coordenada. El transformador afín de `_base.py:130–173` es por coordenada para el escalamiento fijado.
- `forecast.py:335–348,925–939` llama a la distribución en la rama de parche fijo. Aísla tokens de objetivo, reorganiza muestra, lote, horizonte y variable, y recorta al horizonte. La forma antes del reordenamiento es (réplica, lote, token, posición del parche). Después es (lote, réplica, tiempo futuro, variable), con posible eliminación de un eje singleton. La operación conserva el producto condicionado; no añade un selector común de mezcla. La configuración del checkpoint, el muestreador y la rama de ejecución son necesarios para esta conclusión. La ruta automática y los envoltorios quedan fuera del dictamen.

La lectura fue estática. No se ejecutó uni2ts ni se cargaron checkpoints. Se conservan, por ello, la evidencia bibliográfica de arquitectura y la conclusión acotada de inferencia en niveles documentales distintos.

## Estados de evidencia para los experimentos futuros

| Estado | Evidencia necesaria | Aplicación en este expediente |
|---|---|---|
| Exposición comprobada | Registro, blanco o segmento identificado y evidencia de su uso o acceso en la etapa relevante | Ningún diagnóstico sobre los datos propios |
| Ausencia comprobada de un solapamiento delimitado | Inventarios completos para la parte comparada, regla de correspondencia y resultado negativo | No se realizó un cruce con datos propios |
| Incertidumbre documental | Inventario parcial, identificadores insuficientes o falta de condiciones temporales | Registrada por artefacto donde procede |
| Corpus completo no verificable con la documentación | Imposibilidad de auditar todo el universo bajo la evidencia disponible | No se extienden conclusiones de una parte a todo el corpus |

Antes de la evaluación se deben fijar estimando, artefacto y revisión, política de selección, cortes, rubros de disponibilidad, transformaciones y semillas, con independencia de si el estudio es retrospectivo u operacional en sentido estricto.
