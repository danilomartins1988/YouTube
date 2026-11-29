"""Replace the chorus vocal in every chorus slot of a full take's vocal stem with the vocal of a better chorus take
(same timing map: the chorus take has the PT intro (3 s) + one chorus). Usage: splice_chorus.py SLUG FULL_TAG CHORUS_WAV OUT_TAG
Needs Demucs stems: music/stems/lote1/SLUG/FULL_TAG/vocals.wav (made here if missing)."""
import json, os, subprocess, sys, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
slug, ftag, cwav, otag = sys.argv[1:5]; SR = 48000; ST = f'{ROOT}/music/stems/lote1/{slug}'; TMP = os.environ.get('VM_TMP', '/tmp')
def stems(wav, tag):
    if not os.path.exists(f'{ST}/{tag}/vocals.wav'):
        subprocess.run(['python3', '-m', 'demucs', '--two-stems=vocals', '-n', 'htdemucs', '-o', f'{TMP}/dm', wav], check=True, capture_output=True)
        os.makedirs(f'{ST}/{tag}', exist_ok=True); n = os.path.splitext(os.path.basename(wav))[0]
        for f in ('vocals.wav', 'no_vocals.wav'): os.replace(f'{TMP}/dm/htdemucs/{n}/{f}', f'{ST}/{tag}/{f}')
    return f'{ST}/{tag}/vocals.wav'
def rd(f): return np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-']), np.float32).reshape(-1, 2).copy()
full = rd(stems(f'{ROOT}/music/masters/lote1/{slug}/full_{ftag}.wav', ftag))
ch = rd(stems(cwav, 'chorus_' + otag))
S = json.load(open(f'{ROOT}/music/compositions/lote1/{slug}/sections.json')); CH = S['chorus_ms'] / 1000
starts = []
for s in S['sections']:
    if s['name'].startswith('chorus'):
        a = s['start_ms'] / 1000
        while a + CH <= s['end_ms'] / 1000 + 1e-3: starts.append(a); a += CH
OFF = float(os.environ.get('CHORUS_OFFSET_S', '3.0'))   # where the chorus starts inside the chorus take
src = ch[int(OFF * SR):int((OFF + CH) * SR)]; n = len(src); fd = int(0.03 * SR)
w = np.ones(n); w[:fd] = np.linspace(0, 1, fd); w[-fd:] = np.linspace(1, 0, fd)
for a in starts:
    i = int(a * SR); full[i:i + n] = full[i:i + n] * (1 - w[:, None]) + src * w[:, None]
os.makedirs(f'{ST}/{otag}', exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', '-c:a', 'pcm_s24le', f'{ST}/{otag}/vocals.wav'], input=full.tobytes(), check=True)
print('spliced', len(starts), 'chorus slots at', [round(x, 2) for x in starts])
