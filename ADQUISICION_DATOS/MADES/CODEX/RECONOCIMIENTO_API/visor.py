"""Lee solo el índice y las fichas públicas MADES, sin autenticación ni descargas históricas."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import time
from urllib.parse import urljoin,urlsplit
from urllib.request import build_opener, ProxyHandler, Request
from bs4 import BeautifulSoup

from sondear import HOST, NoRedirect

ROOT=f'https://{HOST}/'


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('salida',type=Path)
    a=p.parse_args()
    a.salida.mkdir(exist_ok=False,parents=True)
    get=build_opener(NoRedirect(),ProxyHandler({}))
    manifest=[]

    def grab(url):
        u=urlsplit(url)
        assert u.scheme=='https' and u.hostname==HOST and re.fullmatch(r'/|/estaciones/\d+(?:/[a-z0-9-]+)?',u.path)
        with get.open(Request(url,headers={'User-Agent':'Reconocimiento academico MADES/1.0'}),timeout=25) as response:
            payload=response.read(3_000_001)
        assert len(payload)<=3_000_000
        manifest.append(dict(url=url,utc=datetime.now(timezone.utc).isoformat(),
                             sha256=hashlib.sha256(payload).hexdigest(),bytes=len(payload)))
        return BeautifulSoup(payload,'html.parser')

    index=grab(ROOT)
    urls={}
    for link in index.select('a[href]'):
        url=urljoin(ROOT,link['href'])
        u=urlsplit(url)
        m=re.fullmatch(r'/estaciones/(\d+)/[a-z0-9-]+',u.path)
        if u.hostname==HOST and m: urls[int(m.group(1))]=url
    rows=[]
    fichas=[]
    for sid,url in sorted(urls.items()):
        time.sleep(1.3)
        view=grab(url)
        rec={'id':sid,'url':url}
        names=('Nombre','Ciudad','Departamento','Red','Fuente Datos')
        for dt in view.find_all(['dt','th','strong']):
            label=dt.get_text(' ',strip=True).rstrip(':')
            if label not in names: continue
            other=dt.find_next_sibling() or dt.parent.find_next_sibling()
            if other: rec[label]=other.get_text(' ',strip=True)
        option_metadata={}
        for select in view.find_all('select'):
            for opt in select.find_all('option'):
                val=opt.get('value','')
                if re.fullmatch(r'[a-z][a-z0-9_.-]+',val):
                    d={k:v for k,v in opt.attrs.items() if k in ('data-unit','data-units','data-name','data-label')}
                    option_metadata[val]={'texto':opt.get_text(' ',strip=True),**d}
        rec['opciones']=option_metadata
        fichas.append(rec)
        for table in view.find_all('table'):
            cols=[h.get_text(' ',strip=True) for h in table.find_all('th')]
            if not set(('Variable','Desde','Hasta','Registros')).issubset(cols): continue
            h=table.find_previous('h6')
            categ=h.get_text(' ',strip=True) if h else ''
            for tr in table.find_all('tr'):
                values=[td.get_text(' ',strip=True) for td in tr.find_all('td')]
                if len(values)==len(cols):
                    rows.append(dict(id=sid,url=url,categoria=categ,**dict(zip(cols,values))))
    for name,data in [('huellas_html',manifest),('fichas',fichas),('variables',rows)]:
        (a.salida/f'{name}.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    print('Fichas públicas:',len(fichas),'filas de disponibilidad:',len(rows))


if __name__=='__main__':
    main()
