set -e
(sudo apt-get install -y -qq libegl1 libgl1; pip install -q skia-python) >/dev/null 2>&1
mkdir -p arte fr w; (cd w; git init -q; for t in 1 2 3 4; do git fetch -q --depth 1 https://github.com/jordi-videos-org/render n8r12-artee && break; sleep 5; done; git archive FETCH_HEAD | tar x; cat a.a? | tar x -C ../arte); rm -rf w
A=$2; B=$3; M=$(((A+B)/2))
python3 r.py $1 v $A $M fr/a.mp4 & P=$!; python3 r.py $1 v $M $B fr/b.mp4; wait $P
printf "file a.mp4\nfile b.mp4\n" > fr/l.txt; ffmpeg -v error -y -f concat -i fr/l.txt -c copy fr/$1_$4.mp4; [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 fr/$1_$4.mp4)" = "$((B-A))" ]; rm fr/a.mp4 fr/b.mp4 fr/l.txt
bash cifra.sh fr
