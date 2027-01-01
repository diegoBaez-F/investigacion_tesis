#!/bin/bash
# METAR de Paraguay y vecinos, una estacion por vez (IEM limita la frecuencia)
cd "$(dirname "$0")/../datos"; mkdir -p metar
for s in SGVR SGSP SGPC SGLV SGBN SGGR SARE SARF SARC SBFI SBCG SBPP SBCR SLPS SASA; do
 [ -s metar/$s.csv ] && continue
 curl -sL -m 40 -o metar/$s.csv "https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?station=$s&data=metar&year1=2019&month1=7&day1=18&year2=2019&month2=7&day2=27&tz=UTC&format=onlycomma"
 echo $s $(wc -l < metar/$s.csv) $(head -c 60 metar/$s.csv | tr '\n' ' '); sleep 4
done
