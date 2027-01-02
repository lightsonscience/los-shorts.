#!/bin/bash
# st2.sh cols shot:frac ...
n=$1;shift;a=();b=();i=0;for s in "$@";do if((i%2));then b+=($s);else a+=($s);fi;i=$((i+1));done
IFS=,;timeout 560 node rep.mjs still ${SW:-360} "${a[*]}" > ../st/log0 2>&1 & IFS=,;timeout 560 node rep.mjs still ${SW:-360} "${b[*]}" > ../st/log1 2>&1 & wait;unset IFS
grep -h "ERR\|rror" ../st/log? | grep -v "neck err" | cut -c1-500 | head -8
l=();for s in "$@";do f=$(printf "%02d_%d" ${s%:*} $(python3 -c "print(round(${s#*:}*100))"));l+=($f);done;../v/bin/python ../sheet.py $n ${l[*]}
