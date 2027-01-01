cd "$(dirname "$0")/../datos/cmorph"
for d in 18 19 20 21 22 23 24 25; do for h in $(seq -w 0 23); do echo $d $h; done; done | xargs -P 8 -L1 sh -c 'f=CMORPH_V1.0_ADJ_0.25deg-HLY_201907$0$1.nc; [ -s $f ] || curl -sfL -m 60 -o $f https://www.ncei.noaa.gov/data/cmorph-high-resolution-global-precipitation-estimates/access/hourly/0.25deg/2019/07/$0/$f'
echo fin; ls | wc -l
