#!/bin/bash
# st.sh "a b" "c d" : up to four workers, one list each
cat ep2_head.js ep2_world.js ep2_hybrid.js ep2_shots.js > ep2.js
rm -f ../st/*.jpg ../st/log*; i=0; for l in "$@"; do timeout 400 node rep.mjs still ${SW:-360} $l > ../st/log$i 2>&1 & i=$((i+1)); done; wait; cat ../st/log[0-9] | grep -v "^ " | cut -c1-400; echo ALLDONE
