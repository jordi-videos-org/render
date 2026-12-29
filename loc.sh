# loc.sh id carpeta t1 t2.. : fotogramas sueltos en local, de uno en uno
export CH=$(which google-chrome) BAG=/dev/shm/bag_evs SC=${SC:-.33}; mkdir -p $2; node st.mjs $1 $2/f "${@:3}" 2>&1 | grep -iE "error|cannot" | head
