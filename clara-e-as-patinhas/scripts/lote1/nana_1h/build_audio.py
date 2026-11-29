"""Naná Patinhas 1h (PT only): approved PT master repeated N times, sample-aligned to the video
(4852 frames @30 fps = 7,763,200 samples @48 kHz per play). 10 ms raised-cosine fade-in at each play
start (the master starts on a non-zero sample), the last 1.5 s of each play is already digital silence,
final play fades out over its last 6 s (same as the video fade). Streams float PCM to ffmpeg -> AAC.
Usage: build_audio.py PT.wav OUT.m4a [PLAYS] [BITRATE]"""
import subprocess, sys
import numpy as np, soundfile as sf
src, out = sys.argv[1], sys.argv[2]; plays = int(sys.argv[3]) if len(sys.argv) > 3 else 22
BR = sys.argv[4] if len(sys.argv) > 4 else '256k'
SR, PER = 48000, 7763200
x, sr = sf.read(src, dtype='float32'); assert sr == SR and len(x) >= PER
x = x[:PER].copy()
n = int(0.010 * SR); x[:n] *= (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, n)))[:, None]
last = x.copy(); a, b = int(155.733 * SR), PER
last[a:b] *= (0.5 + 0.5 * np.cos(np.linspace(0, np.pi, b - a)))[:, None]
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-',
                      '-c:a', 'aac', '-b:a', BR, out], stdin=subprocess.PIPE)
for i in range(plays):
    p.stdin.write((last if i == plays - 1 else x).astype('<f4').tobytes())
p.stdin.close(); assert p.wait() == 0
print('samples', plays * PER, 'seconds', plays * PER / SR)
