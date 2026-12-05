# Estado de la validación integral de C4

**Autor de la validación:** OpenCode / DeepSeek. **Fecha:** 5 de diciembre de 2026.
**Expediente validado:** `IA/C4/CODEX/`, entrega C4 de Codex.
**Referencias de repositorio:** investigación `f5e33352a1bbcb8f4156ccb8b937468e9952dbc2`; manuscrito `aaa8cada0717d3e90c887af1429b3ed13ce03703`.
**Alcance:** comprobación independiente de las 15 afirmaciones C4, ecuaciones (2.181)–(2.187), prioridades V1–V4, cuestiones H-01–H-06, bibliografía y coherencia editorial. No se modifica el expediente de Codex ni se inicia C5.

## Comprobaciones realizadas

- Repositorios verificados: el repositorio de investigación está en el commit declarado y el manuscrito en el commit declarado; ambos árboles de trabajo están limpios, salvo el directorio de esta validación.
- Inventario de `IA/C4/CODEX/` cotejado con el informe final: investigación consolidada, registro de afirmaciones, auditoría, composición, referencias, prueba PDF, figura, scripts y resultados.
- `SHA256SUMS_C4.txt` verificado desde el directorio del expediente: las 14 sumas coinciden.
- Leídos: `INVESTIGACION_CONSOLIDADA_C4.md`, `REGISTRO_AFIRMACIONES_C4.tsv`, `AUDITORIA_MATEMATICA_BIBLIOGRAFICA_C4.md`, `COMPOSICION_C4.tex`, `REFERENCIAS_PROPUESTAS_C4.bib`, `INFORME_FINAL_C4.md`, `PLANIFICACION_CIENTIFICA_C4.md`, `RESULTADOS_VERIFICACION_C4.txt`, `RESULTADOS_COMPILACION_C4.txt` y los tres scripts.
- Recuperado el apartado A6 de `IA/C1/CODEX/confrontacion/arquitectura/AUDITORIA_CODEX_FUNDAMENTOS_IA.md`, líneas 95–99. La reconstrucción de A6 coincide en planteamiento con C4-U4-04.
- Cotejo inicial de estructura: las quince afirmaciones del registro corresponden a los bloques U1–U4 de la investigación y a las siete ecuaciones de la composición. La compilación declara 2.181–2.187 en las páginas impresas 128–132 y la figura 2.24 en la 133.

## Observaciones provisionales

- La separación entre representación medible, información disponible y acceso a la etiqueta es coherente con C2 y con el alcance declarado.
- El contraejemplo A6 conserva el exceso de rango en una entrada observada, con ambos desempates del primer corte, según el script y la auditoría.
- La auditoría distingue correctamente la identidad general de varianza, el caso equicorrelacionado, la ley condicional dada la muestra y la correlación de residuos de Breiman.
- La formulación de XGBoost se limita al objetivo aproximado y exige \(H_j+\lambda>0\); no se atribuye a pinball una expansión hessiana ordinaria.
- Queda pendiente comprobar de forma independiente cada derivación, los localizadores bibliográficos y las páginas visuales del PDF.

## Siguiente paso

1. Reproducir los controles con `python3 -s` y comparar la salida con `RESULTADOS_VERIFICACION_C4.txt`.
2. Verificar las fuentes locales y las huellas declaradas en la auditoría.
3. Revisar las seis páginas de C4 y la figura 2.24 en la prueba de composición.
4. Emitir matriz, informe y dictamen.
