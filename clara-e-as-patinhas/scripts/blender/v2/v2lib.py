"""Clara e as Patinhas - elenco v2: shared helpers (Blender 4.0.2, bpy + numpy, sem dependencias externas).

Ideia do v2: os bonecos v1 (pecas rigidas de primitivas) viram *blockout de escultura*. Cada grupo de pecas e unido por
remesh volumetrico (voxel) e suavizado -> malha continua e organica, com pesos de deformacao calculados pela distancia
aos ossos e suavizados na topologia (joelho/cotovelo/pescoco dobram a pele em vez de girar pecas). Pelo = curvas de
particula (Cycles), cor por textura UV fixa (marcacoes canonicas em PNG)."""
import bpy, bmesh, math
import numpy as np
from mathutils import Vector, Matrix, Euler, kdtree


# ------------------------------------------------------------------ mesh utilities
def evaluated_geom(o, space_inv, skip_mod_types=('DISPLACE', 'PARTICLE_SYSTEM')):
    """Vertices (in the space given by the inverse matrix) and faces of an object's evaluated mesh, with some modifiers off."""
    for m in o.modifiers:
        if m.type in skip_mod_types:
            m.show_viewport = False; m.show_render = False
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    ev = o.evaluated_get(dg)
    me = ev.to_mesh()
    M = space_inv @ ev.matrix_world
    V = np.array([tuple(M @ v.co) for v in me.vertices]) if len(me.vertices) else np.zeros((0, 3))
    F = [tuple(p.vertices) for p in me.polygons]
    ev.to_mesh_clear()
    return V, F


def mesh_from_geoms(name, geoms, collection):
    bm = bmesh.new()
    for V, F in geoms:
        vs = [bm.verts.new(tuple(v)) for v in V]
        for f in F:
            try:
                bm.faces.new([vs[i] for i in f])
            except ValueError:
                pass
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); collection.objects.link(o)
    return o


def apply_modifiers(o):
    """Bake the modifier stack into the mesh data (context free)."""
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    old = o.data; o.modifiers.clear(); o.data = me
    if old.users == 0:
        bpy.data.meshes.remove(old)


def remesh_union(name, geoms, voxel, collection, smooth_iter=6, smooth_fac=0.5):
    o = mesh_from_geoms(name, geoms, collection)
    md = o.modifiers.new('remesh', 'REMESH'); md.mode = 'VOXEL'; md.voxel_size = voxel; md.adaptivity = 0.0
    md.use_smooth_shade = True
    apply_modifiers(o)
    if smooth_iter:
        sm = o.modifiers.new('smooth', 'SMOOTH'); sm.factor = smooth_fac; sm.iterations = smooth_iter
        apply_modifiers(o)
    for p in o.data.polygons:
        p.use_smooth = True
    return o


def verts_np(o):
    a = np.zeros(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', a); return a.reshape(-1, 3)


def normals_np(o):
    a = np.zeros(len(o.data.vertices) * 3); o.data.vertices.foreach_get('normal', a); return a.reshape(-1, 3)


def edges_np(o):
    a = np.zeros(len(o.data.edges) * 2, dtype=np.int64); o.data.edges.foreach_get('vertices', a); return a.reshape(-1, 2)


def laplace(values, E, n, iters, keep=0.5):
    """Smooth per-vertex values (N or NxK) over mesh edges."""
    v = values.astype(float).copy()
    cnt = np.zeros(n); np.add.at(cnt, E[:, 0], 1); np.add.at(cnt, E[:, 1], 1); cnt = np.maximum(cnt, 1)
    for _ in range(iters):
        acc = np.zeros_like(v)
        np.add.at(acc, E[:, 0], v[E[:, 1]]); np.add.at(acc, E[:, 1], v[E[:, 0]])
        acc = acc / (cnt[:, None] if v.ndim == 2 else cnt)
        v = keep * v + (1 - keep) * acc
    return v


class PartIndex:
    """Nearest-blockout-part lookup (KD tree over the v1 parts' evaluated vertices)."""
    def __init__(self, items):  # items: list of (label, V)
        tot = sum(len(V) for _, V in items)
        self.kd = kdtree.KDTree(tot); self.labels = []
        i = 0
        for k, (lab, V) in enumerate(items):
            for v in V:
                self.kd.insert(Vector(v), i); self.labels.append(k); i += 1
        self.kd.balance(); self.names = [lab for lab, _ in items]

    def query(self, P):
        out = np.empty(len(P), dtype=np.int64)
        for i, p in enumerate(P):
            out[i] = self.labels[self.kd.find(Vector(p))[1]]
        return out


def seg_dist(P, a, b):
    a = np.asarray(a); b = np.asarray(b); ab = b - a
    t = np.clip(((P - a) @ ab) / max(float(ab @ ab), 1e-12), 0, 1)
    return np.linalg.norm(P - (a + t[:, None] * ab), axis=1)


def skin_weights(o, arm, part_of_vertex, part_names, candidates, bias=None, power=4.0, smooth_iters=12, eps=0.004):
    """Deformation weights: for every vertex, the bones allowed by its nearest blockout part (candidates[part]) are
    weighted by inverse distance to the bone segment (primary bone favoured), then smoothed on the mesh."""
    P = verts_np(o); n = len(P)
    bones = sorted({b for p in part_names for b, _ in candidates(p)})
    bidx = {b: i for i, b in enumerate(bones)}
    W = np.zeros((n, len(bones)))
    seg = {b.name: (np.array(b.head_local), np.array(b.tail_local)) for b in arm.data.bones}
    for k, pname in enumerate(part_names):
        sel = np.nonzero(part_of_vertex == k)[0]
        if not len(sel):
            continue
        cands = candidates(pname)
        for b, fac in cands:
            d = seg_dist(P[sel], *seg[b]) * fac * ((bias or {}).get(b, 1.0))
            W[sel, bidx[b]] = 1.0 / (d + eps) ** power
    W = W / np.maximum(W.sum(1, keepdims=True), 1e-12)
    W = laplace(W, edges_np(o), n, smooth_iters, keep=0.5)
    W[W < 0.02] = 0.0
    W = W / np.maximum(W.sum(1, keepdims=True), 1e-12)
    for b, j in bidx.items():
        nz = np.nonzero(W[:, j])[0]
        if not len(nz):
            continue
        vg = o.vertex_groups.get(b) or o.vertex_groups.new(name=b)
        for i in nz:
            vg.add([int(i)], float(W[i, j]), 'REPLACE')
    md = o.modifiers.new('armature', 'ARMATURE'); md.object = arm
    o.parent = arm; o.matrix_parent_inverse = Matrix.Identity(4)
    return W, bones


def set_vgroup(o, name, values):
    vg = o.vertex_groups.get(name) or o.vertex_groups.new(name=name)
    for i, w in enumerate(values):
        if w > 1e-4:
            vg.add([i], float(min(1.0, w)), 'REPLACE')
    return vg


def smart_uv(o, margin=0.004):
    for x in bpy.context.selected_objects:
        x.select_set(False)
    bpy.context.view_layer.objects.active = o; o.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=margin)
    bpy.ops.object.mode_set(mode='OBJECT'); o.select_set(False)
    if o.data.uv_layers and o.data.uv_layers[0].name != 'UVMap':
        o.data.uv_layers[0].name = 'UVMap'


def bind_rigid(o, arm, bone):
    bpy.context.view_layer.update()
    mw = o.matrix_world.copy()
    o.parent = arm; o.parent_type = 'BONE'; o.parent_bone = bone
    bpy.context.view_layer.update()
    o.matrix_world = mw


# ------------------------------------------------------------------ armature
def build_armature(name, bones, collection, deform=None):
    """bones: list of (name, head, tail, parent). deform: set of deforming bone names (others: control only)."""
    ad = bpy.data.armatures.new(name + '_rig_v2'); ad.display_type = 'STICK'
    arm = bpy.data.objects.new(name, ad); collection.objects.link(arm)
    for x in bpy.context.selected_objects:
        x.select_set(False)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='EDIT')
    for bn, h, t, p in bones:
        eb = ad.edit_bones.new(bn); eb.head = Vector(h); eb.tail = Vector(t); eb.roll = 0
        if p:
            eb.parent = ad.edit_bones[p]; eb.use_connect = False
        eb.use_deform = (deform is None) or (bn in deform)
    bpy.ops.object.mode_set(mode='OBJECT')
    for pb in arm.pose.bones:
        pb.rotation_mode = 'QUATERNION'
    return arm


# ------------------------------------------------------------------ geometry primitives (unit-space, scaled objects)
def uv_sphere(name, collection, segs=48, rings=24, keep=None, bulge=None):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=rings, radius=1.0, calc_uvs=True)
    if keep is not None:
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not keep(v.co)], context='VERTS')
    if bulge is not None:
        for v in bm.verts:
            v.co = bulge(v.co)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new(name, me); collection.objects.link(o)
    return o


def tapered_curve(name, pts, r0, r1, m, collection, res=10):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1.0; cu.bevel_resolution = 3
    cu.use_fill_caps = True; cu.resolution_u = res
    sp = cu.splines.new('POLY' if len(pts) < 3 else 'NURBS'); sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        t = i / max(1, len(pts) - 1)
        sp.points[i].co = (*p, 1.0); sp.points[i].radius = r0 + (r1 - r0) * t
    if sp.type == 'NURBS':
        sp.use_endpoint_u = True; sp.order_u = min(4, len(pts))
    o = bpy.data.objects.new(name, cu); collection.objects.link(o)
    if m:
        cu.materials.append(m)
    return curve_to_mesh(o)


def curve_to_mesh(o):
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    no = bpy.data.objects.new(o.name, me)
    for c in o.users_collection:
        c.objects.link(no)
    no.matrix_world = o.matrix_world.copy()
    nm = o.name; bpy.data.objects.remove(o, do_unlink=True); no.name = nm
    for p in no.data.polygons:
        p.use_smooth = True
    return no


# ------------------------------------------------------------------ materials (Cycles first, EEVEE-compatible)
def _lin(c):
    c = np.asarray(c, float)
    return tuple(np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)) + (1.0,)


def principled(name, color, rough=0.5, sss=0.0, sss_radius=(1.0, 0.4, 0.25), sss_scale=0.01, sheen=0.0, coat=0.0,
               spec=0.5, aniso=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = _lin(color)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Specular IOR Level'].default_value = spec
    if sss:
        b.inputs['Subsurface Weight'].default_value = sss
        b.inputs['Subsurface Radius'].default_value = sss_radius
        b.inputs['Subsurface Scale'].default_value = sss_scale
    if sheen:
        b.inputs['Sheen Weight'].default_value = sheen; b.inputs['Sheen Roughness'].default_value = 0.4
    if coat:
        b.inputs['Coat Weight'].default_value = coat
    if aniso:
        b.inputs['Anisotropic'].default_value = aniso
    return m


def attr_into(m, attr, socket='Base Color'):
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    a = nt.nodes.new('ShaderNodeAttribute'); a.attribute_name = attr
    nt.links.new(a.outputs['Color'], b.inputs[socket])
    return a


def fabric_bump(m, scale=900.0, strength=0.25):
    """Fine weave: two crossed wave textures -> bump (object space, so it sticks to the deforming mesh)."""
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord')
    w1 = nt.nodes.new('ShaderNodeTexWave'); w1.wave_type = 'BANDS'; w1.bands_direction = 'X'; w1.inputs['Scale'].default_value = scale
    w2 = nt.nodes.new('ShaderNodeTexWave'); w2.wave_type = 'BANDS'; w2.bands_direction = 'Z'; w2.inputs['Scale'].default_value = scale
    for w in (w1, w2):
        w.inputs['Distortion'].default_value = 0.5
        nt.links.new(tc.outputs['Object'], w.inputs['Vector'])
    mx = nt.nodes.new('ShaderNodeMath'); mx.operation = 'MULTIPLY'
    nt.links.new(w1.outputs['Fac'], mx.inputs[0]); nt.links.new(w2.outputs['Fac'], mx.inputs[1])
    no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 60.0
    nt.links.new(tc.outputs['Object'], no.inputs['Vector'])
    ad = nt.nodes.new('ShaderNodeMath'); ad.operation = 'ADD'
    nt.links.new(mx.outputs[0], ad.inputs[0]); nt.links.new(no.outputs['Fac'], ad.inputs[1])
    bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = strength; bu.inputs['Distance'].default_value = 0.0004
    nt.links.new(ad.outputs[0], bu.inputs['Height']); nt.links.new(bu.outputs['Normal'], b.inputs['Normal'])


def image_into(m, img, socket='Base Color'):
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    ti = nt.nodes.new('ShaderNodeTexImage'); ti.image = img
    uv = nt.nodes.new('ShaderNodeUVMap'); uv.uv_map = 'UVMap'
    nt.links.new(uv.outputs['UV'], ti.inputs['Vector']); nt.links.new(ti.outputs['Color'], b.inputs[socket])
    return ti


def fur_material(name, img, rough=0.55, gain=1.0, tip_light=0.10, sheen=0.35):
    """Fur strands: Principled BSDF sampling the emitter's canonical texture at the root UV (keeps the bible colours
    saturated; the Principled *Hair* BSDF was tested and washed the colours out to grey/white at this scale)."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = 0.25
    b.inputs['Sheen Weight'].default_value = sheen; b.inputs['Sheen Roughness'].default_value = 0.35
    ti = nt.nodes.new('ShaderNodeTexImage'); ti.image = img
    uv = nt.nodes.new('ShaderNodeUVMap'); uv.uv_map = 'UVMap'; nt.links.new(uv.outputs['UV'], ti.inputs['Vector'])
    hi = nt.nodes.new('ShaderNodeHairInfo')
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.blend_type = 'SCREEN'
    mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; mul.inputs[1].default_value = tip_light
    nt.links.new(hi.outputs['Intercept'], mul.inputs[0]); nt.links.new(mul.outputs[0], mix.inputs['Factor'])
    nt.links.new(ti.outputs['Color'], mix.inputs[6]); mix.inputs[7].default_value = (1, 1, 1, 1)
    # darker roots (depth/occlusion cue) and per-strand value jitter
    root = nt.nodes.new('ShaderNodeMapRange'); root.inputs['From Max'].default_value = 0.35
    root.inputs['To Min'].default_value = 0.72 * gain; root.inputs['To Max'].default_value = gain
    nt.links.new(hi.outputs['Intercept'], root.inputs['Value'])
    rnd = nt.nodes.new('ShaderNodeMapRange'); rnd.inputs['To Min'].default_value = 0.92; rnd.inputs['To Max'].default_value = 1.06
    nt.links.new(hi.outputs['Random'], rnd.inputs['Value'])
    mv = nt.nodes.new('ShaderNodeMath'); mv.operation = 'MULTIPLY'
    nt.links.new(root.outputs['Result'], mv.inputs[0]); nt.links.new(rnd.outputs['Result'], mv.inputs[1])
    hsv = nt.nodes.new('ShaderNodeHueSaturation'); nt.links.new(mv.outputs[0], hsv.inputs['Value'])
    nt.links.new(mix.outputs[2], hsv.inputs['Color'])
    nt.links.new(hsv.outputs['Color'], b.inputs['Base Color'])
    return m


def no_shadow_glass(name, ior=1.376):
    """Cornea: clear glass for camera/reflection rays, invisible to shadow rays (no dark iris)."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Transmission Weight'].default_value = 1.0; b.inputs['Roughness'].default_value = 0.02; b.inputs['IOR'].default_value = ior
    b.inputs['Base Color'].default_value = (1, 1, 1, 1)
    lp = nt.nodes.new('ShaderNodeLightPath'); tr = nt.nodes.new('ShaderNodeBsdfTransparent')
    mx = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(lp.outputs['Is Shadow Ray'], mx.inputs['Fac'])
    nt.links.new(b.outputs[0], mx.inputs[1]); nt.links.new(tr.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], nt.nodes['Material Output'].inputs['Surface'])
    m.blend_method = 'BLEND'; m.shadow_method = 'NONE'; m.use_screen_refraction = True
    return m


def eye_material(name, iris_in, iris_out, sclera=(0.97, 0.96, 0.95), iris_r=0.62, pupil_r=0.3, pupil_aspect=(1.0, 1.0),
                 limbal=(0.12, 0.08, 0.06)):
    """Procedural eyeball in object space of a unit sphere looking down -Y: sclera, iris with radial fibres and a
    darker limbal ring, pupil (optionally slit/oval)."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = 0.25; b.inputs['Subsurface Weight'].default_value = 0.05
    tc = nt.nodes.new('ShaderNodeTexCoord'); sx = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(tc.outputs['Object'], sx.inputs[0])

    def M(op, a, bb=None, v=None):
        n = nt.nodes.new('ShaderNodeMath'); n.operation = op
        (nt.links.new(a, n.inputs[0]) if not isinstance(a, (int, float)) else n.inputs[0].__setattr__('default_value', a))
        if bb is not None:
            (nt.links.new(bb, n.inputs[1]) if not isinstance(bb, (int, float)) else n.inputs[1].__setattr__('default_value', bb))
        return n.outputs[0]
    x, y, z = sx.outputs['X'], sx.outputs['Y'], sx.outputs['Z']
    d = M('SQRT', M('ADD', M('MULTIPLY', x, x), M('MULTIPLY', z, z)))
    back = M('GREATER_THAN', y, 0.0)                         # back hemisphere -> sclera
    dd = M('ADD', d, M('MULTIPLY', back, 5.0))
    xa = M('DIVIDE', x, pupil_aspect[0]); za = M('DIVIDE', z, pupil_aspect[1])
    dp = M('ADD', M('SQRT', M('ADD', M('MULTIPLY', xa, xa), M('MULTIPLY', za, za))), M('MULTIPLY', back, 5.0))
    ang = M('ARCTAN2', x, z)
    fib = nt.nodes.new('ShaderNodeTexNoise'); fib.inputs['Scale'].default_value = 6.0; fib.inputs['Detail'].default_value = 4
    cmb = nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(M('MULTIPLY', ang, 3.0), cmb.inputs['X']); nt.links.new(M('MULTIPLY', d, 1.5), cmb.inputs['Y'])
    nt.links.new(cmb.outputs[0], fib.inputs['Vector'])
    # iris gradient: inner -> outer, by radius
    ramp = nt.nodes.new('ShaderNodeValToRGB'); cr = ramp.color_ramp
    cr.elements[0].position = 0.0; cr.elements[0].color = _lin(iris_in)
    cr.elements[1].position = 1.0; cr.elements[1].color = _lin(iris_out)
    nt.links.new(M('DIVIDE', d, iris_r), ramp.inputs['Fac'])
    fibmix = nt.nodes.new('ShaderNodeMix'); fibmix.data_type = 'RGBA'; fibmix.blend_type = 'OVERLAY'; fibmix.inputs['Factor'].default_value = 0.45
    nt.links.new(ramp.outputs['Color'], fibmix.inputs[6]); nt.links.new(fib.outputs['Color'], fibmix.inputs[7])
    # limbal ring
    limk = nt.nodes.new('ShaderNodeMapRange'); limk.inputs['From Min'].default_value = iris_r * 0.78; limk.inputs['From Max'].default_value = iris_r
    nt.links.new(d, limk.inputs['Value'])
    limmix = nt.nodes.new('ShaderNodeMix'); limmix.data_type = 'RGBA'
    nt.links.new(limk.outputs['Result'], limmix.inputs['Factor'])
    nt.links.new(fibmix.outputs[2], limmix.inputs[6]); limmix.inputs[7].default_value = _lin(limbal)
    # sclera outside iris (soft edge)
    sk = nt.nodes.new('ShaderNodeMapRange'); sk.inputs['From Min'].default_value = iris_r; sk.inputs['From Max'].default_value = iris_r + 0.03
    nt.links.new(dd, sk.inputs['Value'])
    scl = nt.nodes.new('ShaderNodeMix'); scl.data_type = 'RGBA'
    nt.links.new(sk.outputs['Result'], scl.inputs['Factor']); nt.links.new(limmix.outputs[2], scl.inputs[6]); scl.inputs[7].default_value = _lin(sclera)
    # pupil
    pk = nt.nodes.new('ShaderNodeMapRange'); pk.inputs['From Min'].default_value = pupil_r; pk.inputs['From Max'].default_value = pupil_r + 0.02
    nt.links.new(dp, pk.inputs['Value'])
    pu = nt.nodes.new('ShaderNodeMix'); pu.data_type = 'RGBA'
    nt.links.new(pk.outputs['Result'], pu.inputs['Factor']); pu.inputs[6].default_value = (0.005, 0.004, 0.004, 1); nt.links.new(scl.outputs[2], pu.inputs[7])
    nt.links.new(pu.outputs[2], b.inputs['Base Color'])
    return m


def emissive(name, color=(1, 1, 1), strength=6.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = _lin(color); b.inputs['Emission Color'].default_value = _lin(color)
    b.inputs['Emission Strength'].default_value = strength
    return m


# ------------------------------------------------------------------ pose accumulator (rotations in ARMATURE axes, like v1)
class Acc:
    def __init__(self):
        self.r = {}; self.l = {}; self.s = {}; self.props = {}

    def rot(self, b, x=0.0, y=0.0, z=0.0):
        a = self.r.setdefault(b, [0.0, 0.0, 0.0]); a[0] += x; a[1] += y; a[2] += z

    def loc(self, b, x=0.0, y=0.0, z=0.0):
        a = self.l.setdefault(b, [0.0, 0.0, 0.0]); a[0] += x; a[1] += y; a[2] += z

    def scale(self, b, sx, sy=None, sz=None):
        cur = self.s.get(b, [1.0, 1.0, 1.0])
        self.s[b] = [cur[0] * sx, cur[1] * (sy if sy is not None else sx), cur[2] * (sz if sz is not None else sx)]

    def prop(self, k, v, add=False):
        self.props[k] = (self.props.get(k, 0.0) + v) if add else v

    def apply(self, arm):
        pbs = arm.pose.bones
        for pb in pbs:
            pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0); pb.scale = (1, 1, 1)
        for b in set(self.r) | set(self.l) | set(self.s):
            if b not in pbs:
                continue
            pb = pbs[b]; rest = pb.bone.matrix_local.to_quaternion()
            q = Euler([math.radians(a) for a in self.r.get(b, (0, 0, 0))], 'XYZ').to_quaternion()
            pb.rotation_quaternion = rest.inverted() @ q @ rest
            pb.location = rest.inverted() @ Vector(self.l.get(b, (0, 0, 0)))
            s = self.s.get(b)
            if s:
                # scale given in armature axes (x, y, z) -> bone local (approximate for axis-aligned bones)
                v = rest.inverted() @ Vector(s)
                pb.scale = (abs(v.x), abs(v.y), abs(v.z))
        if 'face' in pbs:
            f = pbs['face']
            for k in list(f.keys()):
                if isinstance(f[k], float):
                    f[k] = 0.0
            for k, v in self.props.items():
                f[k] = float(v)
