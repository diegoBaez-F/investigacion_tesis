"""Une las tablas parciales (pm y aod) en las dos que usan las figuras."""
from pathlib import Path
import pandas as pd
S=Path(__file__).resolve().parents[1]/'salidas'
for k,n in(('A','A_paso_por_fuegos'),('B','B_indice_humo')):
    pd.concat([pd.read_csv(S/f'{k}_{p}.csv') for p in('pm','aod')]).to_csv(S/f'{n}.csv',index=False)
