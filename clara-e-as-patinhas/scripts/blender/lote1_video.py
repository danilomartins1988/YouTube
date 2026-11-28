"""Lote 1 videos - ONE universal animation per song (PT original audio; EN/ES as extra audio tracks share the same timing map).

  SONG=au-au-ayra|miau-miau-milo|nana-patinhas blender -b rendering/pilot.blend -P lote1_video.py -- stills OUTPREFIX F1 F2 ...
  SONG=... blender -b rendering/pilot.blend -P lote1_video.py -- render START END OUTDIR      [PILOT_NOMB=1 for cut frames]

Timing: music/compositions/lote1/<song>/sections.json (identical section lengths in PT/EN/ES). Choreography follows the BEAT GRID
(Aditivo 01 sec. 25), so it reads the same in every language. Universal stylised lip-sync from music/compositions/lote1/<song>/mouth_30fps.json.
Rig names: 'tifa' = Toby (male), 'milo' = the cat. 1920x1080, 30 fps."""
import bpy, sys, os, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from cp_lib import reset_pose
from cp_motion import Acc, ease, bump, breathe, tail_wag, ear_flick, blink_amount, sway, clap, clap_pose, wave, hop, paw_lift, sit, arms_up

ROOTP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SONG = os.environ.get('SONG', 'au-au-ayra')
TM = json.load(open(os.path.join(ROOTP, 'music', 'compositions', 'lote1', SONG, 'sections.json')))
MOUTH = json.load(open(os.path.join(ROOTP, 'music', 'compositions', 'lote1', SONG, 'mouth_30fps.json')))['mouth']
from cp_chars import face
FPS = 30
BPM = TM['bpm']; BEAT = 60.0 / BPM; BAR = 4 * BEAT
SEC = [(s['name'], s['start_ms'] / 1000, s['end_ms'] / 1000) for s in TM['sections']]
DUR = TM['duration_ms'] / 1000; END_T = DUR + 1.0
CAST = ('clara', 'ayra', 'pandora', 'tifa', 'milo')
POS = {'clara': (0.0, 0.62), 'ayra': (-0.78, 0.0), 'pandora': (-0.4, -0.32), 'tifa': (0.38, -0.32), 'milo': (0.78, 0.0)}
STAR = {'au-au-ayra': 'ayra', 'miau-miau-milo': 'milo', 'nana-patinhas': None}[SONG]
LULL = SONG == 'nana-patinhas'
BASE_Z = {}


def section(t):
    for n, a, b in SEC:
        if a <= t < b:
            return n, a, b
    return ('end', DUR, END_T)


def seg(t, a, b):
    return min(1.0, max(0.0, (t - a) / (b - a))) if b > a else float(t >= b)


def lie(A, arm, k):
    """Dog/cat lies down (lullaby)."""
    A.loc('root', 0, 0.01 * k, -0.07 * k)
    A.rot('leg_FL', -70 * k, 0, 0); A.rot('leg_FR', -70 * k, 0, 0)
    A.rot('leg_BL', 70 * k, 0, 0); A.rot('leg_BR', 70 * k, 0, 0)
    A.rot('body', 4 * k, 0, 0); A.rot('head', 14 * k, 0, 0)


def run_circle(name, t, s0, s1):
    """Ayra runs one lap around the group during 'corre' (verse 1)."""
    u = seg(t, s0 + 0.2, s1 - 0.4)
    if u <= 0 or u >= 1:
        return None
    k = ease(min(1.0, u * 6)) * ease(min(1.0, (1 - u) * 6))
    ang = 2 * math.pi * ease(u)
    x0, y0 = POS[name]; cx, cy, rx, ry = 0.0, -0.2, 0.9, 0.38   # ellipse in front of Clara, around the other pets
    a0 = math.pi  # start at the left (Ayra's spot)
    x = cx + rx * math.cos(a0 + ang); y = cy + ry * math.sin(a0 + ang)
    x = x0 + (x - x0) * k; y = y0 + (y - y0) * k
    dx, dy = -rx * math.sin(a0 + ang), ry * math.cos(a0 + ang)       # direction of travel
    head = math.degrees(math.atan2(dx, -dy)) * k
    return x, y, head, k


def pose(name, arm, t):
    A = Acc(); breathe(A, arm, t, rate=0.18 if LULL else 0.32)
    sname, s0, s1 = section(t)
    dog = name != 'clara'; star = name == STAR
    expr = 'happy'; mouth = None; spin = 0.0; place = None
    beat = (t - s0) / BEAT; line = int(beat // 4); bl = beat % 4
    if dog and not LULL:
        tail_wag(A, arm, t, freq={'ayra': 2.4, 'pandora': 2.8, 'tifa': 3.4, 'milo': 1.2}[name], amp=18 if name != 'milo' else 12)
    if LULL:
        # sleepy garden: everything slow; animals settle down verse by verse, Clara yawns and rests her head on her hands
        order = {'ayra': 'verse_1', 'pandora': 'verse_1', 'tifa': 'verse_2', 'milo': 'verse_2', 'clara': 'verse_3'}
        names = [n for n, _, _ in SEC]; my = names.index(order[name]); cur = names.index(sname) if sname in names else len(names)
        sw = 0.25 * (1 - seg(t, DUR * 0.55, DUR * 0.9))
        sway(A, arm, t, BPM / 2, sw)
        if cur > my or (cur == my and t > s0 + 0.55 * (s1 - s0)):
            k = 1.0 if cur > my else ease(seg(t, s0 + 0.55 * (s1 - s0), s0 + 0.8 * (s1 - s0)))
            if dog:
                lie(A, arm, k); expr = 'affectionate'
            else:
                clap_pose(A, arm, 0.55 * k); A.rot('head', 8 * k, 0, -12 * k); expr = 'affectionate'
            if cur == my and 0.3 < seg(t, s0, s1) < 0.55:  # yawn before lying down
                mouth = 0.8 * bump(seg(t, s0 + 0.3 * (s1 - s0), s0 + 0.55 * (s1 - s0)))
        elif cur == my and seg(t, s0, s1) < 0.55:
            u = seg(t, s0 + 0.3 * (s1 - s0), s0 + 0.55 * (s1 - s0))
            if u > 0:
                mouth = 0.8 * bump(u)
                if not dog: arms_up(A, arm, 0.6 * bump(u))
        if dog and t > DUR * 0.55:
            tail_wag(A, arm, t, freq=0.4, amp=6)
    elif sname == 'intro':
        if name == 'clara':
            wave(A, arm, t, 'R', k=ease(seg(t, 0.3, 0.9)) * (1 - seg(t, 2.4, 2.9)))
    elif sname.startswith('chorus'):
        sway(A, arm, t, BPM, 0.7)
        lb = line % 4
        if lb in (0, 2):  # "Au, au, au! (au, au, au!)" / "Miau, miau, miau! (miau!)"
            if star:
                for b0 in (0.0, 0.75, 1.5):
                    if b0 - 0.05 < bl < b0 + 0.5:
                        k = bump(seg(bl, b0 - 0.05, b0 + 0.5)); mouth = 0.95 * k
                        if name == 'ayra': A.rot('head', -14 * k, 0, 0); hop(A, arm, seg(bl, b0 - 0.05, b0 + 0.5), height=0.04)
                        else: A.rot('head', -8 * k, 16 * k, 0)
            elif name == 'clara' and 2.0 < bl < 4.0:
                clap(A, arm, (bl % 1.0))
            elif dog and 2.0 < bl < 3.6:  # the friends answer: little hop on the echo
                hop(A, arm, seg(bl, 2.0, 3.0), height=0.035)
        else:  # lines 2/4: star wags / tail play, Clara claps
            if star:
                if name == 'milo':
                    tail_wag(A, arm, t, freq=1.8, amp=45); paw_lift(A, arm, seg(bl, 0.5, 2.5), 'R')
                else:
                    tail_wag(A, arm, t, freq=4.5, amp=45); paw_lift(A, arm, seg(bl, 0.5, 2.5), 'L')
            elif name == 'clara':
                clap(A, arm, (bl % 1.0)) if bl < 2.0 else None
    elif sname.startswith('verse'):
        v = int(sname[-1]); lb = line % 4
        if star and STAR == 'ayra':
            if v == 1:
                rc = run_circle(name, t, s0, s1)
                if rc:
                    x, y, h, k = rc; place = (x, y, h); A.rot('body', 0, 0, 0)
                    from cp_motion import walk
                    walk(A, arm, (t * 2.2) % 1.0, run=True, amp=k)
            elif v == 2:
                for b0 in (0.0, 1.0, 2.0, 3.0):
                    if b0 <= bl < b0 + 0.9: hop(A, arm, seg(bl, b0, b0 + 0.9), height=0.11)
                if lb in (1, 3) and bl > 3.0: mouth = 0.9 * bump(seg(bl, 3.0, 4.0))
            else:
                tail_wag(A, arm, t, freq=4.5, amp=50); A.rot('body', 0, 8 * math.sin(2 * math.pi * t * BPM / 60), 0)
        elif star and STAR == 'milo':
            if v == 1:  # stretch (play bow) on each line
                k = bump(seg(bl, 0.2, 3.6)); A.rot('body', -14 * k, 0, 0); A.rot('leg_FL', -35 * k, 0, 0); A.rot('leg_FR', -35 * k, 0, 0)
                A.loc('root', 0, 0, -0.02 * k); tail_wag(A, arm, t, freq=0.8, amp=25)
                if lb in (1, 3) and bl > 3.0: mouth = 0.9 * bump(seg(bl, 3.0, 4.0))
            elif v == 2:  # bats an imaginary ball, alternating paws
                paw_lift(A, arm, seg(bl % 2.0, 0.0, 1.0), 'L' if int(bl) % 2 == 0 else 'R'); A.rot('head', 10, 0, 12 * math.sin(math.pi * bl))
                if lb in (1, 3) and bl > 3.0: mouth = 0.9 * bump(seg(bl, 3.0, 4.0))
            else:  # slow blinks + head tilt
                A.rot('head', 0, 14, 0); tail_wag(A, arm, t, freq=0.6, amp=20)
        else:
            if dog: sway(A, arm, t, BPM, 0.35)
            if STAR:
                sx = POS[STAR][0] - POS[name][0]; A.rot('head', 0, 0, max(-25, min(25, -28 * sx)))
            if name == 'clara' and lb in (1, 3) and bl > 2.0:
                clap(A, arm, (bl % 1.0))
    elif sname == 'break':
        for b0 in (0.0, 2.0):
            if b0 <= bl < b0 + 0.9: hop(A, arm, seg(bl, b0, b0 + 0.9), height=0.07 if dog else 0.05)
        if name == 'clara': spin = 360 * ease(seg(beat, 8.0, 11.0))
        if star and 1.0 < bl < 1.6: mouth = 0.9
    elif sname == 'outro':
        u = seg(t, s0, s1)
        if name == 'clara':
            wave(A, arm, t, 'R', k=ease(seg(u, 0.1, 0.4)))
        elif star:
            mouth = 0.9 * bump(seg(u, 0.1, 0.5)); hop(A, arm, seg(u, 0.5, 0.85), height=0.06)
    else:
        if name == 'clara' and not LULL: wave(A, arm, t, 'R', k=1.0)
    if name == 'clara' and sname not in ('intro', 'end', 'break'):
        i = int(round(t * FPS)); m = MOUTH[i] if 0 <= i < len(MOUTH) else 0.0
        flutter = 0.6 + 0.4 * abs(math.sin(math.pi * (t / (BEAT / 2))))
        mouth = max(mouth or 0.0, m * flutter * (0.6 if LULL else 1.0))
    if LULL:
        blink = min(1.0, blink_amount(t, 3.0, 0.4, seed={'clara': 0.0, 'ayra': 0.7, 'pandora': 1.9, 'tifa': 2.6, 'milo': 3.3}[name]) + 0.9 * seg(t, DUR * 0.6 + {'clara': 8, 'ayra': 0, 'pandora': 2, 'tifa': 4, 'milo': 6}[name], DUR * 0.6 + 6 + {'clara': 8, 'ayra': 0, 'pandora': 2, 'tifa': 4, 'milo': 6}[name]))
    else:
        blink = blink_amount(t, 3.6 if name == 'clara' else 4.2, 0.15, seed={'clara': 0.0, 'ayra': 0.7, 'pandora': 1.9, 'tifa': 2.6, 'milo': 3.3}[name])
        if name == 'milo' and STAR == 'milo' and sname == 'verse_3':
            blink = max(blink, bump(seg(bl % 2.0, 0.6, 1.6)))
    face(arm, expr, blink=blink, mouth_open=(mouth if mouth is not None else (0.0 if name == 'clara' else 0.2)), A=A)
    A.apply(arm)
    return spin, place


def update(scene, depsgraph=None):
    tc = (scene.frame_current - 1) / FPS
    t = (scene.frame_current - 1 + scene.frame_subframe) / FPS
    for name in CAST:
        arm = bpy.data.objects[name]; reset_pose(arm)
        spin, place = pose(name, arm, t)
        x, y = POS[name]; h = 0.0
        if place: x, y, h = place
        arm.location = (x, y, BASE_Z[name]); arm.rotation_euler = (0, 0, math.radians(spin + h))
    camera(scene, t, tc)
    for k in range(5):
        b = bpy.data.objects.get(f'butterfly_{k}')
        if b:
            sp = 0.3 if LULL else 1.0
            cx, cy = (-2.2, 1.6) if k < 3 else (1.8, 1.2)
            b.location = (cx + 0.9 * math.sin(0.5 * sp * t + k * 1.7), cy + 0.6 * math.sin(0.37 * sp * t + k), 0.6 + 0.25 * math.sin(1.3 * sp * t + k * 0.9))
            for s in (1, -1):
                pv = bpy.data.objects.get(f'bf_wingpiv_{k}_{s}')
                if pv: pv.rotation_euler = (0, s * math.radians(55) * math.sin(2 * math.pi * 9 * sp * t + k), 0)


WIDE = ((0.0, -2.55, 0.82), (0.0, 0.12, 0.34), 30)
def shot_for(sname, t, s0, s1):
    if LULL:  # one slow continuous push-in, no cuts
        u = ease(seg(t, 0, END_T))
        return Vector((0.0, -3.4, 1.15)).lerp(Vector((0.05, -1.9, 0.6)), u), Vector((0.0, 0.15, 0.3)).lerp(Vector((0.0, 0.1, 0.22)), u), 32
    if sname == 'intro':
        u = ease(seg(t, s0, s1)); return Vector((0.0, -4.6, 1.6)).lerp(Vector(WIDE[0]), u), Vector(WIDE[1]), 30
    if sname.startswith('verse') and STAR:
        x, y = POS[STAR]; u = seg(t, s0, s1)
        if STAR == 'ayra' and sname == 'verse_1':  # wide for the lap around the group
            return Vector((0.0, -3.0, 1.2)), Vector((0.0, 0.1, 0.25)), 28
        return Vector((x * 0.7 + 0.2 * (u - 0.5), y - 1.95, 0.6)), Vector((x * 0.85, y + 0.15, 0.3)), 33
    if sname in ('outro', 'end'):
        u = ease(seg(t, s0, END_T)); return Vector(WIDE[0]).lerp(Vector((0.0, -4.4, 1.55)), u), Vector(WIDE[1]), 30
    u = seg(t, s0, s1)
    return Vector(WIDE[0]) + Vector((0.35 * math.sin(math.pi * (u - 0.5)), 0.2 * u, 0)), Vector(WIDE[1]), WIDE[2]


def camera(scene, t, tc=None):
    if os.environ.get('THUMB_CAM'):   # thumbnail still only: fixed camera "x,y,z,tx,ty,tz,lens"
        v = [float(x) for x in os.environ['THUMB_CAM'].split(',')]; cam = scene.camera
        cam.location = v[:3]; cam.data.lens = v[6]
        cam.rotation_euler = (Vector(v[3:6]) - Vector(v[:3])).to_track_quat('-Z', 'Y').to_euler()
        f = bpy.data.objects.get('ep2_focus')
        if f: f.location = v[3:6]
        return
    sname, s0, s1 = section(tc if tc is not None else t)
    if tc is not None and section(t)[0] != sname:
        t = tc
    pos, tg, lens = shot_for(sname, t, s0, s1)
    cam = scene.camera; cam.location = pos; cam.data.lens = lens
    cam.rotation_euler = (tg - pos).to_track_quat('-Z', 'Y').to_euler()
    f = bpy.data.objects.get('ep2_focus')
    if f: f.location = tg


def evening():
    """Lullaby: dim warm evening light (no stimulation)."""
    sc = bpy.context.scene
    key = bpy.data.objects['sun'].data; key.energy = 1.25; key.color = (1.0, 0.66, 0.42)
    bpy.data.objects['sun'].rotation_euler[0] = math.radians(72)
    bpy.data.objects['ep2_rim'].data.energy = 0.9; bpy.data.objects['ep2_rim'].data.color = (1.0, 0.6, 0.4)
    bpy.data.objects['ep2_fill'].data.energy = 35; bpy.data.objects['ep2_fill'].data.color = (0.6, 0.65, 1.0)
    w = sc.world.node_tree.nodes.get('Background')
    if w:
        w.inputs[1].default_value = w.inputs[1].default_value * 0.45
    sc.view_settings.exposure = -0.35


def setup(pct=100):
    sc = bpy.context.scene
    from ep2_scene import level
    level('L1M', pct)
    from cp_env import ground_h
    for n in CAST:
        x, y = POS[n]; BASE_Z[n] = max(ground_h(x, y), 0.0)
    if LULL:
        evening()
    if os.environ.get('PILOT_NOMB'):
        sc.eevee.use_motion_blur = False
    if os.environ.get('PILOT_FAST'):
        e = sc.eevee; e.taa_render_samples = 1; e.use_motion_blur = False; e.use_soft_shadows = False; e.use_gtao = False
        e.use_bloom = False; sc.camera.data.dof.use_dof = False; sc.use_nodes = False
    sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = int(END_T * FPS)
    sc.render.image_settings.file_format = 'PNG'
    bpy.app.handlers.frame_change_pre.clear(); bpy.app.handlers.frame_change_pre.append(update)


if __name__ == '__main__':
    args = sys.argv[sys.argv.index('--') + 1:]
    if args[0] == 'stills':
        setup(int(os.environ.get('PILOT_PCT', '100'))); sc = bpy.context.scene
        for f in args[2:]:
            sc.frame_set(int(f))
            sc.render.filepath = f'{args[1]}_{int(f):05d}.png'; bpy.ops.render.render(write_still=True)
    elif args[0] == 'render':
        s0, s1, outdir = int(args[1]), int(args[2]), args[3]
        setup(int(os.environ.get('PILOT_PCT', '100'))); sc = bpy.context.scene; os.makedirs(outdir, exist_ok=True)
        sc.frame_start = s0; sc.frame_end = s1; sc.render.use_overwrite = bool(os.environ.get('PILOT_NOMB')); sc.render.use_placeholder = False
        sc.render.filepath = os.path.join(outdir, 'f#####')
        bpy.ops.render.render(animation=True)
