# U05 — Discrepancias y pendientes

## Discrepancias comprobadas en las fuentes

### Peralta et al. (2022)

1. **Participación de la estación objetivo.** §4.4.1 describe su historia enmascarada durante entrenamiento y prueba, pero luego afirma que el desempeño mejoró al considerarla durante el entrenamiento.
2. **Artículo frente a cuaderno.** El cuaderno inspeccionado excluye las columnas y las salidas de entrenamiento de la estación elegida. Esa ruta es más estricta que pasajes del artículo y no certifica qué ruta produjo cada tabla.
3. **Horizonte de 24 horas.** Las tablas 9–10 agregan 24 salidas simultáneas; rotular el resultado como una única evaluación «a +24» pierde esta distinción.

**Pendiente resoluble solo con información de los autores o artefactos adicionales:** identificar el código y la configuración exactos que generaron cada tabla, incluida la participación de la estación objetivo durante el entrenamiento.

### Mamani-Suclla et al. (2026)

1. **Transferencia externa.** §3.5 declara condiciones y esquema de partición comunes para ambos conjuntos; §4.5 declara que no hubo reentrenamiento, transferencia ni adaptación. El flujo ejecutado no queda determinado.
2. **Horizonte mexicano.** La tabla 10 y las figuras 17–18 no lo indican. Las figuras locales 15–16 están rotuladas `t+6`, pero ello no permite asignar ese plazo a México.
3. **Cadencia.** Arequipa tiene pasos de 10 minutos y México pasos horarios. `t+1` no representa el mismo plazo físico en ambos conjuntos.
4. **Tamaño local.** Cuatro nodos × 144 registros/día × 180 días no concuerda con 25.920 registros. La conclusión informa además 25.964.
5. **Partición.** 18.172 y 5.192 no corresponden a 70 % y 15 % de 25.920.
6. **Horizonte extendido.** §4.4 evalúa 60 minutos, mientras L4 afirma que no se evaluó una hora o más.
7. **Disponibilidad.** El CSV público es el externo mexicano; los datos locales y el código de modelado no están publicados en los materiales identificados.

**Pendientes resolubles solo con autores/código:** determinar qué filas y nodos forman el conjunto local; reconstruir los cortes; identificar si hubo ajuste en México; fijar variables, retardos y horizonte externo; vincular modelos y artefactos exactos a la tabla 10.

## Límites comprobados, no discrepancias

### Bharadwaj et al. (2026)

1. **Preentrenamiento.** El examen cubre corpus públicamente disponibles. La ausencia de intersección temporal en ellos no demuestra ausencia en corpus no divulgados.
2. **Zero-shot.** Los pesos no se actualizan con AQA-Data, pero el contexto de inferencia incluye 168 horas de la serie objetivo.
3. **Agregación.** El MASE normalizado global balancea contaminantes, normaliza por red y usa una media geométrica. No representa exclusivamente PM2.5 ni una población uniforme de estaciones.
4. **Exclusiones.** Las series con media entre modelos superior a 50 en MASE o CRPS se excluyen de esas métricas; la población evaluada es, por tanto, la población retenida por el filtro.

**Pendiente documental menor:** si el pasaje de la memoria se amplía, citar el código o el apéndice para la fórmula exacta, el orden de agregación y las exclusiones. No se requiere ejecutar el benchmark para sostener estas precisiones.

## Decisiones recomendadas para una intervención posterior

- **Conservar** la crítica sobre generalización de Peralta, pero separar el hecho de que se usaron salidas objetivo durante el ajuste de la contradicción sobre sus entradas.
- **Corregir** la etiqueta del experimento de 24 horas de Peralta.
- **Conservar** la reserva Arequipa–México; no resolver la contradicción por inferencia.
- **No usar** las cifras externas de Mamani-Suclla como demostración certificada de transferencia de un modelo congelado.
- **Conservar** la cautela sobre preentrenamiento en Bharadwaj y especificar el universo efectivamente examinado.
- **No inferir contaminación** de AQA-Data ni ausencia absoluta de ella.

## Fuera del alcance de U05

- Reentrenar modelos o reproducir métricas.
- Solicitar datos a los autores.
- Auditar otros pasajes de §3.3, las tablas completas o §3.5 de la memoria.
- Comparar este expediente con el de Codex u otros agentes.
