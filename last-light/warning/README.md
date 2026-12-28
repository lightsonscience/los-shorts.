# Warning screen (every Last Light video ends with this)

- `warning.mp4`: finished 1080x1920, 24 fps example with sound. General text, works after any story.
- `endcard.py`: makes a new one. Run `python3 endcard.py example.json` in this folder (needs ffmpeg, numpy, opencv-python, pillow).
- `example.json`: text lines, hidden word (`code`), tape counter, `seed` (a new number gives a new look), `face` (picture of this video's monster), `hold` (seconds the text stays).
- Optional `voice`: `[video, start, end]` plays a bent piece of the narration under the text.
- `endall.py`: the text versions, places and hidden words used for each video. Its paths point to the old workspace.
- `vt323.ttf`: the screen font.

Join it after the last spoken line with a hard cut. It starts with one second of black.
