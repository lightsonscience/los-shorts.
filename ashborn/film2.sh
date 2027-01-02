#!/bin/bash
# three workers. each one draws four shots, quits to give its memory back, and is started again until no frame is missing
S=/tmp/claude-0/s/337099311801/scratchpad; cd $S/engF2
left(){ python3 -c "import json,os;print(sum(not os.path.exists('$S/film2/%05d.jpg'%f) for f in json.load(open('$S/film2/need.json'))))"; }
w(){ for r in $(seq 60); do [ "$(left)" = 0 ] && break; node rep.mjs film 1080 $S/film2 >> $S/film2$1.log 2>&1; sleep 2; done; }
for k in 1 2 3; do w $k & sleep 4; done; wait; echo "DONE left $(left)" >> $S/film2.log
