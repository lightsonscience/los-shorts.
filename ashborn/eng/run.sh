#!/bin/bash
# run.sh cols list... : stills in four workers, then a sheet
c=$1; shift; ./st.sh "$@" > ../st/all 2>&1; n=$(echo "$*" | tr ' ,' '\n\n' | awk -F: '{printf "%02d_%d ", $1, $2*100+.5}'); grep -v "err 0" ../st/all; ../v/bin/python ../sheet.py $c $n
