#!/usr/bin/env python3
"""Consolida la tabla maestra E01–E15, el listado de todos los giros al sur >=6 h y diagnósticos descriptivos."""
import csv
import json
from pathlib import Path
import numpy as np

D = Path(__file__).resolve().parents[1]
EPS = [f"E{i:02d}" for i in range(1, 16)]


def fmt(x, d=1):
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "—"
    return f"{x:.{d}f}".replace(".", ",")


def consolidar():
    resumen_rows = []
    giros_rows = []
    diag = {}

    for ep in EPS:
        sal = D / "salidas" / ep
        # 1. Leer serie_columna_asuncion.tsv
        with open(sal / "serie_columna_asuncion.tsv") as f:
            srows = list(csv.DictReader(f, delimiter="\t"))
        n_horas = len(srows)
        husos = []
        for r in srows:
            if r["huso"] not in husos:
                husos.append(r["huso"])
        huso_ep = " → ".join(husos)

        def arr_col(col):
            return np.array([float(r[col]) if r[col] != "" else np.nan for r in srows], dtype=float)

        pm_sfc = arr_col("pm25_superficie_ug_m3")
        m01 = arr_col("masa_0_1km_mg_m2")
        m125 = arr_col("masa_1_2.5km_mg_m2")
        m254 = arr_col("masa_2.5_4km_mg_m2")
        ws = arr_col("viento_10m_m_s")
        v10 = arr_col("v10_m_s")
        t2 = arr_col("t2_C")
        ps = arr_col("psfc_hPa")
        inv_flag = np.array([int(r["tiene_inversion"]) for r in srows], dtype=int)
        inv_int = arr_col("intensidad_inv_C")
        inv_base = arr_col("base_inv_m")
        inv_esp = arr_col("espesor_inv_m")

        horas_inv = int(inv_flag.sum())
        horas_calma = int((ws < 1.5).sum())
        horas_pm_validas = int(np.isfinite(pm_sfc).sum())

        def max_y_hora(arr):
            if not np.isfinite(arr).any():
                return np.nan, "", ""
            idx = int(np.nanargmax(arr))
            # Formato dd/mm HH:MM y completo con huso
            hl_full = srows[idx]["hora_local"]  # YYYY-MM-DD HH:MM
            ddmm_hhmm = f"{hl_full[8:10]}/{hl_full[5:7]} {hl_full[11:16]}"
            return float(arr[idx]), ddmm_hhmm, f"{hl_full} ({srows[idx]['huso']})"

        pm_max, pm_t, pm_tfull = max_y_hora(pm_sfc)
        m01_max, m01_t, m01_tfull = max_y_hora(m01)
        m125_max, m125_t, m125_tfull = max_y_hora(m125)
        m254_max, m254_t, m254_tfull = max_y_hora(m254)

        # Inversión máxima en Asunción
        if np.isfinite(inv_int).any():
            i_inv = int(np.nanargmax(inv_int))
            inv_max_info = {
                "intensidad_C": round(float(inv_int[i_inv]), 2),
                "base_m": round(float(inv_base[i_inv]), 1),
                "espesor_m": round(float(inv_esp[i_inv]), 1),
                "hora_local": f"{srows[i_inv]['hora_local']} ({srows[i_inv]['huso']})",
            }
        else:
            inv_max_info = None

        # 2. Leer eventos_asuncion.tsv para giros al sur >= 6 h
        with open(sal / "eventos_asuncion.tsv") as f:
            erows = list(csv.DictReader(f, delimiter="\t"))
        giros_ep = [r for r in erows if r["tipo"] in ("frente del sur", "cambio N-S sin cumplir")]
        n_giros = len(giros_ep)
        n_frentes = sum(1 for r in giros_ep if r["tipo"] == "frente del sur")
        giros_txt_list = []
        for g in giros_ep:
            cumple_str = "sí" if g["tipo"] == "frente del sur" else "no"
            giros_rows.append({
                "episodio": ep,
                "huso": huso_ep,
                "tipo": g["tipo"],
                "cumple_frente": cumple_str,
                "inicio_local": g["inicio_local"],
                "fin_local": g["fin_local"],
                "duracion_h": int(g["horas"]),
                "detalle": g["detalle"],
            })
            tag = "frente" if cumple_str == "sí" else "no cumple"
            giros_txt_list.append(f"{g['inicio_local']} ({g['horas']} h, {tag})")
        giros_resumen = f"{n_giros} ({n_frentes} frente)" + (": " + "; ".join(giros_txt_list) if giros_txt_list else "")

        # 3. Leer dominio_horario.tsv y inversiones_asuncion_horarias.tsv
        with open(sal / "dominio_horario.tsv") as f:
            drows = list(csv.DictReader(f, delimiter="\t"))
        pct_inv_dom = np.array([float(r["pct_inversion"]) for r in drows])
        pct_calma_dom = np.array([float(r["pct_calma"]) for r in drows])
        celdas_frente_dom = sum(int(r["celdas_llegada_frente"]) for r in drows)

        with open(sal / "inversiones_asuncion_horarias.tsv") as f:
            irows = list(csv.DictReader(f, delimiter="\t"))
        horas_inv_sin2m = len({r["hora_utc"] for r in irows if r["sin_nivel_2m"] == "sí"})

        with open(sal / "grupos_frente.tsv") as f:
            grows = list(csv.DictReader(f, delimiter="\t"))

        # Verificar archivos generados
        n_cuadros = len(srows) // 3
        mp4_ok = all((sal / f"{ep}_{k}.mp4").exists() and (sal / f"{ep}_{k}.mp4").stat().st_size > 1000 for k in ("mapas", "cortes", "inversiones"))
        png_ok = (sal / "asuncion_tiempo_altura.png").exists() and (sal / "frentes_por_dia.png").exists()

        row = {
            "episodio": ep,
            "inicio_local": f"{srows[0]['hora_local']} ({srows[0]['huso']})",
            "fin_local_inc": f"{srows[-1]['hora_local']} ({srows[-1]['huso']})",
            "huso": huso_ep,
            "horas_totales": n_horas,
            "horas_pm25": horas_pm_validas,
            "horas_inversion": horas_inv,
            "horas_inversion_sin_2m": horas_inv_sin2m,
            "horas_calma": horas_calma,
            "giros_sur_6h_total": n_giros,
            "frentes_sur_cumple": n_frentes,
            "giros_sur_resumen": giros_resumen,
            "pm25_max_sup_ug_m3": round(pm_max, 2),
            "hora_pm25_max_sup": pm_t,
            "hora_pm25_max_sup_full": pm_tfull,
            "masa_max_0_1km_mg_m2": round(m01_max, 2),
            "hora_masa_max_0_1km": m01_t,
            "hora_masa_max_0_1km_full": m01_tfull,
            "masa_max_1_2.5km_mg_m2": round(m125_max, 2),
            "hora_masa_max_1_2.5km": m125_t,
            "hora_masa_max_1_2.5km_full": m125_tfull,
            "masa_max_2.5_4km_mg_m2": round(m254_max, 2),
            "hora_masa_max_2.5_4km": m254_t,
            "hora_masa_max_2.5_4km_full": m254_tfull,
        }
        resumen_rows.append(row)

        diag[ep] = {
            **row,
            "pm25_media_sup_ug_m3": round(float(np.nanmean(pm_sfc)), 2),
            "masa_media_0_1km_mg_m2": round(float(np.nanmean(m01)), 2),
            "masa_media_1_2.5km_mg_m2": round(float(np.nanmean(m125)), 2),
            "masa_media_2.5_4km_mg_m2": round(float(np.nanmean(m254)), 2),
            "viento_10m_medio_m_s": round(float(np.mean(ws)), 2),
            "viento_10m_min_m_s": round(float(np.min(ws)), 2),
            "viento_10m_max_m_s": round(float(np.max(ws)), 2),
            "horas_viento_sur_asu": int((v10 > 0).sum()),
            "t2_min_C": round(float(np.min(t2)), 1),
            "t2_max_C": round(float(np.max(t2)), 1),
            "psfc_min_hPa": round(float(np.min(ps)), 1),
            "psfc_max_hPa": round(float(np.max(ps)), 1),
            "inv_max_asu": inv_max_info,
            "dom_pct_inv_min": round(float(pct_inv_dom.min()), 1),
            "dom_pct_inv_max": round(float(pct_inv_dom.max()), 1),
            "dom_pct_calma_media": round(float(pct_calma_dom.mean()), 1),
            "dom_celdas_hora_frente": celdas_frente_dom,
            "grupo_frente_mayor": grows[0] if grows else None,
            "verificacion_archivos": {"n_cuadros_3h": n_cuadros, "mp4_ok": mp4_ok, "png_ok": png_ok},
        }

    out_res = D / "salidas" / "resumen_E01_E15.tsv"
    with open(out_res, "w") as f:
        W = csv.DictWriter(f, fieldnames=list(resumen_rows[0].keys()), delimiter="\t")
        W.writeheader()
        W.writerows(resumen_rows)

    out_gir = D / "salidas" / "giros_sur_E01_E15.tsv"
    if giros_rows:
        with open(out_gir, "w") as f:
            W = csv.DictWriter(f, fieldnames=list(giros_rows[0].keys()), delimiter="\t")
            W.writeheader()
            W.writerows(giros_rows)

    with open(D / "salidas" / "diagnosticos_descriptivos_E01_E15.json", "w") as f:
        json.dump(diag, f, ensure_ascii=False, indent=2)

    print(f"Consolidados {len(resumen_rows)} episodios en {out_res} y {len(giros_rows)} giros >=6 h en {out_gir}")


if __name__ == "__main__":
    consolidar()
