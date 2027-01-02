#!/bin/bash
# four workers; if any frame is missing when they are all done, clear the shot locks and go again
S=/tmp/claude-0/s/337099311801/scratchpad; cd $S/engF2; mkdir -p $S/film2
for r in 1 2 3 4 5 6; do rm -rf $S/film2/lock*; for k in 1 2 3 4; do node rep.mjs film 1080 $S/film2 >> $S/film2$k.log 2>&1 & sleep 2; done; wait; n=$(ls $S/film2/*.jpg | wc -l); echo "round $r: $n" >> $S/film2.log; [ $n -ge 4536 ] && break; done; echo DONE >> $S/film2.log
