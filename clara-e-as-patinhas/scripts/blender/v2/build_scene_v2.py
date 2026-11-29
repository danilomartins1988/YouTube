"""Monta a cena de teste v2: jardim do piloto (copia) + elenco v2 + grama de verdade + primeiro plano + luz v2.

  blender -b rendering/pilot.blend -P scripts/blender/v2/build_scene_v2.py -- rendering/v2_test.blend [assets/characters/canon/v2/cast_v2.blend]

Nada do v1 e alterado: o pilot.blend e so lido; o resultado vai para outro arquivo. O elenco v2 tambem e gravado
sozinho (canon v2) para os episodios futuros importarem (link/append), como manda a biblia."""
import bpy, sys, os, math
import numpy as np
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__)); BL = os.path.dirname(HERE)
for p in (HERE, BL):
    if p not in sys.path:
        sys.path.insert(0, p)
import chars_v2
from v2lib import principled, emissive, _lin, set_vgroup
from cp_lib import ellipsoid, capsule
from cp_env import ground_h, flower

LOW = chars_v2.LOWRES


def remove_v1():
    for n in ('clara', 'ayra', 'pandora', 'tifa', 'milo'):
        c = bpy.data.collections.get(f'CH_{n}')
        if c:
            for o in list(c.all_objects):
                bpy.data.objects.remove(o, do_unlink=True)
            bpy.data.collections.remove(c)
        for o in [o for o in bpy.data.objects if o.name.startswith(f'{n}_') and not o.name.startswith(f'{n}_v2')]:
            bpy.data.objects.remove(o, do_unlink=True)
        o = bpy.data.objects.get(n)
        if o:
            bpy.data.objects.remove(o, do_unlink=True)
    for b in (bpy.data.meshes, bpy.data.materials, bpy.data.images, bpy.data.armatures, bpy.data.curves, bpy.data.textures):
        for d in list(b):
            if d.users == 0:
                b.remove(d)


def grass_patch(C):
    """Real lawn around the stage: particle blades (Cycles), darker roots, yellow-green tips; fades at the edges."""
    import bmesh
    nx, ny = 70, 64; x0, x1, y0, y1 = -2.6, 2.6, -2.6, 2.2
    bm = bmesh.new(); vs = {}
    for j in range(ny + 1):
        for i in range(nx + 1):
            x = x0 + (x1 - x0) * i / nx; y = y0 + (y1 - y0) * j / ny
            vs[(i, j)] = bm.verts.new((x, y, ground_h(x, y) + 0.0015))
    for j in range(ny):
        for i in range(nx):
            bm.faces.new((vs[(i, j)], vs[(i + 1, j)], vs[(i + 1, j + 1)], vs[(i, j + 1)]))
    me = bpy.data.meshes.new('v2_lawn'); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('v2_lawn', me); C.objects.link(o)
    base = principled('v2_lawn_ground', (0.18, 0.36, 0.1), rough=0.9); me.materials.append(base)
    gm = bpy.data.materials.new('v2_grass_blade'); gm.use_nodes = True; nt = gm.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = 0.55; b.inputs['Specular IOR Level'].default_value = 0.3
    b.inputs['Subsurface Weight'].default_value = 0.15; b.inputs['Subsurface Scale'].default_value = 0.002
    hi = nt.nodes.new('ShaderNodeHairInfo'); cr = nt.nodes.new('ShaderNodeValToRGB')
    cr.color_ramp.elements[0].color = _lin((0.13, 0.30, 0.07)); cr.color_ramp.elements[1].color = _lin((0.50, 0.78, 0.22))
    nt.links.new(hi.outputs['Intercept'], cr.inputs['Fac'])
    no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 3.0
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 0.35
    nt.links.new(cr.outputs['Color'], mx.inputs[6]); nt.links.new(no.outputs['Color'], mx.inputs[7])
    nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    me.materials.append(gm)
    P = np.array([tuple(v.co) for v in me.vertices])
    w = np.clip((2.5 - np.abs(P[:, 0])) / 0.6, 0, 1) * np.clip((2.1 - np.abs(P[:, 1] + 0.2)) / 0.6, 0, 1)
    set_vgroup(o, 'dens', w)
    ps = o.modifiers.new('grass', 'PARTICLE_SYSTEM').particle_system; st = ps.settings; st.name = 'v2_grass'
    st.type = 'HAIR'; st.count = 18000 if LOW else 90000
    st.use_advanced_hair = True; st.normal_factor = 0.018; st.factor_random = 0.008; st.hair_length = 0.018
    st.child_type = 'INTERPOLATED'; st.rendered_child_count = 4 if LOW else 9; st.child_percent = 1
    st.roughness_1 = 0.004; st.roughness_endpoint = 0.006; st.clump_factor = -0.2; st.child_length = 0.8; st.child_length_threshold = 0.5
    st.root_radius = 1.0; st.tip_radius = 0.0; st.radius_scale = 0.0016; st.use_close_tip = True
    st.material = 2; st.hair_step = 3; st.render_step = 3; st.display_step = 1
    ps.vertex_group_density = 'dens'
    return o


def bush(C, loc, s, seed, flowers_col=(1.0, 0.55, 0.7)):
    rng = np.random.default_rng(seed); out = []
    lm = principled(f'v2_bush_{seed}', (0.22, 0.5, 0.18), rough=0.8, sheen=0.3)
    nt = lm.node_tree; b = nt.nodes['Principled BSDF']
    v = nt.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 60.0
    bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = 0.6
    nt.links.new(v.outputs['Distance'], bu.inputs['Height']); nt.links.new(bu.outputs['Normal'], b.inputs['Normal'])
    for k in range(6):
        off = Vector((rng.uniform(-0.18, 0.18) * s, rng.uniform(-0.12, 0.12) * s, rng.uniform(0.06, 0.2) * s))
        r = rng.uniform(0.11, 0.17) * s
        out.append(ellipsoid(f'v2_bush{seed}_{k}', Vector(loc) + off + Vector((0, 0, ground_h(*loc[:2]))), (r, r * 0.9, r * 0.85), m=lm, collection=C))
    fm = principled(f'v2_bushflower_{seed}', flowers_col, rough=0.5, sheen=0.3)
    for k in range(14):
        a = rng.uniform(0, 2 * math.pi); h = rng.uniform(0.12, 0.33) * s
        p = Vector(loc) + Vector((math.cos(a) * 0.2 * s, math.sin(a) * 0.16 * s, h + ground_h(*loc[:2])))
        out.append(ellipsoid(f'v2_bf{seed}_{k}', p, (0.018 * s, 0.018 * s, 0.012 * s), m=fm, segs=10, rings=6, collection=C))
    return out


def set_dressing(C):
    """Layers: foreground (flowers/bushes near the camera, soft in DOF), midground (stage), background (existing garden)."""
    cols = [(1.0, 0.55, 0.72), (1.0, 0.85, 0.3), (0.75, 0.6, 1.0), (1.0, 0.62, 0.35), (0.6, 0.8, 1.0)]
    k = 0
    for (x, y, s) in [(-1.25, -1.25, 1.0), (1.3, -1.3, 1.1), (-0.95, -1.75, 0.9), (1.0, -1.85, 0.8), (-1.6, -0.6, 1.2),
                      (1.65, -0.55, 1.1), (-0.6, -2.05, 0.8), (0.55, -2.15, 0.85), (-1.9, 0.4, 1.2), (1.95, 0.5, 1.2),
                      (-0.3, -1.45, 0.55), (0.32, -1.5, 0.6), (-0.62, -0.95, 0.5), (0.66, -0.9, 0.55),
                      (-0.48, -0.78, 0.35), (0.5, -0.8, 0.38), (-0.85, -1.05, 0.6), (0.9, -1.1, 0.6)]:
        flower(C, (x, y), cols[k % len(cols)], 40 + k, s); k += 1
    bush(C, (-1.15, 0.95, 0), 1.2, 1); bush(C, (1.2, 1.0, 0), 1.25, 2, (0.8, 0.65, 1.0)); bush(C, (-1.7, -1.4, 0), 1.0, 3, (1.0, 0.85, 0.35))
    bush(C, (1.75, -1.45, 0), 1.0, 4); bush(C, (0.0, 1.55, 0), 1.0, 5, (1.0, 0.7, 0.45))


def lights():
    sc = bpy.context.scene
    sun = bpy.data.objects['sun'].data; sun.energy = 3.4; sun.angle = math.radians(3.0); sun.color = (1.0, 0.94, 0.84)
    rim = bpy.data.objects['ep2_rim'].data; rim.energy = 2.2; rim.angle = math.radians(4); rim.color = (1.0, 0.88, 0.72)
    fill = bpy.data.objects['ep2_fill'].data; fill.energy = 700; fill.size = 6; fill.color = (0.82, 0.88, 1.0)

    def area(name, loc, tgt, energy, size, col):
        l = bpy.data.lights.new(name, 'AREA'); l.energy = energy; l.size = size; l.color = col
        o = bpy.data.objects.new(name, l); sc.collection.objects.link(o); o.location = loc
        o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
    area('v2_face_key', (-1.3, -2.2, 1.7), (0, 0.1, 0.55), 220, 1.4, (1.0, 0.95, 0.88))   # soft beauty light: readable faces + catchlights
    area('v2_bounce', (0.0, -1.6, 0.05), (0, 0.1, 0.45), 60, 3.0, (1.0, 0.9, 0.78))       # warm bounce card (kills the green cast)
    w = sc.world
    if w and w.node_tree.nodes.get('Background'):
        w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.9


def render_settings():
    sc = bpy.context.scene; r = sc.render
    r.engine = 'CYCLES'; c = sc.cycles
    c.samples = 100; c.adaptive_threshold = 0.015; c.use_adaptive_sampling = True; c.use_denoising = True
    c.max_bounces = 6; c.diffuse_bounces = 3; c.glossy_bounces = 3; c.transmission_bounces = 6; c.transparent_max_bounces = 12
    c.caustics_reflective = False; c.caustics_refractive = False; c.sample_clamp_indirect = 6.0; c.blur_glossy = 1.0
    c.use_persistent_data = True
    sc.cycles_curves.shape = 'THICK'; sc.cycles_curves.subdivisions = 2
    r.resolution_x, r.resolution_y, r.resolution_percentage = 1920, 1080, 100; r.fps = 30
    r.use_motion_blur = False
    sc.view_settings.view_transform = 'Filmic'; sc.view_settings.look = 'Medium High Contrast'; sc.view_settings.exposure = -0.5
    sc.use_nodes = False   # (v1 compositor vignette off; grading done by the view transform)
    cam = sc.camera; cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 2.8; cam.data.sensor_width = 36
    r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGB'; r.image_settings.compression = 30


def main(out, canon):
    sc = bpy.context.scene
    arms = chars_v2.build_all(['clara', 'ayra', 'pandora', 'tifa', 'milo'], out)
    remove_v1()
    C = bpy.data.collections.new('V2_SET'); sc.collection.children.link(C)
    grass_patch(C); set_dressing(C); lights(); render_settings()
    # canon v2 (cast only) - the episodes link/append this file and never rebuild the characters
    if canon:
        os.makedirs(os.path.dirname(canon), exist_ok=True)
        cast = bpy.data.collections['CH2_cast']
        bpy.data.libraries.write(canon, {cast}, fake_user=True, compress=True)
        print('CANON', canon, os.path.getsize(canon) // 1024, 'KB', flush=True)
    bpy.ops.wm.save_as_mainfile(filepath=out, compress=True)
    print('SCENE', out, os.path.getsize(out) // 1024, 'KB', flush=True)


if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]
    main(a[0], a[1] if len(a) > 1 else None)
