#!/usr/bin/env python3
"""
Diagnóstico físico vertical de CHIMERE (_fem y _out 3D) y de condiciones
químicas de borde (IBC: BOUN_CONCS-gas, -aer, -dust) sobre E01-E10
(desarrollo_completo) y E13 (episodio más intenso de 2020, analizado
estrictamente en sus campos internos sin tocar observaciones FIUNA).

Genera:
  - tablas/06_chimere_vertical_inyeccion_y_columna.tsv
  - tablas/07_chimere_bordes_quimicos_ibc.tsv
"""

import json
import pathlib
import subprocess
import numpy as np
import pandas as pd
import netCDF4 as nc

OUT_ROOT = pathlib.Path(
    "/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/CHIMERE/EVALUACION_WRF_CHIMERE"
)
TAB_DIR = OUT_ROOT / "tablas"
TAB_DIR.mkdir(parents=True, exist_ok=True)

EPISODIOS_TSV = pathlib.Path(
    "/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/GFAS/OPENCODE/tablas/episodios_e01_e15.tsv"
)
GFAS_EP_TSV = pathlib.Path(
    "/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/GFAS/CARACTERIZACION_INCENDIOS_FIRMS_GFAS/tablas/04_episodios_E01_E15_y_202409.tsv"
)
CHIM_DIR = pathlib.Path(
    "/opt/apps/chimere/projects/paraguay_fire_2024/08_chimere_runs_2019_2020"
)

# Episodios: E01-E10 (desarrollo) + E13 (diagnóstico físico interno sin FIUNA)
TARGET_EPS = [f"E{i:02d}" for i in range(1, 11)] + ["E13"]
OUT_ON_CLUSTER = {"E08", "E10"}
IBC_ON_CLUSTER = {"E02", "E05", "E06", "E08", "E10"}

# Alturas de referencia de tope de las 15 capas CHIMERE en Asunción (verificadas vs end.*.nc hlay)
# h_top (m AGL): [18, 46, 91, 161, 273, 450, 733, 1192, 1950, 2870, 3881, 5010, 6286, 7760, 9520]
Z_TOP_REF = np.array([18.0, 46.4, 90.9, 161.3, 272.6, 449.7, 733.1, 1191.5,
                      1949.5, 2869.7, 3881.4, 5010.2, 6285.6, 7760.4, 9520.1])
Z_BOT_REF = np.concatenate(([0.0], Z_TOP_REF[:-1]))
Z_MID_REF = 0.5 * (Z_BOT_REF + Z_TOP_REF)

# Celda CHIMERE de Asunción (nucleo urbano, Est. 2,4,5,6,7)
IY_ASU, IX_ASU = 77, 119

M_AIR = 0.0289647
N_AVOG = 6.02214076e23
G0 = 9.80665


def build_worker_code(task_type, ep_dates_map):
    """Genera código Python ejecutable localmente o en compute-0-0 por stdin."""
    if task_type == "vertical":
        return f"""
import json, pathlib, numpy as np, netCDF4 as nc
CHIM_DIR = pathlib.Path("/opt/apps/chimere/projects/paraguay_fire_2024/08_chimere_runs_2019_2020")
ep_dates = {ep_dates_map!r}
IY, IX = {IY_ASU}, {IX_ASU}
M_AIR = 0.0289647; N_AVOG = 6.02214076e23; G0 = 9.80665
res = {{}}
for ep, dates in ep_dates.items():
    fem_prof = np.zeros(15, dtype=np.float64)
    n_fem_days = 0
    sfc_list, ccol_list, mcol_list, fl1_list, fpbl_list, fgt1200_list, pblh_list = [], [], [], [], [], [], []
    for d_str in dates:
        # 1) _fem.nc perfil vertical de inyección de PM2.5 de incendios (OCAR_fin + BCAR_fin + PPM_fin)
        f_fem = CHIM_DIR / f"chim_paraguay_fnl_cams_gfas_{{d_str}}00_24_fem.nc"
        if f_fem.exists():
            with nc.Dataset(f_fem) as df:
                tot_k = np.zeros(15, dtype=np.float64)
                for vn in ("OCAR_fin", "BCAR_fin", "PPM_fin"):
                    if vn in df.variables:
                        arr = df.variables[vn][:]  # (24, 15, 199, 219)
                        tot_k += np.sum(arr, axis=(0, 2, 3), dtype=np.float64)
                fem_prof += tot_k
                n_fem_days += 1
        # 2) _out.nc estructura vertical PM2.5 en Asunción (77, 119)
        f_out = CHIM_DIR / f"chim_paraguay_fnl_cams_gfas_{{d_str}}00_24_out.nc"
        if f_out.exists():
            with nc.Dataset(f_out) as do:
                pm = do.variables["PM25"][:, :, IY, IX].astype(np.float64)
                am = do.variables["airm"][:, :, IY, IX].astype(np.float64)
                pbl = do.variables["pblh"][:, IY, IX].astype(np.float64)
                hgt = float(do.variables["HGT_M"][IY, IX])
                a_vc = do.variables["a_vcoord"][:].astype(np.float64)
                b_vc = do.variables["b_vcoord"][:].astype(np.float64)
                psfc = 101325.0 * np.exp(-hgt / 8400.0)
                p_top = a_vc * 100000.0 + b_vc * psfc
                p_bot = np.concatenate(([psfc], p_top[:-1]))
                dp = (p_bot - p_top)[None, :]
                rho = am * 1e6 * (M_AIR / N_AVOG)
                dz = dp / (rho * G0)
                z_top = np.cumsum(dz, axis=1)
                z_bot = z_top - dz
                mlay = pm * dz  # ug/m2
                tot_m = np.sum(mlay, axis=1)
                mcol = tot_m * 1e-3  # mg/m2
                ccol = tot_m / np.sum(dz, axis=1)
                fl1 = np.where(tot_m > 0, mlay[:, 0] / tot_m, np.nan)
                ov_pbl = np.clip(np.minimum(z_top, pbl[:, None]) - z_bot, 0.0, dz) / dz
                fpbl = np.where(tot_m > 0, np.sum(mlay * ov_pbl, axis=1) / tot_m, np.nan)
                # Masa por encima de 1200 m AGL (capas 8..14, aprox > 1.2 km)
                ov_gt = np.clip(z_top - np.maximum(z_bot, 1200.0), 0.0, dz) / dz
                fgt = np.where(tot_m > 0, np.sum(mlay * ov_gt, axis=1) / tot_m, np.nan)
                sfc_list.extend(pm[:, 0].tolist())
                ccol_list.extend(ccol.tolist())
                mcol_list.extend(mcol.tolist())
                fl1_list.extend(fl1.tolist())
                fpbl_list.extend(fpbl.tolist())
                fgt1200_list.extend(fgt.tolist())
                pblh_list.extend(pbl.tolist())
    res[ep] = {{
        "n_fem_days": n_fem_days,
        "fem_prof": fem_prof.tolist(),
        "n_out_hours": len(sfc_list),
        "sfc_mean": float(np.mean(sfc_list)) if sfc_list else None,
        "ccol_mean": float(np.mean(ccol_list)) if ccol_list else None,
        "mcol_mean": float(np.mean(mcol_list)) if mcol_list else None,
        "ratio_sfc_col_med": float(np.median(np.array(sfc_list) / np.maximum(np.array(ccol_list), 1e-9))) if sfc_list else None,
        "fl1_pct": float(np.nanmean(fl1_list) * 100.0) if fl1_list else None,
        "fpbl_pct": float(np.nanmean(fpbl_list) * 100.0) if fpbl_list else None,
        "fgt1200_pct": float(np.nanmean(fgt1200_list) * 100.0) if fgt1200_list else None,
        "pblh_mean_m": float(np.mean(pblh_list)) if pblh_list else None,
    }}
print(json.dumps(res))
"""
    else:  # ibc
        return f"""
import json, pathlib, numpy as np, netCDF4 as nc
IBC_DIR = pathlib.Path("/opt/apps/chimere/projects/paraguay_fire_2024/08_chimere_runs_2019_2020/IBC")
ep_dates = {ep_dates_map!r}
# Masas molares nominales CHIMERE (g/mol) para convertir ppb -> ug/m3 en superficie (298K, 1013 hPa: / 24.45)
# Nota: se reporta CO en ppb y aerosoles carbonáceos finos (p01..p07 BCAR+OCAR) en ppb y ug/m3 aprox.
MM_MAP = {{"BCAR": 12.0, "OCAR": 18.0, "H2SO4": 98.0, "HNO3": 63.0, "NH3": 17.0,
           "AnA1D": 150.0, "AnBmP": 150.0, "BiA1D": 150.0, "BiBmP": 150.0, "DUST": 100.0}}
FINE_BINS = [f"p{{b:02d}}" for b in range(1, 8)]  # <= 2.5 um
res = {{}}
for ep, dates in ep_dates.items():
    co_daily = {{side: [] for side in ("north", "south", "east", "west", "top")}}
    co_p90_n = []
    carb_n_ppb, carb_n_ug, pm25_n_ug, pm25_s_ug, dust_n_ug = [], [], [], [], []
    n_days = 0
    for d_str in dates:
        fg = IBC_DIR / f"BOUN_CONCS.{{d_str}}00_24_paraguay_fnl_cams_gfas_PARAGUAY.nc-gas"
        fa = IBC_DIR / f"BOUN_CONCS.{{d_str}}00_24_paraguay_fnl_cams_gfas_PARAGUAY.nc-aer"
        fd = IBC_DIR / f"BOUN_CONCS.{{d_str}}00_24_paraguay_fnl_cams_gfas_PARAGUAY.nc-dust"
        if not (fg.exists() and fa.exists()):
            continue
        n_days += 1
        with nc.Dataset(fg) as dsg:
            for side in ("north", "south", "east", "west"):
                arr = dsg.variables[f"CO_{{side}}"][:, :8, :].astype(np.float64)  # capas bajas 0..7 (~0-1.2 km)
                co_daily[side].append(float(np.mean(arr)))
                if side == "north":
                    co_p90_n.append(float(np.percentile(arr, 90)))
            co_daily["top"].append(float(np.mean(dsg.variables["CO_top"][:].astype(np.float64))))
        with nc.Dataset(fa) as dsa:
            # Norte capas bajas (0..7)
            c_ppb = 0.0; c_ug = 0.0; tot_n_ug = 0.0; tot_s_ug = 0.0
            for sp, mm in MM_MAP.items():
                if sp == "DUST":
                    continue
                for b in FINE_BINS:
                    vn = f"{{b}}{{sp}}_north"
                    if vn in dsa.variables:
                        val_n = float(np.mean(dsa.variables[vn][:, :8, :]))
                        ug_n = val_n * (mm / 24.45)
                        tot_n_ug += ug_n
                        if sp in ("BCAR", "OCAR"):
                            c_ppb += val_n
                            c_ug += ug_n
                    vs = f"{{b}}{{sp}}_south"
                    if vs in dsa.variables:
                        tot_s_ug += float(np.mean(dsa.variables[vs][:, :8, :])) * (mm / 24.45)
            carb_n_ppb.append(c_ppb)
            carb_n_ug.append(c_ug)
            pm25_n_ug.append(tot_n_ug)
            pm25_s_ug.append(tot_s_ug)
        if fd.exists():
            with nc.Dataset(fd) as dsd:
                d_ug = 0.0
                for b in FINE_BINS:
                    vn = f"{{b}}DUST_north"
                    if vn in dsd.variables:
                        d_ug += float(np.mean(dsd.variables[vn][:, :8, :])) * (100.0 / 24.45)
                dust_n_ug.append(d_ug)
    res[ep] = {{
        "n_days": n_days,
        "co_north_mean_ppb": float(np.mean(co_daily["north"])) if n_days else None,
        "co_north_std_daily_ppb": float(np.std(co_daily["north"])) if n_days else None,
        "co_north_p90_ppb": float(np.mean(co_p90_n)) if n_days else None,
        "co_south_mean_ppb": float(np.mean(co_daily["south"])) if n_days else None,
        "co_east_mean_ppb": float(np.mean(co_daily["east"])) if n_days else None,
        "co_west_mean_ppb": float(np.mean(co_daily["west"])) if n_days else None,
        "co_top_mean_ppb": float(np.mean(co_daily["top"])) if n_days else None,
        "carb_fin_north_ppb": float(np.mean(carb_n_ppb)) if n_days else None,
        "carb_fin_north_ugm3_ref": float(np.mean(carb_n_ug)) if n_days else None,
        "aer_fin_north_ugm3_ref": float(np.mean(pm25_n_ug)) if n_days else None,
        "aer_fin_south_ugm3_ref": float(np.mean(pm25_s_ug)) if n_days else None,
        "dust_fin_north_ugm3_ref": float(np.mean(dust_n_ug)) if dust_n_ug else None,
    }}
print(json.dumps(res))
"""


def run_worker(code, on_compute=False):
    if on_compute:
        cmd = [
            "ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15", "compute-0-0",
            "/home/dbaez/env/miniconda3/envs/chimere-analysis/bin/python", "-",
        ]
    else:
        cmd = ["/home/dbaez/env/miniconda3/envs/env_asu/bin/python3", "-"]
    res = subprocess.run(cmd, input=code, capture_output=True, text=True, check=True)
    return json.loads(res.stdout)


def main():
    ep_df = pd.read_csv(EPISODIOS_TSV, sep="\t")
    gfas_df = pd.read_csv(GFAS_EP_TSV, sep="\t").set_index("episodio")

    ep_dates_all = {}
    for _, r in ep_df.iterrows():
        ep = r["episodio"]
        if ep not in TARGET_EPS:
            continue
        d0 = pd.Timestamp(r["inicio"])
        d1 = pd.Timestamp(r["fin_exclusivo"])
        ep_dates_all[ep] = [d.strftime("%Y%m%d") for d in pd.date_range(d0, d1 - pd.Timedelta(days=1), freq="D")]

    # 1. Diagnóstico vertical (_fem y _out 3D)
    v_cluster = {ep: ep_dates_all[ep] for ep in TARGET_EPS if ep in OUT_ON_CLUSTER}
    v_compute = {ep: ep_dates_all[ep] for ep in TARGET_EPS if ep not in OUT_ON_CLUSTER}
    vert_res = {}
    vert_res.update(run_worker(build_worker_code("vertical", v_cluster), on_compute=False))
    vert_res.update(run_worker(build_worker_code("vertical", v_compute), on_compute=True))

    rows_t6 = []
    for ep in TARGET_EPS:
        vr = vert_res[ep]
        prof = np.array(vr["fem_prof"], dtype=np.float64)
        tot = float(np.sum(prof))
        if tot > 0:
            frac = prof / tot
            f_l1 = frac[0] * 100.0
            f_lt500 = np.sum(frac[:6]) * 100.0       # capas 0..5 (0-450 m)
            f_500_1200 = np.sum(frac[6:8]) * 100.0   # capas 6..7 (450-1192 m)
            f_1200_2900 = np.sum(frac[8:10]) * 100.0 # capas 8..9 (1192-2870 m)
            f_gt2900 = np.sum(frac[10:]) * 100.0     # capas 10..14 (>2870 m)
            z_mean = float(np.sum(frac * Z_MID_REF))
        else:
            f_l1 = f_lt500 = f_500_1200 = f_1200_2900 = f_gt2900 = z_mean = np.nan

        gfas_mami = float(gfas_df.loc[ep, "mami_pond_masa_m"]) if ep in gfas_df.index else np.nan
        gfas_apt = float(gfas_df.loc[ep, "apt_pond_masa_m"]) if ep in gfas_df.index else np.nan
        frac_ext = 100.0 - float(gfas_df.loc[ep, "pct_pm2p5_wrf_chimere"]) if ep in gfas_df.index else np.nan

        rows_t6.append({
            "episodio": ep,
            "bloque": "desarrollo" if ep != "E13" else "interno_sin_FIUNA",
            "n_dias_fem": vr["n_fem_days"],
            "fem_L1_pct": round(f_l1, 1),
            "fem_0_450m_pct": round(f_lt500, 1),
            "fem_450_1200m_pct": round(f_500_1200, 1),
            "fem_1200_2900m_pct": round(f_1200_2900, 1),
            "fem_gt2900m_pct": round(f_gt2900, 1),
            "fem_z_inj_media_m": round(z_mean, 1),
            "gfas_mami_w_m": round(gfas_mami, 1),
            "gfas_apt_w_m": round(gfas_apt, 1),
            "gfas_emision_externa_pct": round(frac_ext, 1),
            "out_sfc_ugm3": round(vr["sfc_mean"], 2),
            "out_col_mean_ugm3": round(vr["ccol_mean"], 2),
            "out_col_mass_mgm2": round(vr["mcol_mean"], 2),
            "out_ratio_sfc_col_med": round(vr["ratio_sfc_col_med"], 2),
            "out_frac_L1_pct": round(vr["fl1_pct"], 2),
            "out_frac_pbl_pct": round(vr["fpbl_pct"], 1),
            "out_frac_gt1200m_pct": round(vr["fgt1200_pct"], 1),
            "out_pblh_mean_m": round(vr["pblh_mean_m"], 1),
        })

    t6 = pd.DataFrame(rows_t6)
    t6.to_csv(TAB_DIR / "06_chimere_vertical_inyeccion_y_columna.tsv", sep="\t", index=False)
    print("Guardada tabla 06 (vertical _fem y _out 3D):", len(t6), "filas")
    print(t6[["episodio", "fem_0_450m_pct", "fem_1200_2900m_pct", "fem_z_inj_media_m", "gfas_mami_w_m", "out_col_mass_mgm2", "out_ratio_sfc_col_med", "out_frac_pbl_pct", "out_frac_gt1200m_pct"]].to_string(index=False))

    # 2. Diagnóstico condiciones químicas de borde (IBC)
    i_cluster = {ep: ep_dates_all[ep] for ep in TARGET_EPS if ep in IBC_ON_CLUSTER}
    i_compute = {ep: ep_dates_all[ep] for ep in TARGET_EPS if ep not in IBC_ON_CLUSTER}
    ibc_res = {}
    ibc_res.update(run_worker(build_worker_code("ibc", i_cluster), on_compute=False))
    ibc_res.update(run_worker(build_worker_code("ibc", i_compute), on_compute=True))

    rows_t7 = []
    for ep in TARGET_EPS:
        ir = ibc_res[ep]
        frac_ext = 100.0 - float(gfas_df.loc[ep, "pct_pm2p5_wrf_chimere"]) if ep in gfas_df.index else np.nan
        rows_t7.append({
            "episodio": ep,
            "n_dias_ibc": ir["n_days"],
            "gfas_emision_externa_pct": round(frac_ext, 1),
            "CO_north_ppb": round(ir["co_north_mean_ppb"], 1) if ir["co_north_mean_ppb"] is not None else np.nan,
            "CO_north_std_diaria_ppb": round(ir["co_north_std_daily_ppb"], 2) if ir["co_north_std_daily_ppb"] is not None else np.nan,
            "CO_north_p90_ppb": round(ir["co_north_p90_ppb"], 1) if ir["co_north_p90_ppb"] is not None else np.nan,
            "CO_south_ppb": round(ir["co_south_mean_ppb"], 1) if ir["co_south_mean_ppb"] is not None else np.nan,
            "CO_east_ppb": round(ir["co_east_mean_ppb"], 1) if ir["co_east_mean_ppb"] is not None else np.nan,
            "CO_west_ppb": round(ir["co_west_mean_ppb"], 1) if ir["co_west_mean_ppb"] is not None else np.nan,
            "CO_top_ppb": round(ir["co_top_mean_ppb"], 1) if ir["co_top_mean_ppb"] is not None else np.nan,
            "BC_OC_fin_north_ppb": round(ir["carb_fin_north_ppb"], 3) if ir["carb_fin_north_ppb"] is not None else np.nan,
            "BC_OC_fin_north_ugm3_ref": round(ir["carb_fin_north_ugm3_ref"], 2) if ir["carb_fin_north_ugm3_ref"] is not None else np.nan,
            "aer_fin_north_ugm3_ref": round(ir["aer_fin_north_ugm3_ref"], 2) if ir["aer_fin_north_ugm3_ref"] is not None else np.nan,
            "aer_fin_south_ugm3_ref": round(ir["aer_fin_south_ugm3_ref"], 2) if ir["aer_fin_south_ugm3_ref"] is not None else np.nan,
            "dust_fin_north_ugm3_ref": round(ir["dust_fin_north_ugm3_ref"], 2) if ir["dust_fin_north_ugm3_ref"] is not None else np.nan,
        })

    t7 = pd.DataFrame(rows_t7)
    t7.to_csv(TAB_DIR / "07_chimere_bordes_quimicos_ibc.tsv", sep="\t", index=False)
    print("\nGuardada tabla 07 (bordes químicos IBC):", len(t7), "filas")
    print(t7[["episodio", "gfas_emision_externa_pct", "CO_north_ppb", "CO_north_std_diaria_ppb", "CO_south_ppb", "BC_OC_fin_north_ugm3_ref", "aer_fin_north_ugm3_ref"]].to_string(index=False))


if __name__ == "__main__":
    main()
