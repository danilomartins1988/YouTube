"""Universal mouth curve at 30 fps from Demucs vocal stems: PT vocal (primary) + 0.6*max(EN, ES).
Usage: mouth_map.py SLUG PT_TAG EN_TAG ES_TAG  -> music/compositions/lote1/SLUG/mouth_30fps.json"""
import json, os, subprocess, sys, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
slug, tags = sys.argv[1], sys.argv[2:5]; SR = 48000; HOP = SR // 30
dur = json.load(open(f'{ROOT}/music/compositions/lote1/{slug}/sections.json'))['duration_ms'] / 1000
def env(tag):
    b = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f'{ROOT}/music/stems/lote1/{slug}/{tag}/vocals.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'])
    x = np.frombuffer(b, np.float32); n = len(x) // HOP
    e = np.sqrt((x[:n * HOP].reshape(n, HOP) ** 2).mean(1)); e = e / (np.percentile(e, 95) + 1e-9)
    e = np.clip((e - 0.12) / 0.88, 0, 1); return np.convolve(e, np.ones(3) / 3, 'same')
pt, en, es = (env(t) for t in tags); n = int(round((dur + 1.0) * 30)) + 3
m = np.zeros(n); L = min(n, len(pt), len(en), len(es))
m[:L] = np.clip(pt[:L] + 0.6 * np.maximum(en[:L], es[:L]) * (pt[:L] < 0.15), 0, 1)
json.dump({'fps': 30, 'note': 'universal mouth: PT vocal (primary) + 0.6*max(EN,ES)', 'mouth': [round(float(v), 3) for v in m]},
          open(f'{ROOT}/music/compositions/lote1/{slug}/mouth_30fps.json', 'w'))
print(slug, n, 'frames, mean', round(float(m.mean()), 3))
