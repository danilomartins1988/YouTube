"""Clara e as Patinhas - ELENCO v2 (Aditivo 04). Gera os 5 personagens v2 a partir dos bonecos v1 da cena do piloto,
SEM alterar nenhum arquivo v1 (o .blend do piloto e aberto so para leitura; o resultado e salvo em outro arquivo).

  blender -b rendering/pilot.blend -P scripts/blender/v2/chars_v2.py -- OUT.blend [clara,ayra,pandora,tifa,milo]

O que muda em relacao ao v1 (ver intellectual-property/character-bible/BIBLIA_VISUAL_V2.md):
- malha continua por grupo (remesh volumetrico das pecas v1 + volumes novos: bochechas, peito, ombros, coxas, dedos)
- rig com pele que deforma: pesos por distancia aos ossos + suavizacao; ossos novos (quadril/peito, joelhos, cauda em
  cadeia, punho, cabelo, olhos, palpebras inferiores, controle facial)
- olhos novos: globo com iris procedural, cornea de vidro (reflexos reais), palpebras superior/inferior, cilios
- boca da Clara com formas (shape keys) e controles; bochechas que sobem no sorriso
- pelo de verdade (curvas de particula, Cycles) com cor da textura fixa do canon; Pandora em 2 camadas; Toby sedoso
  com topete; Milo com listras e bigodes presos ao focinho
Nomes internos: 'tifa' = Toby (macho)."""
import bpy, sys, os, math, json
import numpy as np
from mathutils import Vector, Matrix, Euler

HERE = os.path.dirname(os.path.abspath(__file__)); BL = os.path.dirname(HERE)
for p in (HERE, BL):
    if p not in sys.path:
        sys.path.insert(0, p)
from v2lib import *  # noqa
import cp_lib
from cp_lib import fbm, vnoise, smooth, hexc, bake_pattern, ellipsoid, capsule
import cp_chars, cast5  # noqa: cast5 registers Milo/Toby configs (read only)
from cp_chars import DOGS, dog_pattern_pandora, dog_pattern_tifa, dog_pattern_ayra
from cast5 import cat_pattern_milo

ROOTP = os.path.dirname(os.path.dirname(BL))
TEXDIR = os.path.join(ROOTP, 'assets', 'characters', 'canon', 'v2', 'textures')
LOWRES = bool(os.environ.get('V2_LOW'))       # quick look-dev build (coarser voxels, smaller textures, fewer hairs)


def mix(a, b, t):
    a = np.asarray(a, float); b = np.asarray(b, float); t = np.asarray(t, float)
    if t.ndim == 1:
        t = t[:, None]
    return a * (1 - t) + b * t


# ====================================================================== patterns (fixed seeds -> canonical textures)
def ayra_v2_pattern(P, N, part):
    """Red merle v2: reddish-brown base (bible #9A4A2C) with marbled merle patches (#C98A63/#E8D2B6) that have ragged,
    domain-warped edges and red islands inside, plus the v1 white trim (blaze, chest, belly, paws, tail tip)."""
    x, y, z = P[:, 0], P[:, 1], P[:, 2]
    red = np.array(hexc('9a4a2c')); red_d = np.array(hexc('7a3a22'))
    m1 = np.array(hexc('c98a63')); m2 = np.array(hexc('e8d2b6')); white = np.array(hexc('fbf7f0'))
    warp = np.stack([fbm(P, 6.0, seed=201, oct=3), fbm(P, 6.0, seed=202, oct=3), fbm(P, 6.0, seed=203, oct=3)], 1) - 0.5
    Q = P + 0.05 * warp
    patch = fbm(Q, 8.0, seed=211, oct=4)
    m = smooth(0.585, 0.625, patch)
    if part in ('head', 'snout', 'ear'):
        m = m * 0.45
    marble = fbm(Q, 20.0, seed=227, oct=3)
    merle = mix(m1, m2, smooth(0.5, 0.8, marble) * 0.7)
    isl = smooth(0.70, 0.74, fbm(Q, 30.0, seed=223, oct=2))
    merle = mix(merle, red, isl * 0.9)
    base = mix(red, red_d, smooth(0.45, 0.8, fbm(P, 12.0, seed=231, oct=2)) * 0.5)
    col = mix(base, merle, m)
    if part == 'ear':
        col = mix(col, red_d, 0.35)
    w = np.zeros(len(P))
    if part in ('body', 'neck'):
        w = np.maximum(w, smooth(0.02, -0.04, y + 0.06) * smooth(0.30, 0.24, z) * smooth(0.09, 0.05, np.abs(x)))
        w = np.maximum(w, smooth(0.20, 0.16, z) * smooth(0.065, 0.03, np.abs(x)))
        if part == 'neck':
            w = np.maximum(w, smooth(0.0, -0.06, y + 0.20) * smooth(0.33, 0.28, z))
    if part == 'head':
        w = np.maximum(w, smooth(0.024, 0.012, np.abs(x)) * smooth(-0.235, -0.30, y))
    if part == 'snout':
        w = np.maximum(w, np.clip(smooth(0.026, 0.01, np.abs(x)) + smooth(-0.2, -0.6, N[:, 2]), 0, 1) * 0.95)
    if part == 'leg':
        w = np.maximum(w, smooth(0.10, 0.05, z))
    if part == 'paw':
        w[:] = 1.0
    if part == 'tail':
        w = np.maximum(w, smooth(0.60, 0.65, y))
    # ragged white edges (fur-like)
    w = np.clip(w + (fbm(P, 45.0, seed=241, oct=2) - 0.5) * 0.25 * (w > 0.02) * (w < 0.98), 0, 1)
    return mix(col, white, w)


PATTERN = {'ayra': ayra_v2_pattern, 'pandora': dog_pattern_pandora, 'tifa': dog_pattern_tifa, 'milo': cat_pattern_milo}

# fur grooming per character (base units, before the rig scale). sys = list of particle systems
FUR = {
    'ayra': dict(img=2048, voxel=0.0035, systems=[
        dict(name='coat', len=0.03, count=16000, children=26, normal=0.15, back=1.0, down=0.4, clump=0.3, rough=0.0012,
             radius=0.0009, rnd=0.08)],
        lenmap={'body': 1.0, 'neck': 1.2, 'ruff': 1.25, 'head': 0.4, 'snout': 0.18, 'leg': 0.45, 'paw': 0.2, 'tail': 1.5, 'jaw': 0.15, 'ear': 0.5}),
    'pandora': dict(img=1024, voxel=0.0035, systems=[
        dict(name='under', len=0.040, count=14000, children=22, normal=1.0, back=0.15, down=0.0, clump=0.15, rough=0.004,
             radius=0.0011, rnd=0.3),
        dict(name='over', len=0.064, count=7000, children=26, normal=0.85, back=0.35, down=0.05, clump=0.55, rough=0.006,
             radius=0.0010, rnd=0.35, kink=('WAVE', 0.006, 2.0))],
        lenmap={'body': 1.0, 'neck': 1.3, 'ruff': 1.35, 'head': 0.55, 'snout': 0.2, 'leg': 0.5, 'paw': 0.3, 'tail': 1.35, 'jaw': 0.2, 'ear': 0.7}),
    'tifa': dict(img=2048, voxel=0.0032, systems=[
        dict(name='silk', len=0.052, count=12000, children=24, normal=0.3, back=0.45, down=0.95, clump=0.55, rough=0.002,
             radius=0.0009, rnd=0.2),
        dict(name='topete', len=0.05, count=500, children=30, normal=0.2, back=-0.25, down=-1.0, clump=0.7, rough=0.003,
             radius=0.0010, rnd=0.25, group='topete')],
        lenmap={'body': 1.0, 'neck': 0.85, 'head': 0.45, 'snout': 0.55, 'leg': 0.55, 'paw': 0.4, 'tail': 0.6, 'jaw': 0.5, 'ear': 0.25}),
    'milo': dict(img=2048, voxel=0.003, systems=[
        dict(name='short', len=0.013, count=16000, children=18, normal=0.3, back=0.85, down=0.1, clump=0.2, rough=0.001,
             radius=0.0007, rnd=0.2)],
        lenmap={'body': 1.0, 'neck': 1.1, 'head': 0.6, 'snout': 0.35, 'leg': 0.7, 'paw': 0.4, 'tail': 1.15, 'jaw': 0.4, 'ear': 0.5}),
}


def pat_label(name, objname):
    s = objname[len(name) + 1:]
    for k in ('body', 'neck', 'ruff', 'head', 'snout', 'jaw', 'tail'):
        if s == k:
            return k
    if s.startswith('ear_'):
        return 'ear'
    if s.startswith('leg_'):
        return 'leg'
    if s.startswith('paw_'):
        return 'paw' if name in ('ayra', 'milo') else 'leg'
    if s.startswith('topete'):
        return 'head'
    return s


# ====================================================================== eyes (shared)
LID_UP = 58.0; LID_LO = 68.0   # open-lid edge elevations (deg); closing the upper lid = +(LID_UP + 92) about X
def make_eye(prefix, arm, side, c, radii, yaw, eyemat, lidmat, coll_, lash_mat=None, hl=True, hl_size=0.22):
    """Eyeball (procedural iris) + glass cornea on bone eye_S; upper lid on lid_S, lower lid on lidlo_S; optional lashes.
    All parts are unit-space meshes scaled by radii, rotated by yaw about Z."""
    c = Vector(c); R = Euler((0, 0, math.radians(yaw)))
    eb = uv_sphere(f'{prefix}_ball', coll_, 48, 24)
    eb.scale = radii; eb.rotation_euler = R; eb.location = c; eb.data.materials.append(eyemat)
    co = uv_sphere(f'{prefix}_cornea', coll_, 48, 24, keep=lambda v: v.y < 0.35,
                   bulge=lambda v: Vector((v.x, v.y * (1.0 + 0.16 * max(0.0, -v.y) ** 2), v.z)) * 1.025)
    co.scale = radii; co.rotation_euler = R; co.location = c; co.data.materials.append(no_shadow_glass('cornea'))
    # rest pose = OPEN: upper lid edge at +LID_UP deg above the eye centre, lower lid edge at -LID_LO deg
    ru = Matrix.Rotation(math.radians(-LID_UP), 3, 'X'); rl = Matrix.Rotation(math.radians(LID_LO), 3, 'X')
    lid = uv_sphere(f'{prefix}_lid', coll_, 48, 24, keep=lambda v: v.z > -0.12, bulge=lambda v: ru @ v)
    lid.scale = Vector(radii) * 1.07; lid.location = c; lid.data.materials.append(lidmat)   # lids NOT yawed: level edges
    lo = uv_sphere(f'{prefix}_lidlo', coll_, 48, 24, keep=lambda v: v.z < 0.12, bulge=lambda v: rl @ v)
    lo.scale = Vector(radii) * 1.06; lo.location = c; lo.data.materials.append(lidmat)
    for o, b in ((eb, f'eye_{side}'), (co, f'eye_{side}'), (lid, f'lid_{side}'), (lo, f'lidlo_{side}')):
        bind_rigid(o, arm, b)
    if lash_mat is not None:
        x = 1 if side == 'L' else -1; pts = []
        for k in range(9):
            ph = math.radians(-78 + 156 * k / 8)
            v = ru @ Vector((math.sin(ph) * 0.995, -math.cos(ph) * 0.995, -0.10))
            v = Vector((v.x * radii[0] * 1.09, v.y * radii[1] * 1.09, v.z * radii[2]))
            pts.append(c + v)
        # outer-corner flick (cute, stylised), outer side = +x for L
        outer = pts[-1] if (pts[-1] - c).x * x > 0 else pts[0]
        flick = outer + Vector((0.006 * x, 0.002, 0.007))
        if outer is pts[-1]:
            pts.append(flick)
        else:
            pts.insert(0, flick)
        ls = tapered_curve(f'{prefix}_lash', [tuple(p) for p in pts], 0.0016, 0.0016, lash_mat, coll_)
        # taper by vertex position: simpler -> thicker in the middle via scale is not possible; keep uniform, thin
        bind_rigid(ls, arm, f'lid_{side}')
    if hl:
        s = radii[0] * hl_size
        h = uv_sphere(f'{prefix}_spark', coll_, 16, 8)
        h.scale = (s, s * 0.5, s); h.location = c + R.to_matrix() @ Vector((radii[0] * 0.3, -radii[1] * 0.97, radii[2] * 0.36))   # under the lid radius: hidden when the eye closes
        h.data.materials.append(emissive('eye_spark', (1, 1, 1), 4.0))
        h.visible_shadow = False
        bind_rigid(h, arm, f'eye_{side}')
    return eb


# ====================================================================== DOGS / CAT
def dog_bones(name, v1arm):
    cfg = DOGS[name]; bw, bl, bh = cfg['body']; bz = cfg['body_z']
    B = {b.name: (tuple(b.head_local), tuple(b.tail_local), b.parent.name if b.parent else None) for b in v1arm.data.bones}
    bones = [('root',) + B['root'][:2] + (None,),
             ('hips', (0, bl * 0.8, bz), (0, bl * 0.15, bz), 'root'),
             ('body', (0, bl * 0.15, bz), (0, -bl * 0.55, bz), 'hips'),
             ('neck', B['neck'][0], B['neck'][1], 'body'),
             ('head', B['head'][0], B['head'][1], 'neck'),
             ('jaw', B['jaw'][0], B['jaw'][1], 'head'),
             ('tongue', B['tongue'][0], B['tongue'][1], 'jaw')]
    for s in ('L', 'R'):
        bones += [(f'ear_{s}', B[f'ear_{s}'][0], B[f'ear_{s}'][1], 'head')]
        h, t = Vector(B[f'lid_{s}'][0]), Vector(B[f'lid_{s}'][1])
        bones += [(f'eye_{s}', h, h + Vector((0, -0.03, 0)), 'head'), (f'lid_{s}', h, h + Vector((0, -0.03, 0)), 'head'),
                  (f'lidlo_{s}', h, h + Vector((0, -0.03, 0)), 'head')]
        for fb in ('F', 'B'):
            h, t = Vector(B[f'leg_{fb}{s}'][0]), Vector(B[f'leg_{fb}{s}'][1])
            k = h + (t - h) * 0.52 + Vector((0, 0.012 if fb == 'F' else -0.015, 0))
            bones += [(f'leg_{fb}{s}', h, k, 'body' if fb == 'F' else 'hips'), (f'leg_{fb}{s}_lo', k, t, f'leg_{fb}{s}')]
    pts = tail_points(name)
    for i in range(len(pts) - 1):
        bones.append((f'tail_{i}', pts[i], pts[i + 1], 'hips' if i == 0 else f'tail_{i - 1}'))
    hz = cfg['head_pos'][2]; hy = cfg['head_pos'][1]
    bones.append(('face', (0, hy, hz + 0.2), (0, hy, hz + 0.24), 'head'))
    deform = {b[0] for b in bones} - {'face', 'eye_L', 'eye_R', 'lid_L', 'lid_R', 'lidlo_L', 'lidlo_R', 'tongue', 'root', 'ear_L', 'ear_R', 'jaw'}
    return bones, deform


def tail_points(name):
    cfg = DOGS[name]; bw, bl, bh = cfg['body']; bz = cfg['body_z']
    t0 = Vector((0, bl * 0.88, bz + bh * 0.4))
    if cfg['tail'] == 'long':
        return [t0, t0 + Vector((0, 0.06, -0.02)), t0 + Vector((0, 0.13, -0.06)), t0 + Vector((0, 0.19, -0.06)), t0 + Vector((0, 0.235, -0.02))]
    if cfg['tail'] == 'plume':
        return [t0, t0 + Vector((0, 0.03, 0.06)), t0 + Vector((0, 0.0, 0.12)), t0 + Vector((0, -0.07, 0.14)), t0 + Vector((0, -0.12, 0.12))]
    return [t0, t0 + Vector((0, 0.03, 0.04)), t0 + Vector((0, 0.045, 0.085))]


def dog_candidates(name):
    ntail = len(tail_points(name)) - 1
    tails = [(f'tail_{i}', 1.0) for i in range(ntail)]

    def cand(lbl):
        if lbl in ('body',):
            return [('body', 1.0), ('hips', 1.0), ('neck', 1.5), ('leg_FL', 1.9), ('leg_FR', 1.9), ('leg_BL', 1.9), ('leg_BR', 1.9), ('tail_0', 1.7)]
        if lbl in ('neck', 'ruff'):
            return [('neck', 0.85), ('head', 1.15), ('body', 1.0)]
        if lbl in ('head', 'snout', 'cheek'):
            return [('head', 0.7), ('neck', 1.3)]
        if lbl.startswith('leg_') or lbl.startswith('paw_') or lbl.startswith('haunch_') or lbl.startswith('shoulder_'):
            s = lbl.split('_')[1]; par = 'body' if s[0] == 'F' else 'hips'
            if lbl.startswith('haunch_') or lbl.startswith('shoulder_'):
                return [(f'leg_{s}', 1.15), (par, 0.9), (f'leg_{s}_lo', 1.6)]
            return [(f'leg_{s}', 1.0), (f'leg_{s}_lo', 1.0), (par, 1.5)]
        if lbl == 'tail':
            return tails + [('hips', 1.5)]
        return [('body', 1.0)]
    return cand


def build_dog_v2(name, C):
    v1 = bpy.data.objects[name]; cfg = DOGS[name]; fur = FUR[name]
    for pb in v1.pose.bones:
        pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0); pb.scale = (1, 1, 1)
    bpy.context.view_layer.update()
    inv = v1.matrix_world.inverted(); I = Matrix.Identity(4)
    bw, bl, bh = cfg['body']; bz = cfg['body_z']; hx, hy, hz = cfg['head_pos']; hr = cfg['head_r']
    sl, sw, sh = cfg['snout']; legx = bw * 0.62; legyf = -bl * 0.62; legyb = bl * 0.6
    v1objs = [o for o in bpy.data.collections[f'CH_{name}'].all_objects] + [o for o in bpy.data.objects if o.name.startswith(f'{name}_') and o.parent == v1]
    v1objs = list({o.name: o for o in v1objs}.values())
    main, items = [], []          # geometry for the fused body; (wlabel, plabel, V) for lookup
    for o in v1objs:
        if o.type != 'MESH' or o.get('shell'):
            continue
        s = o.name[len(name) + 1:]
        if s in ('body', 'neck', 'ruff', 'head', 'snout', 'tail') or s.startswith('leg_') or s.startswith('paw_'):
            V, F = evaluated_geom(o, inv)
            if s.startswith('leg_'):  # thicker legs (puppy proportions, audit: legs too thin)
                c = V.mean(0); V = c + (V - c) * np.array([1.12, 1.12, 1.0])
            main.append((V, F)); items.append((s, pat_label(name, o.name), V))
    tmp = bpy.data.collections.new('tmp_v2'); bpy.context.scene.collection.children.link(tmp)
    extra = [('body', 'body', ellipsoid('x_chest', (0, -bl * 0.5, bz - bh * 0.02), (bw * 0.82, bl * 0.42, bh * 0.92), collection=tmp))]
    for s, x in (('L', 1), ('R', -1)):
        extra.append((f'haunch_B{s}', 'body', ellipsoid(f'x_haunch{s}', (legx * x * 0.92, legyb - 0.005, bz - bh * 0.12), (bw * 0.42, bl * 0.36, bh * 0.72), collection=tmp)))
        extra.append((f'shoulder_F{s}', 'body', ellipsoid(f'x_should{s}', (legx * x * 0.95, legyf + 0.01, bz - bh * 0.2), (bw * 0.36, bl * 0.28, bh * 0.6), collection=tmp)))
        extra.append(('cheek', 'head', ellipsoid(f'x_cheek{s}', (hr[0] * 0.5 * x, hy - hr[1] * 0.5, hz - hr[2] * 0.32), (hr[0] * 0.42, hr[1] * 0.38, hr[2] * 0.42), collection=tmp)))
    for wl, pl, o in extra:
        V, F = evaluated_geom(o, I); main.append((V, F)); items.append((wl, pl, V))
    for o in list(tmp.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(tmp)

    vox = fur['voxel'] * (1.6 if LOWRES else 1.0)
    body = remesh_union(f'{name}_v2_body', main, vox, C, smooth_iter=8, smooth_fac=0.5)
    bones, deform = dog_bones(name, v1)
    arm = build_armature(f'{name}_v2', bones, C, deform)
    idx = PartIndex([(wl, V) for wl, pl, V in items])
    P = verts_np(body); pv = idx.query(P)
    wnames = idx.names
    skin_weights(body, arm, pv, wnames, dog_candidates(name))
    # canonical texture (fixed, deterministic) baked from the pattern at every texel
    smart_uv(body)
    plabels = [pl for wl, pl, V in items]
    pat = PATTERN[name]

    def fn(Pt, Nt):
        k = idx.query(Pt); out = np.zeros((len(Pt), 3))
        for j in np.unique(k):
            sel = k == j; out[sel] = pat(Pt[sel], Nt[sel], plabels[j])
        return out
    size = fur['img'] // (4 if LOWRES else 1)
    img = bake_pattern(body, fn, size, name=f'{name}_v2_markings')
    skinm = principled(f'{name}_v2_skin', (1, 1, 1), rough=0.85, sheen=0.4)
    image_into(skinm, img)
    body.data.materials.append(skinm)

    # separate furred rigid parts: ears + jaw (keep v1 shapes, smoother)
    rigid_fur = []
    for o in v1objs:
        s = o.name[len(name) + 1:]
        if o.type == 'MESH' and (s.startswith('ear_') or s == 'jaw'):
            V, F = evaluated_geom(o, inv)
            n = mesh_from_geoms(f'{name}_v2_{s}', [(V, F)], C)
            for p in n.data.polygons:
                p.use_smooth = True
            smart_uv(n)
            lbl = pat_label(name, o.name)
            im = bake_pattern(n, lambda Pt, Nt, lbl=lbl: pat(Pt, Nt, lbl), 256 if LOWRES else 512, name=f'{name}_v2_{s}_tex')
            m = principled(f'{name}_v2_{s}_m', (1, 1, 1), rough=0.85, sheen=0.4); image_into(m, im); n.data.materials.append(m)
            n.parent = arm; n.matrix_parent_inverse = Matrix.Identity(4)
            bone = o.parent_bone
            vg = n.vertex_groups.new(name=bone); vg.add(list(range(len(n.data.vertices))), 1.0, 'REPLACE')
            md = n.modifiers.new('armature', 'ARMATURE'); md.object = arm
            arm.data.bones[bone].use_deform = True
            rigid_fur.append((n, im, 'ear' if s.startswith('ear') else 'jaw'))
    # keep accessories / nose / mouth / tongue: re-parent to the v2 rig (copies; v1 objects untouched)
    keep = []
    for o in v1objs:
        s = o.name[len(name) + 1:]
        if o.type != 'MESH' or o.get('shell'):
            continue
        if s in ('nose', 'mouthin', 'tongue', 'bandana', 'bowknot', 'collar', 'moon_tag') or s.startswith('earin_') or \
                s.startswith('dot') or s.startswith('bow_'):
            n = o.copy(); n.data = o.data.copy(); C.objects.link(n); n.name = f'{name}_v2_{s}'
            for m in list(n.modifiers):
                if m.type in ('DISPLACE', 'PARTICLE_SYSTEM'):
                    n.modifiers.remove(m)
            n.parent = None; n.matrix_world = inv @ o.matrix_world
            if s.startswith('bow'):   # Pandora's bow: sit ON the long fur, not under it
                hc = Vector((hx, hy, hz)); d = (n.matrix_world.translation - hc).normalized()
                n.matrix_world = Matrix.Translation(d * 0.03) @ n.matrix_world
                n.scale = n.scale * 1.35
            bind_rigid(n, arm, o.parent_bone if o.parent_bone in arm.data.bones else 'head')
            keep.append(n)
    # eyes
    er = hr[0] * (0.23 if name == 'pandora' else 0.27) * (0.96 if name == 'ayra' else 1.02)
    eyecol = {'ayra': ((0.62, 0.86, 0.98), (0.25, 0.55, 0.85)), 'milo': ((0.75, 0.88, 0.35), (0.25, 0.6, 0.22)),
              'pandora': ((0.22, 0.13, 0.09), (0.07, 0.04, 0.03)), 'tifa': ((0.28, 0.17, 0.1), (0.08, 0.05, 0.03))}[name]
    eyem = eye_material(f'{name}_eye', eyecol[0], eyecol[1], sclera=(0.2, 0.13, 0.1), iris_r=0.86,
                        pupil_r=0.4 if name != 'milo' else 0.36, pupil_aspect=(0.62, 1.0) if name == 'milo' else (1, 1),
                        limbal=(0.05, 0.03, 0.02))
    lidcol = tuple(pat(np.array([[0, hy - 0.05, hz + 0.03]]), np.array([[0, 0, 1.0]]), 'head')[0])
    lidm = principled(f'{name}_lid', lidcol, rough=0.8, sheen=0.4)
    eyes = []
    for s, x in (('L', 1), ('R', -1)):
        c = Vector(arm.data.bones[f'eye_{s}'].head_local)
        Pb = verts_np(body); near = np.linalg.norm(Pb[:, [0, 2]] - np.array([c.x, c.z]), axis=1) < er * 0.35
        ys = Pb[near][:, 1].min() if near.any() else c.y
        c = Vector((c.x, ys + er * 0.72, c.z))     # front of the eyeball ~0.25 r in front of the face surface
        # move the eye/lid bones to the new (sunk) centre
        bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT')
        for bn in (f'eye_{s}', f'lid_{s}', f'lidlo_{s}'):
            eb = arm.data.edit_bones[bn]; eb.head = c; eb.tail = c + Vector((0, -0.03, 0))
        bpy.ops.object.mode_set(mode='OBJECT')
        eyes.append((c, er))
        make_eye(f'{name}_v2_eye_{s}', arm, s, c, (er, er * 0.95, er * 1.05), 22 * x, eyem, lidm, C, hl_size=0.2)
    # fur
    hairmat = fur_material(f'{name}_fur', img, gain=1.05 if name != 'pandora' else 1.25)
    body.data.materials.append(hairmat)
    lenmap = fur['lenmap']
    lab = np.array([plabels[k] for k in pv]); wl = np.array([wnames[k] for k in pv])
    lv = np.array([lenmap.get(l, 1.0) for l in lab])
    if name == 'ayra':  # leg feathering behind the legs, longer on the back legs
        lv = np.where((lab == 'leg') & (np.char.startswith(wl, 'leg_B')), 0.62, lv)
    E = edges_np(body); nv = len(P)
    lv = laplace(lv, E, nv, 10, 0.5)
    dens = np.ones(nv)
    for c, r in eyes:
        d = np.linalg.norm(P - np.array(c), axis=1); dens *= smooth(r * 1.0, r * 1.45, d)
    nose = [o for o in keep if o.name.endswith('_nose')]
    if nose:
        nc = np.array(nose[0].matrix_world.translation) if False else verts_world_mean(nose[0], arm)
        d = np.linalg.norm(P - nc, axis=1); dens *= smooth(0.012, 0.03, d)
    for o in keep:  # no hair through bandanas / collars / bows
        if any(k in o.name for k in ('bandana', 'collar', 'bow')):
            A = verts_world_local(o, arm)
            from mathutils import kdtree as _kd
            kd = _kd.KDTree(len(A))
            for i, a in enumerate(A):
                kd.insert(Vector(a), i)
            kd.balance()
            md = np.array([kd.find(Vector(p))[2] for p in P])
            dens *= smooth(0.004, 0.02, md)
    dens = laplace(dens, E, nv, 4, 0.5)
    set_vgroup(body, 'fur_len', np.clip(lv / max(lv.max(), 1e-6), 0, 1))
    set_vgroup(body, 'fur_dens', dens)
    lmax = float(lv.max())
    if name == 'tifa':
        top = smooth(0.035, 0.015, np.abs(P[:, 0])) * smooth(hz + hr[2] * 0.45, hz + hr[2] * 0.75, P[:, 2]) * smooth(hy + 0.05, hy + 0.0, P[:, 1]) * smooth(hy - 0.08, hy - 0.04, P[:, 1])
        set_vgroup(body, 'topete', laplace(top, E, nv, 3, 0.5))
    for sysd in fur['systems']:
        add_fur(body, sysd, lmax, LOWRES, group=sysd.get('group'))
    for n, im, kind in rigid_fur:
        hm = fur_material(f'{n.name}_fur', im, gain=1.05 if name != 'pandora' else 1.25)
        n.data.materials.append(hm)
        sd = dict(fur['systems'][0]); sd['len'] = sd['len'] * lenmap.get(kind, 0.5); sd['count'] = 900 if kind == 'ear' else 600
        sd['name'] = 'coat'; sd['children'] = 14
        if kind == 'jaw':
            sd['down'] = 0.2; sd['back'] = 0.4
        add_fur(n, sd, 1.0, LOWRES)
    # Milo: whiskers rooted on the muzzle surface (v1 ones floated)
    if name == 'milo':
        whiskers(arm, body, cfg, C)
    for o in [body] + [n for n, _, _ in rigid_fur]:
        ss = o.modifiers.new('subd', 'SUBSURF'); ss.levels = 0; ss.render_levels = 1
    arm.scale = v1.scale.copy(); arm['canon'] = f'{name}_v2'
    # particle 'object align' velocity ignores the emitter's scale -> rescale it so strands keep their calibrated length
    sc_ = v1.scale[0]
    for o in [body] + [n for n, _, _ in rigid_fur]:
        for ps in o.particle_systems:
            ps.settings.object_align_factor = tuple(v * sc_ for v in ps.settings.object_align_factor)
    for o in [body] + [n for n, _, _ in rigid_fur]:
        for md in [m for m in o.modifiers if m.type == 'PARTICLE_SYSTEM']:
            print('FURCHK', o.name, md.name, round(strand_p95(o, md.name) or 0, 4), flush=True)
    hide_v1(name)
    return arm


def verts_world_local(o, arm):
    bpy.context.view_layer.update()
    M = arm.matrix_world.inverted() @ o.matrix_world
    return np.array([tuple(M @ v.co) for v in o.data.vertices])


def verts_world_mean(o, arm):
    return verts_world_local(o, arm).mean(0)


def add_fur(o, d, lmax, low=False, group=None):
    ps_mod = o.modifiers.new(d['name'], 'PARTICLE_SYSTEM'); ps = ps_mod.particle_system
    st = ps.settings; st.name = f"{o.name}_{d['name']}"
    st.type = 'HAIR'; st.use_advanced_hair = True; st.emit_from = 'FACE'; st.use_emit_random = True; st.use_even_distribution = True
    st.count = int(d['count'] * (0.5 if low else 1.0))
    L = d['len'] * lmax
    st.normal_factor = d['normal'] * L; st.factor_random = d['rnd'] * L * 0.5; st.tangent_factor = 0.0
    st.object_align_factor = (0.0, d['back'] * L, -d['down'] * L)
    st.hair_length = L          # must come LAST: with advanced hair the velocities define the length; this rescales them
    st.child_type = 'INTERPOLATED'; st.child_percent = 2; st.rendered_child_count = int(d['children'] * (0.5 if low else 1.0))
    st.clump_factor = d['clump']; st.clump_shape = 0.1
    st.roughness_1 = d['rough']; st.roughness_1_size = 1.0; st.roughness_endpoint = d['rough'] * 0.7; st.roughness_end_shape = 1.0
    st.roughness_2 = d['rough'] * 0.8; st.roughness_2_size = 1.0; st.roughness_2_threshold = 0.6
    if d.get('kink'):
        st.kink = d['kink'][0]; st.kink_amplitude = d['kink'][1]; st.kink_frequency = d['kink'][2]
    st.child_length = 1.0; st.child_length_threshold = 0.2
    st.root_radius = 1.0; st.tip_radius = 0.05; st.radius_scale = d['radius']; st.use_close_tip = True
    st.hair_step = 5; st.display_step = 2; st.render_step = 4
    st.material = len(o.data.materials)
    if group:
        ps.vertex_group_density = group
    else:
        if 'fur_dens' in o.vertex_groups:
            ps.vertex_group_density = 'fur_dens'
        if 'fur_len' in o.vertex_groups:
            ps.vertex_group_length = 'fur_len'
    # keep the particle system right after the armature (hair rides the deformed, NOT subdivided, mesh)
    while o.modifiers.find(ps_mod.name) > 1:
        bpy.context.view_layer.objects.active = o
        o.modifiers.move(o.modifiers.find(ps_mod.name), o.modifiers.find(ps_mod.name) - 1)
    # calibrate: with 'advanced' hair the emission velocities (object align) make the real strands much longer than
    # hair_length says, so measure the evaluated strands (object space, 95th percentile) and rescale until = L
    for it in range(8):
        p95 = strand_p95(o, ps_mod.name)
        print('FURCAL', o.name, ps_mod.name, it, round(L, 4), round(p95 or 0, 4), flush=True)
        if not p95:
            break
        st.normal_factor *= L / p95; st.factor_random *= L / p95
        st.object_align_factor = tuple(v * L / p95 for v in st.object_align_factor)
        if abs(p95 / L - 1) < 0.05:
            break
    return ps


def strand_p95(o, modname):
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get(); ev = o.evaluated_get(dg)
    md = ev.modifiers[modname]; ps = md.particle_system
    Ls = []
    for p in list(ps.particles)[:800]:
        k = p.hair_keys
        if len(k) > 1:
            Ls.append((k[-1].co_object(ev, md, p) - k[0].co_object(ev, md, p)).length)
    if not Ls:
        return None
    Ls.sort(); return Ls[int(len(Ls) * 0.95)]


def whiskers(arm, body, cfg, C):
    hx, hy, hz = cfg['head_pos']; hr = cfg['head_r']; sl, sw, sh = cfg['snout']
    P = verts_np(body)
    sn0 = np.array((0, hy - hr[1] * 0.55, hz - hr[2] * 0.3)); sn1 = sn0 + np.array((0, -sl, -0.01))
    pad = (sn0 + sn1) / 2 + np.array((0, -0.006, 0.004))
    wm = principled('whisker_v2', (0.98, 0.97, 0.94), rough=0.3)
    for x in (1, -1):
        tgt = pad + np.array((sw * 0.95 * x, 0, 0))
        root = P[np.argmin(np.linalg.norm(P - tgt, axis=1))]
        for k, dz in enumerate((-0.006, 0.0, 0.006)):
            r0 = Vector(root) + Vector((-0.002 * x, 0.002, dz))
            pts = [r0, r0 + Vector((0.03 * x, -0.004, 0.004 + dz * 0.6)), r0 + Vector((0.06 * x, 0.002, 0.002 + dz * 1.3)),
                   r0 + Vector((0.085 * x, 0.012, -0.006 + dz * 1.8))]
            w = tapered_curve(f'milo_v2_whisker_{x}_{k}', [tuple(p) for p in pts], 0.0011, 0.0003, wm, C, res=8)
            w.parent = arm; w.matrix_parent_inverse = Matrix.Identity(4)
            bind_rigid(w, arm, 'head')


def hide_v1(name):
    c = bpy.data.collections.get(f'CH_{name}')
    if c:
        c.hide_render = True; c.hide_viewport = True
    for o in bpy.data.objects:
        if o.name.startswith(f'{name}_') and o.parent == bpy.data.objects.get(name) and not o.users_collection[0].name.startswith('CH2'):
            o.hide_render = True; o.hide_viewport = True


# ====================================================================== CLARA
CLARA_GROUPS = {
    'skin': ['head', 'neck', 'nose', 'uarm_L', 'uarm_R', 'farm_L', 'farm_R', 'hand_L', 'hand_R', 'thumb_L', 'thumb_R'],
    'overall': ['hips', 'thigh_L', 'thigh_R', 'shin_L', 'shin_R', 'cuff_L', 'cuff_R', 'bib', 'strap_1', 'strap_-1'],
    'shirt': ['torso', 'sleeve_L', 'sleeve_R'],
    'hair': ['hair_cap', 'hair_back', 'fringe', 'fringe2'],
}
CLARA_KEEP = ['ankle_L', 'ankle_R', 'shoe_L', 'shoe_R', 'sole_L', 'sole_R', 'stripe_L', 'stripe_R', 'lace_L', 'lace_R',
              'pocket', 'button_1', 'button_-1', 'clip_center'] + [f'clip_petal{k}' for k in range(5)]
CLARA_VOX = {'skin': 0.002, 'overall': 0.003, 'shirt': 0.003, 'hair': 0.003}


def clara_candidates(lbl):
    s = lbl[-1] if lbl[-2:] in ('_L', '_R') else None
    if lbl in ('head', 'nose', 'cheek_x'):
        return [('head', 0.8), ('chest', 1.6)]
    if lbl == 'neck':
        return [('head', 1.0), ('chest', 0.9)]
    if lbl.startswith('uarm'):
        return [(f'upperarm_{s}', 1.0), (f'forearm_{s}', 1.3), ('chest', 1.6)]
    if lbl.startswith('farm'):
        return [(f'forearm_{s}', 1.0), (f'upperarm_{s}', 1.3), (f'hand_{s}', 1.5)]
    if lbl.startswith('hand') or lbl.startswith('thumb') or lbl.startswith('finger'):
        return [(f'hand_{s}', 1.0), (f'forearm_{s}', 1.6)]
    if lbl == 'torso':
        return [('chest', 1.0), ('hips', 1.25), ('upperarm_L', 1.8), ('upperarm_R', 1.8)]
    if lbl.startswith('sleeve'):
        return [(f'upperarm_{s}', 1.0), ('chest', 1.15)]
    if lbl == 'hips':
        return [('hips', 1.0), ('thigh_L', 1.5), ('thigh_R', 1.5), ('chest', 1.7)]
    if lbl.startswith('thigh'):
        return [(f'thigh_{s}', 1.0), ('hips', 1.3), (f'shin_{s}', 1.3)]
    if lbl.startswith('shin') or lbl.startswith('cuff'):
        return [(f'shin_{s}', 1.0), (f'thigh_{s}', 1.3)]
    if lbl in ('bib', 'strap_1', 'strap_-1'):
        return [('chest', 1.0), ('hips', 1.3)]
    return [('head', 1.0)]


def clara_bones(v1):
    B = {b.name: (tuple(b.head_local), tuple(b.tail_local), b.parent.name if b.parent else None) for b in v1.data.bones}
    bones = []
    for n in ('root', 'hips', 'chest', 'head', 'brow_L', 'brow_R', 'upperarm_L', 'forearm_L', 'upperarm_R', 'forearm_R',
              'thigh_L', 'shin_L', 'foot_L', 'thigh_R', 'shin_R', 'foot_R'):
        bones.append((n,) + B[n])
    for s, x in (('L', 1), ('R', -1)):
        bones.append((f'hand_{s}', (0.18 * x, 0, 0.41), (0.186 * x, -0.004, 0.35), f'forearm_{s}'))
        c = Vector(B[f'lid_{s}'][0])
        for n in ('eye', 'lid', 'lidlo'):
            bones.append((f'{n}_{s}', c, c + Vector((0, -0.04, 0)), 'head'))
    bones.append(('hair_back', (0, 0.06, 0.84), (0, 0.1, 0.70), 'head'))
    bones.append(('face', (0, -0.05, 1.05), (0, -0.05, 1.09), 'head'))
    deform = {'hips', 'chest', 'head', 'upperarm_L', 'forearm_L', 'upperarm_R', 'forearm_R', 'thigh_L', 'shin_L', 'foot_L',
              'thigh_R', 'shin_R', 'foot_R', 'hand_L', 'hand_R', 'hair_back'}
    return bones, deform


MOUTH_SHAPES = {   # width factor, upper(u), lower(u) relative to the mouth line z0 (metres); u in [-1, 1]
    'Basis': (1.0, lambda u: -0.0065 * (1 - u * u) + 0.0012, lambda u: -0.0065 * (1 - u * u) - 0.0012),
    'smile': (1.18, lambda u: -0.011 * (1 - u * u) + 0.0018, lambda u: -0.011 * (1 - u * u) - 0.0018),
    'open': (0.92, lambda u: 0.004 - 0.005 * (1 - u * u), lambda u: 0.004 - 0.005 * (1 - u * u) - 0.026 * (1 - u * u) ** 0.75),
    'O': (0.6, lambda u: 0.013 * (1 - u * u) ** 0.5, lambda u: -0.02 * (1 - u * u) ** 0.5),
    'laugh': (1.2, lambda u: 0.006 * u * u - 0.001, lambda u: 0.006 * u * u - 0.001 - 0.032 * (1 - u * u) ** 0.7),
    'press': (0.58, lambda u: 0.0012 + 0.001 * u * u, lambda u: -0.0012 + 0.001 * u * u),
    'aww': (0.72, lambda u: -0.004 * (1 - u * u), lambda u: -0.004 * (1 - u * u) - 0.013 * (1 - u * u) ** 0.8),
    'yawn': (0.6, lambda u: 0.014 * (1 - u * u) ** 0.5, lambda u: -0.034 * (1 - u * u) ** 0.5),
}
MOUTH_W = 0.033; MOUTH_Z = 0.766; NU, NV = 28, 10


def build_mouth(arm, skin, C):
    """Mouth = a grid patch (upper lip row -> lower lip row) with one shape key per mouth shape, projected onto the
    face by a shrinkwrap. Teeth/tongue rows are collapsed into the lip line when the mouth is closed."""
    import bmesh
    bm = bmesh.new(); grid = {}
    vrows = np.linspace(0, 1, NV + 1)

    def remap(v, closed):     # teeth rows (v<0.22) and tongue rows (v>0.8) collapse onto the lip edges when closed
        return v

    for j, v in enumerate(vrows):
        for i in range(NU + 1):
            grid[(i, j)] = bm.verts.new((0, 0, 0))
    for j in range(NV):
        for i in range(NU):
            bm.faces.new((grid[(i, j)], grid[(i + 1, j)], grid[(i + 1, j + 1)], grid[(i, j + 1)]))
    me = bpy.data.meshes.new('clara_v2_mouth'); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('clara_v2_mouth', me); C.objects.link(o)

    def coords(shape):
        wf, up, lo = MOUTH_SHAPES[shape]; out = []
        closed = shape in ('Basis', 'smile', 'press')
        for j, v in enumerate(vrows):
            for i in range(NU + 1):
                u = -1 + 2 * i / NU
                a, b = up(u), lo(u)
                if closed:          # rows: 0..0.25 -> upper edge, 0.25..0.75 -> span, 0.75..1 -> lower edge
                    vv = min(1.0, max(0.0, (v - 0.25) / 0.5))
                else:
                    vv = v
                z = a + (b - a) * vv
                out.append((u * MOUTH_W * wf, -0.2, MOUTH_Z + z))
        return out
    # vertex order of bm.verts follows creation order: j-major then i
    base = coords('Basis')
    for k, v in enumerate(me.vertices):
        v.co = base[k]
    o.shape_key_add(name='Basis')
    for sname in MOUTH_SHAPES:
        if sname == 'Basis':
            continue
        sk = o.shape_key_add(name=sname, from_mix=False)
        for k, c in enumerate(coords(sname)):
            sk.data[k].co = c
    # colours: teeth (top rows), dark interior, tongue (bottom rows); lip rim slightly redder
    ca = me.color_attributes.new('mouth_col', 'FLOAT_COLOR', 'POINT')
    for k in range(len(me.vertices)):
        j = k // (NU + 1); v = vrows[j]; i = k % (NU + 1); u = -1 + 2 * i / NU
        if v < 0.2:
            c = (0.95, 0.93, 0.9)
        elif v > 0.78:
            c = (0.86, 0.36, 0.40)
        else:
            c = (0.30, 0.05, 0.07)
        if abs(u) > 0.92:
            c = (0.42, 0.10, 0.11)
        ca.data[k].color = (*[x ** 2.2 for x in c], 1.0)
    m = principled('clara_v2_mouth_m', (1, 1, 1), rough=0.45, spec=0.3)
    attr_into(m, 'mouth_col'); me.materials.append(m)
    for p in me.polygons:
        p.use_smooth = True
    sw = o.modifiers.new('onface', 'SHRINKWRAP'); sw.target = skin; sw.wrap_method = 'PROJECT'
    sw.use_project_y = True; sw.use_negative_direction = True; sw.use_positive_direction = True; sw.offset = 0.0007
    o.parent = arm; o.matrix_parent_inverse = Matrix.Identity(4)
    bind_rigid(o, arm, 'head')
    o.visible_shadow = False
    # drivers: face bone custom properties -> shape keys
    f = arm.pose.bones['face']
    for sname in MOUTH_SHAPES:
        if sname == 'Basis':
            continue
        f[sname] = 0.0
        kb = me.shape_keys.key_blocks[sname]; kb.slider_min = -0.5; kb.slider_max = 1.5
        drv = kb.driver_add('value').driver; drv.type = 'AVERAGE'
        var = drv.variables.new(); var.name = 'v'; var.type = 'SINGLE_PROP'
        var.targets[0].id = arm; var.targets[0].data_path = f'pose.bones["face"]["{sname}"]'
    return o


def skin_shape_keys(skin, arm):
    """Cheeks rise/round in the smile and laugh; chin drops a little for wide-open mouths."""
    P = verts_np(skin)
    skin.shape_key_add(name='Basis')
    sk = skin.shape_key_add(name='cheeks', from_mix=False)
    for x in (1, -1):
        c = np.array((0.085 * x, -0.105, 0.778)); d = np.linalg.norm(P - c, axis=1)
        w = np.exp(-(d / 0.022) ** 2)
        for i in np.nonzero(w > 0.01)[0]:
            sk.data[int(i)].co = Vector(sk.data[int(i)].co) + Vector((0.0, -0.004 * w[i], 0.006 * w[i]))
    ch = skin.shape_key_add(name='chin', from_mix=False)
    c = np.array((0, -0.12, 0.72)); d = np.linalg.norm((P - c) * np.array([0.8, 1, 1.4]), axis=1)
    w = np.exp(-(d / 0.035) ** 2) * (P[:, 2] < 0.765)
    for i in np.nonzero(w > 0.01)[0]:
        ch.data[int(i)].co = Vector(ch.data[int(i)].co) + Vector((0.0, 0.0, -0.008 * w[i]))
    f = arm.pose.bones['face']
    for kname, expr in (('cheeks', 'max(min(1.0, smile + laugh + 0.5*aww), 0.0)'), ('chin', 'min(1.0, 0.6*open + laugh + yawn)')):
        f.get(kname) is None
        kb = skin.data.shape_keys.key_blocks[kname]
        drv = kb.driver_add('value').driver; drv.type = 'SCRIPTED'; drv.expression = expr
        for vn in ('smile', 'laugh', 'aww', 'open', 'yawn'):
            var = drv.variables.new(); var.name = vn; var.type = 'SINGLE_PROP'
            var.targets[0].id = arm; var.targets[0].data_path = f'pose.bones["face"]["{vn}"]'


def build_clara_v2(C):
    v1 = bpy.data.objects['clara']
    for pb in v1.pose.bones:
        pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0); pb.scale = (1, 1, 1)
    bpy.context.view_layer.update()
    inv = v1.matrix_world.inverted(); I = Matrix.Identity(4)
    get = lambda s: bpy.data.objects[f'clara_{s}']
    bones, deform = clara_bones(v1)
    arm = build_armature('clara_v2', bones, C, deform)
    tmp = bpy.data.collections.new('tmp_v2c'); bpy.context.scene.collection.children.link(tmp)
    groups = {}
    for g, parts in CLARA_GROUPS.items():
        geoms, items = [], []
        for s in parts:
            V, F = evaluated_geom(get(s), inv); geoms.append((V, F)); items.append((s, V))
        if g == 'skin':   # chubby cheeks + little fingers
            for x in (1, -1):
                o = ellipsoid(f'x_cheek{x}', (0.08 * x, -0.08, 0.772), (0.045, 0.02, 0.034), collection=tmp)
                V, F = evaluated_geom(o, I); geoms.append((V, F)); items.append(('cheek_x', V))
                s = 'L' if x == 1 else 'R'
                for k, yk in enumerate(() if True else (-0.018, -0.006, 0.006, 0.018)):   # finger nubs read badly: mitten hands kept
                    ln = 0.026 - 0.004 * abs(k - 1.5)
                    o = capsule(f'x_f{s}{k}', (0.185 * x, yk, 0.374), (0.188 * x, yk * 1.1, 0.374 - ln), 0.0052, 0.0047, collection=tmp)
                    V, F = evaluated_geom(o, I); geoms.append((V, F)); items.append((f'finger_{s}', V))
        vox = CLARA_VOX[g] * (1.5 if LOWRES else 1.0)
        o = remesh_union(f'clara_v2_{g}', geoms, vox, C, smooth_iter=6 if g != 'hair' else 4, smooth_fac=0.5)
        idx = PartIndex(items); pv = idx.query(verts_np(o))
        skin_weights(o, arm, pv, idx.names, clara_candidates)
        groups[g] = (o, idx, pv)
    for o in list(tmp.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(tmp)
    # hair: back strands get the hair_back bone (secondary motion)
    hair = groups['hair'][0]; P = verts_np(hair)
    k = smooth(0.80, 0.70, P[:, 2]) * smooth(-0.07, -0.02, P[:, 1])
    vg_h = hair.vertex_groups.get('head'); vg_b = hair.vertex_groups.new(name='hair_back')
    for i in range(len(P)):
        if k[i] > 0.01:
            vg_b.add([i], float(k[i]), 'REPLACE'); vg_h.add([i], float(1 - k[i]), 'REPLACE')
    # materials
    skin, _, _ = groups['skin']; P = verts_np(skin)
    base = np.array(hexc('f3c4a6')); blush = np.array(hexc('f0928e'))
    col = np.tile(base, (len(P), 1)).astype(float)
    for x in (1, -1):
        d = np.linalg.norm((P - np.array((0.092 * x, -0.11, 0.776))) * np.array([1, 1.4, 1.2]), axis=1)
        col = mix(col, blush, 0.75 * np.exp(-(d / 0.022) ** 2))
    d = np.linalg.norm(P - np.array((0, -0.155, 0.79)), axis=1); col = mix(col, np.array(hexc('f2b8a6')), 0.35 * np.exp(-(d / 0.012) ** 2))
    ca = skin.data.color_attributes.new('skin_col', 'FLOAT_COLOR', 'POINT')
    for i, c in enumerate(col):
        ca.data[i].color = (*[float(v) ** 2.2 for v in c], 1.0)
    sm = principled('clara_v2_skin', (1, 1, 1), rough=0.48, sss=0.25, sss_radius=(1.0, 0.45, 0.3), sss_scale=0.006, spec=0.4)
    attr_into(sm, 'skin_col'); skin.data.materials.append(sm)
    ov = principled('clara_v2_overall', hexc('ffc81a'), rough=0.72, sheen=0.35); fabric_bump(ov, 1400, 0.3)
    groups['overall'][0].data.materials.append(ov)
    sh = principled('clara_v2_shirt', (0.97, 0.97, 0.95), rough=0.7, sheen=0.5, sss=0.05); fabric_bump(sh, 1800, 0.2)
    groups['shirt'][0].data.materials.append(sh)
    hm = principled('clara_v2_hair', hexc('5c331a'), rough=0.38, sheen=0.5, coat=0.25)
    hair_strands(hm); hair.data.materials.append(hm)
    # keep parts (shoes, pocket, buttons, flower clip) -> copies bound to the v2 rig
    for s in CLARA_KEEP:
        o = get(s); n = o.copy(); n.data = o.data.copy(); C.objects.link(n); n.name = f'clara_v2_{s}'
        n.parent = None; n.matrix_world = inv @ o.matrix_world
        bind_rigid(n, arm, o.parent_bone)
    for s in ('brow_L', 'brow_R'):
        o = get(s); n = curve_to_mesh(o.copy()) if False else None
        cu = o.copy(); cu.data = o.data.copy(); C.objects.link(cu); cu.name = f'clara_v2_{s}'
        cu.parent = None; cu.matrix_world = inv @ o.matrix_world
        n = curve_to_mesh(cu); bind_rigid(n, arm, s)
    # eyes
    eyem = eye_material('clara_eye', (0.62, 0.40, 0.2), (0.30, 0.16, 0.07), iris_r=0.6, pupil_r=0.27)
    lidm = principled('clara_v2_lid', hexc('f0bea0'), rough=0.5, sss=0.25, sss_scale=0.006)
    lash = principled('clara_v2_lash', (0.12, 0.06, 0.04), rough=0.5)
    for s, x in (('L', 1), ('R', -1)):
        c = Vector((0.058 * x, -0.112, 0.83))
        bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT')
        for bn in (f'eye_{s}', f'lid_{s}', f'lidlo_{s}'):
            eb = arm.data.edit_bones[bn]; eb.head = c; eb.tail = c + Vector((0, -0.04, 0))
        bpy.ops.object.mode_set(mode='OBJECT')
        make_eye(f'clara_v2_eye_{s}', arm, s, c, (0.034, 0.03, 0.04), 14 * x, eyem, lidm, C, lash_mat=lash, hl_size=0.18)
    mouth = build_mouth(arm, skin, C)
    skin_shape_keys(skin, arm)
    for g in ('skin', 'overall', 'shirt', 'hair'):
        ss = groups[g][0].modifiers.new('subd', 'SUBSURF'); ss.levels = 0; ss.render_levels = 1
    arm['canon'] = 'clara_v2'
    hide_v1('clara')
    return arm


def hair_strands(m):
    """Stylised strand grooves running from the crown down (longitude bands) -> bump."""
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); sx = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sx.inputs[0])
    sub = nt.nodes.new('ShaderNodeVectorMath'); sub.operation = 'SUBTRACT'; sub.inputs[1].default_value = (0, 0.0, 0.83)
    nt.links.new(tc.outputs['Object'], sub.inputs[0])
    sx2 = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(sub.outputs[0], sx2.inputs[0])
    at = nt.nodes.new('ShaderNodeMath'); at.operation = 'ARCTAN2'
    nt.links.new(sx2.outputs['X'], at.inputs[0]); nt.links.new(sx2.outputs['Y'], at.inputs[1])
    cmb = nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(at.outputs[0], cmb.inputs['X'])
    zz = nt.nodes.new('ShaderNodeMath'); zz.operation = 'MULTIPLY'; zz.inputs[1].default_value = 0.08
    nt.links.new(sx2.outputs['Z'], zz.inputs[0]); nt.links.new(zz.outputs[0], cmb.inputs['Y'])
    no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1.0; no.inputs['Detail'].default_value = 6
    mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (28.0, 28.0, 1.0)
    nt.links.new(cmb.outputs[0], mp.inputs['Vector']); nt.links.new(mp.outputs[0], no.inputs['Vector'])
    bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = 0.35; bu.inputs['Distance'].default_value = 0.001
    nt.links.new(no.outputs['Fac'], bu.inputs['Height']); nt.links.new(bu.outputs['Normal'], b.inputs['Normal'])
    # subtle colour variation along strands
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = _lin(hexc('4a2814')); cr.color_ramp.elements[1].color = _lin(hexc('734528'))
    nt.links.new(no.outputs['Fac'], cr.inputs['Fac']); nt.links.new(cr.outputs['Color'], b.inputs['Base Color'])


from v2lib import _lin  # noqa: E402


def build_all(names, out):
    C = bpy.data.collections.new('CH2_cast'); bpy.context.scene.collection.children.link(C)
    arms = {}
    for n in names:
        sub = bpy.data.collections.new(f'CH2_{n}'); C.children.link(sub)
        arms[n] = build_clara_v2(sub) if n == 'clara' else build_dog_v2(n, sub)
        print('BUILT', n, flush=True)
    # pack textures + save canonical PNGs
    tdir = TEXDIR if not LOWRES else os.path.join(os.path.dirname(out), 'tex_low')
    os.makedirs(tdir, exist_ok=True)
    for im in bpy.data.images:
        if '_v2_' in im.name:
            p = os.path.join(tdir, im.name + '.png')
            w, h = im.size; px = np.empty(w * h * 4, dtype=np.float32); im.pixels.foreach_get(px)
            tmpi = bpy.data.images.new(im.name + '_w', w, h); tmpi.pixels.foreach_set(px)
            tmpi.filepath_raw = p; tmpi.file_format = 'PNG'; tmpi.save(); bpy.data.images.remove(tmpi)
            if im.packed_file is not None:
                im.unpack(method='REMOVE')
            im.source = 'FILE'; im.filepath = p; im.reload(); im.pack()
            print('TEX', im.name, im.size[:], im.packed_file is not None, flush=True)
    bpy.ops.wm.save_as_mainfile(filepath=out, compress=True, copy=False)
    print('SAVED', out, flush=True)
    return arms


if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    out = a[0] if a else '/tmp/cast_v2.blend'
    names = a[1].split(',') if len(a) > 1 else ['clara', 'ayra', 'pandora', 'tifa', 'milo']
    build_all(names, out)
