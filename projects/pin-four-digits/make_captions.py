import json, re
W = json.load(open('work/words.json'))
def ts(t): h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60; return f"{h}:{m:02d}:{s:05.2f}"
chunks, cur = [], []
for w in W:
    cur.append(w)
    txt = " ".join(x['w'] for x in cur)
    if re.search(r"[.,?!:]$", w['w']) or len(cur) == 3 or len(txt) > 13: chunks.append(cur); cur = []
if cur: chunks.append(cur)
hdr = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,DejaVu Sans,80,&H00FFFFFF,&H00FFFFFF,&H00141020,&H64000000,-1,0,0,0,100,100,0,0,1,7,4,2,60,60,560,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
lines = []
for i, c in enumerate(chunks):
    a = c[0]['s']; b = chunks[i + 1][0]['s'] if i + 1 < len(chunks) and chunks[i + 1][0]['s'] - c[-1]['e'] < 0.6 else c[-1]['e'] + 0.25
    txt = " ".join(x['w'] for x in c)
    lines.append(f"Dialogue: 0,{ts(a)},{ts(b)},Cap,,0,0,0,,{{\\fscx92\\fscy92\\t(0,80,\\fscx100\\fscy100)}}{txt}")
open('captions.ass', 'w').write(hdr + "\n".join(lines) + "\n"); print(len(lines), 'caption cards')
