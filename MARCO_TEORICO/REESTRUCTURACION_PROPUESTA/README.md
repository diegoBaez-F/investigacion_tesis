# Informe de entrega · Reestructuración propuesta del capítulo 2

Base de trabajo `3fd95028b3d006fac7286e9d51909afdd378312e`, rama `main`, coincidente con la referencia local `github/main`. El árbol de trabajo del manuscrito se comprobó limpio. La decisión preliminar del investigador abarca la arquitectura de seis secciones. Las reducciones, traslados y extensión se someten a revisión individual.

## Resultados

| Entrega | Contenido |
|---|---|
| [Mapa de correspondencia](MAPA_CORRESPONDENCIA.md) y [bloques con localizadores](inventario_bloques.tsv) | 44 bloques que cubren 3.156 líneas de ocho archivos. Correspondencia en ambos sentidos, dependencias y vínculo con objetivos, hipótesis, métodos y resultados. |
| [Fundamentos de WRF y CHIMERE](FUNDAMENTOS_WRF_CHIMERE.md) | Física, ecuaciones, discretización, interfaz y observables. Contraste de fuentes primarias con WRF v4.3.3 y CHIMERE v2023r3 en E10 y un tramo representativo de septiembre de 2024. |
| [Opciones de síntesis](PROPUESTAS_SINTESIS.md) | 16 fichas numeradas con un núcleo propuesto para el cuerpo y el localizador de cada desarrollo original, además de candidatos de omisión condicionada. |
| [Trazabilidad y validación](TRAZABILIDAD.md) | Fuentes primarias, páginas, ecuaciones, supuestos, evidencias locales y seis grupos de cuestiones pendientes. |
| [Archivo de restauración](preservacion/tesis_3fd9502.tar.gz), [PDF original capturado](preservacion/manuscrito_local_3fd9502.pdf) y [verificación](preservacion/verificacion.txt) | Copia de 123 archivos versionados y del PDF local de 274 páginas. Incluye todos los archivos necesarios para restaurar ecuaciones, demostraciones, figuras y referencias del capítulo. |

Se cotejaron los 123 archivos extraídos con los objetos Git del commit. Una compilación limpia fuera del repositorio produjo 274 páginas sin referencias indefinidas en el registro final. Las pp. impresas 6–164 (PDF 7–165) del capítulo 2 tienen texto extraído y render de cotejo idénticos en la captura y la reconstrucción. El PDF local y el regenerado tienen huellas binarias distintas; la captura preserva los bytes originales. El [inventario de elementos](inventario_elementos.tsv) contiene 214 ecuaciones, 27 figuras y tres tablas, además de las etiquetas de estructura. El [inventario bibliográfico](inventario_citas.tsv) identifica 401 apariciones de claves de cita de 72 referencias, contrastadas con el auxiliar compilado. Los recuentos se refieren al capítulo 2 en la base congelada.

La documentación identifica dos distinciones que afectan la propuesta teórica. La ejecución de CHIMERE consultada utiliza la rama integrada TWOSTEP/BDF2. La rama disponible de interfaz reconstruye presiones mediante una fórmula sigma, mientras las salidas WRF de los dos casos declaran coordenada híbrida. Queda pendiente demostrar la procedencia binaria por tramo y el efecto de la diferencia en presiones, alturas, balances y resultados científicos. Los operadores de columna, el arranque químico de E10 y la configuración de tramos adicionales tienen comprobaciones específicas en el registro de validación.

## Alcance y límites

El trabajo se hizo con el árbol congelado, literatura y documentación primaria, leyes físicas, código local, metadatos y registros de ejecución. La única compilación fue la prueba de restauración. La versión CHIMERE del árbol instalado y los logs identifican el entorno, y las opciones explícitas se documentan en dos configuraciones representativas. El manual de CHIMERE se consultó en fragmentos localizados y se cotejó con el código local para las ramas de interés. La reserva experimental 2A quedó intacta. El programa predictivo y el tratamiento definitivo de cada ficha quedan a decisión del investigador. No se editaron archivos del manuscrito ni se realizaron commits o transferencias.

## Punto exacto de continuación

Abrir [TRAZABILIDAD.md, V01](TRAZABILIDAD.md#validación-independiente-y-decisiones), empezando por las cabeceras WRF de 02/03/2020 00 UTC y 11/09/2024 00 UTC y los registros CHIMERE asociados. Vincular el ejecutable realmente invocado con su fuente, cotejar las definiciones de presión de A1 y A5, y someter a revisión independiente el procedimiento de comprobación vertical. El siguiente objeto de discusión son las fichas §§2.3.1–2.3.4 y las sintetizaciones S01–S16, con el mapa como índice de decisión. La eventual composición se hará sobre una copia de trabajo cuando el investigador apruebe el alcance. El registro general del manuscrito conserva §5.3.2 como su punto de continuación independiente, p. impresa 243.

## Recuperación desde la terminal

Consultar [preservación y prueba de restauración](preservacion/RECUPERACION.md) para los comandos de recuperación aislada, verificación y compilación.
