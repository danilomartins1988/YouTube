"""Find motion-blur-smeared frames (camera cuts) by edge energy vs local median. Usage: smear_scan.py VIDEO.mp4 -> 1-based frame numbers."""
import subprocess, numpy as np, sys
W, H = 320, 180
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-vf', f'scale={W}:{H},format=gray', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
e = []
while True:
    b = p.stdout.read(W * H)
    if len(b) < W * H: break
    a = np.frombuffer(b, np.uint8).astype(np.float32).reshape(H, W)
    e.append(float(np.abs(np.diff(a, axis=1)).mean() + np.abs(np.diff(a, axis=0)).mean()))
e = np.array(e); med = np.array([np.median(e[max(0, i - 15):i + 15]) for i in range(len(e))])
bad = [i + 1 for i in range(len(e)) if e[i] < 0.6 * med[i]]   # 1-based frame numbers
print(len(e), 'frames; smeared (1-based):', ' '.join(map(str, bad)))
