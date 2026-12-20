# Auditoría independiente de `PROPUESTA_4_5_3.md`

**20 de diciembre de 2026.** Auditoría de escritorio, solo local, sobre copias de respaldo ya montadas. No se usó red, ni `rclone`, ni `~/gdrive_wrf_archivo`. No se modificó ningún archivo de entrada; el único archivo escrito es este informe.

**Alcance.** Fase A: extracción ciega de los dos *parfiles* de septiembre de 2024, `removed_start_manifest_20260923.txt`, `WPS/namelist.wps`, las 81 listas `IBC/*.list` y los índices directos, contrastados con `PIPELINE_CIENTIFICO_WRF_CHIMERE.md` (§§8–13, 15, 19, 21), `03_metodologia.tex` (§§4.5.1–4.5.2), `ESTADO_TESIS.md`, `PROPUESTA_4_5_2.md` y `CONSOLIDACION_4_5_2.md`, sin abrir la propuesta. Fase B: verificación de la propuesta contra esa extracción.

---

## 1. Integridad verificada

| Elemento | Valor |
|---|---|
| SHA-256 de `PROPUESTA_4_5_3.md` | `599a6a1696591bea25ed254156b1f6b541177169526e332940f5bfa2d1cb0261` |
| SHA-256 esperado | `599a6a1696591bea25ed254156b1f6b541177169526e332940f5bfa2d1cb0261` |
| Resultado | **Coincide.** La propuesta auditada es la versión designada. |

Fuentes leídas (todas de solo lectura):

| Fuente | Extensión / tamaño |
|---|---|
| `.../08_chimere_runs/chimere.par.paraguay_fnl_cams_gfas_1.sh` | 108 líneas, 2 898 B |
| `.../08_chimere_runs/chimere.par.paraguay_fnl_cams_gfas.safe_wrf_2024092419_1.sh` | 108 líneas, 2 942 B |
| `.../removed_start_manifest_20260923.txt` | 39 entradas, 3 578 B |
| `.../08_chimere_runs/WPS/namelist.wps` | 41 líneas, 1 109 B |
| `.../08_chimere_runs/IBC/*.list` | 81 archivos |
| `/tmp/wrf_audit/indice_directo_compute-0-0.txt` | 782 entradas |
| `/tmp/wrf_audit/indice_directo_cluster.txt` | 147 entradas |
| `/tmp/wrf_audit/indice_directo_pruebas.txt` | 1 entrada |
| `PIPELINE_CIENTIFICO_WRF_CHIMERE.md` | 618 líneas |
| `03_metodologia.tex` | 427 líneas |
| `ESTADO_TESIS.md` | 713 líneas |
| `PROPUESTA_4_5_2.md` / `CONSOLIDACION_4_5_2.md` | 97 / 129 líneas |

No se calcularon hashes de las fuentes de entrada distintas de la propuesta; la integridad de estas se apoya en la coincidencia de rutas, tamaños y metadatos del índice directo.

---

## 2. Reconstrucción independiente clave

### 2.1. Diferencia exacta entre los dos *parfiles* de septiembre de 2024

Ambos archivos tienen 108 líneas y coinciden en 101. El `diff -u` completo arroja **7 líneas distintas**, exactamente las que declara la propuesta (§1.2):

| Línea | Clave | `...gfas_1.sh` (2026-06-11 14:04:35) | `...safe_wrf_2024092419_1.sh` (2026-06-15 20:01:16) |
|---:|---|---|---|
| 1 | Origen declarado | `.../09_chimere_config/chimere.par.paraguay_fnl_cams_gfas` | `.../09_chimere_config/chimere.par.paraguay_fnl_cams_gfas.safe_wrf_2024092419` |
| 11 | `nproc_chimere` | `'18'` | `'24'` |
| 13 | `nproc_xios` | `'2'` | `'4'` |
| 20 | `nsconcs` | `6` | `2` |
| 21 | `nsdepos` | `24` | `2` |
| 22 | `accurmet` | `'low'` | `'full'` |
| 40 | `meteo_DIR` | `.../06_wrf/WRF_FNL_FULL` | `.../06_wrf/WRF_FNL_FULL_CHIMERE_SAFE_2024092419` |

**Inventario literal de claves (idéntico en ambos archivos salvo lo indicado).**

- **Emisiones antropogénicas:** `asurfemis='1'`, `apointemis='0'`, `emissdir='/opt/apps/chimere/projects/paraguay_fire_2024/04_data_processed/emisurf/PARAGUAY-CAMS/EMI_2024'`.
- **Biogénicas:** `iusebemis='0'`, `ilai='MOD'`, `megan_data='${bigfilesdir}/MEGAN'`.
- **Fuegos:** `iuse_firemis='1'`, `ifirevprof='1'`, `ifire2dust='0'`, `ifire2lai='0'`, `ifire2drydep='0'`, `fire_emissdir='/opt/apps/chimere/projects/paraguay_fire_2024/04_data_processed/emifires/PARAGUAY-CAMS'`.
- **Polvo, DMS, sal, liNOx, polen:** `iusedust='0'`, `icuth='1'`, `ifluxv='2'`, `ifecan='1'`, `iusedms='0'`, `iusesalt='0'`, `ilinox='0'`, `ip_ragweed='0'`, `ip_birch='0'`, `ip_grass='0'`, `ip_alder='0'`, `ip_olive='0'`, `ipolresus='0'`, `pollendir='${bigfilesdir}/POLLEN_data'`.
- **Química y aerosoles:** `mecachim='2'`, `aero='1'`, `nbins='10'`, `dmin='0.01'`, `dmax='40.0'`, `iforcut='1'`, `carb='1'`, `soatyp='med'`, `iadrydep='2'`, `resusp='1'`, `sgmodel='0'`, `imakechemprep='1'`, `istopchemprep='0'`.
- **Física / integración / transporte:** `dtphys=20`, `dtchem='20'`, `ngs='2'`, `nsu='3'`, `irs='1'`, `iadv='2'`, `iadvv='1'`, `imethod='0'`, `splitcfl='1'`, `cflmax='.8'`, `ideepconv='1'`, `urbancorr='0'`, `wrf_tstep_grid='6'`.
- **Dominio y vertical:** `dom='PARAGUAY'`, `nlevels='15'`, `pres_topdom='300'`, `pres_top1lev='998'`, `meteo='WRF'`, `metdom='d01'`, `online='0'`, `nested='no'`.
- **IC/BC:** `iusebound='1'`, `iuseini='1'`, `nest_topconc='1'`, `bcdir='${bigfilesdir}'`, `bcgas='LMDz4_INCA3_96x95x19_v2013c'`, `bcgasdt='1'`, `bcaer='LMDz4_INCA3_96x95x19_v2013c'`, `bcaerdt='1'`, `bcdust='GOCART'`, `bcdustdt='1'`.
- **Salida / reinicio:** `nsconcs=6` (P24a) vs `2` (P24b); `nsdepos=24` (P24a) vs `2` (P24b); `accurmet='low'` vs `'full'`; `chimverb='2'`, `do_clean='none'`.

**Conclusión del diff:** ninguna clave de emisiones, química, aerosoles, deposición, IC/BC, advección o física difiere. Las siete diferencias son operativas (paralelismo, frecuencia de reinicio/salida, precisión meteorológica y directorio meteorológico).

### 2.2. Cronología de septiembre de 2024 desde el índice directo

Conteos en `paraguay_fire_2024_sep2024/`:

| Tipo | Conteo | Observación |
|---|---:|---|
| `*_out.nc` | 39 | 27 etiquetados `_24`, 2 pruebas iniciales (`_1`, `_336`) y 10 bloques partidos |
| `*_dep.nc` | 39 | 27 de 84 759 136 B; 12 de 725 640 B o 84 751 164 B |
| `*_aem.nc` / `*_fem.nc` | 38 / 38 | Faltan para una corrida respecto de las 39 `_out` |
| `*_bem.nc` / `*_dem.nc` | **0 / 0** | Consistente con `iusebemis=0` / `iusedust=0` |
| `end.*.nc` reales | 1 | `end.2024093000_23_...nc`, 18 010 770 452 B |
| `end.*.nc.rclonelink` | 5 | `0300_24`, `0400_24`, `0500_24`, `0502_22`, `0612_12` |
| `*_start.nc` (manifiesto) | 39 | 36 × 122 789 202 B + `3021_2` 239 770 925 B + `0100_1` 871 266 B + `0100_336` 871 268 B |
| `wrfout` en `06_wrf/WRF_FNL_FULL_CHIMERE_SAFE_2024092419` | 33 | `00:00` hasta 2024-09-16; `19:00` desde 2024-09-16 |

**Tabla cronológica de corridas** (inicio UTC, horas, tamaños en bytes; `s/d` = sin `_start.nc` en el manifiesto):

| Inicio | h | `_out.nc` | `_dep.nc` | `_start.nc` | mtime `_out` |
|---|---:|---:|---:|---:|---|
| 2024090100 | 1 | 868 950 | 713 678 | 871 266 | 2026-06-05 10:28:18 |
| 2024090100 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-05 19:17:28 |
| 2024090100 | 336 | 2 051 131 128 | 713 680 | 871 268 | 2026-06-05 11:56:11 |
| 2024090200 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-06 01:04:05 |
| 2024090300 | 24 | **—** | **725 640** | s/d | (dep 2026-06-06 19:40:13) |
| 2024090320 | 4 | 488 400 287 | 84 751 164 | 122 789 202 | 2026-06-06 14:07:58 |
| 2024090400 | 24 | 488 400 287 | 725 640 | 122 789 202 | 2026-06-06 21:48:44 |
| 2024090404 | 20 | 2 438 039 903 | 84 759 136 | 122 789 202 | 2026-06-07 04:43:18 |
| 2024090500 | 24 | 244 695 335 | 725 640 | 122 789 202 | 2026-06-07 11:46:10 |
| 2024090502 | 22 | 2 681 744 855 | 84 759 136 | 122 789 202 | 2026-06-07 17:29:21 |
| 2024090600 | 24 | 1 463 220 095 | 725 640 | 122 789 202 | 2026-06-07 20:59:55 |
| 2024090612 | 12 | 1 463 220 095 | 84 759 136 | 122 789 202 | 2026-06-08 00:02:10 |
| 2024090700 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-08 06:56:59 |
| 2024090800 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-08 12:30:28 |
| 2024090900 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-08 20:16:01 |
| 2024091000 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-09 06:14:32 |
| 2024091100 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-09 16:19:40 |
| 2024091200 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-10 02:23:03 |
| 2024091300 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-10 09:57:52 |
| 2024091400 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-10 15:53:19 |
| 2024091500 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-10 22:55:44 |
| 2024091600 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-11 21:18:13 |
| 2024091700 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-12 04:21:34 |
| 2024091800 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-12 11:08:21 |
| 2024091900 | 24 | 732 105 239 | 725 640 | 122 789 202 | 2026-06-12 13:08:25 |
| 2024091906 | 18 | 2 194 334 951 | 84 759 136 | 122 789 202 | 2026-06-12 18:32:15 |
| 2024092000 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-13 00:23:58 |
| 2024092100 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-13 07:50:13 |
| 2024092200 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-13 15:08:22 |
| 2024092300 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-13 22:29:18 |
| 2024092400 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-14 06:08:16 |
| 2024092500 | 24 | 2 681 744 855 | 725 640 | 122 789 202 | 2026-06-14 11:24:34 |
| 2024092518 | 6 | 732 105 239 | 84 751 164 | 122 789 202 | 2026-06-14 13:23:02 |
| 2024092600 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-14 18:34:34 |
| 2024092700 | 18 | 2 194 334 951 | 84 759 136 | 122 789 202 | 2026-06-14 22:31:16 |
| 2024092718 | 6 | 732 105 239 | 84 751 164 | 122 789 202 | 2026-06-14 23:42:46 |
| 2024092800 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-15 03:32:04 |
| 2024092900 | 24 | 2 925 449 823 | 84 759 136 | 122 789 202 | 2026-06-15 07:33:13 |
| 2024093000 | 23 | 2 559 892 379 | 725 640 | 122 789 202 | 2026-06-15 17:36:27 |
| 2024093021 | 2 | 478 478 628 | 84 751 164 | 239 770 925 | 2026-06-15 20:41:39 |

**Huecos y solapamientos.**

- **Hueco real de 20 h el 03/09:** la corrida `2024090300_24` no tiene `_out.nc` (solo `_dep.nc`, 725 640 B); `2024090320_4` cubre únicamente 20:00–24:00. No hay salida entre el 03/09 00:00 y las 20:00.
- **Hueco final de 1 h:** la última corrida (`2024093021_2`) termina el 30/09 a las 23:00 UTC, mientras la Tabla 4.4 de §4.5.1 declara el período 01/09–01/10 (fin exclusivo, 00:00). La propuesta menciona el cierre a las 23:00 pero no lo contrasta con la tabla.
- **Solapamientos nominales:** 04/09 (04–24), 05/09 (02–24), 06/09 (12–24), 19/09 (06–24), 25/09 (18–24), 27/09 (18–24; coexisten `2700_18` y `2718_6`, y `2700_24` sin salida) y 30/09 (21–23).
- **Bloques `_24` truncados:** sus `_out.nc` coinciden byte a byte con la corrida de continuación y su `_dep.nc` es 725 640 B: `0400_24` (4 h), `0500_24` (2 h), `0600_24` (12 h), `1900_24` (6 h) y `2500_24` (22 h). La coincidencia de tamaños es evidencia fuerte, pero la duración efectiva no consta en un registro.
- **Corridas `_24` sin salida:** `0300_24` (solo `_dep`), `2700_24` (solo listas) y `3000_24` (solo `INI_CONCS.2024093000_24.list`).
- **Arranques iniciales:** `0100_1` (868 950 B de salida) y `0100_336` (2 051 131 128 B para 14 días) están claramente truncados; sus `_start.nc` son de ~0,87 MB frente a 122,79 MB del bloque diario. La lista `INI_CONCS.2024090100_360.list` está vacía y no tiene corrida asociada.

**Acotamiento por marcas horarias.**

- `P24b` se escribió el 2026-06-15 a las 20:01:16. Todas las salidas anteriores terminan a las 17:36:27; la única posterior es `2024093021_2` (20:41:39). Si las marcas son de creación y no de copia, `P24b` **solo pudo** intervenir en `2024093021_2`. La propuesta dice que no es posible acreditarlo; es correcto en sentido estricto, pero puede afirmarse como condicional.
- `P24a` se escribió el 2026-06-11 a las 14:04:35, entre las salidas de `2024091500_24` (06-10 22:55) y `2024091600_24` (06-11 21:18). No permite atribuir las corridas anteriores a ese archivo: pudieron usar una copia previa no preservada. Sí permite sostener que las corridas del 16/09 al 30/09 pudieron usar `P24a`.
- **No es concluyente** para atribuir cada ventana a un *parfile*; solo acota el extremo final.

**Comparación de tamaños típicos `_out.nc` (sep2024 vs. 2019–2020).**

| Estadístico | 2019–2020 (n=113) | sep2024 (n=39) |
|---|---:|---:|
| Mediana | 11 102 944 474 B (~11,10 GB) | 2 925 449 823 B (~2,93 GB) |
| Mínimo | 10 766 152 896 B | 868 950 B |
| Máximo | 11 334 857 690 B | 2 925 449 823 B |

La mediana de `_dep.nc` es 196 762 412 B en 2019–2020 y 84 759 136 B en sep2024. La diferencia ~3,8× en `_out.nc` no se explica por las claves del *parfile* (ambas campañas usan `accurmet='low'` en el caso estándar de 2024); apunta a una configuración de salida/XIOS o a un conjunto de variables distinto, pendiente de verificar.

### 2.3. Resumen de `IBC/*.list` y del manifiesto de `_start.nc`

| Elemento | Resultado literal |
|---|---|
| Total de listas | 81 |
| `BOUN_CONCS.*.list` | 38 (260–262 B); cada una declara `2` y referencia su propio `.nc-gas` y `.nc-aer` |
| `INI_CONCS.*.list` | 43: 4 de 0 B (`2024090100_1`, `_24`, `_336`, `_360`) y 39 de 105–106 B |
| Listas `INI` no vacías | Apuntan a un único `end.*.nc` |
| Autorreferencias | 10: `0320_4`, `0404_20`, `0502_22`, `0612_12`, `1906_18`, `2518_6`, `2700_18`, `2718_6`, `3000_23`, `3021_2` apuntan a su propio `end.*` |
| `end.*` reales / `.rclonelink` | 1 / 5 |
| `.nc-gas` / `.nc-aer` de `BOUN` | 38 / 38 (6 070 630 993 B / 34 023 513 891 B en total) |
| `.nc-gas` / `.nc-aer` de `INI` | 38 / 38 (3 209 565 686 B / 17 928 606 336 B en total) |
| Tamaño por archivo `INI` | 84 462 254–84 462 255 B (`.nc-gas`) y 471 805 429–471 805 430 B (`.nc-aer`) |

**Manifiesto (`removed_start_manifest_20260923.txt`).** 39 entradas: 36 bloques con 122 789 202 B, el segmento final `2024093021_2` con 239 770 925 B, y las pruebas `0100_1` (871 266 B) y `0100_336` (871 268 B). No hay `_start.nc` para `2024090300_24`. Las marcas van del 2026-06-05 10:28 al 2026-06-15 20:41.

### 2.4. `WPS/namelist.wps` frente a §4.5.1

| Parámetro | `namelist.wps` local | §4.5.1 (`03_metodologia.tex`) | `PIPELINE` 2019–2020 (l. 95) | Coincidencia |
|---|---|---|---|---|
| `map_proj` | `lambert` | cónica conforme de Lambert | Lambert | Sí |
| `ref_lat`, `ref_lon` | −23,5; −58,5 | 23,5° S; 58,5° O | — | Sí |
| `stand_lon` | −58,5 | — | — | Consistente |
| `truelat1`, `truelat2` | **−23,5; −23,5** | **15° S; 30° S** | **−15; −30** | **No** |
| `dx`, `dy` | 9 000 m | 9 km | 9 km | Sí |
| `e_we`, `e_sn` | 220; 200 | 220×200 escalonados → 219×199 celdas | 219×199 | Sí |
| Fechas | 2024-09-30 21:00 → 23:00 | Septiembre 2024, 01/09–01/10 | — | Ventana final de 2 h |

**Evaluación.** Los 2019–2020 documentados en el expediente rector usan −15/−30, que es lo que recoge §4.5.1. El único `namelist.wps` local de 2024 usa −23,5/−23,5. Esto **no demuestra por sí solo** que §4.5.1 sea incorrecta: el archivo cubre solo la ventana final de 2 h, su fecha es el mismo minuto que el *parfile* `safe_wrf` y podría ser una copia editada para ese tramo. Pero **contradice la afirmación de configuración única** para la campaña 2024 y no puede quedar sin verificación.

**Decisión:** requiere **verificación previa en el cluster**. Si se confirma que los `namelist.wps` de 2024 usaron −23,5/−23,5, hay que **reabrir §4.5.1** (paralelos estándar y alcance de la configuración única). **§4.5.2 no requiere reapertura**, porque no declara parámetros de proyección. Si el archivo resulta ser un artefacto del último tramo, bastará una nota acotada en §4.5.1.

---

## 3. Tabla de hallazgos

| ID | Severidad | Sección / línea | Evidencia literal | Corrección requerida |
|---|---|---|---|---|
| **H-01** | **CRÍTICO** | §3, línea 98 | «no existen `chim_*_2024090300_24_out.nc` (ni `_aem/_fem/_dep/_start`) en `indice_directo_compute-0-0.txt`…» | Sí existe `chim_paraguay_fnl_cams_gfas_2024090300_24_dep.nc` (725 640 B; 2026-06-06 19:40:13). Redactar: «no existen `_out`, `_aem` ni `_fem`; sí existe `_dep.nc` de 725 640 B; el `_start.nc` no figura en el manifiesto». |
| **H-02** | **MAYOR** | §2.5, línea 90 | «39 `*_out.nc` … (24 bloques de 24 h + pruebas iniciales … + días partidos …)» | Hay **27** archivos etiquetados `_24`, no 24. La descomposición 24 + 2 + 10 = 36 no suma 39. Usar 27 + 2 + 10 = 39, o justificar explícitamente qué tres bloques se reclasifican. |
| **H-03** | **MAYOR** | §3, línea 101 | «el 25 de septiembre coexisten … solapando 18–22 UTC» | Las ventanas nominales `2500_24` (25/09 00:00–26/09 00:00) y `2518_6` (25/09 18:00–26/09 00:00) solapan **18–24 UTC**. El tramo 18–22 supone que `2500_24` se truncó a las 22 h por el tamaño de su `_out`; debe declararse como inferencia, no como hecho. |
| **H-04** | **MAYOR** | §3, línea 101; §2.5 | «…cerrando a las 23:00 UTC del 30 de septiembre» | No se advierte que la Tabla 4.4 de §4.5.1 declara el fin 01/10/2024 00:00 (fin exclusivo). Documentar el hueco de 1 h o corregir la tabla; la nota de §4.5.1 ya lo marca pendiente, pero la propuesta debe señalarlo como discrepancia. |
| **H-05** | **MAYOR** | §2.4, línea 81; §4, línea 120 | «`resusp=1` Loosmore» atribuido a `PIPE §13` | El expediente rector §13 solo dice `resusp=1` («resuspensión PPM»); no menciona «Loosmore» en ninguna sección. Atribuirlo al código/CHEMPREP o eliminarlo; no citar §13 como fuente del nombre. |
| **H-06** | **MAYOR** | §4, líneas 114 y 116 | «Las emisiones antropogénicas se incorporaron a partir del inventario global mensual CAMS-GLOB-ANT v6.2…»; «CAMS GFAS v1.2…» | Las versiones están documentadas solo para 2019–2020. Para 2024 únicamente consta la ruta `EMI_2024` y `fire_emissdir=PARAGUAY-CAMS`; no hay archivos ni logs. La matriz (§2.1) lo marca pendiente, pero la prosa lo afirma para ambas campañas. Cualificar por campaña. |
| **H-07** | **MAYOR** | §4, línea 116 | «…se modularon a resolución horaria para su consumo por CHIMERE» | El perfil diurno se define en `emiFIRES`, no en el *parfile*; para 2024 no se conserva su configuración. El perfil gaussiano solo está documentado para 2019–2020 (`PIPE §9.2`). Acotar a la campaña histórica o marcar como no verificado. |
| **H-08** | **MAYOR** | §4, línea 122 | «El estado químico inicial en arranques en frío se obtuvo mediante la interpolación tridimensional de dichas climatologías —como en la inicialización de septiembre de 2024 a las 00:00 UTC del 1 de septiembre [baezrincon2026argencon]» | `INI_CONCS.2024090100_24.list` mide **0 B** y no existe par `INI_CONCS.2024090100_24*_nc-gas/.nc-aer` en el índice. La afirmación sobre 2024 no es verificable localmente y la cita remite a ARGENCON. Sustituir por una formulación condicional o limitarla a 2019–2020. |
| **H-09** | **MAYOR** | §4, líneas 122 y 135 | «…entre bloques consecutivos de un mismo período la continuidad química se mantuvo mediante archivos de reinicio del modelo» | De 39 listas `INI` no vacías, 10 apuntan a su propio `end.*` (no al bloque anterior), 1 (`3000_24`) apunta a un `end` inexistente y 4 listas del 01/09 están vacías. La continuidad no es uniforme en 2024. Cualificar: «en los bloques encadenados verificables» y remitir la excepción a la limitación pendiente. |
| **H-10** | **MENOR** | §3, línea 97 | «…y corridas iniciales abortadas» | No consta aborto en un registro; se observan salidas truncadas y listas vacías. Usar «incompletas/truncadas» salvo que un log lo confirme. |
| **H-11** | **MENOR** | §2.5, línea 89 | «38+38 `INI_CONCS.*.nc-gas/.nc-aer` (84,5 MB y 471,8 MB)» | Las cifras son tamaños **por archivo** (84 462 254–84 462 255 B y 471 805 429–471 805 430 B), no totales. Aclararlo: totales ≈3,21 GB y ≈17,93 GB. |
| **H-12** | **MENOR** | §4, línea 120 | «aerosoles orgánicos secundarios bajo un esquema de oxidación intermedia de un paso» | `soatyp='med'` es lo único documentado en el *parfile*; «un paso» no aparece en las fuentes locales citadas. Trazarlo al código o retirarlo. |
| **H-13** | **MENOR** | §3, línea 103 | «…no es posible acreditar si `safe_wrf_2024092419` intervino únicamente en `2024093021_2` o también en bloques previos» | Con las marcas preservadas, `P24b` (20:01:16) es posterior a todas las salidas previas (última 17:36:27) y anterior a `3021_2` (20:41:39). Puede afirmarse: «solo pudo intervenir en `3021_2`, si las marcas son de creación». Mantener la cautela solo como condicional. |
| **H-14** | **MENOR** | §3, línea 100 | «Días partidos con bloque truncado + continuación» | «Truncado» se infiere de la igualdad de tamaños entre el bloque `_24` y la continuación, no de un registro. Añadir la base de la inferencia en una nota. |

No se han incluido como hallazgos de la propuesta las discrepancias que esta reporta correctamente (por ejemplo, `truelat1/2`), aunque su consecuencia sobre §4.5.1 se evalúa en §2.4 y §5.

---

## 4. Evaluación de la prosa propuesta para §4.5.3

**Fortalezas.**

- Continúa el registro de §4.5.2: prosa directa, sin rutas operativas, sin identificadores de *namelist* en el cuerpo y con una tabla breve.
- La distinción entre campañas en el párrafo de fuentes naturales (l. 118) es el mejor tramo: separa explícitamente MEGAN y polvo local activos en 2019–2020 y desactivados en 2024, y mantiene las fuentes inactivas comunes. Está respaldada por ambos *parfiles* y por el expediente histórico.
- La descripción del mecanismo y del módulo seccional, de la deposición seca y de las familias de PM es coherente con §§12–13 del expediente.
- No introduce identificadores `diurn`, `nsconcs` ni rutas: correcto para el manuscrito.

**Riesgos de sobreafirmación.**

1. **Versión y año base de los inventarios (H-06).** La prosa presenta CAMS-GLOB-ANT v6.2 y GFAS v1.2 como la configuración de las emisiones sin distinguir que para 2024 solo consta la ruta. Debe decirse «para 2019–2020» y, para 2024, «la rama superficial permaneció activa con el inventario alojado en `EMI_2024`, cuya versión y año de referencia no se pudieron verificar localmente».
2. **Perfil diurno de fuegos (H-07).** «Se modularon a resolución horaria» es cierto en el producto histórico; en 2024 depende de un `emiFIRES` no preservado. Acotarlo.
3. **Inicialización de 2024 (H-08).** La mención «como en la inicialización de septiembre de 2024 a las 00:00 UTC del 1 de septiembre» no está probada por los archivos: la lista `INI` de esa hora está vacía. Es una inferencia, no un dato.
4. **Continuidad por reinicios (H-09).** Las autorreferencias y listas vacías impiden afirmar una cadena homogénea en 2024. La frase debe acotarse.
5. **Rol de `safe_wrf_2024092419`.** La prosa **no lo menciona**, lo cual es correcto: es un detalle operativo que no debe entrar en la subsección. Pero la omisión no debe convertirse en una afirmación implícita de homogeneidad del mes. Si se describe la campaña 2024 como un mes continuo, conviene respaldarlo con la regla de ensamblaje, que todavía no está acreditada.
6. **Diferencias 2019–2020 vs. sep2024.** La prosa solo destaca las fuentes naturales. No menciona otras diferencias observadas en los *parfiles* (frecuencia de reinicio/salida y precisión meteorológica), que son operativas y probablemente no corresponden al manuscrito; si se menciona el tamaño de salida o la frecuencia, habrá que hacerlo con la misma distinción de campañas.
7. **Cierre del período.** Si §4.5.3 describe la campaña 2024 completa, debe alinearse con el cierre efectivo a las 23:00 del 30/09 o con la corrección de la Tabla 4.4 (H-04).

**Ajustes sugeridos (sin reescribir la sección).**

- Añadir «en la campaña histórica» al inventario y al perfil diurno; reservar para 2024 lo acreditado por el *parfile* (activación superficial y de fuegos, IC/BC mensuales) y las ausencias.
- Reemplazar la inicialización de 2024 por una formulación condicional o eliminarla hasta recuperar logs.
- Acotar la continuidad: «en los tramos encadenados mediante `end.*` verificables».
- Mantener la tabla con la fila de fuentes naturales tal como está; es la que mejor separa campañas.

---

## 5. Veredicto preliminar para Codex

**REQUIERE CORRECCIONES.**

La propuesta es sólida en la identificación de los *parfiles*, en la matriz de parámetros y en la distinción de fuentes naturales entre campañas. Sin embargo:

- contiene un **error factual** (H-01: `_dep.nc` del 03/09 declarado inexistente);
- presenta como hechos varias **inferencias no acreditadas** (H-03, H-08, H-09) y **atribuye a fuentes locales datos que no contienen** (H-05);
- mantiene una **descomposición numérica incorrecta** de las 39 salidas (H-02);
- no advierte el **cierre a las 23:00** frente a la Tabla 4.4 de §4.5.1 (H-04);
- y en la prosa atribuye a 2024 versiones de inventario, perfiles y continuidad que solo están documentados para 2019–2020 (H-06 a H-09).

**Comprobaciones pendientes cuando `cluster` y `compute-0-0` vuelvan en línea** (lista acotada):

1. **`WPS/namelist.wps` de 2024:** recuperar todos los namelists y `geogrid.log`; resolver `truelat1/2 = −23,5` frente a −15/−30 y decidir si §4.5.1 se reabre (§2.4).
2. **`09_chimere_config` y logs de ejecución:** atribuir cada ventana a `P24a`, `P24b` u otro *parfile*; confirmar `-restart`, el calentamiento y la regla de ensamblaje del mes.
3. **Inventarios 2024:** versión y año base de `EMI_2024`; archivos diarios GFAS; configuración de `emiSURF` y `emiFIRES`; perfil diurno efectivo.
4. **Tablas `CHEMPREP` y cabeceras de `_out.nc` de 2024:** `SPECIES`, `FAMILIES`, límites de bins, variables XIOS y causa de la diferencia ~2,93 GB vs. ~11,10 GB.
5. **Cadena de reinicios:** listas `INI` vacías del 01/09, autorreferencias de los 10 segmentos, ausencia de salida del 03/09, cierre a las 23:00 del 30/09 y `INI_CONCS.2024093000_24.list` sin corrida.
6. **Configuración 2019–2020 por episodio:** confirmar `iusebemis=1`, `iusedust=1` e `ifire2dust=1` en E01–E15, y la `resuspensión` efectiva (H-05).
7. **ARGENCON 2026:** verificar qué afirma exactamente sobre la inicialización de 2024 y sobre los inventarios usados, antes de conservar las citas de H-06 y H-08.

---

*Informe de auditoría únicamente. No se redactan `DICTAMEN_4_5_3.md` ni `CONSOLIDACION_4_5_3.md`; quedan para Codex.*
