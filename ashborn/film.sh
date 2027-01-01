#!/bin/bash
# four workers; if any frame is missing when they are all done, clear the shot locks and go again
S=/tmp/claude-0/s/337099311801/scratchpad; cd $S/engF; mkdir -p $S/film
for r in 1 2 3 4 5 6; do rm -rf $S/film/lock*; for k in 1 2 3 4; do node rep.mjs film 1080 $S/film >> $S/film$k.log 2>&1 & sleep 2; done; wait; n=$(ls $S/film/*.jpg | wc -l); echo "round $r: $n" >> $S/film.log; [ $n -ge 4236 ] && break; done; echo DONE >> $S/film.log
