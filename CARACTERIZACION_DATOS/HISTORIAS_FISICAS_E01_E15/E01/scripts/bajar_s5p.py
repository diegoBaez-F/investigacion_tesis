"""TROPOMI (Sentinel-5P OFFL) CO e indice de aerosol: orbitas que cubren Paraguay, 20-24/07/2019. Copia publica meeo-s5p."""
import re,urllib.request,urllib.parse
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
B="https://meeo-s5p.s3.eu-central-1.amazonaws.com/"; D=Path(__file__).resolve().parents[1]/'datos/s5p'; q=[]
for d in range(20,25):
    for p in ('L2__CO____','L2__AER_AI'):
        x=urllib.request.urlopen(B+f"?list-type=2&prefix=OFFL/{p}/2019/07/{d}/",timeout=40).read().decode()
        for k in re.findall(r"<Key>([^<]*\.nc)</Key>",x):
            a,b=[datetime.strptime(s,'%Y%m%dT%H%M%S') for s in re.findall(r'(2019\d{4}T\d{6})',k)[:2]]
            m=a+(b-a)/2; lon=(13.5-m.hour-m.minute/60)*15
            if abs(lon+60)<15: q.append(k)
def baja(k):
    f=D/k.split('/')[-1]
    if not f.exists(): urllib.request.urlretrieve(B+k,str(f)+'.part'); Path(str(f)+'.part').rename(f)
    print(f.name,f.stat().st_size//10**6,flush=True)
with ThreadPoolExecutor(5) as e: list(e.map(baja,q))
print('fin',len(q))
