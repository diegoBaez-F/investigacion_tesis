"""Generador reproducible del manifiesto de particiones temporales FIUNA (Alternativa 2A).

Lee exclusivamente en modo de solo lectura los 11 Parquet horarios de
`fiuna_horario_exploratorio_v1/horario/` y el inventario de episodios
`01_episodios_2019_2020.csv`. No entrena modelos ni modifica insumos.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow as pa

HORIZONS = [1, 3, 6, 12, 24]

STATION_GROUPS_2021 = {
    "Estacion1": "Grupo_I_estable_sin_2019",
    "Estacion2": "Grupo_III_deterioro_2021_compresion_2020",
    "Estacion3": "Grupo_III_escalon_2021_09",
    "Estacion4": "Grupo_II_compresion_D10_2020_04",
    "Estacion5": "Grupo_I_estable",
    "Estacion6": "Grupo_III_escalon_2021_03",
    "Estacion7": "Grupo_I_estable_huecos_2020Q4",
    "Estacion8": "Grupo_I_estable",
    "Estacion9": "Grupo_I_estable_fondo_urbano",
    "Estacion10": "Grupo_I_estable_huecos_2020Q4",
    "Estacion11": "Grupo_III_deterioro_2021_sin_met_nativa",
}

# Definicion canonica de la Alternativa 2A (fechas UTC, extremo derecho exclusivo).
# Regla causal exacta (C2, C7, ec. 4.13 de §4.6.1):
#   - t_n = cierre de la ultima hora de referencia (`fin_utc` de la hora de origen).
#   - I_{n,h} = [t_n + (h-1)*1h, t_n + h*1h), cierra en t_n + h*1h.
#   - Para un bloque [inicio, fin):
#       * origen t_n >= inicio (en ajuste, primer t_n valido del bloque; en evaluacion, t_n >= corte)
#       * etiqueta cierra en t_n + h*1h <= fin (sin fuga de etiquetas ni margen arbitrario adicional)
#       * hora de referencia (que cierra en t_n) y hora objetivo (que cierra en t_n + h*1h)
#         deben cumplir `pm25_cubre_6 == True`.
PARTITIONS = [
    {
        "id": "fold_1",
        "rol": "entrenamiento",
        "inicio_utc": "2019-04-01T00:00:00Z",
        "fin_utc_exclusivo": "2019-10-29T00:00:00Z",
        "nota": "Pliegue 1 ajuste; corte en 2019-10-29 para preservar E06 integro en validacion.",
    },
    {
        "id": "fold_1",
        "rol": "validacion",
        "inicio_utc": "2019-10-29T00:00:00Z",
        "fin_utc_exclusivo": "2020-01-01T00:00:00Z",
        "nota": "Pliegue 1 validacion; preserva E06 completo (2019-10-30..2019-11-06) y E07.",
    },
    {
        "id": "fold_2",
        "rol": "entrenamiento",
        "inicio_utc": "2019-04-01T00:00:00Z",
        "fin_utc_exclusivo": "2020-01-01T00:00:00Z",
        "nota": "Pliegue 2 ajuste expansivo (todo 2019; Estacion1 ausente en ajuste).",
    },
    {
        "id": "fold_2",
        "rol": "validacion",
        "inicio_utc": "2020-01-01T00:00:00Z",
        "fin_utc_exclusivo": "2020-03-01T00:00:00Z",
        "nota": "Pliegue 2 validacion (verano 2020; E09; Estacion1 solo evaluable en modelos globales/transferencia).",
    },
    {
        "id": "fold_3",
        "rol": "entrenamiento",
        "inicio_utc": "2019-04-01T00:00:00Z",
        "fin_utc_exclusivo": "2020-03-01T00:00:00Z",
        "nota": "Pliegue 3 ajuste expansivo (incluye ene-feb 2020 de Estacion1).",
    },
    {
        "id": "fold_3",
        "rol": "validacion",
        "inicio_utc": "2020-03-01T00:00:00Z",
        "fin_utc_exclusivo": "2020-05-01T00:00:00Z",
        "nota": "Pliegue 3 validacion (otono 2020; E10 de 17 dias; las 11 estaciones tienen entrenamiento previo).",
    },
    {
        "id": "desarrollo_completo",
        "rol": "reajuste_final",
        "inicio_utc": "2019-04-01T00:00:00Z",
        "fin_utc_exclusivo": "2020-05-01T00:00:00Z",
        "nota": "Reajuste final con hiperparametros congelados tras los 3 pliegues (Estacion1: 4 meses completos).",
    },
    {
        "id": "prueba_principal",
        "rol": "prueba_final",
        "inicio_utc": "2020-05-01T00:00:00Z",
        "fin_utc_exclusivo": "2021-01-01T00:00:00Z",
        "nota": "Prueba principal sellada (may-dic 2020; temporada completa de incendios 2020 E11-E15; alineada con reserva de ausencias).",
    },
    {
        "id": "reserva_complementaria_2021",
        "rol": "reserva_complementaria",
        "inicio_utc": "2021-01-01T00:00:00Z",
        "fin_utc_exclusivo": "2022-01-01T00:00:00Z",
        "nota": "Reserva opcional fuera del periodo principal para experimentos complementarios de estabilidad y generalizacion (sin compromiso de uso).",
    },
]


def sha256_file(path: Path) -> str:
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def count_eligible(fin_utc: pd.Series, valid_c6: np.ndarray, start_ts: pd.Timestamp, end_ts: pd.Timestamp):
    """Calcula origenes elegibles por horizonte h y en interseccion comun de los 5 horizontes.

    `fin_utc` esta ordenado horariamente sin saltos (calendario UTC continuo).
    El indice i representa la hora [fin_utc[i]-1h, fin_utc[i]) con cierre t_n = fin_utc[i].
    La hora objetivo para horizonte h es el indice i + h (cierre t_n + h*1h).
    """
    t = fin_utc.to_numpy()
    n_total = len(t)
    in_start = fin_utc >= start_ts
    per_h = {}
    common_mask = in_start.to_numpy() & valid_c6.copy()
    for h in HORIZONS:
        shifted_valid = np.zeros(n_total, dtype=bool)
        shifted_valid[: n_total - h] = valid_c6[h:]
        target_end_ok = np.zeros(n_total, dtype=bool)
        target_end_ok[: n_total - h] = (fin_utc.iloc[h:] <= end_ts).to_numpy()
        elig = in_start.to_numpy() & valid_c6 & shifted_valid & target_end_ok
        # Verificacion causal estricta: todo objetivo elegible cierra <= end_ts y todo origen >= start_ts.
        if elig.any():
            idx = np.where(elig)[0]
            assert (fin_utc.iloc[idx] >= start_ts).all()
            assert (fin_utc.iloc[idx + h] <= end_ts).all()
            # Verificacion de continuidad temporal exacta (delta = h horas).
            assert ((fin_utc.iloc[idx + h].reset_index(drop=True) - fin_utc.iloc[idx].reset_index(drop=True)) == pd.Timedelta(hours=h)).all()
        per_h[h] = int(elig.sum())
        common_mask &= shifted_valid & target_end_ok
    per_h["comun_5h"] = int(common_mask.sum())
    # Tambien contabilizamos horas calendario con pm25_cubre_6 dentro de [start_ts, end_ts)
    # usando inicio_utc = fin_utc - 1h.
    inicio_utc = fin_utc - pd.Timedelta(hours=1)
    horas_bloque_c6 = int(((inicio_utc >= start_ts) & (inicio_utc < end_ts) & valid_c6).sum())
    return per_h, horas_bloque_c6


def map_episodes(episodes_csv: Path) -> pd.DataFrame:
    ep = pd.read_csv(episodes_csv)
    rows = []
    # Bloques disjuntos del periodo principal (para verificacion de no-fragmentacion)
    disjoint_blocks = [
        ("fold_1_entrenamiento", pd.Timestamp("2019-04-01T00:00:00Z"), pd.Timestamp("2019-10-29T00:00:00Z")),
        ("fold_1_validacion", pd.Timestamp("2019-10-29T00:00:00Z"), pd.Timestamp("2020-01-01T00:00:00Z")),
        ("fold_2_validacion", pd.Timestamp("2020-01-01T00:00:00Z"), pd.Timestamp("2020-03-01T00:00:00Z")),
        ("fold_3_validacion", pd.Timestamp("2020-03-01T00:00:00Z"), pd.Timestamp("2020-05-01T00:00:00Z")),
        ("prueba_principal", pd.Timestamp("2020-05-01T00:00:00Z"), pd.Timestamp("2021-01-01T00:00:00Z")),
    ]
    for _, r in ep.iterrows():
        s = pd.Timestamp(r["start_utc"])
        e = pd.Timestamp(r["end_utc_exclusive"])
        matched = []
        for bname, bs, be in disjoint_blocks:
            ov_s = max(s, bs)
            ov_e = min(e, be)
            if ov_e > ov_s:
                hrs = int((ov_e - ov_s) / pd.Timedelta(hours=1))
                matched.append(f"{bname}({hrs}h)")
        rows.append(
            {
                "episode_id": r["episode_id"],
                "start_utc": r["start_utc"],
                "end_utc_exclusive": r["end_utc_exclusive"],
                "duration_hours": int(r["duration_hours"]),
                "gfas_fire_level": r["gfas_fire_level"],
                "bloques_2A": " + ".join(matched),
                "fragmentado_en_frontera_principal": "prueba_principal" in " ".join(matched) and len(matched) > 1,
                "fragmentado_en_pliegues": len(matched) > 1,
            }
        )
    return pd.DataFrame(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="Genera el manifiesto reproducible de particiones 2A.")
    parser.add_argument(
        "--horario-dir",
        type=Path,
        default=Path("/home/dbaez/pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_horario_exploratorio_v1/horario"),
    )
    parser.add_argument(
        "--episodios-csv",
        type=Path,
        default=Path("/tmp/tesis_fiuna_final_main/METODOLOGIA/RESPALDO_WRF_CHIMERE/HISTORICO/01_episodios_2019_2020.csv"),
    )
    parser.add_argument("--out-dir", type=Path, required=True)
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    insumos_sha = {}
    station_rows = []
    station_bounds = {}

    for i in range(1, 12):
        st = f"Estacion{i}"
        pq_path = args.horario_dir / f"{st}.parquet"
        insumos_sha[str(pq_path)] = sha256_file(pq_path)
        df = pd.read_parquet(pq_path, columns=["inicio_utc", "fin_utc", "pm25_cubre_6", "cola_utc_2022"])
        # Verificacion de orden estricto horario sin saltos
        diffs = df["fin_utc"].diff().dropna()
        assert (diffs == pd.Timedelta(hours=1)).all(), f"Calendario discontinuo en {st}"
        valid_c6 = df["pm25_cubre_6"].to_numpy(dtype=bool)
        valid_fin = df.loc[valid_c6, "fin_utc"]
        station_bounds[st] = {
            "primera_hora_c6_inicio_utc": df.loc[valid_c6, "inicio_utc"].iloc[0].strftime("%Y-%m-%dT%H:%M:%SZ"),
            "primer_origen_tn_c6_utc": valid_fin.iloc[0].strftime("%Y-%m-%dT%H:%M:%SZ"),
            "ultima_hora_c6_fin_utc": valid_fin.iloc[-1].strftime("%Y-%m-%dT%H:%M:%SZ"),
            "grupo_2021": STATION_GROUPS_2021[st],
        }
        for part in PARTITIONS:
            s_ts = pd.Timestamp(part["inicio_utc"])
            e_ts = pd.Timestamp(part["fin_utc_exclusivo"])
            counts, horas_c6 = count_eligible(df["fin_utc"], valid_c6, s_ts, e_ts)
            row = {
                "particion": part["id"],
                "rol": part["rol"],
                "inicio_utc": part["inicio_utc"],
                "fin_utc_exclusivo": part["fin_utc_exclusivo"],
                "estacion": st,
                "nucleo_10_estaciones": st != "Estacion1",
                "grupo_2021": STATION_GROUPS_2021[st],
                "horas_c6_en_bloque": horas_c6,
            }
            for h in HORIZONS:
                row[f"n_h{h}"] = counts[h]
            row["n_comun_5h"] = counts["comun_5h"]
            station_rows.append(row)

    df_st = pd.DataFrame(station_rows)
    df_st.to_csv(args.out_dir / "tamanos_muestrales_estacion_horizonte.tsv", sep="\t", index=False)

    # Resumen agregado: nucleo 10 estaciones, Estacion1, red completa 11 estaciones, y Grupo I (para 2021)
    summary_rows = []
    for part in PARTITIONS:
        sub = df_st[(df_st["particion"] == part["id"]) & (df_st["rol"] == part["rol"])]
        for subset_name, mask in [
            ("nucleo_10_estaciones", sub["estacion"] != "Estacion1"),
            ("Estacion1", sub["estacion"] == "Estacion1"),
            ("red_11_estaciones", np.ones(len(sub), dtype=bool)),
            ("grupo_I_6_estaciones", sub["estacion"].isin(["Estacion1", "Estacion5", "Estacion7", "Estacion8", "Estacion9", "Estacion10"])),
        ]:
            g = sub[mask]
            srow = {
                "particion": part["id"],
                "rol": part["rol"],
                "subconjunto": subset_name,
                "estaciones_con_origenes_h1": int((g["n_h1"] > 0).sum()),
                "horas_c6_en_bloque": int(g["horas_c6_en_bloque"].sum()),
            }
            for h in HORIZONS:
                srow[f"n_h{h}"] = int(g[f"n_h{h}"].sum())
            srow["n_comun_5h"] = int(g["n_comun_5h"].sum())
            summary_rows.append(srow)

    df_sum = pd.DataFrame(summary_rows)
    df_sum.to_csv(args.out_dir / "resumen_particiones_por_horizonte.tsv", sep="\t", index=False)

    insumos_sha[str(args.episodios_csv)] = sha256_file(args.episodios_csv)
    df_ep = map_episodes(args.episodios_csv)
    df_ep.to_csv(args.out_dir / "asignacion_episodios_2A.tsv", sep="\t", index=False)

    # Comprobaciones clave sobre episodios
    e06_row = df_ep[df_ep["episode_id"] == "E06"].iloc[0]
    assert e06_row["bloques_2A"] == "fold_1_validacion(168h)", f"E06 no quedo integro en fold_1_validacion: {e06_row['bloques_2A']}"
    assert not df_ep["fragmentado_en_frontera_principal"].any(), "Algun episodio quedo fragmentado en la frontera de prueba_principal"

    manifest = {
        "esquema": "FIUNA_PARTICIONES_TEMPORALES_2A_PRELIMINAR",
        "estado": "adopcion_preliminar_sin_entrenamiento",
        "fecha_generacion": "2026-12-21",
        "producto_base": "fiuna_horario_exploratorio_v1",
        "criterio_cobertura": ">=6 observaciones validas por hora en [inicio_utc, fin_utc), sin extension temporal minima obligatoria",
        "convencion_temporal": {
            "referencia": "UTC (§4.6.1, ec. 4.13)",
            "origen_tn": "Cierre (fin_utc) de la ultima hora de referencia disponible al corte",
            "soporte_objetivo_I_nh": "[t_n + (h-1)*1h, t_n + h*1h)",
            "horizontes_h": HORIZONS,
            "regla_causal_etiquetas": "En todo bloque [inicio_utc, fin_utc_exclusivo), t_n >= inicio_utc y t_n + h*1h <= fin_utc_exclusivo, sin margenes adicionales arbitrarios.",
            "historia_anterior_al_origen": "Los origenes de validacion y prueba (t_n >= corte) pueden consumir legitimamente historia observada causal <= t_n anterior al corte; esto no constituye contaminacion siempre que los parametros y transformaciones se ajusten exclusivamente con etiquetas que cierran <= corte.",
            "nota_ventana_entrada_L": "Los tamanos muestrales aqui reportados reflejan la elegibilidad base (hora de referencia y hora objetivo con pm25_cubre_6). La longitud de ventana historica L se fijara en §4.6.2 y podra acotar marginalmente los primeros origenes tras el arranque o tras huecos de E7/E10.",
        },
        "tratamiento_Estacion1": {
            "inicio_reticula_utc": "2020-01-01T03:00:00Z",
            "primer_origen_tn_c6_utc": station_bounds["Estacion1"]["primer_origen_tn_c6_utc"],
            "modelos_independientes_por_estacion": "Excluida de fold_1 y fold_2 (0 datos de ajuste); evaluable en fold_3 (~1.436 h ajuste ene-feb 2020) y en prueba_principal (~2.899 h ajuste ene-abr 2020).",
            "modelos_globales_compartidos": "Opcionalmente evaluable en fold_2 como transferencia espacial (estacion no vista); reportar siempre metricas separadas para nucleo_10_estaciones y red_11_estaciones.",
        },
        "reserva_2021": {
            "periodo_utc": ["2021-01-01T00:00:00Z", "2022-01-01T00:00:00Z"],
            "estado": "reservado_para_experimentos_complementarios_sin_compromiso",
            "separacion_grupos": "Diferenciar explicitamente Grupo_I (6 estaciones sin colapso), Grupo_II (E4) y Grupo_III (E2, E3, E6, E11).",
        },
        "particiones": PARTITIONS,
        "estaciones": station_bounds,
        "entorno": {
            "python": platform.python_version(),
            "pandas": pd.__version__,
            "numpy": np.__version__,
            "pyarrow": pa.__version__,
        },
        "sha256_insumos": insumos_sha,
    }
    (args.out_dir / "MANIFIESTO_PARTICIONES_2A.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("MANIFIESTO_2A_OK")
    print(df_sum[df_sum["subconjunto"].isin(["nucleo_10_estaciones", "Estacion1", "red_11_estaciones"])].to_string(index=False))
    print("\n=== ASIGNACION EPISODIOS ===")
    print(df_ep[["episode_id", "gfas_fire_level", "bloques_2A", "fragmentado_en_pliegues"]].to_string(index=False))


if __name__ == "__main__":
    main()
