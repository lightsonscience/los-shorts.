#!/bin/bash
# four workers; shots that are not in the cut are locked out; if any frame is missing when they are all done, clear the locks and go again
S=/tmp/claude-0/s/337099311801/scratchpad; cd $S/engF2; mkdir -p $S/film2
for r in 1 2 3 4 5 6; do rm -rf $S/film2/lock*; for i in 6 16 22 35 54 55 58 64 65; do mkdir $S/film2/lock$i; done; for k in 1 2 3 4; do node rep.mjs film 1080 $S/film2 >> $S/film2$k.log 2>&1 & sleep 2; done; wait; n=$(ls $S/film2/*.jpg | wc -l); echo "round $r: $n" >> $S/film2.log; [ $n -ge 4260 ] && break; done; echo DONE >> $S/film2.log
