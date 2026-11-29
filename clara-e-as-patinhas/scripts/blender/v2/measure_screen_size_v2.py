"""Altura na tela (px de 1080) de cada personagem v2 nos quadros dados do teste (mesmo metodo do measure_screen_size.py)."""
import bpy, sys, os, json
from bpy_extras.object_utils import world_to_camera_view
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
frames = [int(x) for x in os.environ['FRAMES'].split(',')]
sys.argv = [sys.argv[0]]
import test_chorus as TC
TC.setup(); sc = bpy.context.scene
for o in bpy.data.objects:      # geometry only (no hair evaluation needed for the silhouette box)
    for m in o.modifiers:
        if m.type == 'PARTICLE_SYSTEM':
            m.show_viewport = False
out = {}
for f in frames:
    sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); res = {}
    for n in TC.CAST:
        arm = bpy.data.objects[f'{n}_v2']; ys = []; xs = []
        for o in arm.children_recursive:
            if o.type != 'MESH' or o.hide_render:
                continue
            ev = o.evaluated_get(dg); me = ev.to_mesh(); mw = ev.matrix_world
            for v in list(me.vertices)[::9]:
                c = world_to_camera_view(sc, sc.camera, mw @ v.co)
                if c.z > 0:
                    xs.append(c.x); ys.append(c.y)
            ev.to_mesh_clear()
        y0, y1 = max(0, min(ys)), min(1, max(ys)); x0, x1 = max(0, min(xs)), min(1, max(xs))
        res[n] = round((y1 - y0) * 1080) if (y1 > y0 and x1 > x0) else 0
    out[f] = res; print('MEAS', f, res, flush=True)
json.dump(out, open(os.environ['OUT'], 'w'))
