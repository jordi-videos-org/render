#!/bin/bash
# jpg.sh "SCRIPT extra" WxHxSP t…   : fotogramas sueltos
set -e; $PY $1 $2 fr f "${@:3}" 2>&1 | grep -E "CUADRO|rror|File"; tar cf v.tar fr; bash cifra.sh v.tar
