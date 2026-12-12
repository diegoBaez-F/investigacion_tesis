# Informe de validación independiente focalizada — U06 (§3.4)

## 1. Alcance, trazabilidad e independencia

Esta validación independiente focalizada (**U06**) examina cuatro fuentes primarias de la sección 3.4 («Integración física y estadística») y audita las observaciones históricas de la segunda revisión personal (`178-01` a `178-03`, `179-01` a `179-03`, `RP2-180-01` y `RP2-180-02`) sobre el manuscrito en el commit `b339f0c5eb2519bf79e795325b604ecad1ca56d6` (`capitulos/03_estado_del_arte.tex` y `notas/segunda_revision_personal_estado_del_arte.md`), recuperado mediante `git show` sin modificar ningún archivo versionado.

- **Independencia de la Fase 1:** las cuatro publicaciones originales fueron consultadas textual y visualmente antes de examinar el manuscrito. Las conclusiones quedaron fijadas sin alteraciones posteriores en [FASE1_INVESTIGACION_ORIGINAL.md](file:///home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/REDACCION/SECCION_04/OPENCODE/U06/FASE1_INVESTIGACION_ORIGINAL.md), con huella **SHA-256** `2da536aee6faf1f963a553d48ebe24dd3d23bab1a39a089da9cff1aac7d931c0`.
- **Independencia respecto de otros agentes:** no se consultó `CODEX/U06` ni expedientes de otros agentes en ninguna etapa. No se ejecutaron experimentos ni se modificaron el manuscrito, la bibliografía, las tablas ni las ramas Git.

---

## 2. Respuesta individual a las observaciones históricas de la segunda revisión personal

| Observación | Estado en `b339f0c5` | Dictamen tras cotejo con originales | Acción recomendada |
| --- | --- | --- | --- |
| **`178-01`** | **Resuelta** (l. 112: `\section{Integración física y estadística}`, etiqueta intacta). | Satisfactoria. | Conservar. |
| **`178-02`** | **Resuelta** (l. 115, oración 1: cinco vías de integración simplificadas). | Satisfactoria. | Conservar. |
| **`178-03`** | **Resuelta** (l. 115, oración 2: cuatro ejes de evaluación sin repetir marco teórico). | Satisfactoria. | Conservar. |
| **`179-01`** (Hettige) | **Resuelta en lo editorial** (l. 117 retiró la cláusula sobre reloj operativo y conservó el viento histórico), pero **persisten errores puntuales de contenido**. | **Error en comparador de Tablas 1–2:** `3,7 %`/`6,1 %` y `8,3 %`/`8,1 %` se calculan frente al **segundo mejor modelo de cada columna** (`AirFormer`, `GTS`, `STGCN`, `PM2.5-GNN`), no frente a `AirFormer` solo (`7,16 %`/`11,88 %` en Tabla 1). Solo en Tabla 4 (*Sudden Change*, error continuo MAE/RMSE y no detección binaria) `AirFormer` es el segundo mejor en todas las columnas. **Imprecisión en A.5:** los comparadores degradados al incluir viento son GNN/atención/ODE y modelos clásicos (sin tabla numérica publicada), no «variables tabulares». La omisión explícita de reacciones químicas figura en §5 (p. 10) y A.7 (p. 16), no en p. 3. | Corrección puntual en l. 117 (y registrar ecos en Tabla 3.2 l. 138 y §3.5 l. 155 para etapa posterior). |
| **`179-02`** (Aira) | **Resuelta en lo editorial** (l. 117 introduce directamente las tres estaciones de Buenos Aires); **cifras 100 % verificadas**, con dos correcciones puntuales menores. | Cifras exactas (`-0,34`, `-0,19`, `-0,50`, `+0,00 ± 0,02` entre 5 semillas, `+0,05 ppb`; ERA5 retrospectivo en p. 15). **Correcciones puntuales:** (a) retirar `tabla~1` de la cita (Tabla 1 p. 10 corresponde a orígenes diarios 00 h, mientras la ablación horaria figura en p. 12 y Fig. 3 p. 27); (b) corregir «informaron» → «informó» (autor único: Javier Aira). | Ajuste puntual de cita y concordancia en l. 117; conservar el resto. |
| **`179-03`** (Hinestroza-Ramírez) | **Resuelta en lo editorial** (l. 117 retiró «Conviene distinguir» y dos puntos), pero **persiste un error de contenido sobre el MFB**. | Correlación mayor, menor RMSE y redistribución vertical sin validación observacional se confirman en Figs. 11–14 (pp. 13–16). **Error en MFB:** el artículo no publica MFB medio numérico ni un sesgo medio negativo en ambos períodos; la inspección visual de Fig. 12d (p. 14) muestra que `LE-WRF` en **W2** es **predominantemente positivo** (el texto p. 14 solo indica mayor sesgo negativo en W1 que en W2). Además, WRF vs. ECMWF contrasta la **configuración meteorológica completa** (núcleo no hidrostático, GFS, física, topografía y resolución), no la resolución aislada. | Corrección puntual en l. 117 (y registrar eco en Tabla 3.2 l. 138). |
| **`RP2-180-01`** (Bertrand: CAMS/CHIMERE/IFS) | **Resuelta editorial y científicamente** (l. 119). | **Composición histórica confirmada** en §2 (pp. 5318–5319 y nota al pie 1): durante 2017–2019 el ensamble europeo CAMS (`0,1°`) era la mediana de 7 CTM (`CHIMERE`, `EMEP`, `EURAD-IM`, `LOTOS-EUROS`, `MATCH`, `MOCAGE`, `SILAM`), con meteorología superficial horaria interpolada de IFS (ECMWF). Cifras de Tabla 2 en 498 estaciones de $\mathrm{PM}_{2.5}$ (`37 %`, `31 %`, `22 %`) 100 % exactas. | Conservar l. 119 (sustituir «blancos» por «indicadores» o «variables objetivo» cuando se edite). |
| **`RP2-180-02`** (Bertrand: `Set2`, Tabla 3 y excedencias) | **Resuelta en lo editorial** (l. 121 separada en tres oraciones), pero **persisten dos errores de contenido** y una precisión de denominador. | (1) **Error en `Set2`:** en Fig. 1 (p. 5322), `Set2` deteriora principalmente a `Lm` (OLS), pero **también degrada visiblemente a `Ridge`** en $\mathrm{O}_3$ máximo diario (no es exacto decir «no así en *Ridge* o LASSO»). (2) **Precisión en Tabla 3:** `31 %` sobre basal `15,2 µg m⁻³` es exacto, pero implica un RMSE absoluto algo mayor (`10,49` vs. `10,28 µg m⁻³` en Tabla 2, basal `14,9`). (3) **Error en excedencias:** aunque solo se evalúan $\mathrm{O}_3$ (`>180 µg m⁻³`) y $\mathrm{PM}_{10}$ (`>50 µg m⁻³`), el **mejor CSI en $\mathrm{O}_3$ global diario (`0,34`) lo logra `GBM`** (Fig. 5b) y el **mejor CSI en $\mathrm{PM}_{10}$ (`0,40`) lo logra `RF` global horario** (Fig. 6d); además Bertrand et al. no atribuyen la menor detección de `RF`/`GBM` en $\mathrm{O}_3$ local (4 meses) a la «pérdida cuadrática». | Corrección puntual en las oraciones 1 y 3 de l. 121 y matiz breve en oración 2 (registrar eco en Tabla 3.2 l. 139). |

---

## 3. Síntesis cuantitativa de la auditoría (`AFIRMACIONES_AUDITADAS.tsv`)

Se auditaron **15 unidades de afirmación** (`U06-01` a `U06-15`) en [AFIRMACIONES_AUDITADAS.tsv](file:///home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/REDACCION/SECCION_04/OPENCODE/U06/AFIRMACIONES_AUDITADAS.tsv), cubriendo íntegramente los pasajes U06 de §3.4 (ll. 112–121) y sus ecos directos en Tabla 3.2 (ll. 138–139) y §3.5 (l. 155):

| Categoría de dictamen | Cantidad | Identificadores |
| --- | :---: | --- |
| **Confirmada.** | 4 | `U06-01`, `U06-02`, `U06-08`, `U06-09` |
| **Confirmada con necesidad de precisar su alcance.** | 5 | `U06-04`, `U06-05`, `U06-06`, `U06-11`, `U06-14` |
| **Interpretación propia sustentada.** | 0 | — |
| **Interpretación insuficientemente sustentada.** | 0 | — |
| **Error de atribución o contenido.** | 6 | `U06-03`, `U06-07`, `U06-10`, `U06-12`, `U06-13`, `U06-15` |
| **Pendiente por falta de evidencia.** | 0 | — |
| **Total** | **15** | `U06-01`–`U06-15` |

---

## 4. Dictamen científico independiente

Las reformas editoriales de la Etapa 2 resolvieron adecuadamente los aspectos de estructura y sobriedad señalados en `178-01` a `178-03`, `179-01` a `179-03`, `RP2-180-01` y `RP2-180-02`, y los pasajes sobre la introducción de §3.4, el diseño general de Hettige, las métricas de ablación de Aira y la composición/métricas $\mathrm{PM}_{2.5}$ de Bertrand deben **conservarse**.

No obstante, la inspección directa (textual, visual y aritmética) de los originales identificó **cuatro errores factuales puntuales en §3.4** que conviene corregir en la fase de consolidación (sin rehacer la sección):

1. **Hettige (`U06-03`, ecos `U06-13`/`U06-15`):** atribuir las reducciones de Tablas 1 y 2 (`3,7 %`/`6,1 %` y `8,3 %`/`8,1 %`) al **segundo mejor modelo de cada columna** (`AirFormer`, `GTS`, `STGCN`, `PM2.5-GNN`), reservando `AirFormer` como segundo mejor uniforme únicamente para la Tabla 4 (cambios bruscos, error continuo MAE/RMSE), y corregir la referencia de A.5 (variables auxiliares de viento en comparadores GNN/atención/ODE/clásicos, no «variables tabulares»).
2. **Aira (`U06-05`):** retirar `tabla~1` de la cita de la ablación horaria (remitir a `p. 12` y `fig. 3, p. 27`) y ajustar la concordancia a singular («informó»).
3. **Hinestroza-Ramírez (`U06-07`, eco `U06-13`):** retirar la afirmación de que WRF mantuvo un «sesgo fraccional medio negativo» en ambos períodos (Fig. 12d muestra `LE-WRF` predominantemente positivo en W2; expresar el hallazgo en términos de distribuciones por estación, con mayor sesgo negativo en W1 que en W2) y precisar que el contraste corresponde a la configuración meteorológica completa de WRF frente a ECMWF.
4. **Bertrand (`U06-10`, `U06-12`, eco `U06-14`):** corregir «no así en *Ridge* o LASSO» (Fig. 1 muestra también degradación en `Ridge` con `Set2` en $\mathrm{O}_3$), matizar el cambio de basal entre Tablas 2 y 3 (`14,9` vs. `15,2 µg m⁻³`), y sustituir «subdetección en árboles bajo pérdida cuadrática» por el resultado real de Figs. 5–6 (menor detección de `RF`/`GBM` en $\mathrm{O}_3$ local diario con 4 meses y en `RF` horario, mientras `GBM` global diario logra el mejor CSI en $\mathrm{O}_3$, `0,34`, y `RF` global horario logra el mejor CSI en $\mathrm{PM}_{10}$, `0,40`, sin diagnóstico de «pérdida cuadrática» en la fuente).
