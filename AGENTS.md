# AGENTS.md — Reglas de trabajo (`investigacion_tesis`)

## 1. Papel del repositorio

- Este repositorio alberga expedientes reproducibles, auditorías técnicas, scripts de procesamiento y graficación, verificación de integridad (`SHA256SUMS.txt`) y propuestas de trabajo para la memoria de maestría.
- A diferencia del manuscrito final, aquí corresponde conservar trazabilidad técnica completa: rutas exactas, nombres de columnas, identificadores de filtros, parámetros, decisiones de protocolo y reservas abiertas.

## 2. Regla obligatoria al tocar el manuscrito

- Si desde una sesión iniciada en `investigacion_tesis` se solicita redactar, editar o revisar cualquier archivo en `/home/dbaez/tesis_maestria`, el agente **debe leer primero** `/home/dbaez/tesis_maestria/AGENTS.md` y `/home/dbaez/tesis_maestria/ESTADO_TESIS.md` y aplicar íntegramente sus criterios de redacción académica (en particular la separación entre trazabilidad interna y prosa del manuscrito).

## 3. Frontera en documentos de `RESULTADOS/` y `METODOLOGIA/`

- Al elaborar propuestas editoriales o insumos dirigidos al manuscrito, separar explícitamente los bloques de trazabilidad interna (expedientes fuente, columnas, reglas de sello, verificaciones) de los títulos, encabezados de tabla, pies de figura y fragmentos candidatos para la tesis.
- Evitar contaminar los textos candidatos para el manuscrito con identificadores de código, jerga de auditoría, advertencias defensivas repetitivas o notas de bitácora.

## 4. Principios transversales

- **Sello experimental 2A:** respetar estrictamente la reserva de `prueba_principal` (mayo–diciembre de 2020 y episodios `E11`–`E15` frente a FIUNA); no abrir ni cruzar observaciones reservadas sin autorización explícita y protocolo congelado.
- **Rigor científico:** no inventar cifras, métricas ni referencias; distinguir siempre resultados verificados, análisis pendientes e hipótesis o interpretaciones abiertas, sin anticipar resultados de aprendizaje automático.
- **Integridad y Git:** actualizar y verificar `SHA256SUMS.txt` tras modificar productos de expedientes consolidados; prohibido ejecutar operaciones Git destructivas (`git reset --hard`, `git push --force`, etc.) o realizar `git commit` / `git push` sin instrucción explícita.
