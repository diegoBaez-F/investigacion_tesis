# Validación científica independiente de C3 — informe PARCIAL

**Estado:** parcial, en curso (interrumpido por cuota). Detalle completo, localizadores, derivaciones y pendientes: [ESTADO_VALIDACION_C3.md](ESTADO_VALIDACION_C3.md). Matriz por elemento: [MATRIZ_VALIDACION_C3.tsv](MATRIZ_VALIDACION_C3.tsv). Salidas de las comprobaciones: [resultados/salidas_V0_V5.txt](resultados/salidas_V0_V5.txt). Scripts: `scripts/V0`–`V5`.
**Referencias:** tesis `4dcdb49e62e07000a778075a681510b00cc96296`, investigación `1fc548e954c5b55ea2bbb264f254df4de1341d90`. Entrega evaluada: `IA/C3/CODEX/` (4 unidades, 20 afirmaciones, 9 ecuaciones, 2 figuras, scripts, prueba de composición). Sin modificaciones, commits ni cambios de configuración.

## 1. Dictamen provisional

**Favorable condicionado a correcciones.** Una corrección sustancial (F-01) y varias menores. Las cuestiones 7 y 8 (caja y observación) quedan **sin verificar numéricamente**; el dictamen cambiaría solo si esa verificación contradice la transición exacta o la media del tramo. No se declara validada la entrega íntegra.

## 2. Resultados verificados

1. **Riesgo marginal frente a continuación (cuestiones 1 y 2).** Con σ²=1, N=2 y φ=3/4 se reproducen de forma independiente (matriz de covarianza exacta y Monte Carlo) ajuste 1/8, copia independiente 15/8, siguiente origen 9/16 y óptimo a un paso 7/16. La diferencia copia−continuación es (2/N)φ^{j−1}Σφ^i y cambia de signo con φ y j. La desigualdad E err ≤ R*_F ≤ E R_P se confirma incluso con marginales distintas.
2. **Ridge y covarianza general (3).** Sesgo −λA⁻¹β y covarianza A XᵀΣX A exactos. El cociente de varianzas por dirección singular es s_j² para toda Σ. La covarianza completa no queda ordenada respecto de OLS: en el ejemplo de Codex la varianza predictiva en x0=(1,−0,4) sube de 0,01 a 0,04. El contraejemplo no depende de Σ singular (persiste con Σ=11ᵀ+εI, ε<0,15).
3. **Factor de varianza y tamaño efectivo (4).** La fórmula cerrada coincide exactamente con la suma matricial; 0≤κ≤N; se reproducen todas las cifras de Codex; κ=1 con dependencia (MA(2)); alternancia con varianza nula en N par; error absoluto uniforme en [−1,0] acotado por 4/N (cota laxa).
4. **Registros, errores, pérdidas y diferencias (5).** 2γ_e² exige gaussianidad conjunta; con amplitud compartida los errores son blancos y los cuadrados no. La identidad de γ_D es simétrica en los términos cruzados.
5. **Referencias (6).** El homólogo n+h−s⌈h/s⌉ coincide con la búsqueda exhaustiva. Catálogo de Codex reproducido. **Observación sustancial (F-01):** la composición omite que el promedio sobre orígenes comunes estima un riesgo condicionado a disponibilidad y que el orden entre métodos puede invertirse (ejemplo exacto: P gana 11/17 frente a 58/85 en los orígenes comunes; M gana 0,88 frente a 1,00 en todos); tampoco distingue la disponibilidad al corte de la del blanco.
6. **Optimismo de Hastie (9).** Confirmado el hallazgo de Codex: (7.21) es exacta para cuadrática y 0–1 con ŷ∈{0,1}; con entropía la covarianza correcta es con logit p. Regla general propia ω=−(1/N)ΣCov(y,u(ŷ)) para pérdidas afines en y binaria.
7. **Localizadores.** Los 28 pares impresa/PDF citados por Codex tienen el número de página correcto (contenido leído en Hastie, Wilks y Seinfeld p. 1016).
8. **Composición y figuras (parcial).** Siete páginas y las dos figuras revisadas visualmente; numeración (2.172)–(2.180) y figuras 2.22–2.23 coherentes con el manuscrito.

## 3. Observaciones (resumen; tabla completa en ESTADO §4)

| Clase | ID | Resumen |
|---|---|---|
| Sustancial | F-01 | Comparabilidad de orígenes y disponibilidad del blanco bajo abstención. |
| Menor | F-02 a F-06 | Retirada de D_f de b; integrabilidad de coeficientes en (2.174); alcance de la cita Wilks p. 259; escala del ejemplo de entropía; semilla frente a artefacto. |
| Complementaria | F-07, F-08 | Lectura de la curva «siguiente origen» frente al óptimo constante; peso del bloque ridge. |
| Rectificación propia | F-09 | Frase contradictoria y tasa O(1/N) de mi informe de la Unidad 1; Codex tiene razón. |

No se identificaron errores críticos en las cuestiones examinadas.

## 4. Sin verificar (no se declara resultado)

Cuestiones 7 y 8 en sus partes numéricas (EDO con subsidencia, pérdida lineal y λ→0; media del tramo con λ variable; observación promediada con forzamiento estocástico, hipótesis ARMA(1,1)); U2-05 (Bartlett y varianza de largo plazo); comprobaciones numéricas de U1-06, U2-04 y U3-05; contenido de las páginas de Brockwell, Shumway y Seinfeld p. 1017; `SHA256SUMS_C3.txt` y la entrada bibliográfica propuesta; evaluación detallada de la selección editorial y de la transición a C4–C7 (cuestión 10).
