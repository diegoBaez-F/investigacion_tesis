# Continuidad después de C4

**5 de diciembre de 2026 · cluster**

El manuscrito incorpora C4 hasta (2.188) y la Figura 2.24 en el commit 6f2c5c047a678b625b981e951e0780e9bccc81bb. El [informe oficial](/home/dbaez/tesis_maestria/notas/informe_incorporacion_c4.md) registra las 142 páginas y la huella del PDF local. En investigación, [el registro de incorporación](C4/CODEX/incorporacion/REGISTRO_INCORPORACION_C4.md) enlaza con el expediente aprobado b7af15ce101151019c1e90b74cdbf59d7a620268 y la precisión localizada sobre pinball. La validación externa integral de C4 queda diferida.

## C5 en la arquitectura de fundamentos

C5 es **Aprendizaje profundo secuencial, mecanismos de atención y Transformers para series temporales**, dentro de §2.5, después de la representación explícita y los ensambles de C4. Su punto de partida es la misma tarea de predicción horaria de PM₂,₅, los orígenes y horizontes de C2, y la información de emisión especificada en C2 y C4. C5 pasa de una representación diseñada de la ventana a una representación temporal aprendida. El preentrenamiento y la transferencia pertenecen a C6. La comparación inferencial y el aporte predictivo de covariables se desarrollarán en C7.

- **Composición y gradientes.** Redes diferenciables, rutas del gradiente a través del tiempo o la profundidad y condiciones que delimitan desvanecimiento y explosión. Presentar recurrencia y compuertas LSTM/GRU como mecanismos de memoria. Distinguir una ruta aditiva del gradiente total.
- **Convolución temporal.** Causalidad, dilatación y campo receptivo, incluidas la cantidad de convoluciones y la historia realmente observada en el borde. La cobertura formal se interpreta como capacidad estructural, con la memoria aprendida como cuestión empírica.
- **Atención.** Consultas, claves y valores, escalamiento, autoatención y atención cruzada, cabezas, posiciones, máscaras, conexiones residuales y normalización. Recuperar en A7 la equivariancia y sus hipótesis. Un codificador sobre contexto histórico disponible puede atender en ambas direcciones. La estructura interna y la disponibilidad al corte se verifican por separado.
- **Adaptaciones temporales.** Parches, tokens por variable, normalización reversible y tratamiento de covariables históricas y futuras conocidas. Estimar el costo denso según el número efectivo de consultas y claves. Seleccionar ejemplos según su papel verificable en la tesis y conservar las referencias estadísticas comunes de C3 para las comparaciones que correspondan.

Los antecedentes rectores son la [propuesta de Carbon, bloque C5 y §6.1.7](C1/CODEX/confrontacion/arquitectura/PROPUESTA_CARBON_FUNDAMENTOS_IA.md) y la [auditoría de Codex, A7 y arquitectura revisada](C1/CODEX/confrontacion/arquitectura/AUDITORIA_CODEX_FUNDAMENTOS_IA.md). A7 corrige las generalizaciones sobre gradientes, equivariancia, máscaras y costo. Los diseños de evaluación y los modelos efectivamente ensayados deberán verificarse en sus propios registros.

## Ejemplares disponibles y primer cotejo

La [biblioteca local de IA](/home/dbaez/biblioteca_tesis/inteligencia_artificial/RECONOCIMIENTO_DOCUMENTAL_BIBLIOTECA_IA.md) conserva los ejemplares en los directorios 04_optimizacion_deep_learning y 05_transformers. Se comprobó su presencia y se localizaron pasajes de entrada. Su lectura científica completa queda para el desarrollo del bloque.

| Núcleo | Ejemplares y localizadores de partida |
| --- | --- |
| Gradientes y memoria | Goodfellow, Bengio y Courville, Goodfellow2016.pdf, caps. 6 y 8 y cap. 10, §§10.7 y 10.10 (pp. impresas iniciales 401 y 408, según el sumario). Prince2023.pdf, cap. 7 y cap. 12, §§12.2–12.4 (pp. 208–215 en la versión previa del autor). Bengio1994.pdf y Hochreiter1997.pdf para los mecanismos de dependencia larga y LSTM. |
| Convolución | Bai2018.pdf, versión arXiv v2, §§3.2–3.3, PDF 3. Convolución causal y dilatada. |
| Atención | Vaswani2017.pdf, actas de NeurIPS, §§3.2.1–3.2.2 (PDF 3–4), §3.5 (PDF 5) y §4 (PDF 6). Bahdanau2015.pdf como antecedente de alineamiento y atención cruzada. |
| Series temporales | Nie2023.pdf (PatchTST), Liu2024.pdf (iTransformer), Kim2022.pdf (RevIN) y Lim2021.pdf (TFT, prepublicación v3 de 2020 que ya usa C2). Zeng2023.pdf ofrece un contraste empírico con DLinear que se interpretará bajo sus propios bancos y protocolos. |

**Punto de reanudación.** Tomar la ventana admisible y el corte de (2.144)–(2.146) y (2.181). Definir qué representa cada eje de un tensor de entrada y cómo se vincula con los horizontes. Cotejar después el producto de jacobianos de una recurrencia, un ejemplo de campo receptivo y la operación QKV, con una comparación de máscaras sobre la misma ventana. A partir de esos mecanismos se podrá seleccionar qué adaptaciones requieren desarrollo. El punto de partida es científico y documental. La redacción para el manuscrito y la eventual incorporación de C5 quedan sujetas a autorización.
