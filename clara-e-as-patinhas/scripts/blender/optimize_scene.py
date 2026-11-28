"""Join all static garden meshes (no parent, not animated) into one object to cut per-frame depsgraph sync.
blender -b rendering/pilot.blend -P optimize_scene.py -> rendering/pilot_fast.blend (pilot.blend untouched)"""
import bpy, os
ROOTP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SKIP = ('butterfly', 'bf_', 'ep2_', 'milo', 'clara', 'ayra', 'pandora', 'tifa')
def static(o):
    if o.type != 'MESH' or o.parent is not None or o.animation_data or any(o.name.startswith(s) for s in SKIP): return False
    if any(c.parent == o for c in bpy.data.objects): return False
    return True
objs = [o for o in bpy.context.scene.objects if static(o)]
print('STATIC', len(objs))
bpy.ops.object.select_all(action='DESELECT')
for o in objs: o.select_set(True)
bpy.context.view_layer.objects.active = objs[0]
bpy.ops.object.convert(target='MESH')
bpy.ops.object.join()
bpy.context.view_layer.objects.active.name = 'garden_static'
print('AFTER', len(bpy.data.objects))
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ROOTP, 'rendering', 'pilot_fast.blend'), compress=True, copy=True)
