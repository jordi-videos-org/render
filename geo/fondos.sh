cd /home/claude/q2/ag2; m(){ mkdir -p public/shorts/$1_m /dev/shm/q2/tm; nice python3 geo/mapa_laea.py geo/paises_mapa.json public/shorts/$1_m /dev/shm/q2/tm $2 $3 $4 $5 $6 $7 $8; nice python3 geo/mapa_laea.py geo/paises_mapa.json /dev/shm/q2/tm /dev/shm/q2/tm $9 $3 $4 $(($5-6000)) $(($6+6000)) $(($7-6000)) $(($8+6000)) && mv /dev/shm/q2/tm/region.jpg public/shorts/$1_m/fondo.jpg; }
m pu .2 -150 -28 -10200 8800 -6200 6600 .1; m la .24 62 38 -7600 7600 -5600 5400 .1
rm -r /dev/shm/q2/tm; ls -la public/shorts/*_m
