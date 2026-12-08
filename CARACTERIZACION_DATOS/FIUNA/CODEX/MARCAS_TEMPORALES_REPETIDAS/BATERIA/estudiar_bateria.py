"""Referencia empírica de cambios del campo de batería, exclusivamente Estacion11."""
import argparse
from collections import Counter
from pathlib import Path
import sys

sys.dont_write_bytecode = True

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

STEP = pd.Timedelta(minutes=5)
MAX_STEPS = 144
HORIZONS = (12, 110, 112, 144)
REGIMES = ["carga_aparente", "descarga_aparente", "estable"]
COLORS = dict(zip(REGIMES, ["#0072B2", "#B84620", "#657080"]))


def phase(x):
    return "carga_aparente" if x > 0 else ("descarga_aparente" if x < 0 else "estable")


def read_inputs(codex):
    sys.path.insert(0, str(codex / "DUPLICADOS_IDENTICOS"))
    ref = codex / "REFERENCIA_TEMPORAL"
    sys.path.insert(0, str(ref / "REVISION_CODEX"))
    import auditar_estructura as audit
    from estudiar_duplicados import reconstruct, read_tsv

    dossier = codex / "MARCAS_TEMPORALES_REPETIDAS"
    groups = pd.read_csv(dossier / "GRUPOS.tsv", sep="\t",
                         parse_dates=["utc", "marca_previa", "marca_posterior"])
    records = read_tsv(dossier / "REGISTROS.tsv")
    files = read_tsv(ref / "tablas/insumos_fuentes.tsv")
    files = files[files.grupo.eq("fiuna_raw_csv") & files.identificador.str.startswith("Estacion11_")]
    copies = read_tsv(codex / "DUPLICADOS_IDENTICOS/FILAS_COINCIDENTES.tsv")
    assert not copies.estacion.eq("Estacion11").any()
    assert len(groups) == 40 and len(records) == 2280 and len(files) == 3
    assert groups.estacion.eq("Estacion11").all()
    blocks = read_tsv(ref / "tablas/bloques_compensatorios_22.tsv")
    events = read_tsv(ref / "tablas/ajustes_estacionales_red.tsv")
    sources = {}
    for src in files.itertuples():
        year = int(src.identificador.split("_")[1])
        path = Path(src.ruta)
        assert audit.hashfile(path) == src.sha256
        raw = audit.raw(path, year)
        raw["utc"] = reconstruct(raw, "Estacion11", year, blocks, events, audit)
        f = raw[["linea", "id", "utc", "bat"]].copy()
        f["bat"] = pd.to_numeric(f.bat, errors="coerce").where(lambda x: np.isfinite(x))
        f["archivo_anio"] = year
        sources[year] = f.reset_index(drop=True)
    return groups, records, sources


def ordinary(frame, excluded, past):
    """Tramos máximos sin cruces de rachas, saltos de ID ni de tiempo."""
    accepted = frame.bat.notna() & frame.id.notna() & ~frame.linea.isin(excluded)
    linked = (accepted & accepted.shift(fill_value=False) & frame.id.diff().eq(1)
              & frame.utc.diff().eq(STEP) & frame.linea.diff().eq(1))
    spans = (~linked).cumsum()
    batch = []
    differences = frame.loc[linked, "bat"] - frame.bat.shift()[linked]
    intervals = Counter(differences.to_numpy())
    count_spans = 0
    for _, segment in frame[accepted].groupby(spans[accepted], sort=False):
        count_spans += 1
        if len(segment) <= past:
            continue
        b = segment.bat.to_numpy()
        n = len(b)
        starts = np.arange(past, n)
        past_change = b[starts] - b[starts-past]
        past_phase = np.select([past_change > 0, past_change < 0], REGIMES[:2], default=REGIMES[2])
        out = pd.DataFrame(dict(nivel=b[starts], fase=past_phase, utc=segment.utc.iloc[starts].to_numpy(),
                                pasos_disponibles=np.minimum(n - 1 - starts, MAX_STEPS)))
        hit = np.zeros((4,n), dtype=np.int16)
        rises = np.r_[0, np.cumsum(np.diff(b)>0)]
        for step in range(1, min(MAX_STEPS,n-1)+1):
            delta = b[:-step] - b[step:]
            for k in range(4):
                first = hit[k,:n-step]
                first[(first == 0) & (delta >= k+1)] = step
            if step in HORIZONS:
                endpoint = np.minimum(starts+step,n-1)
                observed = starts+step < n
                out[f"neta_{step}"] = np.where(observed, b[endpoint]-b[starts], np.nan)
                out[f"no_subidas_{step}"] = observed & ((rises[endpoint]-rises[starts])==0)
        for k in range(4):
            out[f"hit_{k+1}"] = hit[k,starts]
        batch.append(out)
    return pd.concat(batch, ignore_index=True), intervals, count_spans


def duration_table(starts, regimes, past):
    summaries = []
    for profile, chosen in starts.items():
        for name in regimes:
            data = chosen[chosen.fase.eq(name)] if name != "total" else chosen
            for horizon in HORIZONS:
                f = data[data.pasos_disponibles.ge(horizon)]
                for k in range(1,5):
                    h = f[f[f"hit_{k}"].between(1,horizon)][f"hit_{k}"] * 5
                    qs = h.quantile([.25,.5,.75]) if len(h) else {}
                    summaries.append(dict(historia_min=past*5, referencia=profile, fase=name,
                        horizonte_min=horizon*5, descenso=k, n_inicios=len(f), dias=f.utc.dt.date.nunique(),
                        n_alcanzan=len(h), fraccion=len(h)/len(f) if len(f) else np.nan,
                        min_alcanzan=h.min(), q25_min=qs.get(.25), mediana_min=qs.get(.5),
                        q75_min=qs.get(.75), max_alcanzan=h.max()))
    return summaries


def compare_blocks(groups, records, sources):
    answer, case, analogue = [], None, None
    for g in groups.itertuples():
        trace = records[records.grupo.eq(g.grupo)]
        f = sources[g.anio]
        take = f.set_index("linea").loc[trace.linea]
        assert take.id.tolist() == trace.id.tolist() and take.bat.tolist() == trace.bat.tolist()
        assert take.utc.eq(g.utc).all()
        i = f.index[f.linea.eq(g.linea_inicial)][0]
        j = f.index[f.linea.eq(g.linea_final)][0]
        assert f.iloc[i-1].utc == g.marca_previa and f.iloc[j+1].utc == g.marca_posterior
        b = take.bat.to_numpy()
        left = f.iloc[max(0,i-13):i]
        right = f.iloc[j+1:j+14]
        def regular(window):
            return (len(window) == 13 and window.bat.notna().all() and window.id.diff().iloc[1:].eq(1).all()
                    and window.utc.diff().iloc[1:].eq(STEP).all()
                    and window.linea.diff().iloc[1:].eq(1).all())
        prev_change = left.bat.iloc[-1] - left.bat.iloc[0] if regular(left) else np.nan
        post_change = right.bat.iloc[-1] - right.bat.iloc[0] if regular(right) else np.nan
        changes = np.diff(b)
        first_reach = {}
        for k in range(1,5):
            hits = np.flatnonzero(b[0]-b>=k)
            first_reach[f"primer_menos{k}_salto_id"] = take.id.iloc[hits[0]]-take.id.iloc[0] if len(hits) else np.nan
        answer.append(dict(grupo=g.grupo, anio=g.anio, utc=g.utc, n=len(b),
            id_inicio=take.id.iloc[0], id_fin=take.id.iloc[-1],
            bateria_previa=left.bat.iloc[-1], inicio=b[0], fin=b[-1], bateria_posterior=right.bat.iloc[0],
            min_bateria=b.min(), max_bateria=b.max(), delta_neto=b[-1]-b[0],
            n_descensos=int((changes<0).sum()), n_subidas=int((changes>0).sum()),
            n_iguales=int((changes==0).sum()), salto_entrada=b[0]-left.bat.iloc[-1],
            salto_salida=right.bat.iloc[0]-b[-1], cambio_60min_previo=prev_change,
            cambio_60min_posterior=post_change, minutos_entre_anclas=(g.marca_posterior-g.marca_previa)/STEP*5,
            minutos_si_5_por_id=5*(take.id.iloc[-1]-take.id.iloc[0]), **first_reach))
        if g.grupo == "M005":
            case = (g, left, take.reset_index(), right)
        if g.grupo == "M039":
            analogue = take.reset_index()
    return pd.DataFrame(answer), (*case, analogue)


def matched_shape(data, duration):
    f = data[data.pasos_disponibles.ge(duration)]
    exact = f[f[f"neta_{duration}"].eq(-4)]
    return dict(minutos=5*duration, n_inicios=len(f), dias=f.utc.dt.date.nunique(),
                alcanza_menos4=f.hit_4.between(1,duration).sum(),
                termina_menos4=len(exact), termina_menos4_sin_subidas=int(exact[f"no_subidas_{duration}"].sum()))


def plots(dest, starts, blocks, case):
    profiles = [("Todos los niveles · 2019–2021", starts["estacion11_2019_2021"]),
                ("Lectura inicial 83 · Estacion11, 2020", starts["nivel83_2020"])]
    fig, axes = plt.subplots(2,4,sharex=True,sharey=True,figsize=(12.8,6.1),layout="constrained")
    fig.suptitle("Primer descenso de batería desde una lectura inicial · referencia de cinco minutos")
    for i,(title,f) in enumerate(profiles):
        for k in range(1,5):
            ax = axes[i,k-1]
            for regime in REGIMES:
                sample = f[f.pasos_disponibles.ge(MAX_STEPS) & f.fase.eq(regime)]
                if sample.empty:
                    continue
                reaches = sample[f"hit_{k}"].value_counts().reindex(range(1,MAX_STEPS+1),fill_value=0)
                ax.step(np.r_[0,5*np.arange(1,MAX_STEPS+1)],np.r_[0,reaches.cumsum()/len(sample)],
                        color=COLORS[regime],where="post",label=regime.replace("_"," "))
            ax.axvline(60,ls=":",color="#9A9A9A",lw=.9)
            ax.axvline(550,ls=":",color="#9A9A9A",lw=.9)
            ax.set_title(f"{title}\n−{k} {'unidad' if k == 1 else 'unidades'}",fontsize=8.5)
            ax.grid(alpha=.2)
            if i == 1:
                ax.set_xlabel("Minutos")
    axes[0,0].set_ylabel("Fracción acumulada")
    axes[1,0].set_ylabel("Fracción acumulada")
    axes[0,3].legend(fontsize=7,loc="lower right")
    fig.savefig(dest/"01_tiempos_de_descenso.pdf")
    plt.close(fig)

    g, left, event, right, analogue = case
    base = event.id.iloc[0]
    fig, ax = plt.subplots(2,1,figsize=(10.7,6.4),layout="constrained")
    fig.suptitle("Estacion11 · M005 · 27 de abril de 2020")
    for q,label,color in [(left,"Vecinos anteriores","#657080"),(event,"Racha M005","#0072B2"),
                           (right,"Vecinos posteriores","#B84620")]:
        ax[0].plot(q.id-base,q.bat,"o",ms=3,label=label,color=color)
    ax[0].plot(analogue.id-analogue.id.iloc[0],analogue.bat,
               marker="^",markerfacecolor="none",markeredgewidth=.65,color="#33946C",
               ls="none",ms=4,label="M039, mismo origen relativo de ID")
    ax[0].set_xlabel("Diferencia con el primer ID de la racha")
    ax[0].axvspan(0,event.id.iloc[-1]-base,color="#0072B2",alpha=.08)
    ax[0].legend(loc="best",fontsize=8,ncol=2)
    for q, label, color in [(left,"Vecinos anteriores en UTC candidata","#657080"),
                            (right,"Vecinos posteriores en UTC candidata","#B84620")]:
        ax[1].plot((q.utc-g.utc)/STEP*5,q.bat,"o",ms=3,label=label,color=color)
    ax[1].axvline(0,color="#0072B2",ls=":",lw=1.0,label="Marca común de M005")
    ax[1].annotate("111 lecturas, de 83 a 79",xy=(0,81),xytext=(-58,80.1),
                   arrowprops={"arrowstyle":"-","color":"#0072B2"},fontsize=9)
    ax[1].set_xlabel("Minutos respecto a 06:15 UTC candidata")
    ax[1].legend(loc="best",fontsize=8)
    for a in ax:
        a.set_ylabel("Batería (lectura del CSV)")
        a.grid(alpha=.22)
    fig.savefig(dest/"02_m005_y_vecinos.pdf")
    plt.close(fig)

    b=blocks.sort_values("utc",ascending=False).reset_index(drop=True)
    fig, ax=plt.subplots(figsize=(9.2,9.5),layout="constrained")
    y=np.arange(len(b))
    for x,label,marker,color in [("delta_neto","Dentro de la racha","o","#0072B2"),
            ("cambio_60min_previo","60 min previos","<","#657080"),
            ("cambio_60min_posterior","60 min posteriores",">","#B84620")]:
        shift={"delta_neto":0,"cambio_60min_previo":-.22,"cambio_60min_posterior":.22}[x]
        ax.plot(b[x],y+shift,marker=marker,ls="none",ms=4,label=label,color=color)
    ax.set_yticks(y,[f"{r.grupo} · {r.n} filas" for r in b.itertuples()],fontsize=8)
    ax.axvline(0,color="#4b4b4b",lw=.7)
    ax.set_xlabel("Cambio neto de batería (unidades registradas)")
    ax.set_title("Cambios en las rachas y en sus tramos ordinarios vecinos")
    fig.legend(fontsize=8,loc="outside lower center",ncol=3)
    ax.grid(alpha=.2)
    fig.savefig(dest/"03_rachas_y_vecinos.pdf")
    plt.close(fig)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--codex",type=Path,default=Path(__file__).resolve().parents[2])
    parser.add_argument("--salida",type=Path,default=Path(__file__).resolve().parent)
    a=parser.parse_args()
    a.salida.mkdir(parents=True,exist_ok=True)
    figures=a.salida/"figuras"
    figures.mkdir(exist_ok=True)
    groups, records, sources = read_inputs(a.codex)
    result, case=compare_blocks(groups,records,sources)
    result.to_csv(a.salida/"RACHAS.tsv",sep="\t",index=False)
    summaries, steps, shapes=[], [], []
    for past in (12,6):
        by_year={}
        for year, f in sources.items():
            excluded=records[records.grupo.isin(groups.loc[groups.anio.eq(year),"grupo"])].linea
            out,delta,span_count=ordinary(f,excluded,past)
            by_year[year]=out
            if past==12:
                steps.extend(dict(anio=year,tramos=span_count,delta_bateria=k,n_pasos=v)
                             for k,v in sorted(delta.items()))
        all_years=pd.concat(by_year,ignore_index=True)
        y20=by_year[2020]
        subset=y20[y20.nivel.eq(83)]
        profiles=dict(estacion11_2019_2021=all_years,nivel83_2020=subset,
                      nivel83_abril2020=subset[subset.utc.dt.month.eq(4)])
        summaries.extend(duration_table(profiles,[*REGIMES,"total"],past))
        for name,data in list(profiles.items())[1:]:
            for regime in [*REGIMES,"total"]:
                f=data if regime=="total" else data[data.fase.eq(regime)]
                shapes.extend(dict(historia_min=past*5,referencia=name,fase=regime,**matched_shape(f,h))
                              for h in HORIZONS[:-1])
        if past==12:
            plots(figures,profiles,result,case)
    for name,data in [("TIEMPOS_DESCENSO",summaries),("CAMBIOS_5MIN",steps),("M005_REFERENCIAS",shapes)]:
        pd.DataFrame(data).to_csv(a.salida/f"{name}.tsv",sep="\t",index=False)


if __name__=="__main__":
    main()
