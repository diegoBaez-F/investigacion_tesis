"""Controles de integridad del expediente y de sus denominadores."""
import argparse
import hashlib
from pathlib import Path

import pandas as pd


def file_hash(path):
    with path.open('rb') as source:
        return hashlib.file_digest(source,'sha256').hexdigest()


def validate(root):
    tables=root/'resultados'
    def read(name):
        return pd.read_csv(tables/f'{name}.tsv',sep='\t')
    dinac=read('01_DINAC_cobertura')
    totals=dinac.groupby('variable').n.sum()
    assert totals['speed']==17371 and totals['prcp']==2, totals
    assert dinac.groupby('variable').total.sum().eq(17544).all()
    fiuna=read('02_fiuna_cobertura')
    assert fiuna.loc[fiuna.variable.isin(['pm1','pm25','pm10'])].groupby('variable').n.sum().eq(96423).all()
    assert fiuna.loc[(fiuna.site=='Estacion11')&(fiuna.variable=='hr'),'n'].iloc[0]==0
    blh=read('03_ERA5_cotejo').iloc[0]
    assert blh.site=='BLH_largo' and blh.n_valid==blh.n==blh.same_cell==17544 and blh.max_abs==0
    wrf=read('05_wrf_cobertura')
    assert set(wrf.episode)=={f'E{i:02d}' for i in range(1,11)}
    assert wrf.n.le(wrf.expected).all()
    dep=read('08_dep_intervalos_6h')
    assert not dep.duplicated(['episode','time']).any()
    assert len(dep)==336 and dep.shared_day.sum()==4 and dep.nominal_6h.sum()==336
    assert len(dep.loc[dep.episode.eq('E08')])==28
    assert dep.loc[dep.episode.eq('E08'),'topc'].gt(0).sum()==9
    assert dep.loc[dep.episode.eq('E08'),'nominal_6h'].all()
    assert dep.loc[dep.episode.eq('E08'),'O3_gasWET'].eq(0).all()
    assert dep.wrf_rain_n.dropna().between(0,6).all()
    for path in tables.glob('*.pdf'):
        assert path.read_bytes().startswith(b'%PDF-'), path
    assert len(list(tables.glob('fig*.pdf')))==5
    print('Comprobaciones de población, meteorología, cobertura WRF y deposición superadas.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--create',action='store_true',help='Escribir manifiesto tras verificar resultados.')
    args=parser.parse_args()
    root=Path(__file__).resolve().parent
    manifest=root/'SHA256SUMS.txt'
    validate(root)
    if args.create:
        paths=[p for p in root.rglob('*') if p.is_file() and p!=manifest and '__pycache__' not in p.parts]
        manifest.write_text(''.join(f'{file_hash(p)}  {p.relative_to(root)}\n' for p in sorted(paths)))
    else:
        for row in manifest.read_text().splitlines():
            expected,name=row.split('  ',1)
            assert file_hash(root/name)==expected,name
        print('Manifiesto íntegro.')


if __name__=='__main__':
    main()
