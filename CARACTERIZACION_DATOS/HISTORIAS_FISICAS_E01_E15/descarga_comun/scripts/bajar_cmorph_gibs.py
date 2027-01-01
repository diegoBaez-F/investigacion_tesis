import sys,urllib.request; sys.dont_write_bytecode=True
from datetime import date,timedelta
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from episodios import EP
D=Path(__file__).resolve().parents[1]/'datos'; q=[]
dias=sorted({date.fromisoformat(a)+timedelta(k) for a,n in EP.values() for k in range(n+1)})
W="https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi?SERVICE=WMS&REQUEST=GetMap&VERSION=1.1.1&SRS=EPSG:4326&BBOX=-64,-31,-50,-17&WIDTH=1400&HEIGHT=1400&FORMAT=image/png&LAYERS=VIIRS_SNPP_CorrectedReflectance_TrueColor,Coastlines_15m&TIME="
for d in dias:
    q.append((W+d.isoformat(),D/f'gibs/VIIRS_{d:%Y%m%d}.png'))
    for h in range(24):
        n=f'CMORPH_V1.0_ADJ_0.25deg-HLY_{d:%Y%m%d}{h:02d}.nc'; q.append((f'https://www.ncei.noaa.gov/data/cmorph-high-resolution-global-precipitation-estimates/access/hourly/0.25deg/{d:%Y/%m/%d}/{n}',D/'cmorph'/n))
for p in ('Paraguay','Argentina','Brazil','Bolivia'):
    q.insert(0,(f'https://firms.modaps.eosdis.nasa.gov/data/country/modis/2020/modis_2020_{p}.csv',D/f'firms_modis_2020_{p}.csv'))
f=[]
def b(x):
    u,o=x
    if o.exists(): return
    for i in range(3):
        try:
            r=urllib.request.urlopen(u,timeout=60).read(); o.with_suffix('.part').write_bytes(r); o.with_suffix('.part').rename(o); return
        except Exception as e: z=str(e)
    f.append((o.name,z))
with ThreadPoolExecutor(8) as e: list(e.map(b,q))
print('pedidos',len(q),'fallos',len(f),f[:20]); print('fin')
