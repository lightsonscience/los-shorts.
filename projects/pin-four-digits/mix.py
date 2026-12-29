#!/usr/bin/env python3
"""Level-locked mix: music and SFX set relative to the voice's gated RMS.  python3 mix.py voice music sfx [music_db] [sfx_db]"""
import sys, subprocess, numpy as np, wave
SR = 48000
def load(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout; return np.frombuffer(r, np.float32).copy()
def grms(x, gate=-50):
    n = SR // 10; b = x[:len(x) // n * n].reshape(-1, n); r = np.sqrt((b ** 2).mean(1) + 1e-12); db = 20 * np.log10(r); keep = r[db > gate]; return np.sqrt((keep ** 2).mean()) if len(keep) else 1e-6
v, m, s = load(sys.argv[1]), load(sys.argv[2]), load(sys.argv[3]); mdb = float(sys.argv[4]) if len(sys.argv) > 4 else -6; sdb = float(sys.argv[5]) if len(sys.argv) > 5 else -6
N = len(v); m = np.pad(m, (0, max(0, N - len(m))))[:N]; s = np.pad(s, (0, max(0, N - len(s))))[:N]
rv = grms(v); m *= rv * 10 ** (mdb / 20) / grms(m); s *= rv * 10 ** (sdb / 20) / grms(s)
cap = 0.7 * np.abs(v).max(); pk = np.abs(s).max(); s *= min(1, cap / pk) if pk > 0 else 1
out = v + m + s; out /= max(1, np.abs(out).max() / 0.97)
w = wave.open("mix_raw.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()
db = lambda x: 20 * np.log10(x)
print(f"voice {db(rv):.1f} dBFS | music {db(grms(m)) - db(rv):+.1f} dB vs voice | sfx {db(grms(s)) - db(rv):+.1f} dB vs voice (peak {db(np.abs(s).max()):.1f} / voice peak {db(np.abs(v).max()):.1f})")
