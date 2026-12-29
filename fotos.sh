W=$1; H=$2; P=$3; shift 3
for a in "$@"; do $PY es2.py ${a%%:*} ${a##*:} $W $H $P 2>&1 | grep -E "CUADRO|rror|line" ; done; bash cifra.sh fr
