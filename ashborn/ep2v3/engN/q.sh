#!/bin/bash
# q.sh "0:.5,1:.5" "2:.5" : stills, one worker per list, after a syntax check
bash chk.sh || exit 1; rm -f ../st/[0-9]*_*.jpg ../st/log?; i=0; for l in "$@"; do timeout 250 node rep.mjs still ${SW:-360} $l > ../st/log$i 2>&1 & i=$((i+1)); done; wait; cat ../st/log? | grep -v "^ *$" | cut -c1-700 | head -40
../v/bin/python ../sheet.py ${N:-4} $(ls ../st | grep -E '^[0-9]+_[0-9]+.jpg' | sed 's/.jpg//' | sort -V)
