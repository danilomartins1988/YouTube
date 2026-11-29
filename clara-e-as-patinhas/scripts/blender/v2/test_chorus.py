"""Teste comparativo v2 (Aditivo 04, Parte XI): refrao final duplo de "Pata Pata Patata" (master PT aprovado),
17,7 s a partir de 119,264 s da musica = os MESMOS instantes do piloto (comparacao lado a lado direta).

  blender -b rendering/v2_test.blend -P scripts/blender/v2/test_chorus.py -- render START END OUTDIR
  blender -b rendering/v2_test.blend -P scripts/blender/v2/test_chorus.py -- stills OUTPREFIX F1 F2 ...
  (env V2_NIGHT=1 -> variante noturna para comparar com o Naná; V2_PCT=50 -> meia resolucao para conferencia)

Coreografia na grade de batidas (94,85 BPM; silabas "pa-ta-pa-ta-pa-ta-TÁ" em meias batidas, "TÁ" no 4o tempo):
  pisadas nos "pa", antecipacao (agacha) e pulo que ATERRISSA no "TÁ"; "bate palma" = 2 palmas nas silabas "pal-ma",
  pisada no "pé". Cada personagem tem a sua variacao (Ayra atletica, Pandora gira, Toby giro engracado, Milo bote felino).
Camera: 4 planos (corte na fronteira de compasso), sempre na altura dos personagens."""
import bpy, sys, os, math, json
import numpy as np
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__)); BL = os.path.dirname(HERE)
for p in (HERE, BL):
    if p not in sys.path:
        sys.path.insert(0, p)
from v2lib import Acc
import motion_v2 as M

ROOTP = os.path.dirname(os.path.dirname(BL))
FPS = 30; T0 = 119.264; DUR = 17.74; NFR = int(round(DUR * FPS))
BPM = 94.85; BEAT = 60.0 / BPM; BAR = 4 * BEAT
NIGHT = bool(os.environ.get('V2_NIGHT'))
MOUTH = json.load(open(os.path.join(ROOTP, 'music', 'compositions', 'pilot', 'mouth_30fps.json')))['mouth']
CAST = ('clara', 'ayra', 'pandora', 'tifa', 'milo')
POS = {'clara': (0.0, 0.1, 0), 'ayra': (-0.5, -0.12, 18), 'pandora': (-0.2, -0.38, 6), 'tifa': (0.22, -0.38, -6), 'milo': (0.5, -0.12, -18)}
SEED = {'clara': 0.0, 'ayra': 0.7, 'pandora': 1.9, 'tifa': 2.6, 'milo': 3.3}
NTAIL = {}
SHOTS = [  # (bar0, bar1, cam0, cam1, tgt0, tgt1, lens, focus_char)
    (0, 2, (0.0, -1.85, 0.56), (0.0, -1.62, 0.53), (0, -0.05, 0.47), (0, -0.05, 0.46), 32, 'pandora'),
    (2, 4, (0.24, -1.1, 0.8), (0.14, -0.98, 0.78), (0.0, 0.14, 0.74), (0.0, 0.14, 0.73), 45, 'clara'),
    (4, 6, (-0.14, -1.25, 0.2), (0.1, -1.12, 0.19), (0.0, -0.25, 0.17), (0.0, -0.25, 0.16), 30, 'tifa'),
    (6, 99, (0.0, -1.62, 0.62), (0.0, -1.9, 0.68), (0, -0.05, 0.48), (0, -0.05, 0.48), 30, 'pandora'),
]


def bar_of(t):
    return int(t // BAR), (t % BAR) / BEAT


def is_palma(b):
    return b % 4 == 2


def mouth_at(ts):
    f = ts * FPS; i = int(f); u = f - i
    a = MOUTH[min(i, len(MOUTH) - 1)]; b = MOUTH[min(i + 1, len(MOUTH) - 1)]
    return a * (1 - u) + b * u


# ------------------------------------------------------------------ per-character choreography
def root_motion(name, t):
    """Vertical root motion (hops) only -> used for the overlap springs too."""
    z = 0.0
    for b in range(0, 8):
        tb = b * BAR
        if is_palma(b):
            if name == 'pandora':
                for off in (1.0, 1.5):
                    z += M.hop_profile(t, tb + off * BEAT, air=0.22, h=0.03)[0]
            continue
        h = {'clara': 0.035, 'ayra': 0.075, 'pandora': 0.045, 'tifa': 0.04, 'milo': 0.05}[name]
        if b in (3, 6, 7):
            h *= 1.35
        z += M.hop_profile(t, tb + 3 * BEAT, air=0.36, h=h)[0]
    return z


SPRING = {}


def precompute():
    dt = 1.0 / 120; ts = np.arange(-1.0, DUR + 1.0, dt)
    for n in CAST:
        u = np.array([root_motion(n, t) for t in ts])
        y = M.spring_track(u, dt, freq=2.2 if n != 'tifa' else 2.8, zeta=0.28)
        SPRING[n] = (ts, y - u)


def lag(n, t):
    ts, v = SPRING[n]; return float(np.interp(t, ts, v))


def pose_clara(A, t):
    b, bp = bar_of(t); tb = b * BAR; ts = T0 + t
    M.breathe(A, t, False, rate=0.35, amp=0.7)
    M.clara_groove(A, t, BEAT, amp=0.55)
    sing = min(1.0, mouth_at(ts) * 1.05)
    # expression timeline
    expr, k = 'alegria', 0.0; other = None
    if b == 4 and bp < 2.0:
        other = 'curiosidade'; k = M.ease(min(1.0, bp / 0.4)) * (1 - M.ease(seg01(bp, 1.6, 2.0)))
    if b == 5:
        other = 'carinho'; k = M.ease(seg01(bp, 0.0, 0.5)) * (1 - M.ease(seg01(bp, 2.2, 2.7)))
    if b == 6 and bp < 1.2:
        other = 'surpresa'; k = M.bump(seg01(bp, 0.0, 1.2))
    for lb in (3, 6):   # laugh after the big "TÁ"
        tl = lb * BAR + 3 * BEAT
        if tl - 0.05 < t < tl + 1.1:
            other = 'risada'; k = M.ease(seg01(t, tl - 0.05, tl + 0.1)) * (1 - M.ease(seg01(t, tl + 0.75, tl + 1.1)))
    e = M.mix_expr(M.CLARA_EXPR, expr, other, k) if other else dict(M.CLARA_EXPR[expr])
    g = M.saccade_gaze(t, 0.2, every=1.9, amp=5.0)
    gx, gz = e.get('gaze', (0, 0)); e['gaze'] = (gx + g[0], gz + g[1])
    if b == 4 and other == 'curiosidade':   # looks down at the pets
        e['gaze'] = (e['gaze'][0] - 6, e['gaze'][1] - 14); A.rot('head', 10 * k, 0, 0)
    M.apply_clara_expr(A, e, blink=M.blink(t, 0.1), sing=sing * (1 - 0.7 * (other == 'risada') * k), sing_o=0.25)
    A.rot('hair_back', 1400 * lag('clara', t), 0, 0)
    # body choreography
    if is_palma(b):
        kp = M.ease(seg01(bp, -0.3, 0.6)) * (1 - M.ease(seg01(bp, 3.4, 4.0)))
        sp = 1.0
        for off in (1.0, 1.5):
            th = tb + off * BEAT
            if th - 0.24 <= t <= th:
                sp = min(sp, 1 - M.ease(seg01(t, th - 0.24, th)) ** 1.6)
            elif th < t < th + 0.16:
                sp = min(sp, 0.35 * M.ease(seg01(t, th, th + 0.16)))
        M.clara_arms_clap(A, kp, sp)
        M.clara_stamp(A, t, tb + 3 * BEAT, 'R')
        A.rot('head', 0, 0, 6 * M.bump(seg01(bp, 0.8, 1.8)))
    else:
        M.clara_stamp(A, t, tb + 0.0 * BEAT, 'L'); M.clara_stamp(A, t, tb + 1.0 * BEAT, 'R')
        kt = M.ease(seg01(bp, 2.45, 3.0)) * (1 - M.ease(seg01(bp, 3.55, 4.1)))
        M.clara_tada(A, kt)
        for s, x in (('L', 1), ('R', -1)):   # relaxed arms swing with the stamps
            A.rot(f'upperarm_{s}', 0, -8 * x * (1 - kt), 0); A.rot(f'forearm_{s}', -16 * (1 - kt), 0, 0)
    z, sq = M.hop_profile(t, tb + 3 * BEAT, 0.34, 0.035 * (1.35 if b in (3, 6, 7) else 1.0)) if not is_palma(b) else (0.0, 1.0)
    A.loc('root', 0, 0, z); A.scale('hips', 1.0, 1.0, sq)


def seg01(x, a, b):
    return M.seg(x, a, b)


def pose_pet(name, A, t):
    b, bp = bar_of(t); tb = b * BAR; sd = SEED[name]; dog = True
    M.breathe(A, t, True, rate=0.42, amp=0.8, seed=sd)
    M.dog_groove(A, t, BEAT, amp=0.7, seed=sd)
    nt = NTAIL[name]
    M.tail_wag(A, t, nt, freq={'ayra': 2.6, 'pandora': 3.0, 'tifa': 3.6, 'milo': 0.7}[name],
               amp={'ayra': 24, 'pandora': 18, 'tifa': 30, 'milo': 16}[name], lift=-20 if name == 'milo' else 10, seed=sd)
    ex = 'feliz'; other = None; k = 0.0; jaw_x = 0.0
    if is_palma(b):
        kp = M.ease(seg01(bp, 0.6, 1.0)) * (1 - M.ease(seg01(bp, 2.2, 2.6)))
        if name in ('ayra', 'tifa'):
            M.play_bow(A, kp)
        if name == 'milo':   # paw bats on "pal-ma"
            M.dog_stamp(A, t, tb + 1.0 * BEAT, 'R', dur=0.28); M.dog_stamp(A, t, tb + 1.5 * BEAT, 'L', dur=0.28)
        if name == 'pandora':
            for off in (1.0, 1.5):
                M.dog_hop(A, t, tb + off * BEAT, h=0.03, air=0.22)
        M.dog_stamp(A, t, tb + 3 * BEAT, 'L' if name in ('ayra', 'pandora') else 'R')
        jaw_x = 0.6 * M.bump(seg01(bp, 2.9, 3.6))
    else:
        if name == 'tifa':   # Toby: quick little steps (double time)
            for i, off in enumerate((0.0, 0.5, 1.0, 1.5)):
                M.dog_stamp(A, t, tb + off * BEAT, 'L' if i % 2 == 0 else 'R', dur=0.2)
        else:
            M.dog_stamp(A, t, tb + 0.0 * BEAT, 'L'); M.dog_stamp(A, t, tb + 1.0 * BEAT, 'R')
        h = {'ayra': 0.075, 'pandora': 0.045, 'tifa': 0.04, 'milo': 0.05}[name] * (1.35 if b in (3, 6, 7) else 1.0)
        if name == 'milo' and b in (1, 5):     # feline crouch-wiggle then pounce
            kc = M.ease(seg01(bp, 1.6, 2.4)) * (1 - M.ease(seg01(bp, 2.6, 2.7)))
            A.rot('body', 10 * kc, 0, 0); A.rot('hips', -6 * kc, 0, 6 * kc * math.sin(2 * math.pi * 5 * t)); A.loc('root', 0, 0, -0.02 * kc)
            h *= 1.3
        M.dog_hop(A, t, tb + 3 * BEAT, h=h, air=0.36)
        jaw_x = 0.7 * M.bump(seg01(bp, 2.85, 3.7))   # happy "au!" on the TÁ
    if name == 'pandora' and b == 4:
        other = 'carinho'; k = M.ease(seg01(bp, 0.2, 0.8)) * (1 - M.ease(seg01(bp, 2.0, 2.4)))
        A.rot('head', 0, 0, 25 * k)    # looks up at Clara
    if name == 'milo' and b == 4:
        other = 'curioso'; k = M.bump(seg01(bp, 0.0, 2.4))
    if b in (3, 6) and bp > 3.0:
        other = 'risada'; k = M.bump(seg01(bp, 3.0, 4.0))
    e = M.mix_expr(M.PET_EXPR, ex, other, k) if other else dict(M.PET_EXPR[ex])
    M.apply_pet_expr(A, e, blink=M.blink(t, sd), jaw_extra=jaw_x)
    lg = lag(name, t)
    for s, x in (('L', 1), ('R', -1)):   # ears / tail overlap (spring lag on the vertical motion)
        A.rot(f'ear_{s}', 900 * lg, 0, 0)
    A.rot('tail_0', -700 * lg, 0, 0)
    A.rot('head', 300 * lg, 0, 0)
    spin = 0.0
    if name == 'pandora' and b in (1, 5):
        spin = M.spin_angle(t, tb + 2.0 * BEAT, 1.0 * BEAT)
    if name == 'tifa' and b == 5:    # funny spin: overshoots and wobbles
        spin = M.spin_angle(t, tb + 1.9 * BEAT, 1.1 * BEAT, turns=1.0)
        A.rot('head', 0, 14 * math.sin(2 * math.pi * 6 * t) * M.bump(seg01(bp, 3.0, 4.0)), 0)
    return spin


def place(name, arm, spin):
    x, y, h = POS[name]
    arm.location = (x, y, 0.0); arm.rotation_euler = (0, 0, math.radians(h + spin))


def shot_for(f):
    t = (f - 1) / FPS; b = t / BAR
    for s in SHOTS:
        if s[0] <= b < s[1]:
            return s
    return SHOTS[-1]


def update(scene, depsgraph=None):
    f = scene.frame_current; sub = scene.frame_subframe
    t = (f - 1 + sub) / FPS
    for n in CAST:
        arm = bpy.data.objects[f'{n}_v2']; A = Acc()
        if n == 'clara':
            pose_clara(A, t); spin = 0.0
        else:
            spin = pose_pet(n, A, t) or 0.0
        A.apply(arm); place(n, arm, spin)
        if n == 'clara':
            sk = A.props.get('spark', 1.0)
            for s in ('L', 'R'):
                o = bpy.data.objects.get(f'clara_v2_eye_{s}_spark')
                if o:
                    o.scale = Vector(o.get('base_scale', tuple(o.scale))) * sk
    s = shot_for(f); b0, b1, c0, c1, g0, g1, lens, foc = s
    u = M.ease(M.seg(t, b0 * BAR, min(b1, DUR / BAR) * BAR))
    cam = scene.camera; c = Vector(c0).lerp(Vector(c1), u); g = Vector(g0).lerp(Vector(g1), u)
    cam.location = c; cam.rotation_euler = (g - c).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = lens
    fa = bpy.data.objects[f'{foc}_v2']
    fp = fa.matrix_world @ fa.data.bones['head'].head_local
    cam.data.dof.focus_object = None; cam.data.dof.focus_distance = (fp - c).length


def night():
    """Cozy night (Aditivo 04: moon, blue tones, golden fairy lights, no big black areas, faces readable)."""
    sc = bpy.context.scene
    bpy.data.objects['sun'].data.energy = 0.12; bpy.data.objects['sun'].data.color = (0.55, 0.65, 1.0)   # moonlight
    bpy.data.objects['ep2_rim'].data.energy = 0.45; bpy.data.objects['ep2_rim'].data.color = (0.55, 0.68, 1.0)
    bpy.data.objects['ep2_fill'].data.energy = 70; bpy.data.objects['ep2_fill'].data.color = (0.45, 0.55, 1.0)
    bpy.data.objects['v2_face_key'].data.energy = 45; bpy.data.objects['v2_face_key'].data.color = (1.0, 0.74, 0.45)
    bpy.data.objects['v2_bounce'].data.energy = 10; bpy.data.objects['v2_bounce'].data.color = (1.0, 0.68, 0.4)
    w = sc.world.node_tree; bg = w.nodes['Background']
    for n in list(w.nodes):
        if n.bl_idname == 'ShaderNodeValToRGB':
            n.color_ramp.elements[0].color = (0.03, 0.05, 0.14, 1); n.color_ramp.elements[1].color = (0.008, 0.014, 0.06, 1)
    bg.inputs['Strength'].default_value = 0.55
    C = bpy.data.collections.new('V2_NIGHT'); sc.collection.children.link(C)
    from v2lib import emissive
    gold = emissive('fairy', (1.0, 0.78, 0.38), 25.0)
    import math as _m
    for k in range(26):       # string of fairy lights hanging between the two trees behind the stage
        x = -1.6 + 3.2 * k / 25; z = 1.15 - 0.35 * _m.sin(_m.pi * k / 25)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.022, location=(x, 1.25, z)); o = bpy.context.active_object
        o.data.materials.append(gold); C.objects.link(o); sc.collection.objects.unlink(o)
        if k % 5 == 2:
            l = bpy.data.lights.new(f'fairy{k}', 'POINT'); l.energy = 9; l.color = (1.0, 0.75, 0.4); l.shadow_soft_size = 0.05
            lo = bpy.data.objects.new(f'fairy{k}', l); C.objects.link(lo); lo.location = (x, 1.2, z - 0.05)
    lan = bpy.data.lights.new('lantern', 'POINT'); lan.energy = 14; lan.color = (1.0, 0.7, 0.38); lan.shadow_soft_size = 0.12
    lo = bpy.data.objects.new('lantern', lan); C.objects.link(lo); lo.location = (0.75, -0.55, 0.35)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.04, location=(0.75, -0.55, 0.35)); o = bpy.context.active_object
    o.data.materials.append(emissive('lantern_glow', (1.0, 0.75, 0.4), 12.0)); o.visible_shadow = False
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.9, location=(-6.0, 24.0, 7.5)); o = bpy.context.active_object
    o.data.materials.append(emissive('moon', (0.95, 0.95, 0.85), 6.0))
    sc.view_settings.exposure = -0.2


def setup():
    sc = bpy.context.scene
    for n in CAST[1:]:
        NTAIL[n] = len([b for b in bpy.data.objects[f'{n}_v2'].data.bones if b.name.startswith('tail_')])
    for s in ('L', 'R'):
        o = bpy.data.objects.get(f'clara_v2_eye_{s}_spark')
        if o and 'base_scale' not in o:
            o['base_scale'] = tuple(o.scale)
    precompute()
    if NIGHT:
        night()
    pct = int(os.environ.get('V2_PCT', '100')); sc.render.resolution_percentage = pct
    if os.environ.get('V2_SPP'):
        sc.cycles.samples = int(os.environ['V2_SPP'])
    sc.frame_start = 1; sc.frame_end = NFR; sc.render.fps = FPS
    bpy.app.handlers.frame_change_pre.clear(); bpy.app.handlers.frame_change_pre.append(update)


def use_gpu():
    pr = bpy.context.preferences.addons['cycles'].preferences
    for kind in ('OPTIX', 'CUDA'):
        try:
            pr.compute_device_type = kind; pr.get_devices()
            devs = [d for d in pr.devices if d.type == kind]
            if devs:
                for d in pr.devices:
                    d.use = d.type == kind
                bpy.context.scene.cycles.device = 'GPU'
                print('GPU', kind, [d.name for d in devs], flush=True)
                if kind == 'OPTIX':
                    bpy.context.scene.cycles.denoiser = 'OPTIX'
                return kind
        except Exception as ex:   # noqa
            print('GPU fail', kind, ex)
    bpy.context.scene.cycles.device = 'CPU'
    print('GPU none -> CPU', flush=True)
    return None


if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]
    if os.environ.get('V2_GPU'):
        use_gpu()
    else:
        bpy.context.scene.cycles.device = 'CPU'
    setup(); sc = bpy.context.scene
    if os.environ.get('V2_NODENOISE'):
        sc.cycles.use_denoising = False
    if a[0] == 'stills':
        for f in a[2:]:
            sc.frame_set(int(f)); sc.render.filepath = f'{a[1]}_{int(f):04d}.png'; bpy.ops.render.render(write_still=True)
    elif a[0] == 'render':
        # frame-by-frame stills loop (an animation render with these handlers + persistent data hung after frame 1
        # on the pod); resumable: existing frames are skipped; 'step' lets two processes interleave frames.
        s0, s1, outdir = int(a[1]), int(a[2]), a[3]; step = int(a[4]) if len(a) > 4 else 1
        os.makedirs(outdir, exist_ok=True); sc.cycles.use_persistent_data = bool(os.environ.get('V2_PERSIST'))
        import time
        for f in range(s0, s1 + 1, step):
            p = os.path.join(outdir, f'f{f:04d}.png')
            if os.path.exists(p) and os.path.getsize(p) > 0:
                continue
            t0 = time.time(); sc.frame_set(f); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
            print('FRAME', f, round(time.time() - t0, 1), flush=True)
