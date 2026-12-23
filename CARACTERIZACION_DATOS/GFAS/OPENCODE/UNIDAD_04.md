# UNIDAD 04 — Procesamiento de GFAS e incorporación de sus emisiones en CHIMERE

**Corte:** 9 de diciembre de 2026.
**Ámbito:** cadena GFAS v1.2 → emiFIRES → `EMISf` → CHIMERE `_fem` para los episodios E01–E15.
**Carácter:** solo lectura. No se descargaron datos, no se ejecutaron simulaciones, no se modificaron datos originales y no se hizo commit.

**Etiquetas:** **[V]** verificado directamente en código, archivos o configuración; **[D]** documentación/inventario previo; **[I]** inferencia.

---

## 1. Resumen ejecutivo

1. **La cadena documentada tiene cuatro etapas:** GFAS crudo → filtrado/recorte → remuestreo y conversión → agregación química → CHIMERE. **[V]**
2. **GFAS crudo es diario y en `kg m⁻² s⁻¹`.** emiFIRES lo convierte a `g cm⁻² s⁻¹` (factor 0,1) y luego a `molecule cm⁻² s⁻¹` con la matriz de agregación. **[V]**
3. **La agregación usa `AGGREGATION_melchior`:** 42 especies modelo, masas molares, tasas de reacción y coeficientes por especie cruda. **[V]**
4. **El `EMISf` es un producto diario con 24 valores horarios y 42 especies**, en una lista dispersa de 42.710/42.719 “sources” sobre la malla 219×199. **[D]**
5. **CHIMERE activa el fuego con `iuse_firemis=1` y lo verticaliza con `ifirevprof=1`**, además de `ifire2dust=1`, `ifire2lai=0` e `ifire2drydep=0`. **[V]**
6. **La salida `_fem` es 3D (15 niveles) y contiene solo las 42 especies**, no los diagnósticos de altura o FRP. **[D]**
7. **La FRP se usa para derivar `relsurf`/`cumburntarea`**, no para escalar directamente las emisiones. **[V]**
8. **El código aplica un perfil diurno aunque el parámetro `diurn` vale 0**; el flag no se lee en `sectoremis_cams.F90`. **[V]**
9. **Cuatro variables crudas no se usan:** `tcfire`, `nmhcfire`, `injh` y `apb`. **[V]**
10. **La versión del producto (`EMISf v2022`) no coincide con la del código disponible (`emiFIRES_CAMSv2023r2`)**; la cadena exacta de producción no está completamente documentada. **[D]/[I]**

---

## 2. Cadena documentada

```
GFAS v1.2 (ADS)
  GRIB mensual, 0,1°, diario, kg m⁻² s⁻¹
        │
        │  readCAMSfiresCDF / readfire_netcdf_daily
        ▼
FiresFilt_<especie>_<fecha><hora>
  ascii, solo celdas > 0, recortado al dominio CHIMERE
        │
        │  src2chimere4fires
        ▼
FiresFlux_<especie>_<fecha><hora>
  malla 219×199, g cm⁻² s⁻¹, promedio por celda
        │
        │  sectoremis_cams + AGGREGATION_melchior
        ▼
EMISf_PARAGUAY_YYYYMMDD.nc
  219×199, 24 h, 42 especies, molecule cm⁻² s⁻¹
        │
        │  CHIMERE (iuse_firemis=1, ifirevprof=1)
        ▼
chim_..._fem.nc
  219×199×15, 24 h, 42 especies, verticalizado
```

**Lectura [V]:** el diagrama se reconstruye a partir de `01_emifireCAMS.sh`, `readCAMSfiresCDF.F90`, `src2chimere4fires.F90`, `sectoremis_cams.F90` y `AGGREGATION_melchior`.

---

## 3. Etapa 1 — Lectura y filtrado de GFAS

### 3.1 Entrada del código

`readCAMSfiresCDF.F90` espera, para cada día:

```text
$FIREDIR/cams_gfas_YYYYMMDD.nc
```

con dimensiones `longitude`, `latitude`, `time` y variables con los nombres de `CAMS_specieslist.txt` (`tpmfire`, `pm2p5fire`, ..., `apt`, `mami`). Es la vía `irun=2` (“analysis NetCDF”) de `emifireCAMS.par`. **[V]**

> **Importante:** la colección local es GRIB mensual. El código emiFIRES lee NetCDF diarios, no GRIB. La colección GRIB local es una **reconstrucción compatible** de las variables GFAS; no se ha verificado que sea el archivo de entrada exacto que produjo el `EMISf` del clúster. **[V]/[I]**

### 3.2 Transformaciones

| Operación | Detalle | Etiqueta |
|---|---|---|
| Longitud | Pasa de `[0:360]` a `[-180:180]` | [V] |
| Latitud | Invierte de norte→sur a sur→norte | [V] |
| Recorte | Limita al dominio CHIMERE con margen de 0,1° | [V] |
| Filtro | Escribe solo celdas con valor `> 0` | [V] |
| Unidades | **No convierte**; conserva `kg m⁻² s⁻¹` | [V] |
| Tiempo | Si el dato es diario, copia el valor a las 24 horas | [V] |
| Salida | `FiresFilt_<pol>_<YYYYMMDD><HH>` en ascii | [V] |

**Lectura [V]:** el filtrado de ceros reduce el número de celdas y hace manejable el remuestreo. No hay interpolación temporal en esta etapa: el valor diario se replica.

---

## 4. Etapa 2 — Remuestreo y superficie de fuego

### 4.1 Remuestreo

`src2chimere4fires.F90`:

| Aspecto | Valor | Etiqueta |
|---|---|---|
| Entrada | `FiresFilt_*` en 0,1° | [V] |
| Salida | `FiresFlux_*` en 219×199 | [V] |
| Peso | Uso del suelo (`usgs`) y pesos de celda | [V] |
| Conversión de especies reactivas | `kg m⁻² s⁻¹ → g cm⁻² s⁻¹` × 0,1 | [V] |
| Variables no reactivas | Promedio de valores válidos, sin ×0,1 | [V] |
| Salida | Ascii `nx ny valor` | [V] |

La constante es explícita:

```fortran
real(kind=iprec), parameter :: kgm2TOgcm2 = 0.1d+00
```

La conversión `kg m⁻² s⁻¹ → g cm⁻² s⁻¹` es correcta: 1 kg = 10³ g y 1 m² = 10⁴ cm², luego 10³/10⁴ = 0,1. **[V]**

### 4.2 Superficie de fuego a partir de FRP

Para cada día:

```fortran
xmax = 10.
ymax = 1.
loc_frpsurf(nx,ny) = FRP(nx,ny) * ymax / xmax
```

Luego acumula `relsurfhrc` sobre la malla CHIMERE, con tope 1 por celda, y escribe `FiresFlux_relsurf_*`. **[V]**

- `xmax=10`, `ymax=1` implica que **10 W m⁻² se trata como 100 %** de superficie.
- El comentario del código dice “FRPmax=50 W m⁻² representa 100 %”; hay una discrepancia de factor 5 entre comentario y código. **[V]**
- `relsurf` se convierte en `cumburntarea` ([0:1]) en `EMISf`.
- La FRP no multiplica las emisiones de especies; solo construye esta superficie diagnóstica.

---

## 5. Etapa 3 — Agregación química y `EMISf`

### 5.1 Matriz de agregación

`sectoremis_cams.F90` lee `AGGREGATION_melchior`:

- 42 especies modelo.
- Masa molar por especie.
- Tasa de reacción por especie.
- Coeficientes por especie cruda.

Para cada especie cruda `i` y especie modelo `ns`:

```fortran
fac(ns) = 6.023d23 / mmass(ns)
aggmat(i,ns) = coef(i,ns) * fac(ns) *
               (1 - exp(-intoh*rreac(i))) /
               (1 - exp(-intoh*mreac(ns)))
```

con `intoh = 1.0`. **[V]**

El porcentaje `specmat` se divide por 100 antes de aplicarse. La emisión final es:

```text
EMISf(ns) = Σ_i  FiresFlux(i) × specmat(i)/100 × aggmat(i,ns)
```

**Lectura [V]:** la conversión a moléculas incluye la masa molar de la especie **modelo**, no la de la especie cruda, y un factor de reactividad. Por eso los coeficientes pueden ser mayores que 1 (p. ej., OC 1,6) y la masa no se conserva literalmente.

### 5.2 Escritura de `EMISf`

| Elemento | Valor |
|---|---|
| Formato | NetCDF4 |
| Dimensiones | `west_east=219`, `south_north=199`, `hours=24`, `sources`, `nemisf=42`, `SpStrLen=23` |
| Variables | 42 especies + 7 diagnósticos + coordenadas |
| Unidades de especies | `molecule/cm2/s` |
| Unidades de BB carbon | `molecule/cm2/s` en `EMISf`; `g/m2/s` en `_fem` |
| Frecuencia | 24 valores horarios |
| Entrada cruda | diaria |
| `Generating_process` | `emifiresCAMS` |
| `Emission_version` | `v2022` |

### 5.3 Perfil diurno

Aunque `emifireCAMS.par` declara `diurn: 0`, `sectoremis_cams.F90` **aplica siempre** un perfil diurno cuando `timefreq=1`:

```fortran
diurn_w = 0.2
diurn_t0 = 13.5
diurn_s = 2.
delta = (xlon/360.)*24.
diurn_fac = diurn_w + (1.-diurn_w)*(24./(diurn_s*sqrt(2*pi))) *
            exp(-0.5*((ihh+0.5+delta-diurn_t0)/diurn_s)**2.)
```

- Peso mínimo: 20 %.
- Pico: 13,5 h solar local.
- Ancho: 2 h.
- Se aplica a especies reactivas; la FRP usa un factor distinto (`5.` en lugar de `24.`).
- El flag `diurn` del `.par` no se lee en este código. **[V]**

**Lectura [V]:** el `EMISf` no es una simple copia del valor diario: tiene una modulación diurna. Si el código de producción es exactamente esta versión, el ciclo está presente; si se usó otra versión, el flag `diurn=0` podría haber tenido efecto. Se documenta como discrepancia.

### 5.4 Diagnósticos

`sectoremis_cams` escribe además:

| Variable | Unidad | Tratamiento |
|---|---|---|
| `cumburntarea` | [0:1] | Acumulado de `relsurf` |
| `mami` | m | Promedio de la variable cruda |
| `offire` | percent | Promedio; etiqueta cambiada de `dimensionless` a `percent` |
| `frpfire` | W m⁻² | Promedio |
| `apt` | m | Promedio |
| `cfire` | kg m⁻² s⁻¹ | Promedio |
| `crfire` | kg m⁻² s⁻¹ | Promedio |

**Lectura [V]:** `offire` se escribe como porcentaje sin una conversión explícita; los valores crudos ya parecen estar en porcentaje. No se corrigió la etiqueta GRIB.

---

## 6. Etapa 4 — Incorporación en CHIMERE

### 6.1 Configuración efectiva

| Parámetro | Valor | Etiqueta |
|---|---|---|
| `iuse_firemis` | 1 | [V] |
| `ifirevprof` | 1 | [V] |
| `ifire2dust` | 1 | [V] |
| `ifire2lai` | 0 | [V] |
| `ifire2drydep` | 0 | [V] |
| Mecanismo | `mecachim=2` (MELCHIOR2) | [V] |
| Aerosoles | `aero=1`, `nbins=10`, `carb=1` | [V] |
| Dominio | 219×199×15, 9 km, Lambert | [V] |
| Timestep | 20 min físico/químico | [V] |
| Salida | horaria | [V] |

**Lectura [V]:** el fuego se activa y se verticaliza; además, una parte del aerosol de fuego se acopla al polvo (`ifire2dust=1`). No modifica LAI ni deposición.

### 6.2 Fuentes de la configuración

| Fuente | Uso |
|---|---|
| `chimere.par.paraguay_fnl_cams_gfas_E##_*` | Flags efectivos de fuego, aerosol, dominio y timestep [V] |
| `_fem` y `_out` global attributes | `CHIMERE_version`, `Domain`, `CHIMERE_type`, timesteps [D] |
| `CARACTERIZACION_DATOS/CHIMERE/OPENCODE/UNIDAD_04.md` | Contraste independiente de flags y configuración [V] |
| `episodes.csv` | Ventanas y días nominales E01–E15 [D] |
| `data_products.csv` | Conteos y tamaños de `EMISf`/`_fem` [D] |

### 6.3 Verticalización

- `EMISf` es 2D por fuente: `(hours, sources)`.
- `_fem` es 3D: `(time_counter, bottom_top, y, x)`, con 15 niveles.
- La verticalización ocurre dentro de CHIMERE con `ifirevprof=1`.
- `EMISf` aporta `apt` (tope de pluma) y `mami` (altura media de máxima inyección); no aporta `injh` ni `apb`.
- La forma exacta del perfil vertical no está en los archivos locales; se infiere que CHIMERE usa `apt`/`mami` para distribuir la emisión entre las capas. **[V]/[I]**

### 6.4 Salida `_fem`

| Elemento | Valor |
|---|---|
| Dimensiones | 219×199×15, 24 h |
| Especies | 42 |
| Variables | 50 (42 especies + 8 coordenadas/tiempo) |
| Unidades | `molecules/cm2/s` salvo `BBBCAR_fin` y `BBOCAR_fin` en `g/m2/s` |
| Diagnósticos | No se escriben |
| Volumen | ≈378,8 GB para 144 días (E13 con 33 días) |

**Lectura [D]/[I]:** `_fem` permite auditar la emisión verticalizada por especie, pero no conserva `apt`, `mami`, `frpfire` ni `cumburntarea`. Para estudiar la inyección hay que volver al `EMISf`. El volumen es una estimación a partir de 25 días de E13 y la extrapolación a 33.

---

## 7. Transformaciones entre productos

| Etapa | Formato | Malla | Tiempo | Especies | Unidades | Transformación clave |
|---|---|---|---|---|---|---|
| GFAS crudo | GRIB | 310×265, 0,1° | diario | 43 variables | kg m⁻² s⁻¹ | — |
| Filtrado | ascii | 310×265 recortado | 24 copias/día | 39 variables | kg m⁻² s⁻¹ | recorte, filtro >0, swap lat/lon |
| `FiresFlux` | ascii | 219×199 | horario | 39 variables | g cm⁻² s⁻¹ | remuestreo, ×0,1, promedio |
| `EMISf` | NetCDF | 219×199, fuentes dispersas | 24 h/día | 42 especies + 7 diagnósticos | molecule cm⁻² s⁻¹ | agregación química, perfil diurno |
| `_fem` | NetCDF | 219×199×15 | 24 h/día | 42 especies | molecules cm⁻² s⁻¹ (BB en g m⁻² s⁻¹) | verticalización CHIMERE |

### 7.1 Resumen de factores

| Transformación | Factor | Etiqueta |
|---|---|---|
| kg m⁻² s⁻¹ → g cm⁻² s⁻¹ | ×0,1 | [V] |
| g cm⁻² s⁻¹ → molecule cm⁻² s⁻¹ | ×6,023 × 10²³ / masa molar | [V] |
| Porcentaje de especie cruda | ÷100 | [V] |
| Reactividad | `(1−exp(−k_r))/(1−exp(−k_m))` | [V] |
| FRP → superficie | FRP/10, tope 1 | [V] |
| Diurno | 0,2 + 0,8 × gaussiana(13,5 h, σ=2 h) | [V] |

---

## 8. Trazabilidad por episodio E01–E15

### 8.1 Configuración común

Todos los episodios usan:

- la misma base GFAS y la misma lista de 42 especies;
- los mismos flags de fuego (`iuse_firemis=1`, `ifirevprof=1`, `ifire2dust=1`, `ifire2lai=0`, `ifire2drydep=0`);
- la misma malla, mecanismo y resolución;
- la misma cadena de agregación `melchior`.

No hay un cambio de esquema de fuego entre episodios. **[V]**

### 8.2 Cobertura

| Episodio | Periodo | Días nominales | `EMISf` | `_fem` | Estado |
|---|---|---:|---:|---:|---|
| E01 | 2019-07-19 → 07-26 | 7 | 7 | 7 | completo |
| E02 | 2019-08-19 → 08-29 | 10 | 10 | 10 | completo |
| E03 | 2019-09-06 → 09-13 | 7 | 6 | 6 | parcial; comparte 09-12 con E04 |
| E04 | 2019-09-12 → 09-20 | 8 | 8 | 8 | completo |
| E05 | 2019-09-27 → 10-04 | 7 | 7 | 7 | completo |
| E06 | 2019-10-30 → 11-06 | 7 | 7 | 7 | completo |
| E07 | 2019-12-17 → 12-24 | 7 | 7 | 7 | completo |
| E08 | 2019-12-28 → 2020-01-04 | 7 | 7 | 7 | completo; cruza el año |
| E09 | 2020-02-05 → 02-12 | 7 | 7 | 7 | completo |
| E10 | 2020-03-02 → 03-19 | 17 | 17 | 17 | completo |
| E11 | 2020-07-27 → 08-03 | 7 | 7 | 7 | completo |
| E12 | 2020-08-24 → 08-31 | 7 | 7 | 7 | completo |
| E13 | 2020-09-02 → 10-05 | 33 | 33 | 33 | completo; snapshot previo 25 |
| E14 | 2020-10-11 → 10-18 | 7 | 7 | 7 | completo |
| E15 | 2020-11-20 → 11-27 | 7 | 7 | 7 | completo; 7 días |

**Total:** 144 días únicos de `EMISf` y `_fem`; 145 días atribuidos por episodio por el día compartido E03/E04. **[D]**

### 8.3 Casos especiales

- **E03:** 6 días de emisión; el 2019-09-12 se atribuye a E04. No es una pérdida de GFAS: es una frontera de atribución entre episodios.
- **E08:** cruza el año 2019/2020; usa GFAS de ambos años y tres configuraciones de emisiones antropogénicas, pero el fuego no cambia.
- **E10:** 17 días, el segundo más largo.
- **E13:** 33 días, el más largo; el inventario de septiembre mostraba 25 `_fem` porque la simulación estaba en curso. La verificación CHIMERE de diciembre reporta 33.
- **E15:** 7 días en el producto; el protocolo previo aceptaba 6.

---

## 9. Discrepancias y puntos no resueltos

| Punto | Observación | Etiqueta |
|---|---|---|
| Versión | `EMISf` dice `v2022`; el código disponible es `emiFIRES_CAMSv2023r2` | [D]/[I] |
| `sources` | 42.710 en `cluster` vs 42.719 en `compute-0-0`; diferencia de 9 celdas | [V]/[I] |
| `offire` | GRIB `dimensionless`; `EMISf` `percent`; valores 0–5,7 | [V]/[I] |
| FRP | Comentario 50 W m⁻²; código 10 W m⁻² para 100 % | [V] |
| Diurno | `.par` `diurn=0`; código aplica perfil siempre | [V] |
| Variables excluidas | `tcfire`, `nmhcfire`, `injh`, `apb` no llegan a `EMISf` | [V] |
| BB carbon | `EMISf` en molecule/cm²/s; `_fem` en g/m²/s | [V] |
| E13 | Snapshot 25 días vs verificación 33 días | [D]/[V] |
| Entrada exacta | El código lee NetCDF diario; la colección local es GRIB mensual | [V]/[I] |
| Configuración de producción | El `.par` del tar es un ejemplo ATL/2018; el producto es PARAGUAY 2019–2020 | [D]/[I] |

### 9.1 Lo que no puede afirmarse

- No puede afirmarse que el GRIB local sea el archivo exacto que alimentó el `EMISf`; es una reconstrucción compatible de las variables.
- No puede afirmarse que la versión `v2023r2` sea la que generó el producto `v2022`.
- No puede afirmarse la forma exacta del perfil vertical de CHIMERE; solo el flag y la salida 3D.
- No puede resolverse la diferencia de 9 `sources` con la evidencia local.

---

## 10. Síntesis

La cadena GFAS→CHIMERE está documentada y es coherente: GFAS diario en `kg m⁻² s⁻¹` → filtrado/recorte → remuestreo a 219×199 en `g cm⁻² s⁻¹` → agregación a 42 especies en `molecule cm⁻² s⁻¹` → verticalización CHIMERE en 15 niveles. La FRP se usa para superficie quemada, no para escalar emisiones. `apt` y `mami` son las únicas alturas que llegan al `EMISf`; `injh` y `apb` quedan fuera. Los episodios E01–E15 comparten el mismo esquema de fuego y cubren 144 días únicos. Las incertidumbres principales son la versión exacta del código, la diferencia de `sources` y la entrada NetCDF original.
