"""Mean absolute frame difference at 5 fps, 96x54 gray (coordinator's motion metric). Usage: motion.py VIDEO [fps_in_is_5]"""
import subprocess, numpy as np, sys
W, H = 96, 54
vf = f'scale={W}:{H},format=gray' if len(sys.argv) > 2 else f'fps=5,scale={W}:{H},format=gray'
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-vf', vf, '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
fr = []
while True:
    b = p.stdout.read(W * H)
    if len(b) < W * H: break
    fr.append(np.frombuffer(b, np.uint8).astype(np.float32))
d = np.array([np.abs(fr[i] - fr[i - 1]).mean() for i in range(1, len(fr))])
per2 = [round(float(d[i:i + 10].mean()), 2) for i in range(0, len(d), 10)]
print(f'mean {d.mean():.2f}  median {np.median(d):.2f}  min2s {min(per2):.2f}  max2s {max(per2):.2f}  frames {len(fr)}')
print('per 2 s:', per2)
