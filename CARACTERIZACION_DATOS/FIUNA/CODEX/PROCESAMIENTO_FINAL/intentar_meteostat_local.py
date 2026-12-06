"""Prueba opcional con la caché local de Meteostat. Exige todos los archivos y no descarga."""
import argparse
from datetime import datetime
import hashlib
from importlib.metadata import version
from pathlib import Path

from meteostat import Hourly, Point, Stations
from meteostat.interface import meteodata, stations, timeseries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cache', type=Path, help='caché local de confianza')
    parser.add_argument('salida', type=Path, help='CSV de salida aislado')
    parser.add_argument("--fin", default="2022-01-01T02:55")
    args = parser.parse_args()
    if version("meteostat") != "1.6.8":
        parser.error("Este control sin red está comprobado para Meteostat 1.6.8.")
    cache = args.cache.resolve()
    if args.salida.resolve().is_relative_to(cache):
        parser.error('La salida no puede estar dentro de la caché.')

    def require_local(path, _max_age):
        local = Path(path)
        if not local.is_file():
            raise FileNotFoundError(f'Caché ausente: {path}')
        print(f'{local.relative_to(cache)}\t{hashlib.sha256(local.read_bytes()).hexdigest()}')
        return True

    for module in (meteodata, stations, timeseries):
        module.file_in_cache = require_local
    for cls in (Hourly, Stations):
        cls.cache_dir = str(cache)
        cls.autoclean = False
        cls.max_age = 1
    target = Point(-27.3333, -58.7333, 70)
    hourly = Hourly(target, datetime(2019,4,13,15,35), datetime.fromisoformat(args.fin)).fetch()
    print('Meteostat', version('meteostat'), 'estaciones', list(target.stations), 'filas', len(hourly))
    hourly[['temp','rhum']].to_csv(args.salida)


if __name__ == '__main__':
    main()
