# Informe de incorporación oficial — Sección 3.5 del Estado del arte

## 1. Referencia de incorporación y autoría de agentes

- **Sección incorporada:** `3.5 Síntesis crítica y brechas de conocimiento` (`\section{Síntesis crítica y brechas de conocimiento}`, etiqueta `sec:ea_sintesis_brechas`, p. impresa 184 / p. física 185, cerrando el Capítulo 3 en p. impresa 186 / p. física 187).
- **Base oficial de `/home/dbaez/tesis_maestria`:** `be5d502`.
- **Expediente de origen en `/home/dbaez/investigacion_tesis`:** `ESTADO_DEL_ARTE/REDACCION/SECCION_05/ANTIGRAVITY/NEON/` (`677d50a`), revisado independientemente por **Codex** (`39496b1`).
- **Identificación de agentes:** **Gemini 4 Carbon High** como agente de redacción original de la sección 3.5, **Codex** como revisor científico independiente (`39496b1`) y **Antigravity Hydrogen Medium** como agente responsable del refinamiento y de la incorporación oficial; `NEON/` se conserva como nombre histórico del directorio.
- **Archivos modificados en `/home/dbaez/tesis_maestria`:**
  - `capitulos/03_estado_del_arte.tex` (anexión de la sección 3.5 y corrección estrictamente localizada de Bertrand en 3.4 derivada de `R35-08`).
  - `ESTADO_TESIS.md` (registro de incorporación oficial de la sección 3.5 y cierre del Capítulo 3).
  - `main.pdf` (compilación oficial de **203 páginas**).
- **Bibliografía:** no se añadieron nuevas claves bibliográficas; la sección 3.5 reutiliza **39 claves distintas** ya contenidas en las **125 claves** de `bibliografia/referencias.bib`.

## 2. Precisiones finales resueltas antes de incorporar

1. **Segunda brecha (`EA35-03`):** se formuló explícitamente como interrogante abierta cuál es el signo y la magnitud de la diferencia de riesgo entre una regla base y otra ampliada para un mismo blanco, horizonte, pérdida y población declarada, bajo disponibilidad efectiva y procedimientos comparables.
2. **Diferencia de riesgo poblacional frente a estimación muestral (`EA35-03`):** se distinguió la diferencia de riesgo poblacional entre reglas efectivamente ajustadas \(R(f_{\mathrm{base}})-R(f_{\mathrm{ampliada}})\) respecto de su estimación mediante el promedio muestral de diferencias de pérdida pareadas \(\bar{\delta}_n\) (con \(\delta_n=L_{\mathrm{base},n}-L_{\mathrm{ampliada},n}\) sobre orígenes comunes), explicitando que la ecuación `(2.214)` expresa la varianza de ese promedio bajo sus hipótesis de dependencia serial.
3. **Berlinghieri (`EA35-04`):** se explicitó que la reducción casi a la mitad de la pérdida \(\mathrm{MEE}\) en `CAMS`, `NAQFC` y `GEOS-CF` se establece **frente a la persistencia**.
4. **Disponibilidad, emisión y verificación (`EA35-04`):** se distinguieron explícitamente la disponibilidad de insumos, la emisión efectiva y la verificación posterior del blanco, advirtiendo que una comparación sobre casos comunes verificables no representa necesariamente todos los orígenes programados.
5. **Díaz-Robles (`EA35-04`):** se retiró la cita `diazrobles2026easantiago` de la afirmación sobre filtros de calidad o fallos de corrida, quedando `toth2014eaaod` y `pachon2024eapapila`.
6. **Corrección de coherencia transversal en §3.4 (`R35-08`, `EA34-04`):** en `capitulos/03_estado_del_arte.tex` (línea 99), `SECCION_04/ANTIGRAVITY/NEON/COMPOSICION_EA_03_04.tex` y `REGISTRO_AFIRMACIONES_EA_03_04.tsv` (`EA34-04`), se sustituyó la afirmación de que Bertrand «requiere una red continental densa» por una reserva sobre transferibilidad desde esa cobertura continental hacia redes de distinta extensión y geometría.

## 3. Verificación técnica de compilación e integridad

- **Compilación XeLaTeX/Biber:** `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex` finalizó con código `0`, generando `/home/dbaez/tesis_maestria/main.pdf` de **203 páginas** y resolviendo **125 claves bibliográficas** en la sección 0 (`Found 125 citekeys in bib section 0`).
- **Etiquetas verificadas en `capitulos/03_estado_del_arte.aux`:**
  - `sec:ea_episodios_observaciones` $\to$ `{3.1}{166}`
  - `sec:ea_reconstruccion_pronostico` $\to$ `{3.2}{169}`
  - `sec:ea_prediccion_registro` $\to$ `{3.3}{173}`
  - `sec:ea_integracion_fisica_estadistica` $\to$ `{3.4}{178}`
  - `sec:ea_sintesis_brechas` $\to$ `{3.5}{184}`
- **Integridad textual:** el cotejo (`pdftotext` + `diff -u`) sobre las páginas físicas 4 a 184 respecto de `be5d502` confirmó preservación íntegra de todo el contenido previo sin desplazamiento de páginas en el cuerpo anterior, limitándose las diferencias exclusivamente al pasaje autorizado de Bertrand en la p. impresa 180 y al ajuste de líneas consiguiente hasta el cierre de 3.4 en la p. impresa 184 (`DIFF_EXIT=0`).
- **Composición visual:** cero `Overfull \hbox` nuevos en `main.log`; la inspección visual de las páginas físicas `185`, `186` y `187` (páginas impresas `184`–`186`) confirmó tipografía limpia y transición ordenada al Capítulo 4 (p. impresa `187`).
