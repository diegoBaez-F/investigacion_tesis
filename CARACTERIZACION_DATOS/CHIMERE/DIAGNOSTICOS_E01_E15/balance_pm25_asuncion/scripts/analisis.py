"""Balance de PM2,5 en columna por intervalos de 6 h: cierre, tablas por episodio y figuras.

Masa(t+6h) - Masa(t) = flujo neto + emisión - depósito + resto
El resto se separa por especies (es exacto: todos los términos son lineales en la concentración).
"""
import csv
import datetime as dt
import multiprocessing as mp
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.backends.backend_pdf import PdfPages  # noqa: E402

sys.dont_write_bytecode = True
N = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(N / "scripts"))
import balance as B  # noqa: E402
from extraer import EPISODIOS, dias  # noqa: E402

S = N / "salidas"
PRINCIPAL = "gran_asuncion"
EMITIDAS = ["BCAR", "OCAR", "PPM", "H2SO4"]
GRUPOS = {"carbono_negro": ["BCAR"], "carbono_organico": ["OCAR"], "otro_primario": ["PPM"], "polvo": ["DUST"],
          "organico_secundario": ["AnA1D", "AnBmP", "BiA1D", "BiBmP", "ISOPA1"], "sulfato": ["H2SO4"],
          "nitrato": ["HNO3"], "amonio": ["NH3"]}
PRIMARIOS = ["carbono_negro", "carbono_organico", "otro_primario", "polvo"]
SECUNDARIOS = ["organico_secundario", "sulfato", "nitrato", "amonio"]
PESO = np.array([0.5, 1, 1, 1, 1, 1, 0.5])


def por_especie(ep, rec, filas):
    """Añade a cada intervalo el resto de cada grupo y los términos del carbono negro."""
    ch, wr, dep_pm, fijo, geo = B.cargar(ep)
    celdas = B.RECINTOS[rec]
    idx = tuple(np.array([(j - B.J0, i - B.I0) for j, i in celdas]).T)
    borde = B.caras(celdas)
    area = ((geo["dx"] / geo["mx"]) ** 2)[idx]
    conc, emi, dep = {}, {}, {}
    for d in dias(ep):
        f = np.load(B.C / f"esp_{ep}_{d:%Y%m%d}.npz")
        nombres = list(f["especies"])
        c, ea, ei, dd = f["conc"], f["e_antr"], f["e_inc"], f["dep"]
        for n, t in enumerate(f["t"]):
            conc[B.fecha(t)] = c[:, n]
            emi[B.fecha(t)] = ea[:, n] + ei[:, n]
        for n, t in enumerate(f["t_dep"]):
            dep[B.fecha(t)] = dd[:, n]
    horas = sorted(conc)
    M, neto, E = ({g: {} for g in GRUPOS} for _ in range(3))
    for t in horas:
        for g, esp in GRUPOS.items():
            q = sum(conc[t][nombres.index(e)] for e in esp)
            m, ent, sal, _ = B.hora({"pm25": q, "airm": ch[t]["airm"]}, wr[t], fijo, geo, celdas, borde, "centrado")
            M[g][t], neto[g][t] = m, ent - sal
            campo = sum((emi[t][EMITIDAS.index(e)] for e in esp if e in EMITIDAS), 0 * ch[t]["e_polvo"])
            if g == "polvo":
                campo = ch[t]["e_polvo"]
            E[g][t] = float((campo[idx] * area).sum() * 3600e-6)
    for r in filas:
        hs = [r["t0"] + k * B.H1 for k in range(7)]
        for g, esp in GRUPOS.items():
            n6 = float(PESO @ [neto[g][h] for h in hs])
            e6 = sum(E[g][h] for h in hs[1:])
            d6 = float((sum(dep[hs[-1]][nombres.index(e)] for e in esp)[idx] * area).sum() * 1e-6)
            r["resto_" + g] = M[g][hs[-1]] - M[g][hs[0]] - (n6 + e6 - d6)
            if g == "carbono_negro":
                r.update(cn_neto=n6, cn_emi=e6, cn_dep=d6, cn_dM=M[g][hs[-1]] - M[g][hs[0]])
        r["resto_primario"] = sum(r["resto_" + g] for g in PRIMARIOS)
        r["resto_secundario"] = sum(r["resto_" + g] for g in SECUNDARIOS)


def uno(arg):
    ep, rec = arg
    filas, serie = B.episodio(ep, rec, "centrado")
    por_especie(ep, rec, filas)
    fin_arranque = dt.datetime.combine(dias(ep)[0], dt.time(0)) + dt.timedelta(hours=24)
    prev = None
    for r in filas:
        r["arranque"] = int(r["t0"] < fin_arranque)
        r["crece"] = int(r["dM"] > 0)
        r["neto"] = r["ent"] - r["sal"]
        contiguo = prev is not None and r["t0"] - prev["t0"] == dt.timedelta(hours=6)
        for k in ("ent", "sal", "emi", "dep"):
            r["d_" + k] = r[k] - prev[k] if contiguo else float("nan")
        prev = r
    return ep, rec, filas, {t: (v["sup"], v["col"]) for t, v in serie.items()}


def figura(ep, rec, filas, serie):
    t = sorted(serie)
    fig, ax = plt.subplots(4, 1, figsize=(10, 9), sharex=True, height_ratios=[1, 1, 1.15, 0.9])
    ax[0].plot(t, [serie[x][0] for x in t], color="#257de0", lw=1.6)
    ax[0].set_title("PM2,5 en superficie, media del recinto (µg/m³)", loc="left", fontsize=9)
    ax[1].plot(t, [serie[x][1] for x in t], color="#257de0", lw=1.6)
    ax[1].set_title("PM2,5 en columna (mg/m²)", loc="left", fontsize=9)
    bordes = [r["t0"] for r in filas] + [filas[-1]["t0"] + dt.timedelta(hours=6)]
    for e, series, titulo in ((ax[2], (("ent", "entrada", "#257de0"), ("sal", "salida", "#f47230")), "Entrada y salida horizontal (t cada 6 h)"),
                              (ax[3], (("emi", "emisión", "#00b894"), ("dep", "depósito", "#f2a600")), "Emisión y depósito (t cada 6 h)")):
        for clave, nombre, color in series:
            e.stairs([r[clave] for r in filas], mdates.date2num(bordes), color=color, lw=1.8, label=nombre, baseline=None)
        e.set_title(titulo, loc="left", fontsize=9)
        e.legend(frameon=False, ncol=2, fontsize=8, loc="lower right", bbox_to_anchor=(1, 1.0))
    for e in ax:
        for r in filas:
            if r["crece"]:
                e.axvspan(r["t0"], r["t0"] + dt.timedelta(hours=6), color="#000000", alpha=0.06, lw=0)
        e.set_ylim(bottom=0)
        e.grid(axis="y", color="#e6e6e6", lw=0.8)
        e.spines[["top", "right"]].set_visible(False)
        e.tick_params(labelsize=8, colors="#666666")
    ax[-1].xaxis.set_major_locator(mdates.DayLocator(interval=max(1, len(dias(ep)) // 12)))
    ax[-1].xaxis.set_major_formatter(mdates.DateFormatter("%d/%m"))
    ax[-1].set_xlabel("Hora UTC. Sombreado: intervalos de 6 h en que crece la masa en columna. El primer día es de arranque.", fontsize=8)
    nombre = {"ciudad": "Asunción (4 celdas urbanas)", "gran_asuncion": "recinto de 45 × 45 km"}[rec]
    fig.suptitle(f"{ep} · {dias(ep)[0]:%d/%m/%Y} a {dias(ep)[-1]:%d/%m/%Y} · {nombre}", x=0.01, ha="left", fontsize=11)
    fig.tight_layout()
    return fig


def main():
    S.mkdir(exist_ok=True)
    with mp.Pool(8) as p:
        res = p.map(uno, [(e, r) for r in B.RECINTOS for e in EPISODIOS], chunksize=1)
    campos = (["ep", "t0", "arranque", "crece", "M0", "M1", "dM", "sup0", "sup1", "ent", "sal", "neto", "emi", "e_antr", "e_inc",
               "e_polvo", "dep", "dseco", "dhum", "resto", "resto_primario", "resto_secundario"]
              + ["resto_" + g for g in GRUPOS] + ["cn_dM", "cn_neto", "cn_emi", "cn_dep", "resus", "d_ent", "d_sal", "d_emi", "d_dep"])
    cierre = [["recinto", "especie", "n", "mediana", "P90"]]
    for rec in B.RECINTOS:
        sub = [x for x in res if x[1] == rec]
        validas = [r for _, _, filas, _ in sub for r in filas if not r["arranque"]]
        for nombre, k in (("carbono_negro", ("resto_carbono_negro", "cn_neto", "cn_emi", "cn_dep")), ("PM2,5", ("resto", "neto", "emi", "dep"))):
            q = np.array([abs(r[k[0]]) / (abs(r[k[1]]) + abs(r[k[2]]) + abs(r[k[3]])) for r in validas])
            cierre.append([rec, nombre, len(q), f"{np.median(q):.3f}", f"{np.percentile(q, 90):.3f}"])
        with open(S / f"intervalos_{rec}.csv", "w", newline="") as f:
            w = csv.DictWriter(f, campos, extrasaction="ignore")
            w.writeheader()
            for _, _, filas, _ in sub:
                for r in filas:
                    w.writerow({k: (f"{v:.4f}" if isinstance(v, float) else (f"{v:%Y-%m-%d %H:%M}" if k == "t0" else v))
                                for k, v in r.items() if k in campos})
        columnas = ["dM", "neto", "emi", "dep", "resto", "resto_primario", "resto_secundario"] + ["resto_" + g for g in GRUPOS]
        with open(S / f"tabla_episodios_{rec}.tsv", "w") as f:
            f.write("\t".join(["ep", "n_crecen"] + columnas + ["frac_" + c for c in columnas[1:]]) + "\n")
            for ep in list(EPISODIOS) + ["todos"]:
                u = [r for r in validas if r["crece"] and (ep == "todos" or r["ep"] == ep)]
                v = {c: sum(r[c] for r in u) for c in columnas}
                f.write("\t".join([ep, str(len(u))] + [f"{v[c]:.2f}" for c in columnas] + [f"{v[c] / v['dM']:.3f}" for c in columnas[1:]]) + "\n")
        with PdfPages(S / f"figuras_{rec}.pdf") as pdf:
            for ep, _, filas, serie in sub:
                fig = figura(ep, rec, filas, serie)
                pdf.savefig(fig)
                if rec == PRINCIPAL:
                    fig.savefig(S / f"{ep}.png", dpi=130)
                plt.close(fig)
    with open(S / "cierre.tsv", "w") as f:
        f.writelines("\t".join(map(str, x)) + "\n" for x in cierre)
    difer = max(abs(r["resto"] - r["resto_primario"] - r["resto_secundario"]) for _, _, filas, _ in res for r in filas)
    print(f"máx. |resto PM2,5 - suma por especies| = {difer:.2e} t")


if __name__ == "__main__":
    main()
