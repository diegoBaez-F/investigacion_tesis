"""Validación independiente y dirigida del producto intermedio propio FIUNA v1."""
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

PRODUCT_ROOT = Path(
    "/home/dbaez/pm25_ml_experiment/02_data_intermediate/"
    "sensores_bajo_costo/fiuna_intermedio_propio_v1"
)
CODEX_ROOT = Path(
    "/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/FIUNA/CODEX"
)
FIELDS = ["pm1", "pm25", "pm10", "temp", "hum", "pres", "bat"]
STEP_NS = 300_000_000_000
ASSIGN_RUNS = {"M021", "M023", "M028", "M030"}


def sha256_file(path: Path) -> str:
    with path.open("rb") as fh:
        return hashlib.file_digest(fh, "sha256").hexdigest()


def parse_token_str(tok: str):
    if tok in ("", "N/A"):
        return None
    return tok


def check_schemas_and_reference_tables():
    """Punto 1: Correspondencia de esquemas reales y tablas rectoras en E/."""
    fuentes = pq.read_table(PRODUCT_ROOT / "A/fuentes.parquet")
    expected_fuentes_cols = [
        "grupo", "identificador", "ruta", "bytes", "mtime_iso", "sha256", "fuente_id"
    ]
    assert fuentes.column_names == expected_fuentes_cols, fuentes.column_names
    assert fuentes.num_rows == 32

    a0 = pq.read_table(PRODUCT_ROOT / "A/filas_01.parquet")
    expected_a_cols = [
        "fila_uid", "fuente_id", "linea", "byte_inicio", "longitud_bytes", "id",
        "marca_original", "utc_candidata", "utc_asignada", "destino",
        "representante_uid", "tipo_consolidacion", "pm10_normalizado",
        "bloque_compensatorio", "utc_menos_reloj_min", "grupo_racha",
        "mascara_disponibilidad",
    ]
    assert a0.column_names == expected_a_cols, a0.column_names
    assert a0["marca_original"].type == pa.timestamp("ns")
    assert a0["utc_candidata"].type == pa.timestamp("ns", "UTC")
    assert a0["utc_asignada"].type == pa.timestamp("ns", "UTC")
    assert a0["mascara_disponibilidad"].type == pa.uint8()

    b2 = pq.read_table(PRODUCT_ROOT / "B/Estacion2.parquet")
    for col in FIELDS:
        assert b2[col].type == pa.decimal128(18, 6), (col, b2[col].type)

    c_tbl = pq.read_table(PRODUCT_ROOT / "C/indeterminadas.parquet")
    for col in FIELDS:
        assert c_tbl[col].type == pa.decimal128(18, 6), (col, c_tbl[col].type)
    assert c_tbl["utc_ancla_anterior"].type == pa.timestamp("ns", "UTC")
    assert c_tbl["utc_ancla_posterior"].type == pa.timestamp("ns", "UTC")

    d2 = pq.read_table(PRODUCT_ROOT / "D/Estacion2.parquet")
    assert d2["utc"].type == pa.timestamp("ns", "UTC")
    assert d2["hay_observacion"].type == pa.bool_()
    for col in FIELDS:
        assert d2[col].type == pa.decimal128(18, 6), (col, d2[col].type)

    e_ops = pq.read_table(PRODUCT_ROOT / "E/operaciones.parquet")
    e_df = e_ops.select(["fila_uid", "decision"]).to_pandas()
    assert e_df.duplicated(subset=["fila_uid", "decision"]).sum() == 0, "Clave E no única"

    manifest = json.loads((PRODUCT_ROOT / "MANIFIESTO_PRODUCTO.json").read_text())
    for k in ["bloques", "eventos", "e052", "rachas", "m032"]:
        tsv_path = Path(manifest["insumos"][k]["ruta"])
        assert sha256_file(tsv_path) == manifest["insumos"][k]["sha256"], k
        tsv_df = pd.read_csv(tsv_path, sep="\t")
        pq_df = pq.read_table(PRODUCT_ROOT / f"E/{k}.parquet").to_pandas()
        assert pq_df.shape == tsv_df.shape, (k, pq_df.shape, tsv_df.shape)
        assert list(pq_df.columns) == list(tsv_df.columns), k
    return {"fuentes": fuentes, "manifest": manifest, "e_ops": e_ops}


def compute_independent_utc_offset_min(
    station: str, year: int, lines_arr: np.ndarray,
    eventos_df: pd.DataFrame, bloques_df: pd.DataFrame, e052_df: pd.DataFrame
):
    """Calcula independientemente el desplazamiento UTC - reloj (minutos) por fila."""
    base = 240 if year == 2019 else 180
    offset = np.full(len(lines_arr), base, dtype=np.int16)
    ev = eventos_df[(eventos_df.estacion == station) & (eventos_df.anio == year)]
    for row in ev.itertuples():
        delta = 60 if "+1h_offset_UTC" in row.efecto_reloj else -60
        offset[lines_arr >= row.csv_line_nueva] += delta

    comp_expected = np.full(len(lines_arr), None, dtype=object)
    bl = bloques_df[(bloques_df.estacion == station) & (bloques_df.anio == year)]
    for row in bl.itertuples():
        mask = (lines_arr >= row.csv_line_inicio) & (lines_arr <= row.csv_line_fin)
        assert int(mask.sum()) == int(row.n_registros_bloque)
        offset[mask] -= 60
        comp_expected[mask] = f"{station}/{year}/{row.csv_line_inicio}"

    if (station, year) == ("Estacion11", 2019):
        mask = np.isin(lines_arr, e052_df["fila_movida"].to_numpy())
        assert int(mask.sum()) == 6
        offset[mask] -= 60
        comp_expected[mask] = "E052"
    return offset, comp_expected


def validate_all():
    info = check_schemas_and_reference_tables()
    fuentes_df = info["fuentes"].to_pandas()
    manifest = info["manifest"]

    pm10_tsv = pd.read_csv(
        manifest["insumos"]["pm10"]["ruta"], sep="\t", dtype={"token": str, "candidato": str}
    )
    vacios_tsv = pd.read_csv(manifest["insumos"]["vacios"]["ruta"], sep="\t")
    eventos_df = pd.read_csv(manifest["insumos"]["eventos"]["ruta"], sep="\t")
    bloques_df = pd.read_csv(manifest["insumos"]["bloques"]["ruta"], sep="\t")
    e052_df = pd.read_csv(manifest["insumos"]["e052"]["ruta"], sep="\t")
    rachas_df = pd.read_csv(manifest["insumos"]["rachas"]["ruta"], sep="\t")
    filas_rachas_df = pd.read_csv(manifest["insumos"]["filas_rachas"]["ruta"], sep="\t")
    filas_rachas_df = filas_rachas_df.merge(
        rachas_df[["grupo", "estacion", "anio"]], on="grupo", validate="many_to_one"
    )
    balance_tsv = pd.read_csv(PRODUCT_ROOT / "BALANCE_REGISTROS.tsv", sep="\t")
    limites_tsv = pd.read_csv(PRODUCT_ROOT / "LIMITES_RETICULA.tsv", sep="\t")

    c_tbl = pq.read_table(PRODUCT_ROOT / "C/indeterminadas.parquet")
    c_df = c_tbl.to_pandas()

    # Verificar que C preserva exactamente las 2.247 filas indeterminadas y M032
    assert len(c_df) == 2247
    assert c_df["utc_asignada"].isna().all()
    assert c_df["fila_uid"].is_unique
    assert not c_df["grupo_racha"].isin(ASSIGN_RUNS).any()
    assert c_df["representante_uid"].nunique() == 2244

    # Verificar igualdad numérica en los 3 pares de M032 en C
    c_by_uid = c_df.set_index("fila_uid")
    c_copies = c_df[c_df["representante_uid"] != c_df["fila_uid"]]
    assert len(c_copies) == 3
    assert set(c_copies["grupo_racha"]) == {"M032"}
    assert (c_copies["tipo_consolidacion"] == "parcial").all()
    for row in c_copies.itertuples():
        rep = c_by_uid.loc[row.representante_uid]
        assert row.grupo_racha == rep.grupo_racha
        assert row.utc_candidata == rep.utc_candidata
        assert row.mascara_disponibilidad == rep.mascara_disponibilidad
        for col in FIELDS:
            v1, v2 = getattr(row, col), getattr(rep, col)
            assert (v1 is None and v2 is None) or (v1 == v2)

    # Cargar B y D por estación para trazabilidad y retícula
    b_by_station = {}
    d_by_station = {}
    for st in sorted({s.split("_")[0] for s in fuentes_df["identificador"]}):
        b_by_station[st] = pq.read_table(PRODUCT_ROOT / f"B/{st}.parquet")
        d_by_station[st] = pq.read_table(PRODUCT_ROOT / f"D/{st}.parquet")

    total_fisicas = 0
    total_vacias = 0
    total_B = 0
    total_B_vinc = 0
    total_C = 0
    total_pm10 = 0
    total_comp = 0
    total_racha_asig = 0

    b_uid_to_station_row = {}
    for st, b_tbl in b_by_station.items():
        uids = b_tbl["fila_uid"].to_numpy()
        for idx, uid in enumerate(uids):
            b_uid_to_station_row[int(uid)] = (st, idx)

    # Validar los 32 CSV originales byte a byte y fila a fila contra A, B, C
    for src in fuentes_df.itertuples():
        station, year_str = src.identificador.split("_")
        year = int(year_str)
        csv_path = Path(src.ruta)
        assert csv_path.stat().st_size == int(src.bytes)
        raw_bytes = csv_path.read_bytes()
        assert hashlib.sha256(raw_bytes).hexdigest() == src.sha256

        raw_lines = raw_bytes.splitlines(keepends=True)
        n_lines = len(raw_lines)
        total_fisicas += n_lines

        a_tbl = pq.read_table(PRODUCT_ROOT / f"A/filas_{src.fuente_id:02d}.parquet")
        a_df = a_tbl.to_pandas()
        assert len(a_df) == n_lines
        assert np.array_equal(a_df["linea"].to_numpy(), np.arange(1, n_lines + 1))
        assert np.array_equal(
            a_df["fila_uid"].to_numpy(), src.fuente_id * 1_000_000 + np.arange(1, n_lines + 1)
        )

        # Verificar trazabilidad exacta de bytes (reconstrucción 100% del CSV desde A)
        starts = a_df["byte_inicio"].to_numpy()
        lens = a_df["longitud_bytes"].to_numpy()
        reconstructed_bytes = b"".join(
            raw_bytes[s : s + l] for s, l in zip(starts, lens)
        )
        assert reconstructed_bytes == raw_bytes, f"Desajuste de bytes en {src.identificador}"

        # Separar vacías y con contenido
        vacias_mask = (a_df["destino"] == "vacia").to_numpy()
        n_vac = int(vacias_mask.sum())
        total_vacias += n_vac
        vac_expected = vacios_tsv[
            (vacios_tsv.estacion == station) & (vacios_tsv.anio == year)
        ]["linea"].to_numpy()
        assert np.array_equal(a_df.loc[vacias_mask, "linea"].to_numpy(), vac_expected)
        for idx in np.where(vacias_mask)[0]:
            assert raw_bytes[starts[idx] : starts[idx] + lens[idx]].rstrip(b"\r\n") == b";;;;;;;;;"
        for col in ["id", "marca_original", "utc_candidata", "utc_asignada",
                    "representante_uid", "mascara_disponibilidad"]:
            assert a_df.loc[vacias_mask, col].isna().all()

        # Filas con contenido
        non_vac = a_df[~vacias_mask].copy()
        lines_nv = non_vac["linea"].to_numpy()
        offsets_exp, comp_exp = compute_independent_utc_offset_min(
            station, year, lines_nv, eventos_df, bloques_df, e052_df
        )
        assert np.array_equal(non_vac["utc_menos_reloj_min"].to_numpy(), offsets_exp)
        assert np.array_equal(
            non_vac["bloque_compensatorio"].fillna("").to_numpy(),
            np.where(pd.isna(comp_exp), "", comp_exp),
        )
        total_comp += int(non_vac["bloque_compensatorio"].notna().sum())

        # Verificar marca_original y utc_candidata directamente desde tokens de fecha/hora
        pm10_sub = pm10_tsv[(pm10_tsv.estacion == station) & (pm10_tsv.anio == year)]
        pm10_map = {int(r.fila): r.token for r in pm10_sub.itertuples()}
        assert int(non_vac["pm10_normalizado"].sum()) == len(pm10_map)
        total_pm10 += len(pm10_map)

        # Parseo independiente de cada fila con contenido
        parsed_ids = np.empty(len(non_vac), dtype=np.int64)
        parsed_masks = np.zeros(len(non_vac), dtype=np.uint8)
        parsed_vals = {col: [] for col in FIELDS}
        date_strs = []

        for pos, (s, l, ln, pm_norm) in enumerate(zip(
            starts[~vacias_mask], lens[~vacias_mask], lines_nv, non_vac["pm10_normalizado"]
        )):
            text_line = raw_bytes[s : s + l].rstrip(b"\r\n").decode("ascii")
            parts = [p.strip('"') for p in text_line.split(";")]
            assert len(parts) == 10, (src.identificador, ln, parts)
            parsed_ids[pos] = int(parts[0])
            date_strs.append(f"{parts[1]} {parts[2]}")
            if pm_norm:
                assert parts[5] == pm10_map[int(ln)]
                parts[5] = parts[5].replace(".", "", 1)
            mask_val = 0
            for bit, col in enumerate(FIELDS):
                tok = parse_token_str(parts[3 + bit])
                parsed_vals[col].append(tok)
                if tok is not None:
                    mask_val |= 1 << bit
            parsed_masks[pos] = mask_val

        assert np.array_equal(non_vac["id"].to_numpy(dtype=np.int64), parsed_ids)
        assert np.array_equal(non_vac["mascara_disponibilidad"].to_numpy(dtype=np.uint8), parsed_masks)

        # Verificar marca_original y utc_candidata = marca_original + offset
        ts_orig = pd.Series(pd.to_datetime(date_strs, dayfirst=True, format="mixed"))
        assert (non_vac["marca_original"].reset_index(drop=True) == ts_orig).all()
        ts_cand_exp = ts_orig.dt.tz_localize("UTC") + pd.to_timedelta(offsets_exp, unit="m")
        assert (non_vac["utc_candidata"].reset_index(drop=True) == ts_cand_exp).all()

        # Verificar conteos de destino y balance por CSV
        dest_counts = a_df["destino"].value_counts().to_dict()
        n_B = dest_counts.get("B", 0)
        n_Bv = dest_counts.get("B_vinculada", 0)
        n_C = dest_counts.get("C", 0)
        assert n_vac + n_B + n_Bv + n_C == n_lines
        total_B += n_B
        total_B_vinc += n_Bv
        total_C += n_C

        bal_row = balance_tsv[balance_tsv.fuente_id == src.fuente_id].iloc[0]
        assert int(bal_row.filas_fisicas) == n_lines
        assert int(bal_row.vacias) == n_vac
        assert int(bal_row.B) == n_B
        assert int(bal_row.B_vinculadas) == n_Bv
        assert int(bal_row.C_fisicas) == n_C

        # Verificar 4 rachas asignables independientemente por ID y dos anclas
        runs_sub = rachas_df[(rachas_df.estacion == station) & (rachas_df.anio == year)]
        by_line_nv = non_vac.set_index("linea")
        for g in runs_sub.itertuples():
            fr = filas_rachas_df[filas_rachas_df.grupo == g.grupo]
            assert len(fr) == g.n
            sub_a = by_line_nv.loc[fr["linea"].to_numpy()]
            assert (sub_a["grupo_racha"] == g.grupo).all()
            if g.grupo in ASSIGN_RUNS:
                total_racha_asig += len(fr)
                t_prev = by_line_nv.loc[g.linea_inicial - 1, "utc_candidata"]
                t_post = by_line_nv.loc[g.linea_final + 1, "utc_candidata"]
                id_prev = int(by_line_nv.loc[g.linea_inicial - 1, "id"])
                id_post = int(by_line_nv.loc[g.linea_final + 1, "id"])
                left = t_prev + pd.to_timedelta((sub_a["id"] - id_prev) * 5, unit="m")
                right = t_post + pd.to_timedelta((sub_a["id"] - id_post) * 5, unit="m")
                assert (left == right).all()
                assert (sub_a["utc_asignada"] == left).all()
            else:
                assert sub_a["utc_asignada"].isna().all()

        # Verificar valores en B (incluidas B_vinculada vía representante_uid) y C
        b_tbl_st = b_by_station[station]
        nv_dest = non_vac["destino"].to_numpy()
        nv_rep = non_vac["representante_uid"].to_numpy(dtype=np.int64)
        nv_uid = non_vac["fila_uid"].to_numpy(dtype=np.int64)
        nv_utc_asig = non_vac["utc_asignada"].reset_index(drop=True)
        nv_utc_cand = non_vac["utc_candidata"].reset_index(drop=True)
        nv_mask = non_vac["mascara_disponibilidad"].to_numpy(dtype=np.uint8)

        b_sel = np.isin(nv_dest, ["B", "B_vinculada"])
        if b_sel.any():
            b_indices = pa.array([b_uid_to_station_row[int(u)][1] for u in nv_rep[b_sel]], type=pa.int64())
            assert all(b_uid_to_station_row[int(u)][0] == station for u in nv_rep[b_sel])
            b_sub = b_tbl_st.take(b_indices)
            assert (pd.Series(b_sub["utc_asignada"].to_pandas()) == nv_utc_asig[b_sel].reset_index(drop=True)).all()
            assert np.array_equal(b_sub["mascara_disponibilidad"].to_numpy(), nv_mask[b_sel])
            sel_pos = np.where(b_sel)[0]
            for col in FIELDS:
                expected_arr = pc.cast(
                    pa.array([parsed_vals[col][p] for p in sel_pos], type=pa.string()),
                    pa.decimal128(18, 6),
                )
                assert b_sub[col].combine_chunks().equals(expected_arr), (src.identificador, col)

        c_sel = nv_dest == "C"
        if c_sel.any():
            c_sub = c_by_uid.loc[nv_uid[c_sel]].reset_index()
            assert np.array_equal(c_sub["representante_uid"].to_numpy(dtype=np.int64), nv_rep[c_sel])
            assert (c_sub["utc_candidata"] == nv_utc_cand[c_sel].reset_index(drop=True)).all()
            assert np.array_equal(c_sub["mascara_disponibilidad"].to_numpy(dtype=np.uint8), nv_mask[c_sel])
            sel_pos = np.where(c_sel)[0]
            for col in FIELDS:
                expected_col = [Decimal(parsed_vals[col][p]) if parsed_vals[col][p] is not None else None for p in sel_pos]
                assert c_sub[col].tolist() == expected_col, (src.identificador, "C", col)
        print(f"OK {src.identificador}: {n_lines} filas", file=sys.stderr, flush=True)

    # Verificar balance global
    assert total_fisicas == 2_901_003
    assert total_vacias == 72
    assert total_B == 2_897_064
    assert total_B_vinc == 1_620
    assert total_C == 2_247
    assert total_vacias + total_B + total_B_vinc + total_C == 2_901_003
    assert total_pm10 == 94
    assert total_comp == 534
    assert total_racha_asig == 33

    # Punto 6: Verificar retícula D y LIMITES_RETICULA.tsv
    total_d_pos = 0
    total_d_obs = 0
    total_d_vac = 0
    total_d_null_obs = 0
    total_b_null_cells = 0

    for st in sorted(b_by_station):
        b_tbl = b_by_station[st]
        d_tbl = d_by_station[st]
        b_utc = b_tbl["utc_asignada"].cast(pa.int64()).to_numpy()
        d_utc = d_tbl["utc"].cast(pa.int64()).to_numpy()
        hay = d_tbl["hay_observacion"].to_numpy()

        # B estrictamente creciente y en pasos múltiplos de 5 min
        assert np.all(np.diff(b_utc) > 0)
        assert np.all(b_utc % STEP_NS == 0)

        # D cubre exactamente [min(B), max(B)] con paso constante de 5 min
        assert hay[0] and hay[-1]
        assert d_utc[0] == b_utc[0] and d_utc[-1] == b_utc[-1]
        assert np.all(np.diff(d_utc) == STEP_NS)

        obs_d = d_tbl.filter(d_tbl["hay_observacion"])
        vac_d = d_tbl.filter(pc.invert(d_tbl["hay_observacion"]))
        assert obs_d.num_rows == b_tbl.num_rows
        assert obs_d["utc"].combine_chunks().equals(b_tbl["utc_asignada"].combine_chunks())
        for col in ["fila_uid", "mascara_disponibilidad", *FIELDS]:
            assert obs_d[col].combine_chunks().equals(b_tbl[col].combine_chunks())
            assert vac_d[col].null_count == vac_d.num_rows

        # Verificar mascara_disponibilidad bit a bit en B
        b_mask = b_tbl["mascara_disponibilidad"].to_numpy()
        for bit, col in enumerate(FIELDS):
            assert np.array_equal((b_mask >> bit) & 1, pc.is_valid(b_tbl[col]).to_numpy())
            total_b_null_cells += b_tbl[col].null_count

        obs_with_null = int(pc.sum(pc.less(b_tbl["mascara_disponibilidad"], 127)).as_py())
        lim_row = limites_tsv[limites_tsv.estacion == st].iloc[0]
        assert int(lim_row.posiciones) == d_tbl.num_rows
        assert int(lim_row.observadas) == obs_d.num_rows
        assert int(lim_row.vacias) == vac_d.num_rows
        assert int(lim_row.observadas_con_algun_campo_nulo) == obs_with_null

        total_d_pos += d_tbl.num_rows
        total_d_obs += obs_d.num_rows
        total_d_vac += vac_d.num_rows
        total_d_null_obs += obs_with_null

    assert total_d_pos == 3_090_138
    assert total_d_obs == 2_897_064
    assert total_d_vac == 193_074
    assert total_d_null_obs == 271_272
    assert total_b_null_cells == 813_816

    summary = {
        "estado": "APROBADA",
        "csv_verificados": 32,
        "filas_fisicas": total_fisicas,
        "vacias": total_vacias,
        "B": total_B,
        "B_vinculadas": total_B_vinc,
        "C_fisicas": total_C,
        "C_representantes_numericos": int(c_df["representante_uid"].nunique()),
        "pm10_normalizados": total_pm10,
        "compensadas": total_comp,
        "rachas_asignadas_filas": total_racha_asig,
        "nulos_en_campos_B": total_b_null_cells,
        "reticula_posiciones": total_d_pos,
        "reticula_observadas": total_d_obs,
        "reticula_vacias": total_d_vac,
        "reticula_observadas_con_algun_campo_nulo": total_d_null_obs,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    validate_all()
