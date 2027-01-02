#!/bin/bash
# r.sh cols shot:frac ... : stills split over two workers
bash chk.sh || exit 1; n=$1; shift; a=();b=();i=0;for s in "$@";do if((i%2));then b+=($s);else a+=($s);fi;i=$((i+1));done
IFS=,; timeout 280 node rep.mjs still ${SW:-360} "${a[*]}" > ../st/log0 2>&1 & IFS=,; timeout 280 node rep.mjs still ${SW:-360} "${b[*]}" > ../st/log1 2>&1 & wait; unset IFS
grep -hi -A2 "error" ../st/log? | cut -c1-300 | head -12
l=(); for s in "$@"; do f=$(printf "%02d_%d" ${s%:*} $(python3 -c "print(round(${s#*:}*100))")); l+=($f); done; ../v/bin/python ../sheet.py $n ${l[*]}
