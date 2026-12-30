pip install -q skia-python opencv-python-headless numpy 2>&1 | tail -1; sudo apt-get install -y -qq libegl1 libgl1 fontconfig >/dev/null 2>&1
mkdir -p fr; cd n8; export H8=$PWD/; python3 comp10.py v $1 $2 ../fr/cq_$(printf %05d $1).mp4; cd ..; ls -la fr; bash cifra.sh fr
