# Measure on-screen height (px) of each character at given times, v1 pipeline (read-only).
import bpy, sys, os, json
from bpy_extras.object_utils import world_to_camera_view
mod = os.environ['MOD']; times = [float(x) for x in os.environ['TIMES'].split(',')]
sys.argv = [sys.argv[0]]
P = '/home/user/YouTube/clara-e-as-patinhas/scripts/blender'; sys.path.insert(0, P)
import importlib; m = importlib.import_module(mod)
m.setup(100); sc = bpy.context.scene
out = {}
for t in times:
    f = int(round(t * 30)) + 1; sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
    res = {}
    for n in ('clara', 'ayra', 'pandora', 'tifa', 'milo'):
        col = bpy.data.collections.get('CH_' + n); ys = []; xs = []; vis = False
        for o in col.all_objects:
            if o.type != 'MESH' or o.get('shell'): continue
            ev = o.evaluated_get(dg); me = ev.to_mesh(); mw = ev.matrix_world
            for v in list(me.vertices)[::7]:
                c = world_to_camera_view(sc, sc.camera, mw @ v.co)
                if c.z > 0: xs.append(c.x); ys.append(c.y)
            ev.to_mesh_clear()
        if ys:
            y0, y1 = max(0, min(ys)), min(1, max(ys)); x0, x1 = max(0, min(xs)), min(1, max(xs))
            res[n] = round((y1 - y0) * 1080) if (y1 > y0 and x1 > x0) else 0
    out[t] = res; print('MEAS', t, res, flush=True)
json.dump(out, open(os.environ['OUT'], 'w'))
