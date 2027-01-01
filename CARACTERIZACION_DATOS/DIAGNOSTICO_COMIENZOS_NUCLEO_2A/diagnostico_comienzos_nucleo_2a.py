"""Diagnóstico descriptivo del núcleo urbano (estaciones FIUNA 2 a 10) en
desarrollo (abril de 2019 a abril de 2020 UTC).

Solo lectura de productos archivados, sin ajustar modelos ni usar datos
posteriores al 30 de abril de 2020 UTC. Calcula:
  1. Cobertura mensual del núcleo urbano.
  2. Huecos alrededor de valores altos (> P90).
  3. Umbrales P90 por época (global, semestre y temporada de quemas).
  4. Comienzos de superación de P90 (>= 6 h seguidas dentro de las 24 h
     posteriores a una hora fija, partiendo de valores <= P90).
  5. Coincidencia de los comienzos con humedad relativa >= 95 % o niebla
     (FG) en los partes METAR de SGAS.
  6. Comprobación de disponibilidad de insumos para calcular el índice de
     humo con la emisión GFAS del día anterior (sin recalcular HYSPLIT).
"""
from __future__ import annotations

import datetime as dt
import re
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

HOME = Path.home()
FIUNA_DIR = HOME / "pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_intermedio_propio_v1/D"
METAR_FILES = [
    HOME / "procedencia_aire_hysplit_2019_2020_20261231/datos/SGAS_a.csv",
    HOME / "historia_fisica_E02_E15_20261231/datos/metar/SGAS.csv",
]
BASE_HORARIA = HOME / "investigacion_tesis/CARACTERIZACION_DATOS/HYSPLIT_PROCEDENCIA/procedencia_2019_2020/salidas/base_horaria.csv"
RUNS_DIR = HOME / "paso4_humo_serie_20261227/runs"
GFAS_DIR = HOME / "pm25_ml_experiment/01_data_raw/fire_external/gfas"

T_START = pd.Timestamp("2019-04-01 00:00:00+00:00")
T_END_EXCL = pd.Timestamp("2020-05-01 00:00:00+00:00")
ESTACIONES_NUCLEO = list(range(2, 11))
MIN_LECTURAS_HORA = 6
MIN_ESTACIONES_NUCLEO = 5
MIN_RUN_HORAS = 6
VENTANA_HORAS = 24
UMBRAL_HR = 95.0

RE_FOG = re.compile(r"(?:^|\s)[+-]?(?:VC|MI|BC|PR|FZ)?FG(?:\s|$)")
RE_BR = re.compile(r"(?:^|\s)[+-]?(?:VC)?BR(?:\s|$)")
RE_TEMP = re.compile(r"(?:^|\s)(M?\d{2})/(M?\d{2})(?:\s|$)")


def cargar_nucleo_fiuna() -> pd.DataFrame:
    """Agrega estaciones 2..10 a escala horaria UTC solo en abril 2019 - abril 2020."""
    t0_pa = pa.scalar(T_START.to_pydatetime(), type=pa.timestamp("ns", tz="UTC"))
    t1_pa = pa.scalar(T_END_EXCL.to_pydatetime(), type=pa.timestamp("ns", tz="UTC"))
    pm_por_est = {}
    hr_por_est = {}
    hr_max_por_est = {}
    for est in ESTACIONES_NUCLEO:
        ruta = FIUNA_DIR / f"Estacion{est}.parquet"
        tbl = pq.read_table(
            ruta,
            columns=["utc", "pm25", "hum"],
            filters=[("utc", ">=", t0_pa), ("utc", "<", t1_pa)],
        )
        df = tbl.to_pandas()
        assert df["utc"].min() >= T_START and df["utc"].max() < T_END_EXCL
        df["hora_utc"] = df["utc"].dt.floor("h")
        df["pm25"] = pd.to_numeric(df["pm25"], errors="coerce")
        df["hum"] = pd.to_numeric(df["hum"], errors="coerce")

        g_pm = df.groupby("hora_utc")["pm25"].agg(["count", "mean"])
        pm_por_est[est] = g_pm.loc[g_pm["count"] >= MIN_LECTURAS_HORA, "mean"]

        g_hr = df.groupby("hora_utc")["hum"].agg(["count", "mean", "max"])
        hr_por_est[est] = g_hr.loc[g_hr["count"] >= MIN_LECTURAS_HORA, "mean"]
        hr_max_por_est[est] = g_hr.loc[g_hr["count"] >= MIN_LECTURAS_HORA, "max"]

    idx = pd.date_range(T_START, T_END_EXCL - pd.Timedelta(hours=1), freq="h", tz="UTC")
    pm_mat = pd.DataFrame(pm_por_est, index=idx)
    hr_mat = pd.DataFrame(hr_por_est, index=idx)
    hr_max_mat = pd.DataFrame(hr_max_por_est, index=idx)

    n_est_pm = pm_mat.notna().sum(axis=1)
    n_est_hr = hr_mat.notna().sum(axis=1)

    out = pd.DataFrame(index=idx)
    out["n_est_pm"] = n_est_pm
    out["pm25_nucleo"] = pm_mat.median(axis=1).where(n_est_pm >= MIN_ESTACIONES_NUCLEO)
    out["pm25_nucleo_ge1"] = pm_mat.median(axis=1).where(n_est_pm >= 1)
    out["n_est_hr"] = n_est_hr
    out["hr_nucleo_med"] = hr_mat.median(axis=1).where(n_est_hr >= MIN_ESTACIONES_NUCLEO)
    out["hr_nucleo_max_est"] = hr_mat.max(axis=1).where(n_est_hr >= 1)
    out["hr_5min_max"] = hr_max_mat.max(axis=1)
    out["n_est_hr_ge95"] = (hr_mat >= UMBRAL_HR).sum(axis=1)
    return out


def parse_metar_rh(texto: str) -> float:
    m = RE_TEMP.search(texto)
    if not m:
        return np.nan
    def _val(s: str) -> float:
        return -float(s[1:]) if s.startswith("M") else float(s)
    t, td = _val(m.group(1)), _val(m.group(2))
    return float(100.0 * np.exp(17.625 * td / (243.04 + td) - 17.625 * t / (243.04 + t)))


def cargar_metar_sgas(idx: pd.DatetimeIndex) -> pd.DataFrame:
    """Lee partes METAR de SGAS en abril 2019 - abril 2020 y los alinea por hora UTC."""
    partes = []
    for ruta in METAR_FILES:
        df = pd.read_csv(ruta, on_bad_lines="skip")
        partes.append(df[["valid", "metar"]])
    m = pd.concat(partes, ignore_index=True).drop_duplicates(["valid", "metar"])
    m["utc"] = pd.to_datetime(m["valid"], utc=True, errors="coerce")
    m = m.dropna(subset=["utc", "metar"])
    # Incluir margen de +/- 1 h en los extremos del periodo sin salir de 2020-04-30
    m = m[(m["utc"] >= T_START - pd.Timedelta(hours=1)) & (m["utc"] < T_END_EXCL)].copy()
    m["metar"] = m["metar"].astype(str)
    m["fg"] = m["metar"].str.contains(RE_FOG)
    m["br"] = m["metar"].str.contains(RE_BR)
    m["rh_sgas"] = m["metar"].map(parse_metar_rh)
    # Asignar a la hora UTC de inicio del intervalo [t, t+1h) y también verificar parte exacto en t o t+1h
    m["hora_utc"] = m["utc"].dt.floor("h")
    g = m.groupby("hora_utc").agg(
        n_metar=("metar", "count"),
        sgas_fg=("fg", "any"),
        sgas_br=("br", "any"),
        sgas_rh_max=("rh_sgas", "max"),
    )
    res = g.reindex(idx)
    res["n_metar"] = res["n_metar"].fillna(0).astype(int)
    res["sgas_fg"] = res["sgas_fg"].fillna(False).astype(bool)
    res["sgas_br"] = res["sgas_br"].fillna(False).astype(bool)
    return res


def etiqueta_semestre(idx: pd.DatetimeIndex) -> pd.Series:
    return pd.Series(np.where(idx.month.isin([4, 5, 6, 7, 8, 9]), "frio_abr_sep", "calido_oct_mar"), index=idx)


def etiqueta_quemas(idx: pd.DatetimeIndex) -> pd.Series:
    return pd.Series(np.where(idx.month.isin([7, 8, 9, 10]), "quemas_jul_oct", "fuera_quemas"), index=idx)


def rachas_bool(mask: pd.Series) -> list[tuple[pd.Timestamp, pd.Timestamp, int]]:
    vals = mask.to_numpy(dtype=bool)
    idx = mask.index
    out = []
    i = 0
    n = len(vals)
    while i < n:
        if vals[i]:
            j = i
            while j < n and vals[j]:
                j += 1
            out.append((idx[i], idx[j - 1], j - i))
            i = j
        else:
            i += 1
    return out


def analizar_huecos_altos(pm: pd.Series, thr: pd.Series, nombre: str) -> None:
    missing = pm.isna()
    high = pm.notna() & (pm > thr)
    # Horas faltantes a distancia <= 1h, <= 6h, <= 24h de una hora alta
    hi_arr = high.to_numpy(dtype=bool)
    mi_arr = missing.to_numpy(dtype=bool)
    n = len(pm)

    def near_high(rad: int) -> int:
        c = 0
        for i in np.where(mi_arr)[0]:
            lo, hi = max(0, i - rad), min(n, i + rad + 1)
            if hi_arr[lo:hi].any():
                c += 1
        return c

    # Horas altas adyacentes a un hueco
    adj_before = int(np.sum(hi_arr[1:] & mi_arr[:-1]))
    adj_after = int(np.sum(hi_arr[:-1] & mi_arr[1:]))
    adj_any = int(np.sum(hi_arr & (np.r_[False, mi_arr[:-1]] | np.r_[mi_arr[1:], False])))

    # Rachas altas que tocan un hueco
    runs = rachas_bool(high)
    runs_ge6 = [r for r in runs if r[2] >= MIN_RUN_HORAS]
    touch_all = 0
    touch_ge6 = 0
    gaps_touching_high = []
    for a, b, dur in runs:
        pos_a = pm.index.get_loc(a)
        pos_b = pm.index.get_loc(b)
        prev_miss = pos_a > 0 and mi_arr[pos_a - 1]
        next_miss = pos_b + 1 < n and mi_arr[pos_b + 1]
        if prev_miss or next_miss:
            touch_all += 1
            if dur >= MIN_RUN_HORAS:
                touch_ge6 += 1
            gaps_touching_high.append((a, b, dur, prev_miss, next_miss))

    # Huecos (rachas de NaN) con horas altas antes y/o después
    gap_runs = rachas_bool(missing)
    gaps_flanked_both = 0
    gaps_flanked_any = 0
    detalles = []
    for a, b, dur in gap_runs:
        pa_i = pm.index.get_loc(a)
        pb_i = pm.index.get_loc(b)
        h_before = pa_i > 0 and hi_arr[pa_i - 1]
        h_after = pb_i + 1 < n and hi_arr[pb_i + 1]
        if h_before and h_after:
            gaps_flanked_both += 1
        if h_before or h_after:
            gaps_flanked_any += 1
            detalles.append((a, b, dur, h_before, h_after))

    print(f"\n--- Huecos alrededor de valores altos ({nombre}) ---")
    print(f"  Horas > P90: {int(high.sum())} | Horas faltantes totales: {int(missing.sum())} (en {len(gap_runs)} huecos)")
    print(f"  Horas faltantes dentro de +/-1h de (>P90): {near_high(1)} | +/-6h: {near_high(6)} | +/-24h: {near_high(24)}")
    print(f"  Horas > P90 adyacentes a un hueco: {adj_any} (hueco antes: {adj_before}, hueco después: {adj_after})")
    print(f"  Rachas > P90 totales: {len(runs)} (tocan hueco: {touch_all}) | Rachas >=6h: {len(runs_ge6)} (tocan hueco: {touch_ge6})")
    print(f"  Huecos adyacentes a >P90: {gaps_flanked_any} (rodeados de >P90 a ambos lados: {gaps_flanked_both})")
    for a, b, dur, hb, ha in detalles:
        print(f"    Hueco {a:%Y-%m-%d %H:%M}..{b:%Y-%m-%d %H:%M} ({dur} h) | alto antes={hb}, alto después={ha}")


def evaluar_comienzos(df: pd.DataFrame, thr: pd.Series, nombre: str) -> None:
    """Evalúa comienzos para cada hora fija del día (0..23 UTC) y rachas distintas."""
    pm = df["pm25_nucleo"]
    high = pm.notna() & (pm > thr)
    runs_ge6 = [r for r in rachas_bool(high) if r[2] >= MIN_RUN_HORAS]

    # Rachas distintas >= 6 h precedidas por valor observado <= P90
    distintos = []
    for a, b, dur in runs_ge6:
        pos_a = df.index.get_loc(a)
        prev_ok = pos_a > 0 and pd.notna(pm.iloc[pos_a - 1]) and pm.iloc[pos_a - 1] <= thr.iloc[pos_a - 1]
        sub = df.loc[a:b]
        hr_ge95 = bool((sub["hr_nucleo_med"] >= UMBRAL_HR).any())
        hr_est_ge95 = bool((sub["n_est_hr_ge95"] > 0).any())
        sgas_fg = bool(sub["sgas_fg"].any())
        sgas_br = bool(sub["sgas_br"].any())
        sgas_rh95 = bool((sub["sgas_rh_max"] >= UMBRAL_HR).any())
        distintos.append({
            "inicio_utc": a, "fin_utc": b, "dur_h": dur, "prev_bajo_umbral": prev_ok,
            "pm_max": float(sub["pm25_nucleo"].max()),
            "hr_med_max": float(sub["hr_nucleo_med"].max()),
            "hr_ge95": hr_ge95, "hr_est_ge95": hr_est_ge95,
            "sgas_fg": sgas_fg, "sgas_br": sgas_br, "sgas_rh95": sgas_rh95,
            "hr95_o_fg": hr_ge95 or sgas_fg,
        })
    dist_df = pd.DataFrame(distintos)
    print(f"\n================ COMIENZOS ({nombre}) ================")
    n_prev = int(dist_df["prev_bajo_umbral"].sum()) if len(dist_df) else 0
    print(f"Rachas distintas >= 6 h > P90: {len(dist_df)} (precedidas por hora observada <= P90: {n_prev})")
    if len(dist_df):
        sub_p = dist_df[dist_df["prev_bajo_umbral"]]
        print(
            f"  Entre las {len(sub_p)} rachas con origen <= P90: "
            f"HR núcleo >=95% = {int(sub_p['hr_ge95'].sum())}, "
            f"niebla SGAS (FG) = {int(sub_p['sgas_fg'].sum())}, "
            f"HR núcleo >=95% o FG = {int(sub_p['hr95_o_fg'].sum())} | "
            f"(ref: alguna est. HR>=95%: {int(sub_p['hr_est_ge95'].sum())}, "
            f"SGAS RH>=95%: {int(sub_p['sgas_rh95'].sum())}, SGAS BR: {int(sub_p['sgas_br'].sum())})"
        )

    # Evaluación por hora fija diaria h0 = 0..23 UTC
    # Condición de partida: en t0, pm(t0) observado y <= thr(t0).
    # Evento en las 24 h posteriores [t0+1h, t0+24h]: existe una racha contigua de >= 6 h con pm > thr
    # completamente contenida dentro de las 24 h posteriores.
    # También se reporta la variante "racha de >= 6 h que inicia dentro de las 24 h posteriores".
    res_h = []
    pm_arr = pm.to_numpy()
    thr_arr = thr.to_numpy()
    hi_arr = high.to_numpy(dtype=bool)
    hr_arr = (df["hr_nucleo_med"] >= UMBRAL_HR).to_numpy(dtype=bool)
    hr_est_arr = (df["n_est_hr_ge95"] > 0).to_numpy(dtype=bool)
    fg_arr = df["sgas_fg"].to_numpy(dtype=bool)
    sgas_rh_arr = (df["sgas_rh_max"] >= UMBRAL_HR).to_numpy(dtype=bool)
    n = len(df)

    for h0 in range(24):
        n_dias = 0
        n_eleg = 0
        n_eleg_sin_hueco = 0
        n_com_dentro = 0
        n_com_dentro_hr95 = 0
        n_com_dentro_fg = 0
        n_com_dentro_ambos_o = 0
        n_com_dentro_est95_o_fg = 0
        n_com_dentro_sgasrh95_o_fg = 0
        n_com_inicia = 0

        for pos in range(h0, n - VENTANA_HORAS, 24):
            n_dias += 1
            if np.isnan(pm_arr[pos]) or pm_arr[pos] > thr_arr[pos]:
                continue
            n_eleg += 1
            win_sl = slice(pos + 1, pos + 1 + VENTANA_HORAS)
            if not np.isnan(pm_arr[win_sl]).any():
                n_eleg_sin_hueco += 1
            w_hi = hi_arr[win_sl]
            # Buscar rachas >= 6 h dentro de las 24 h
            runs_w = []
            i = 0
            while i < VENTANA_HORAS:
                if w_hi[i]:
                    j = i
                    while j < VENTANA_HORAS and w_hi[j]:
                        j += 1
                    if j - i >= MIN_RUN_HORAS:
                        runs_w.append((pos + 1 + i, pos + 1 + j))
                    i = j
                else:
                    i += 1
            if runs_w:
                n_com_dentro += 1
                any_hr = any(hr_arr[a:b].any() for a, b in runs_w)
                any_fg = any(fg_arr[a:b].any() for a, b in runs_w)
                any_est = any(hr_est_arr[a:b].any() for a, b in runs_w)
                any_srh = any(sgas_rh_arr[a:b].any() for a, b in runs_w)
                n_com_dentro_hr95 += int(any_hr)
                n_com_dentro_fg += int(any_fg)
                n_com_dentro_ambos_o += int(any_hr or any_fg)
                n_com_dentro_est95_o_fg += int(any_est or any_fg)
                n_com_dentro_sgasrh95_o_fg += int(any_srh or any_fg)
            # Variante: cualquier racha >= 6 h en la serie completa que inicie en [pos+1, pos+24]
            inicia = False
            for r_a, _, _ in runs_ge6:
                rp = df.index.get_loc(r_a)
                if pos + 1 <= rp <= pos + VENTANA_HORAS:
                    inicia = True
                    break
            n_com_inicia += int(inicia)

        res_h.append({
            "h0_utc": h0, "n_dias": n_dias, "n_eleg": n_eleg,
            "n_eleg_sin_hueco": n_eleg_sin_hueco,
            "com_dentro24h": n_com_dentro, "com_inicia24h": n_com_inicia,
            "hr95": n_com_dentro_hr95, "fg": n_com_dentro_fg,
            "hr95_o_fg": n_com_dentro_ambos_o,
            "est95_o_fg": n_com_dentro_est95_o_fg,
            "sgasrh95_o_fg": n_com_dentro_sgasrh95_o_fg,
        })
    rh = pd.DataFrame(res_h)
    print("\nResumen por hora fija (0..23 UTC) [racha >=6h contenida en +1..+24h]:")
    print(
        f"  Comienzos: min={rh['com_dentro24h'].min()}, med={rh['com_dentro24h'].median():.1f}, "
        f"max={rh['com_dentro24h'].max()} | (variante inicia en 24h: min={rh['com_inicia24h'].min()}, "
        f"max={rh['com_inicia24h'].max()})"
    )
    print(
        f"  Con HR núcleo >=95% o FG: min={rh['hr95_o_fg'].min()}, med={rh['hr95_o_fg'].median():.1f}, "
        f"max={rh['hr95_o_fg'].max()}"
    )
    cols = ["h0_utc", "n_eleg", "com_dentro24h", "com_inicia24h", "hr95", "fg", "hr95_o_fg", "est95_o_fg"]
    print(rh[rh["h0_utc"].isin([0, 3, 6, 9, 12, 15, 18, 21])][cols].to_string(index=False))

    # Listar fechas de rachas distintas >= 6 h con HR >= 95% o FG
    if len(dist_df):
        sub_flag = dist_df[dist_df["prev_bajo_umbral"] & (dist_df["hr95_o_fg"] | dist_df["hr_est_ge95"])]
        if len(sub_flag):
            print("\n  Rachas distintas >= 6 h con HR>=95% (núcleo o alguna est.) o FG:")
            for _, r in sub_flag.iterrows():
                print(
                    f"    {r['inicio_utc']:%Y-%m-%d %H}..{r['fin_utc']:%Y-%m-%d %H} ({int(r['dur_h'])}h) "
                    f"PM_max={r['pm_max']:.1f} HR_med_max={r['hr_med_max']:.1f}% "
                    f"hr95={r['hr_ge95']} est95={r['hr_est_ge95']} FG={r['sgas_fg']} BR={r['sgas_br']}"
                )


def comprobar_indice_humo_dia_anterior() -> None:
    """Verifica disponibilidad de cdump y GFAS para d-1 sin recalcular HYSPLIT."""
    idx = pd.date_range(T_START, T_END_EXCL - pd.Timedelta(hours=1), freq="h", tz="UTC")
    # En 03_metodologia.tex §4.4.4, cada hora de observacion [t-1h, t) se empareja con la llegada t
    llegadas = idx + pd.Timedelta(hours=1)
    n_listo = sum((RUNS_DIR / t.strftime("%Y%m%d%H") / "listo").exists() for t in llegadas)
    # Días GFAS necesarios con rezago de 1 día: desde (min(llegadas) - 120h - 1d) hasta (max(llegadas) - 1h - 1d)
    d_ini = (llegadas.min() - pd.Timedelta(hours=120) - pd.Timedelta(days=1)).date()
    d_fin = (llegadas.max() - pd.Timedelta(hours=1) - pd.Timedelta(days=1)).date()
    meses = sorted({(d.year, d.month) for d in pd.date_range(d_ini, d_fin, freq="D")})
    gfas_ok = [
        (GFAS_DIR / f"{y}" / f"gfas_v1.2_{y}{m:02d}_south_america.grib").exists()
        for y, m in meses
    ]
    print("\n================ ÍNDICE DE HUMO CON EMISIÓN DEL DÍA ANTERIOR ================")
    print(f"  Llegadas HYSPLIT en desarrollo ({llegadas.min():%Y-%m-%d %H}..{llegadas.max():%Y-%m-%d %H} UTC): {n_listo}/{len(llegadas)} con cdump listo")
    print(f"  Rango de fechas GFAS requerido con rezago de 1 día (d-1): {d_ini} a {d_fin}")
    print(f"  Archivos mensuales GFAS presentes: {sum(gfas_ok)}/{len(gfas_ok)} ({meses[0]}..{meses[-1]})")


def main() -> None:
    df = cargar_nucleo_fiuna()
    metar = cargar_metar_sgas(df.index)
    df = df.join(metar)

    # Cotejo rápido con base_horaria.csv restringida estrictamente a abril 2019 - abril 2020
    if BASE_HORARIA.exists():
        bh = pd.read_csv(BASE_HORARIA, usecols=[0, 11])
        bh.columns = ["hora_utc", "pm_bh"]
        bh["hora_utc"] = pd.to_datetime(bh["hora_utc"], utc=True)
        bh = bh[(bh["hora_utc"] >= T_START) & (bh["hora_utc"] < T_END_EXCL)].set_index("hora_utc")
        c = df[["pm25_nucleo"]].join(bh, how="inner").dropna()
        max_dif = float((c["pm25_nucleo"] - c["pm_bh"]).abs().max())
        print(f"Cotejo con base_horaria.csv (solo abr 2019-abr 2020): n={len(c)}, dif máx={max_dif:.6f} ug/m3")

    # 1. Cobertura por mes
    print("\n================ 1. COBERTURA POR MES (NÚCLEO URBANO, EST. 2-10, >=5 EST., >=6 LECT./H) ================")
    df["ym"] = df.index.strftime("%Y-%m")
    rows = []
    for ym, g in df.groupby("ym"):
        n_tot = len(g)
        n_ok = int(g["pm25_nucleo"].notna().sum())
        n_ge1 = int(g["pm25_nucleo_ge1"].notna().sum())
        n_hr = int(g["hr_nucleo_med"].notna().sum())
        n_met = int((g["n_metar"] > 0).sum())
        gaps = rachas_bool(g["pm25_nucleo"].isna())
        max_gap = max((x[2] for x in gaps), default=0)
        rows.append({
            "mes": ym, "horas_tot": n_tot, "validas_ge5": n_ok,
            "cob_pct": round(100.0 * n_ok / n_tot, 2),
            "faltantes": n_tot - n_ok, "n_huecos": len(gaps), "hueco_max_h": max_gap,
            "validas_ge1": n_ge1, "hr_validas": n_hr, "metar_h": n_met,
        })
    cov_df = pd.DataFrame(rows)
    print(cov_df.to_string(index=False))
    tot_h = len(df)
    tot_ok = int(df["pm25_nucleo"].notna().sum())
    print(f"TOTAL: {tot_ok}/{tot_h} h ({100.0 * tot_ok / tot_h:.2f}%), faltantes={tot_h - tot_ok} h, dif ge1-ge5={int(df['pm25_nucleo_ge1'].notna().sum()) - tot_ok} h")

    # 2. Umbral P90 por época
    sem = etiqueta_semestre(df.index)
    quem = etiqueta_quemas(df.index)
    p90_global = float(df["pm25_nucleo"].quantile(0.90))
    p90_sem_map = df.groupby(sem)["pm25_nucleo"].quantile(0.90).to_dict()
    p90_quem_map = df.groupby(quem)["pm25_nucleo"].quantile(0.90).to_dict()

    print("\n================ 2. UMBRAL P90 POR ÉPOCA (NÚCLEO URBANO, ug/m3) ================")
    print(f"  Global (abr 2019 - abr 2020, n={tot_ok}): P90 = {p90_global:.2f}")
    for k, v in p90_sem_map.items():
        nk = int(df.loc[sem == k, "pm25_nucleo"].notna().sum())
        print(f"  Semestre {k:15s} (n={nk:4d}): P90 = {v:.2f}")
    for k, v in p90_quem_map.items():
        nk = int(df.loc[quem == k, "pm25_nucleo"].notna().sum())
        print(f"  Época    {k:15s} (n={nk:4d}): P90 = {v:.2f}")

    thr_global = pd.Series(p90_global, index=df.index)
    thr_sem = sem.map(p90_sem_map)
    thr_quem = quem.map(p90_quem_map)

    # 3. Huecos alrededor de valores altos
    print("\n================ 3. HUECOS ALREDEDOR DE VALORES ALTOS ================")
    analizar_huecos_altos(df["pm25_nucleo"], thr_global, "P90 global")
    analizar_huecos_altos(df["pm25_nucleo"], thr_sem, "P90 por semestre")
    analizar_huecos_altos(df["pm25_nucleo"], thr_quem, "P90 por temporada de quemas")

    # 4 y 5. Comienzos y coincidencia con HR >= 95% o niebla SGAS
    evaluar_comienzos(df, thr_global, "P90 global")
    evaluar_comienzos(df, thr_sem, "P90 por semestre")
    evaluar_comienzos(df, thr_quem, "P90 por temporada de quemas")

    # 6. Índice de humo con emisión del día anterior
    comprobar_indice_humo_dia_anterior()


if __name__ == "__main__":
    main()
