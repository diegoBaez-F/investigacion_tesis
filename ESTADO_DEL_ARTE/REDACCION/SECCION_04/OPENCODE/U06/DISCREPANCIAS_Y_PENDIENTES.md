# Discrepancias, hallazgos internos y pendientes — U06 (§3.4)

## 1. Correcciones puntuales necesarias en §3.4 (commit `b339f0c5eb2519bf79e795325b604ecad1ca56d6`)

1. **Hettige et al. (2024) — Comparador de las Tablas 1 y 2 (`U06-03`, l. 117):**
   - El manuscrito atribuye `3,7 %` / `6,1 %` (datos completos 7:1:2) y `8,3 %` / `8,1 %` (régimen escaso 3:1:6) al comparador único *AirFormer*.
   - **Realidad verificada (Tablas 1–2, pp. 7–8):** esos promedios corresponden al **segundo mejor modelo de cada columna** (`AirFormer`, `GTS`, `STGCN` y `PM2.5-GNN` en Tabla 1; `AirFormer`, `GTS` y `STGCN` en Tabla 2). Frente a *AirFormer* exclusivamente, la Tabla 1 promediaría `7,16 %` en MAE y `11,88 %` en RMSE. Solo en la **Tabla 4** (*Sudden Change*, pp. 15–16, `6,2 %` MAE y `4,6 %` RMSE —errores continuos de concentración, no detección binaria de episodios—) *AirFormer* es el segundo mejor en las cuatro columnas.
2. **Hettige et al. (2024) — Ensayo de viento en Apéndice A.5 y localizador de química (`U06-04`, l. 117):**
   - A.5 (p. 15) informa cualitativamente (sin tabla de errores) que los comparadores salvo `PM2.5-GNN` empeoraron al incorporar viento como variables auxiliares; esos comparadores son redes sobre grafos/atención (`DCRNN`, `STGCN`, `GMAN`, `GTS`, `AirFormer`), ODE neuronales y modelos clásicos, **no «variables tabulares auxiliares»**.
   - La omisión explícita de reacciones químicas la declaran los autores en **§5 (p. 10) y A.7 (p. 16)**, mientras p. 3 solo presenta la ecuación de continuidad sin emisiones ni deposición.
3. **Aira (2026) — Localizador `tabla~1` y concordancia de autor único (`U06-05`, l. 117):**
   - La ablación horaria (`-0,34`, `-0,19`, `-0,50`, `+0,00 ± 0,02 ppb`) corresponde a **p. 12 y Fig. 3 (p. 27)** ($n = 25\,245$), no a la **Tabla 1 (p. 10)** (orígenes diarios comunes a las 00 h, $n = 1\,025$).
   - Al ser un preprint de **autor único (Javier Aira)**, corresponde «informó» en lugar de «informaron».
4. **Hinestroza-Ramírez et al. (2023) — Signo del MFB y alcance de la comparación WRF vs. ECMWF (`U06-07`, `U06-06`, l. 117):**
   - El manuscrito afirma que WRF mantuvo un «sesgo fraccional medio negativo (más acusado en el primer período)». El artículo no publica medias numéricas de MFB ni de RMSE (solo histogramas por estación en Fig. 12, p. 14), y la inspección visual de **Fig. 12d** demuestra que `LE-WRF` en **W2** es **predominantemente positivo** (modas en `[0,0, +0,2]`), limitándose el texto (p. 14) a notar un mayor sesgo negativo en W1 que en W2.
   - Conviene precisar que comparar WRF (`1,1 km`, no hidrostático, GFS, parametrizaciones propias) con ECMWF (`0,07°`, hidrostático) evalúa la **configuración meteorológica completa** y no el efecto aislado de la resolución horizontal.
5. **Bertrand et al. (2023) — Degradación con `Set2` en `Ridge`, denominadores de Tabla 3 y detección de excedencias (`U06-10`, `U06-11`, `U06-12`, l. 121):**
   - **Sensibilidad `Set2` (`U06-10`):** en Fig. 1 (p. 5322), `Set2` degradó principalmente a `Lm` (OLS), pero **también elevó visiblemente el RMSE de `Ridge`** en $\mathrm{O}_3$ máximo diario (no es exacto afirmar «no así en *Ridge* o LASSO»).
   - **Tablas 2 y 3 (`U06-11`):** el `31 %` de RF global en $\mathrm{PM}_{2.5}$ máximo diario en Tabla 3 se calcula sobre un basal `Raw` mayor (`15,2` frente a `14,9 µg m⁻³` en Tabla 2), implicando un RMSE absoluto levemente superior (`10,49` vs. `10,28 µg m⁻³`).
   - **Excedencias (`U06-12`):** la afirmación «evidenciando subdetección en árboles bajo pérdida cuadrática» es inexacta. En Figs. 5–6 (pp. 5326–5327), **`GBM` global diario obtuvo el mejor CSI en $\mathrm{O}_3$ (`0,34`)** y **`RF` global horario obtuvo el mejor CSI en $\mathrm{PM}_{10}$ (`0,40`)**; la menor detección de árboles se concentra en $\mathrm{O}_3$ local diario (4 meses de verano) y `RF` horario, y Bertrand et al. nunca atribuyen ese resultado a la «pérdida cuadrática».

---

## 2. Ecos en Tabla 3.2 y §3.5 (registrados para Etapa 4, sin modificar ahora)

- **Tabla 3.2 (`U06-13`, l. 138):** reproduce «frente a AirFormer» para el `6,1 %`, «comparadores tabulares» y «persiste MFB negativo con WRF».
- **Tabla 3.2 (`U06-14`, l. 139):** fusiona «bajo MSE» en la celda compartida con Bertrand et al.
- **§3.5 (`U06-15`, l. 155):** reproduce «frente al comparador externo AirFormer» y «concatenar viento».

---

## 3. Incertidumbres y limitaciones de los propios originales (registro interno)

1. **Hettige et al. (2024):** (a) no publican cifras numéricas del ensayo con viento en los comparadores de A.5; (b) diferencias de $\pm 0{,}01$ a $\pm 0{,}09\text{ pp}$ entre porcentajes impresos y recalculados por redondeo a dos decimales de los errores; (c) en §3.3 (p. 5) fijan $k = 0{,}1$ pero en §3.4 (p. 6) incluyen $k$ en los parámetros entrenables $\phi$; (d) errata editorial en A.2 (p. 13) al describir $W_p$ como «distance based»; (e) la partición `3:1:6` cambia simultáneamente el tamaño de entrenamiento y el período de prueba (`60 %` vs. `20 %`).
2. **Aira (2026):** (a) prepublicación (*Research Square*, 19 ago. 2026) aún no revisada por pares; (b) los archivos suplementarios (*Online Resources 1–4*, incluyendo Tabla S12) no residen en la biblioteca local; (c) la evaluación es retrospectiva sobre un solo año retenido (2025) con reanálisis ERA5.
3. **Hinestroza-Ramírez et al. (2023):** (a) no tabulan valores numéricos agregados de MFB, RMSE o CF por período ni especifican el inventario antropogénico local de D4 en Tabla 3; (b) inconsistencias editoriales menores: GMTED2010 aparece a `0,002° ≈ 220 m` en texto (p. 5) y `2 km × 2 km` en Tabla 3 (p. 6); p. 5 remite a Tabla 3 para la resolución espacial de WRF cuando esta figura en Tabla 1; Tabla 2 omite el esquema de cúmulos Kain–Fritsch citado en el texto (p. 5).
4. **Bertrand et al. (2023):** (a) Tablas 2–3 reportan únicamente reducciones porcentuales enteras respecto de basales `Raw` con un decimal, imponiendo intervalos de redondeo de $\pm 0{,}06$ a $\pm 0{,}11\,\mu\mathrm{g}\,\mathrm{m}^{-3}$ al reconstruir RMSE absolutos; (b) los basales `Raw` difieren entre Tablas 2 y 3 (p. ej., `14,9` vs. `15,2` en $\mathrm{PM}_{2.5}$ máx. diario) sin explicitar el conteo exacto de pares de cada tabla; (c) errata menor en el superíndice de la nota al pie de `Day of week` en la fila `Set2` de Tabla 1 (`a` en lugar de `b`).

---

## 4. Preservación de Fase 1 y estado de repositorios

- `FASE1_INVESTIGACION_ORIGINAL.md`: inmutable desde antes de consultar `b339f0c5`; huella SHA-256 fijada: `2da536aee6faf1f963a553d48ebe24dd3d23bab1a39a089da9cff1aac7d931c0`.
- `/home/dbaez/tesis_maestria`: sin modificaciones al manuscrito, bibliografía, tablas, §3.5, `AGENTS.md`, `ESTADO_TESIS.md` ni PDF anotado.
- `/home/dbaez/investigacion_tesis`: rama activa `infraestructura-colab` intacta, sin cambios de rama, commits ni pushes; `CODEX/U06` no consultado.
