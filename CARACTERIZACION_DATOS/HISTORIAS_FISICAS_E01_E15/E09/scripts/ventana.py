"""Parámetros comunes de las extracciones y figuras de E09."""
import argparse
import pandas as pd

parser = argparse.ArgumentParser()
parser.add_argument('--inicio-local', default='2020-02-04 21:00')
parser.add_argument('--fin-local', default='2020-02-11 20:00')
parser.add_argument('--huso', default=-3, type=int, help='Horas respecto de UTC')
args = parser.parse_args()
H1 = pd.Timedelta(hours=1)
OFFSET = pd.Timedelta(hours=-args.huso)
T = pd.date_range(args.inicio_local, args.fin_local, freq='h', name='local')
INICIO_UTC, FIN_UTC = T[0]+OFFSET, T[-1]+OFFSET
HUSO = 'UTC' if args.huso == 0 else f'UTC{args.huso:+d}'.replace('-', '−')
