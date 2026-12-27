# Fichas de modelos secuenciales y preentrenados

Descripciones individuales trasladadas desde el [borrador de la §2.5](BORRADOR_2_5_MODELOS_APRENDIZAJE_INFORMACION_FISICA.tex) el 27 de diciembre de 2026. Son material de consulta para elegir candidatos y **no fijan las familias que se ensayarán**. Las afirmaciones proceden del texto base `3fd95028b3d006fac7286e9d51909afdd378312e` y no se volvieron a cotejar con las publicaciones originales. Las claves remiten a la bibliografía del manuscrito.

## Unidades recurrentes

### LSTM
La ecuación y su explicación están en la §2.5 del [borrador](BORRADOR_2_5_MODELOS_APRENDIZAJE_INFORMACION_FISICA.tex).
Fuentes: `hochreiter1997c5`; `goodfellow2016c5`, §10.10.

### GRU
Persigue un propósito semejante al de LSTM con un solo estado y dos compuertas. Fuente: `cho2014c5`.

## Arquitecturas para pronóstico

### PatchTST
Agrupa registros consecutivos en parches y atiende dentro de cada variable, con pesos compartidos entre variables. Fuente: `nie2023c5`.

### iTransformer
Representa la historia completa de cada variable como un elemento y atiende entre variables. Fuente: `liu2024c5`.

### Temporal Fusion Transformer
Separa atributos estáticos, series observadas e insumos futuros conocidos, y combina selección de variables, recurrencia y atención. Fuente: `lim2020tft`.

### DLinear
Aplica proyecciones lineales a componentes obtenidos con un promedio móvil. Fuente: `zeng2023c5`.

### N-BEATS
Bloques densos que combinan proyecciones a bases de pronóstico y reconstrucciones parciales de la historia. Fuente: `oreshkin2020c5`.

### N-HiTS
Continúa el enfoque de N-BEATS con agrupación de entradas a distintas escalas e interpolación de la salida. Fuente: `challu2023c5`.

## Modelos preentrenados

| Modelo | Representación y arquitectura | Salida | Otras variables y observaciones | Fuentes |
|---|---|---|---|---|
| Chronos (original) | Discretiza en un número finito de valores la serie escalada | Probabilidades autorregresivas y trayectorias | Univariado. La discretización satura los valores que exceden su intervalo | `Ansari2024Chronos` |
| Chronos-2 | Parches continuos | Cuantiles marginales | Admite otras variables y covariables pasadas o futuras conocidas | `Ansari2025Chronos2` |
| TimesFM | Atención causal sobre parches; emite bloques de pasos futuros | Puntual en la formulación principal; cabezales cuantílicos experimentales en la versión 1.0 | | `Das2024TimesFM`, `GoogleTimesFM10Card` |
| Moirai | Codificador enmascarado | Parámetros de mezclas de distribuciones | Admite covariables | `Woo2024Moirai` |
| MOMENT | Preentrenamiento por reconstrucción de parches ocultos | | La reconstrucción puede usar información posterior al tramo oculto; exige imponer causalidad al pronosticar | `Goswami2024MOMENT` |
| Tiny Time Mixers | Perceptrones multicapa, sin atención | | | `Ekambaram2024TTM` |

Las celdas vacías corresponden a aspectos que el borrador no describía.
