cd "$(dirname "$0")/../datos/metar"
for s in SGAS SARC SARF SARE SGES SBFI SBCG SBCR SLPS SASA SBPP SLVR; do [ -s $s.csv ] || { curl -sfL -m 170 -o $s.tmp "https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?station=$s&data=metar&year1=2019&month1=8&day1=18&year2=2020&month2=11&day2=28&tz=UTC&format=onlycomma" && mv $s.tmp $s.csv; }; echo $s $(wc -l < $s.csv); sleep 5; done; echo fin
