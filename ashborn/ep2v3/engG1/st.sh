#!/bin/bash
# st.sh "a b c d" : four workers, one list each
rm -f ../st/*.jpg ../st/log*; i=0; for l in "$@"; do timeout 170 node rep.mjs still 360 $l > ../st/log$i 2>&1 & i=$((i+1)); done; wait; cat ../st/log[0-9] | grep -v "^ " | cut -c1-300; echo ALLDONE
