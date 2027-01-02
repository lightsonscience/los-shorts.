#!/bin/bash
# draws every frame of the cut, one engine after another. starts again where it stopped
S=/tmp/claude-0/s/337099311801/scratchpad
left(){ python3 -c "import json,os;print(sum(not os.path.exists('$S/$1/%05d.jpg'%f) for f in json.load(open('$S/$1/need.json'))))"; }
w(){ for r in $(seq 80); do [ "$(left $2)" = 0 ] && break; (cd $S/$1; node rep.mjs film 1080 $S/$2 >> $S/$2_$3.log 2>&1); sleep 2; done; }
go(){ for k in $(seq $3); do w $1 $2 $k & sleep 5; done; wait; echo "$2 left $(left $2) $(date +%T)" >> $S/film3.log; }
go engG1 film3h 3; go engN film3n 2; go engD film3d 3; go engG2 film3c 3
