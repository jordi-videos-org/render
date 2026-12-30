set -e
(sudo apt-get install -y -qq libegl1 libgl1 libcairo2; pip install -q skia-python cairosvg numpy opencv-python-headless shapely pillow) >/dev/null 2>&1
python3 base9.py rango $1 $2 $3 | tail -3
if [ "$4" = h ]; then mkdir -p fr; python3 r.py $1 s $5 fr/$6.jpg; else mkdir -p fr; python3 r.py $1 v $2 $3 fr/$6.mp4; [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 fr/$6.mp4)" = "$(($3-$2))" ]; fi
bash cifra.sh fr
