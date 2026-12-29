#!/bin/bash
# rec.sh TAG SECONDS
cd "$(dirname "$0")/.."; MOUSE=1 python tools/rec2.py $1 "$(cygpath -am build/noom.nes)" "$(cygpath -am run/_$1.lua)" "$(cygpath -am run/$1.avi)" $2 2>&1 | grep -v Uninit
