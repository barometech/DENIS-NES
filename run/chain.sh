#!/bin/bash
# chain.sh FIRST LAST : searches the parts one after another; a<p> = start of part p, b<p> = its end
for p in $(seq $1 $2); do
 if [ $((p%3)) = 1 ]; then ok=0; for w in 300 500; do ./s2d.exe a$p b$p $w 330 12 32 > l$p.log 2>&1 && { ok=1; break; }; done
 else ok=0; for w in 120 300; do ./fps.exe a$p b$p $w 420 12 26 > l$p.log 2>&1 && { ok=1; break; }; done; fi
 echo "$p ok=$ok $(date +%H:%M) $(grep 'DONE part\|total' l$p.log | tail -1)" >> chain.log
 [ $ok = 1 ] || exit 1; [ $p = 14 ] || ./go.exe b$p a$((p+1)) 60 >> chain.log || exit 1
done
