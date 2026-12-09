#!/usr/bin/env python3
"""web/timing.js from work/words.json (real VO) or a provisional estimate (--fake)."""
import json, re, sys, os
sys.path.insert(0, '.'); from timing import syll
if '--fake' in sys.argv or not os.path.exists('work/words.json'):
    t = 0.15; words = []
    for w in open('script.txt').read().split():
        d = syll(w) / 5.6; words.append({"w": w, "s": round(t, 3), "e": round(t + d, 3)}); t += d
        if re.search(r'[.?!]$', w): t += 0.3
        elif re.search(r'[,:]$', w): t += 0.12
    dur = t + 0.6; src = 'fake'
else:
    words = json.load(open('work/words.json')); dur = json.load(open('work/phrases.json'))['duration']; src = 'voice'
open('web/timing.js', 'w').write(f"// {src}\nexport const WORDS = {json.dumps(words)};\nexport const DUR = {dur:.3f};\n")
print(src, f"{dur:.2f}s", int(round(dur * 30)), "frames", len(words), "words")
