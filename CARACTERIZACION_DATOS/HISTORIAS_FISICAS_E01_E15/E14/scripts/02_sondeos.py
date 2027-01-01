"""Sondeos IGRA v2 (texto original) -> tabla de niveles y resumen: inversiones bajo 3 km y viento bajo 1500 m."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import numpy as np
import pandas as pd
from ventana import INICIO_UTC, FIN_UTC, fmt_local_iso

R = Path(__file__).resolve().parents[1]
NOM = {
    'PAM00086218': 'Asuncion',
    'ARM00087155': 'Resistencia',
    'BRM00083827': 'Foz',
    'BRM00083612': 'CampoGrande',
    'BRM00083928': 'Uruguaiana',
}


def n(s, e=1.0):
    s = s.strip()
    return np.nan if s in ('-9999', '-8888', '') else float(s) / e


f = []
for i, nom in NOM.items():
    with open(R / f'datos/igra/{i}.txt') as fh:
        for l in fh:
            if l[0] == '#':
                t = pd.Timestamp(int(l[13:17]), int(l[18:20]), int(l[21:23]), int(l[24:26]))
                continue
            f.append((
                nom, t, l[0:2], n(l[9:15], 100), n(l[16:21]), n(l[22:27], 10),
                n(l[28:33], 10), n(l[34:39], 10), n(l[40:45]), n(l[46:51], 10),
            ))

d = pd.DataFrame(f, columns='est utc tipo p z t hr dpd dir v'.split())
d['z'] = pd.to_numeric(d.z)
d.to_csv(R / 'salidas/sondeos_niveles.csv', index=False)

o = []
for (e, t), g in d.groupby(['est', 'utc']):
    g = g[g.p.notna()].sort_values('p', ascending=False).drop_duplicates('p')
    k = g[g.t.notna()].copy()
    if len(k) < 5:
        continue
    tk = k.t + 273.15
    es = 6.112 * np.exp(17.67 * (k.t - k.dpd) / (k.t - k.dpd + 243.5))
    q = (0.622 * es / (k.p - es)).fillna(0.003)
    tv = tk * (1 + 0.61 * q)
    h = np.r_[0, np.cumsum(287.05 / 9.80665 * (tv.values[1:] + tv.values[:-1]) / 2 * np.log(k.p.values[:-1] / k.p.values[1:]))]
    k['h'] = h
    k['th'] = tk * (1000 / k.p) ** 0.286
    b = k[k.h <= 3000]
    cap = []
    j = 0
    T = b.t.values
    Z = b.h.values
    while j < len(b) - 1:
        if T[j + 1] > T[j]:
            m = j
            while m < len(b) - 1 and T[m + 1] > T[m]:
                m += 1
            cap.append(f'{Z[j]:.0f}-{Z[m]:.0f} m (+{T[m] - T[j]:.1f})')
            j = m
        else:
            j += 1
    w = g[g.v.notna() & g.p.between(k.p.min(), k.p.max())].copy()
    w['h'] = np.interp(-w.p, -k.p.values, k.h.values)
    w = w[w.h <= 3000]

    def en(z):
        if not len(w):
            return ''
        r = w.iloc[(w.h - z).abs().argmin()]
        return f'{r.h:.0f}m {r.dir:.0f}/{r.v:.1f}'

    b2 = w[w.h <= 1500]
    mx = b2.loc[b2.v.idxmax()] if len(b2) else None
    o.append(dict(
        est=e, utc=t, local=fmt_local_iso(t), Tsup=T[0], DPD=k.dpd.values[0], Psup=k.p.values[0],
        inversiones='; '.join(cap) or '-',
        vmax_1500=f'{mx.h:.0f} m {mx.dir:.0f}/{mx.v:.1f}' if mx is not None else '',
        sup=en(0), v500=en(500), v1000=en(1000), v1500=en(1500), v3000=en(3000),
        dth_0_1000=np.interp(1000, k.h, k.th) - k.th.iloc[0],
    ))

o = pd.DataFrame(o).round(1)
o.to_csv(R / 'salidas/sondeos_resumen.csv', index=False)
pd.set_option('display.width', 330, 'display.max_colwidth', 70)
print(o[o.est == 'Asuncion'].to_string())
print(o[(o.est.isin(['Resistencia', 'Foz'])) & (o.utc >= INICIO_UTC) & (o.utc <= FIN_UTC)].to_string())
