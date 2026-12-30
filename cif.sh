#!/bin/bash
# cif.sh carpeta : empaqueta y cifra en salida/
tar cf v.tar -C $1 .; openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in v.tar | split -b 45m - salida/v.bin.
