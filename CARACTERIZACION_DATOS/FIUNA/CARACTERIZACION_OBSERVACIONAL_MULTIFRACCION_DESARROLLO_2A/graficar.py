#!/usr/bin/env python3
"""Regenerar figuras candidatas desde tablas archivadas, sin releer observaciones."""
import argparse
from pathlib import Path
import pandas as pd
from caracterizar import figures
p=argparse.ArgumentParser(); p.add_argument('--productos',type=Path,required=True); p.add_argument('--metadata',type=Path,required=True); a=p.parse_args()
names=['mensual','distribuciones','diurno','acf','pares_espaciales','granulometria_5min','extension_horaria','episodios_multisitio','contrastes_grupos','rachas_locales']; frames=[pd.read_csv(a.productos/'tablas'/f'{n}.tsv',sep='\t') for n in names]; meta=pd.read_csv(a.metadata,sep='\t').set_index('id'); figures(a.productos,frames,meta)
