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
STAR = {'au-au-ayra': 'ayra', 'miau-miau-milo': 'milo', 'nana-patinhas': None, 'toby-roda-roda': 'tifa', 'pula-pula-pandora': 'pandora'}[SONG]
TOBY = SONG == 'toby-roda-roda'
PANDORA = SONG == 'pula-pula-pandora'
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



# ------------------------------------------------------------------ lullaby v2 (owner fix 2026-11-29: calm but clearly alive)
L_START = {'ayra': (-0.98, -0.42), 'pandora': (-0.5, -0.62), 'tifa': (0.5, -0.62), 'milo': (0.98, -0.42)}
L_BED = {'ayra': (-0.78, 0.12), 'pandora': (-0.42, -0.16), 'tifa': (0.42, -0.16), 'milo': (0.78, 0.12)}
L_TS = {'ayra': 19.5, 'pandora': 29.0, 'tifa': 60.0, 'milo': 69.0}      # start of "go to bed" (walk 6 s, circle 3 s, lie 2.5 s)
L_SEED = {'clara': 0.0, 'ayra': 0.7, 'pandora': 1.9, 'tifa': 2.6, 'milo': 3.3}
C_SIT = (5.5, 9.0); C_LIE = (101.5, 106.5)                               # Clara sits on the blanket, later lies down on her side
L_SHOTS = [  # (t0, t1, cam0, cam1, tgt0, tgt1, lens) - slow dolly/pan/push-ins, a cut every ~13-15 s
 (0.0, 16.7, (0, -3.6, 1.3), (0, -2.7, 0.9), (0, 0.1, 0.35), (0, 0.1, 0.32), 30),
 (16.7, 30.0, (-1.25, -1.65, 0.52), (-0.95, -1.5, 0.45), (-0.7, -0.15, 0.15), (-0.62, 0.05, 0.14), 35),
 (30.0, 44.1, (-1.8, -1.15, 0.38), (-1.3, -1.7, 0.42), (-0.25, 0.05, 0.2), (0.1, 0.1, 0.2), 32),
 (44.1, 57.9, (0.3, -1.35, 0.58), (0.15, -0.95, 0.5), (0.0, 0.45, 0.32), (0.0, 0.48, 0.3), 35),
 (57.9, 71.0, (1.25, -1.65, 0.52), (0.95, -1.5, 0.45), (0.7, -0.15, 0.15), (0.62, 0.05, 0.14), 35),
 (71.0, 85.3, (0.8, -2.6, 1.6), (-0.6, -2.4, 1.4), (0.0, 0.1, 0.2), (0.0, 0.1, 0.2), 30),
 (85.3, 99.0, (-0.6, -1.2, 0.62), (0.4, -1.25, 0.6), (0.05, 0.45, 0.35), (0.05, 0.45, 0.33), 34),
 (99.0, 112.0, (0.25, -1.55, 0.72), (0.25, -1.3, 0.6), (0.2, 0.45, 0.2), (0.22, 0.5, 0.16), 35),
 (112.0, 126.4, (-1.0, -1.5, 0.42), (1.0, -1.5, 0.42), (-0.6, 0.05, 0.1), (0.6, 0.05, 0.1), 34),
 (126.4, 141.0, (0.1, -2.2, 0.5), (0.1, -1.85, 0.48), (0.5, 2.0, 0.8), (0.5, 2.0, 0.68), 28),
 (141.0, 153.9, (0.3, -1.45, 0.56), (0.3, -0.95, 0.42), (0.25, 0.55, 0.16), (0.25, 0.55, 0.14), 35),
 (153.9, 999.0, (0, -2.4, 0.9), (0, -3.6, 1.3), (0, 0.2, 0.3), (0, 0.2, 0.32), 30),
]


def lull_shot(t):
    for t0, t1, c0, c1, g0, g1, lens in L_SHOTS:
        if t0 <= t < t1:
            u = ease(seg(t, t0, min(t1, END_T))) - 0.5; K = 0.3   # travel reduced to 30 % around the mid-point (calm, measured motion)
            c0, c1, g0, g1 = Vector(c0), Vector(c1), Vector(g0), Vector(g1)
            return (c0 + c1) / 2 + (c1 - c0) * K * u, (g0 + g1) / 2 + (g1 - g0) * K * u, lens
    return Vector(L_SHOTS[-1][3]), Vector(L_SHOTS[-1][5]), L_SHOTS[-1][6]


def lull_pet(name, arm, A, t):
    """Pet: sits and dozes (nods, yawns, ear twitches, tail curls), then walks to its bed, turns around and lies down."""
    sd = L_SEED[name]; ts = L_TS[name]
    sx, sy = L_START[name]; bx, by = L_BED[name]
    ph = math.sin(2 * math.pi * 0.2 * t + sd)
    expr = 'affectionate'; mouth = None; place = None; asleep = 0.0
    if t < ts:                                   # sitting, dozing
        k = ease(seg(t, 3.0 + 0.4 * sd, 5.0 + 0.4 * sd)) * (1 - ease(seg(t, ts - 1.2, ts)))
        sit(A, arm, k)
        A.rot('body', 3.0 * ph, 0, 0)            # visible breathing
        nod = bump(seg((t + 3 * sd) % 9.0, 5.0, 8.0))   # nodding off every ~9 s
        A.rot('head', 7 * math.sin(2 * math.pi * 0.11 * t + sd) + 20 * nod, 9 * math.sin(2 * math.pi * 0.07 * t + 2 * sd), 0)
        yw = seg(t, ts - 7.0, ts - 4.5)
        if 0 < yw < 1: mouth = 0.85 * bump(yw); A.rot('head', -22 * bump(yw), 0, 0)
        tail_wag(A, arm, t, freq=0.35, amp=14)
        place = (sx, sy, 0.0)
    elif t < ts + 6.0:                           # slow walk to the bed
        u = seg(t, ts, ts + 6.0); e = ease(u)
        x, y = sx + (bx - sx) * e, sy + (by - sy) * e
        h = math.degrees(math.atan2(bx - sx, -(by - sy)))
        from cp_motion import walk
        walk(A, arm, (t * 0.9) % 1.0, amp=0.8 * bump(min(1.0, u * 1.0)) + 0.2)
        A.rot('head', 0, 0, 6 * math.sin(2 * math.pi * 0.4 * t)); tail_wag(A, arm, t, freq=0.8, amp=18)
        place = (x, y, h)
    elif t < ts + 9.0:                           # turns around once on the bed (like real puppies)
        u = seg(t, ts + 6.0, ts + 9.0)
        h0 = math.degrees(math.atan2(bx - sx, -(by - sy)))
        h = h0 + (360 - h0) * ease(u)
        from cp_motion import walk
        walk(A, arm, (t * 1.1) % 1.0, amp=0.6)
        place = (bx + 0.04 * math.sin(2 * math.pi * u), by + 0.04 * (1 - math.cos(2 * math.pi * u)), h)
    else:                                        # lies down and sleeps
        k = ease(seg(t, ts + 9.0, ts + 11.5)); lie(A, arm, k)
        asleep = ease(seg(t, ts + 12.0, ts + 15.0))
        A.rot('body', 3.5 * ph, 0, 0)            # slow visible breathing
        A.rot('head', 4 * math.sin(2 * math.pi * 0.12 * t + sd) * (1 - 0.5 * asleep), 0, 6 * asleep)
        tail_wag(A, arm, t, freq=0.22, amp=10 + 6 * (1 - asleep))
        place = (bx, by, 0.0)
    fl = seg((t + 2.3 * sd) % 4.7, 0.0, 0.45)    # ear twitch every ~4.7 s
    if 0 < fl < 1: ear_flick(A, arm, fl, 'L' if int((t + sd) / 4.7) % 2 else 'R', amp=26)
    blink = max(blink_amount(t, 3.0, 0.4, seed=sd), asleep)
    if asleep > 0.9 and ((t + sd) % 11.0) < 0.9:  # a sleepy half-open peek now and then
        blink = 0.55
    return expr, mouth, place, blink


def lull_clara(arm, A, t):
    """Clara: sits on the blanket rocking and singing, stretches/yawns, lies down on her side (head on the pillow) and sleeps."""
    ph = math.sin(2 * math.pi * 0.2 * t)
    ks = ease(seg(t, *C_SIT)); kl = ease(seg(t, *C_LIE))
    mouth = None
    A.rot('chest', 3.5 * ph, 0, 0); A.rot('head', -1.5 * ph, 0, 0)          # visible breathing
    A.rot('upperarm_L', 0, -2 * ph, 0); A.rot('upperarm_R', 0, 2 * ph, 0)
    if ks < 1.0 and t < C_SIT[1]:
        sway(A, arm, t, BPM / 2, 0.3 * (1 - ks))
    # legs: straight out in front when sitting, knees bent when lying
    for s in ('L', 'R'):
        A.rot(f'thigh_{s}', -86 * ks * (1 - kl) - 60 * kl, 0, 0); A.rot(f'shin_{s}', 75 * kl, 0, 0)
    rock = (1 - kl) * ks
    A.rot('hips', 0, 0, 0); A.rot('chest', 0, 5 * rock * math.sin(2 * math.pi * 0.16 * t), 0)    # gentle rocking side to side
    A.rot('head', 6 * rock * math.sin(2 * math.pi * 0.09 * t + 1), 7 * rock * math.sin(2 * math.pi * 0.16 * t + 0.6), 0)
    if ks > 0 and kl < 1:   # hands resting on the lap, patting slowly to the beat
        pat = abs(math.sin(math.pi * t * BPM / 60 / 2))
        for s, x in (('L', 1), ('R', -1)):
            A.rot(f'upperarm_{s}', -35 * ks * (1 - kl), 0, -10 * x * ks); A.rot(f'forearm_{s}', (-30 - 8 * pat) * ks * (1 - kl), 0, -20 * x * ks)
    ys = seg(t, 88.0, 92.0)                                                        # big stretch + yawn (chorus 3)
    if 0 < ys < 1:
        arms_up(A, arm, 0.8 * bump(ys)); mouth = 0.85 * bump(seg(ys, 0.15, 0.85)); A.rot('head', -12 * bump(ys), 0, 0)
    if kl > 0:   # lying: hands together under the cheek
        for s, x in (('L', 1), ('R', -1)):
            A.rot(f'upperarm_{s}', -70 * kl, 0, -18 * x * kl); A.rot(f'forearm_{s}', -60 * kl, 0, -40 * x * kl)
        A.rot('head', 0, 0, -10 * kl)
    asleep = ease(seg(t, C_LIE[1] + 2.0, C_LIE[1] + 6.0))
    blink = max(blink_amount(t, 3.6, 0.35, seed=0.0), 0.35 * ease(seg(t, 80, 100)), asleep)
    return mouth, blink, ks, kl, asleep


def clara_matrix(arm, ks, kl):
    """World matrix for Clara sitting (pelvis on the blanket) / lying on her side (head toward +x, on the pillow)."""
    from mathutils import Matrix
    x, y = POS['clara']; z0 = BASE_Z['clara'] + L_BLANKET_H
    hip = Vector((0, 0, 0.44))
    M = (Matrix.Translation(Vector((x, y, z0 - 0.375 * ks + 0.075 * kl))) @ Matrix.Translation(hip)
         @ Matrix.Rotation(math.radians(90 * kl), 4, 'Y') @ Matrix.Translation(-hip))
    arm.matrix_world = M


L_BLANKET_H = 0.018
L_FIREFLIES = []; L_STARS = []; L_LIGHT0 = {}


def lull_props():
    """Blanket + pillow for Clara, a cushion bed per pet, fireflies, stars and a moon (all built in code)."""
    from cp_env import ground_h
    def mat(name, col, emit=0.0):
        m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = 0.9
        if emit:
            b.inputs['Emission Color' if 'Emission Color' in b.inputs else 'Emission'].default_value = (*col, 1)
            b.inputs['Emission Strength'].default_value = emit
        return m
    def add(prim, name, loc, scale, m, **kw):
        getattr(bpy.ops.mesh, prim)(location=loc, **kw); o = bpy.context.active_object; o.name = name; o.scale = scale
        o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
    gx, gy = POS['clara']; gz = BASE_Z['clara']
    bl = add('primitive_cube_add', 'lull_blanket', (gx + 0.22, gy - 0.12, gz + L_BLANKET_H / 2), (0.52, 0.42, L_BLANKET_H / 2), mat('lull_blanket', (0.55, 0.62, 0.95)))
    mod = bl.modifiers.new('bev', 'BEVEL'); mod.width = 0.012; mod.segments = 3
    add('primitive_uv_sphere_add', 'lull_pillow', (gx + 0.55, gy + 0.03, gz + L_BLANKET_H + 0.03), (0.13, 0.17, 0.05), mat('lull_pillow', (1.0, 0.86, 0.9)), segments=24, ring_count=12)
    cols = {'ayra': (0.95, 0.75, 0.45), 'pandora': (0.8, 0.7, 0.95), 'tifa': (0.55, 0.85, 0.65), 'milo': (0.75, 0.55, 0.9)}
    for n, (bx, by) in L_BED.items():
        z = ground_h(bx, by); r = 0.16 * (1.0 if n == 'ayra' else 0.85)
        add('primitive_cylinder_add', f'lull_bed_{n}', (bx, by, z + 0.012), (r, r * 1.15, 0.012), mat(f'lull_bed_{n}', cols[n]), vertices=32)
        add('primitive_torus_add', f'lull_bedrim_{n}', (bx, by, z + 0.025), (1, 1.15, 0.6), mat(f'lull_bedrim_{n}', tuple(c * 0.85 for c in cols[n])),
            major_radius=r, minor_radius=0.028, major_segments=40, minor_segments=10)
    ff = mat('lull_firefly', (1.0, 0.92, 0.45), emit=12.0)
    import random; rnd = random.Random(7)
    for i in range(18):
        o = add('primitive_uv_sphere_add', f'lull_firefly_{i}', (0, 0, -5), (0.011, 0.011, 0.011), ff, segments=8, ring_count=6)
        L_FIREFLIES.append((o, rnd.uniform(-1.7, 1.7), rnd.uniform(-0.7, 1.6), rnd.uniform(0.15, 0.85), rnd.uniform(0, 6.28), rnd.uniform(35, 75)))
    st = mat('lull_star', (1.0, 0.97, 0.85), emit=6.0)
    for i in range(45):
        o = add('primitive_uv_sphere_add', f'lull_star_{i}', (rnd.uniform(-7, 7), rnd.uniform(10, 13), rnd.uniform(1.4, 4.6)), (0.02, 0.02, 0.02), st, segments=8, ring_count=6)
        L_STARS.append((o, rnd.uniform(60, 140), o.scale[0] * rnd.uniform(0.8, 1.6)))
    add('primitive_uv_sphere_add', 'lull_moon', (3.4, 11.0, 0.2), (0.3, 0.3, 0.3), mat('lull_moon', (1.0, 0.95, 0.78), emit=4.0), segments=32, ring_count=16)
    sc = bpy.context.scene; w = sc.world.node_tree.nodes.get('Background')
    L_LIGHT0.update(world=w.inputs[1].default_value if w else 1.0, sun=bpy.data.objects['sun'].data.energy,
                    rim=bpy.data.objects['ep2_rim'].data.energy, fill=bpy.data.objects['ep2_fill'].data.energy, wcol=tuple(w.inputs[0].default_value) if w else None)


def lull_world(t):
    """Light dims gradually; fireflies drift in; stars appear; the moon rises; butterflies leave."""
    sc = bpy.context.scene; u = ease(seg(t, 0, DUR))
    bpy.data.objects['sun'].data.energy = 2.0 - 1.15 * u
    bpy.data.objects['ep2_rim'].data.energy = 1.1 - 0.5 * u
    bpy.data.objects['ep2_fill'].data.energy = 45 - 20 * u
    w = sc.world.node_tree.nodes.get('Background')
    if w: w.inputs[1].default_value = L_LIGHT0['world'] * (0.62 - 0.3 * u)
    sc.view_settings.exposure = -0.15 - 0.4 * u
    for o, x, y, z, p, t0 in L_FIREFLIES:
        k = ease(seg(t, t0, t0 + 12.0))
        o.location = (x + 0.25 * math.sin(0.21 * t + p), y + 0.2 * math.sin(0.17 * t + 2 * p), z + 0.08 * math.sin(0.33 * t + p))
        s = 0.011 * k * (0.65 + 0.35 * math.sin(1.1 * t + p)); o.scale = (s, s, s)
    for o, t0, s0 in L_STARS:
        s = s0 * ease(seg(t, t0, t0 + 8.0)); o.scale = (s, s, s)
    bpy.data.objects['lull_moon'].location = (3.4, 11.0, 0.1 + 2.4 * ease(seg(t, 15.0, 150.0)))


def toby_pose(name, arm, A, t, sname, s0, s1, beat, line, bl):
    """'Roda, Roda, Toby': Toby spins on 'roda, roda, rodou', wobbles dizzy and plops down on 'opa!'; friends hop, Clara claps."""
    dog = name != 'clara'; star = name == 'tifa'; spin = 0.0; mouth = None; lb = line % 4
    if sname.startswith('chorus'):
        sway(A, arm, t, BPM, 0.6)
        if star:
            if lb in (0, 2):        # "Roda, roda, rodou!" - one full turn, a little bounce on each "roda"
                spin = 360 * ease(seg(bl, 0.0, 3.2)); hop(A, arm, seg(bl % 1.0, 0.0, 0.9), height=0.025)
                tail_wag(A, arm, t, freq=4.0, amp=40)
            elif lb == 1:           # "O Toby rodou!" - proud little hop
                hop(A, arm, seg(bl, 0.5, 1.6), height=0.07); tail_wag(A, arm, t, freq=4.5, amp=45)
            else:                   # "Tontinho ficou! (opa!)" - dizzy wobble, then plops down
                w = 2 * math.pi * 1.6 * t; k = 1 - ease(seg(bl, 2.6, 3.0))
                A.rot('head', 12 * math.sin(w) * k, 0, 16 * math.cos(w) * k); A.rot('body', 0, 12 * math.sin(w + 1) * k, 0)
                spin = 25 * math.sin(w * 0.5) * k
                sit(A, arm, ease(seg(bl, 2.7, 3.1)) * (1 - ease(seg(bl, 3.6, 4.0))))
                if 2.7 < bl < 3.4: mouth = 0.9
        elif name == 'clara':
            clap(A, arm, bl % 1.0)
        else:                       # friends: hop when Toby finishes a turn, laugh on "opa!"
            if lb in (0, 2) and 3.0 < bl < 3.9: hop(A, arm, seg(bl, 3.0, 3.9), height=0.04)
            if lb == 3 and 2.8 < bl < 3.6: mouth = 0.7
            tail_wag(A, arm, t, freq=3.0, amp=25)
    elif sname.startswith('verse'):
        v = int(sname[-1])
        if star:
            tail_wag(A, arm, t, freq=3.5, amp=35)
            if v == 1:              # "devagar" - slow turns, one per bar
                spin = 360 * ((beat / 4.0) % 1.0) if (line % 2 == 0) else 360 * ease(seg(bl, 0, 4))
                from cp_motion import walk
                walk(A, arm, (t * 1.2) % 1.0, amp=0.5)
            elif v == 2:            # "depressa" - fast turns; "e caiu no chão... (pó!)" - flops on his side
                if lb == 3:
                    spin = 360 * ease(seg(bl, 0.0, 1.5)); k = ease(seg(bl, 1.6, 2.2)) * (1 - ease(seg(bl, 3.4, 4.0)))
                    lie(A, arm, k); A.rot('body', 0, 55 * k, 0); A.rot('root', 0, 0, 0)
                else:
                    spin = 360 * ((beat / 2.0) % 1.0)
                    from cp_motion import walk
                    walk(A, arm, (t * 2.0) % 1.0, run=True, amp=0.7)
            else:                   # "pra cá, pra lá" - half turns left / right
                spin = 90 * math.sin(math.pi * (bl - 0.5) / 2.0)
                hop(A, arm, seg(bl % 2.0, 0.0, 0.8), height=0.03)
        else:
            if dog: sway(A, arm, t, BPM, 0.35)
            sx = POS['tifa'][0] - POS[name][0]; A.rot('head', 0, 0, max(-25, min(25, -28 * sx)))
            if name == 'clara' and lb in (1, 3) and bl > 2.0: clap(A, arm, bl % 1.0)
    elif sname == 'break':      # everybody twirls, one after the other
        order = {'tifa': 0, 'ayra': 1, 'pandora': 2, 'milo': 3, 'clara': 4}[name]
        b0 = 4.0 * order * 0.5
        spin = 360 * ease(seg(beat, b0, b0 + 2.0)) + (360 * ease(seg(beat, 24.0, 28.0)) if star else 0)
        if dog: hop(A, arm, seg(beat % 2.0, 0.0, 0.9), height=0.04)
        else: arms_up(A, arm, 0.5 * bump(seg(beat % 4.0, 0.0, 4.0)))
    elif sname == 'outro':
        u = seg(t, s0, s1)
        if name == 'clara': wave(A, arm, t, 'R', k=ease(seg(u, 0.1, 0.4)))
        elif star:
            spin = 360 * ease(seg(u, 0.05, 0.45)); sit(A, arm, ease(seg(u, 0.5, 0.6))); mouth = 0.8 * bump(seg(u, 0.5, 0.75))
        else: tail_wag(A, arm, t, freq=3.0, amp=25)
    elif sname == 'intro':
        if name == 'clara': wave(A, arm, t, 'R', k=ease(seg(t, 0.3, 0.9)) * (1 - seg(t, 2.4, 2.9)))
    return spin, mouth


def pandora_pose(name, arm, A, t, sname, s0, s1, beat, line, bl):
    """'Pula Pula Pandora': Pandora hops on every 'pula', crouches on 'um, dois, tres' and does a big jump on 'pulou!';
    tiny jumps (v1), big jumps (v2), jump-and-spin (v3). Friends join the big jump, Clara claps."""
    dog = name != 'clara'; star = name == 'pandora'; spin = 0.0; mouth = None; lb = line % 4
    if sname.startswith('chorus'):
        sway(A, arm, t, BPM, 0.5)
        if star:
            tail_wag(A, arm, t, freq=4.0, amp=35)
            if lb in (0, 1, 3):     # "Pula, pula, pula, Pandora/agora!" - a hop on each "pula"
                for b0 in (0.0, 1.0, 2.0):
                    if b0 <= bl < b0 + 0.85: hop(A, arm, seg(bl, b0, b0 + 0.85), height=0.07)
                if bl > 3.0: mouth = 0.8 * bump(seg(bl, 3.0, 3.9))
            else:                   # "Um, dois, tres... pulou!" - three little crouches, then the BIG jump
                if bl < 2.8: sit(A, arm, 0.35 * bump(seg(bl % 1.0, 0.0, 0.9)))
                else: hop(A, arm, seg(bl, 2.8, 4.0), height=0.2); mouth = 0.9 * bump(seg(bl, 2.9, 3.6))
        elif name == 'clara':
            if lb == 2 and bl >= 2.8: hop(A, arm, seg(bl, 2.8, 4.0), height=0.08); arms_up(A, arm, bump(seg(bl, 2.8, 4.0)))
            else: clap(A, arm, bl % 1.0)
        else:
            if lb == 2 and bl >= 2.8: hop(A, arm, seg(bl, 2.85, 3.9), height=0.08)   # everybody jumps on "pulou!"
            tail_wag(A, arm, t, freq=3.0, amp=25)
    elif sname.startswith('verse'):
        v = int(sname[-1])
        if star:
            tail_wag(A, arm, t, freq=4.0, amp=35)
            if v == 1:              # tiny little jumps on every beat
                hop(A, arm, seg(bl % 1.0, 0.0, 0.85), height=0.025)
            elif v == 2:            # big high jumps, every two beats
                hop(A, arm, seg(bl % 2.0, 0.1, 1.7), height=0.16)
                if lb in (1, 3) and bl > 3.0: mouth = 0.8 * bump(seg(bl, 3.0, 3.9))
            else:                   # "pula e gira" - jump and spin
                u = seg(bl % 2.0, 0.1, 1.6); hop(A, arm, u, height=0.1); spin = 360 * ease(u)
        else:
            if dog: sway(A, arm, t, BPM, 0.35)
            sx = POS['pandora'][0] - POS[name][0]; A.rot('head', 0, 0, max(-25, min(25, -28 * sx)))
            if name == 'clara' and lb in (1, 3) and bl > 2.0: clap(A, arm, bl % 1.0)
    elif sname == 'break':
        if dog: hop(A, arm, seg(bl % 1.0, 0.0, 0.85), height=0.05 if not star else 0.09)
        if name == 'clara': spin = 360 * ease(seg(beat, 8.0, 11.0))
        if star: spin = 360 * ease(seg(beat, 12.0, 14.0))
    elif sname == 'outro':
        u = seg(t, s0, s1)
        if name == 'clara': wave(A, arm, t, 'R', k=ease(seg(u, 0.1, 0.4)))
        elif star: hop(A, arm, seg(u, 0.4, 0.8), height=0.2); mouth = 0.8 * bump(seg(u, 0.5, 0.8))
        else: tail_wag(A, arm, t, freq=3.0, amp=25)
    elif sname == 'intro':
        if name == 'clara': wave(A, arm, t, 'R', k=ease(seg(t, 0.3, 0.9)) * (1 - seg(t, 2.4, 2.9)))
    return spin, mouth


def pose(name, arm, t):
    A = Acc(); breathe(A, arm, t, rate=0.18 if LULL else 0.32)
    sname, s0, s1 = section(t)
    dog = name != 'clara'; star = name == STAR
    expr = 'happy'; mouth = None; spin = 0.0; place = None
    beat = (t - s0) / BEAT; line = int(beat // 4); bl = beat % 4
    if dog and not LULL:
        tail_wag(A, arm, t, freq={'ayra': 2.4, 'pandora': 2.8, 'tifa': 3.4, 'milo': 1.2}[name], amp=18 if name != 'milo' else 12)
    if LULL:
        if dog:
            expr, mouth, place, lblink = lull_pet(name, arm, A, t)
        else:
            mouth, lblink, ks, kl, asleep = lull_clara(arm, A, t); expr = 'affectionate'
    elif TOBY:
        spin, mouth = toby_pose(name, arm, A, t, sname, s0, s1, beat, line, bl)
    elif PANDORA:
        spin, mouth = pandora_pose(name, arm, A, t, sname, s0, s1, beat, line, bl)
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
        mouth = max(mouth or 0.0, m * flutter * ((0.6 - 0.35 * ease(seg(t, C_LIE[1], C_LIE[1] + 4))) if LULL else 1.0))
    if LULL:
        blink = lblink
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
        if LULL and name == 'clara':
            clara_matrix(arm, ease(seg(t, *C_SIT)), ease(seg(t, *C_LIE))); continue
        z = BASE_Z[name]
        if LULL and place:
            from cp_env import ground_h
            z = max(ground_h(x, y), 0.0) + (0.024 if t >= L_TS[name] + 6.0 else 0.0)   # on the cushion once in bed
        arm.location = (x, y, z); arm.rotation_euler = (0, 0, math.radians(spin + h))
    camera(scene, t, tc)
    if LULL: lull_world(t)
    for k in range(5):
        b = bpy.data.objects.get(f'butterfly_{k}')
        if b:
            sp = 0.45 if LULL else 1.0
            if LULL: b.scale = (1 - ease(seg(t, 70.0 + 4 * k, 78.0 + 4 * k)),) * 3
            cx, cy = (-2.2, 1.6) if k < 3 else (1.8, 1.2)
            b.location = (cx + 0.9 * math.sin(0.5 * sp * t + k * 1.7), cy + 0.6 * math.sin(0.37 * sp * t + k), 0.6 + 0.25 * math.sin(1.3 * sp * t + k * 0.9))
            for s in (1, -1):
                pv = bpy.data.objects.get(f'bf_wingpiv_{k}_{s}')
                if pv: pv.rotation_euler = (0, s * math.radians(55) * math.sin(2 * math.pi * 9 * sp * t + k), 0)


WIDE = ((0.0, -2.55, 0.82), (0.0, 0.12, 0.34), 30)
def shot_for(sname, t, s0, s1):
    if LULL:  # several slow moves, a gentle cut every ~13-15 s
        return lull_shot(t)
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
        evening(); lull_props(); sc.eevee.use_motion_blur = False   # slow motion: no blur (clean cuts)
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
