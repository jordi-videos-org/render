n=$1; B=eoimages.gsfc.nasa.gov/images/imagerecords/73000/73751/world.topo.bathy.200407.3x21600x21600.$n
for u in "https://$B.jpg" "https://neo.gsfc.nasa.gov/archive/bluemarble/bmng/world_500m/world.topo.bathy.200407.3x21600x21600.$n.jpg" "https://$B.png"; do
 curl -sSLf --connect-timeout 20 --max-time 420 --speed-limit 50000 --speed-time 40 -o x "$u" -w "%{http_code} %{size_download} %{speed_download}\n"; e=$?; echo "$u $e"; [ $e = 0 ] && file x | head -c 300 && split -b 45M x salida/$n. && exit 0; done
exit 0
