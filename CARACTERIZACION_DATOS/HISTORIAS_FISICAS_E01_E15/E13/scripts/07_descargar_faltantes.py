"""Descarga únicamente lo faltante para E13: 792 archivos CMORPH horarios y 24 PNG VIIRS GIBS."""
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
from ventana import T_UTC

R = Path(__file__).resolve().parents[1]
D_CMORPH = R / 'datos/cmorph'
D_GIBS = R / 'datos/gibs'
D_CMORPH.mkdir(parents=True, exist_ok=True)
D_GIBS.mkdir(parents=True, exist_ok=True)

GIBS_DATES = [
    '2020-09-03', '2020-09-04', '2020-09-05', '2020-09-09',
    '2020-09-11', '2020-09-12', '2020-09-13', '2020-09-14',
    '2020-09-15', '2020-09-16', '2020-09-17', '2020-09-18',
    '2020-09-19', '2020-09-22', '2020-09-23', '2020-09-24',
    '2020-09-25', '2020-09-26', '2020-09-27', '2020-09-28',
    '2020-09-29', '2020-09-30', '2020-10-01', '2020-10-02',
]

WMS = (
    'https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi'
    '?SERVICE=WMS&REQUEST=GetMap&VERSION=1.1.1&SRS=EPSG:4326'
    '&BBOX=-64,-31,-50,-17&WIDTH=1400&HEIGHT=1400&FORMAT=image/png'
    '&LAYERS=VIIRS_SNPP_CorrectedReflectance_TrueColor,Coastlines_15m&TIME='
)

tareas = []
for ds in GIBS_DATES:
    y, m, d = ds.split('-')
    dst = D_GIBS / f'VIIRS_{y}{m}{d}.png'
    tareas.append(('png', WMS + ds, dst))

for h in T_UTC:
    nombre = f'CMORPH_V1.0_ADJ_0.25deg-HLY_{h:%Y%m%d%H}.nc'
    url = (
        'https://www.ncei.noaa.gov/data/cmorph-high-resolution-global-precipitation-estimates/'
        f'access/hourly/0.25deg/{h:%Y/%m/%d}/{nombre}'
    )
    tareas.append(('nc', url, D_CMORPH / nombre))


def valido(kind, data):
    if kind == 'png':
        return len(data) > 50_000 and data[:8] == b'\x89PNG\r\n\x1a\n'
    return len(data) > 50_000


def bajar(item):
    kind, url, dst = item
    if dst.is_file() and dst.stat().st_size > 50_000:
        return ('skip', dst.name, dst.stat().st_size)
    err = ''
    for intento in range(5):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'tesis-maestria-E13/1.0'})
            with urllib.request.urlopen(req, timeout=90) as resp:
                data = resp.read()
            if not valido(kind, data):
                raise ValueError(f'contenido inválido ({len(data)} bytes)')
            tmp = dst.with_suffix(dst.suffix + '.part')
            tmp.write_bytes(data)
            tmp.rename(dst)
            return ('ok', dst.name, len(data))
        except Exception as exc:
            err = str(exc)
            time.sleep(1.5 * (intento + 1))
    return ('fail', dst.name, err)


t0 = time.time()
with ThreadPoolExecutor(max_workers=8) as pool:
    res = list(pool.map(bajar, tareas))

ok = [r for r in res if r[0] == 'ok']
skip = [r for r in res if r[0] == 'skip']
fail = [r for r in res if r[0] == 'fail']
total_mb = sum(r[2] for r in ok + skip) / (1024 * 1024)
print(
    f'Descarga terminada en {time.time() - t0:.1f}s | ok={len(ok)} skip={len(skip)} fail={len(fail)} | total={total_mb:.2f} MB',
    flush=True,
)
if fail:
    for f in fail[:30]:
        print('FALLO:', f, flush=True)
    sys.exit(1)
