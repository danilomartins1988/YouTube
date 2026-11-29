"""Folhas do canon v2: expressoes da Clara (8), expressoes dos bichinhos, poses da biblioteca de movimentos e
line-up do elenco. Renderiza quadros separados (PNG) que depois viram folhas com o ffmpeg.

  blender -b rendering/v2_test.blend -P scripts/blender/v2/sheets_v2.py -- OUTDIR [expr|pets|poses|lineup|all]"""
import bpy, sys, os, math
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__)); BL = os.path.dirname(HERE)
for p in (HERE, BL):
    if p not in sys.path:
        sys.path.insert(0, p)
from v2lib import Acc
import motion_v2 as M
import test_chorus as TC

CAST = ('clara', 'ayra', 'pandora', 'tifa', 'milo')


def neutral_all():
    for n in CAST:
        a = bpy.data.objects[f'{n}_v2']; A = Acc()
        if n == 'clara':
            M.apply_clara_expr(A, M.CLARA_EXPR['neutro'])
        else:
            M.apply_pet_expr(A, M.PET_EXPR['feliz'])
        A.apply(a)


def aim(loc, tgt, lens, fstop=4.0):
    cam = bpy.context.scene.camera; cam.location = Vector(loc); cam.data.lens = lens
    cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    cam.data.dof.focus_distance = (Vector(tgt) - Vector(loc)).length; cam.data.dof.aperture_fstop = fstop


def shot(path, res=(800, 800)):
    sc = bpy.context.scene; sc.render.resolution_x, sc.render.resolution_y = res; sc.render.resolution_percentage = 100
    bpy.context.view_layer.update(); sc.render.filepath = path; bpy.ops.render.render(write_still=True)


def only(names):
    for n in CAST:
        a = bpy.data.objects[f'{n}_v2']; hide = n not in names
        for o in [a] + list(a.children_recursive):
            o.hide_render = hide


def place_default():
    for n in CAST:
        x, y, h = TC.POS[n]; a = bpy.data.objects[f'{n}_v2']; a.location = (x, y, 0); a.rotation_euler = (0, 0, math.radians(h))


def expr_sheet(out):
    only(['clara']); place_default()
    a = bpy.data.objects['clara_v2']
    for i, (name, e) in enumerate([(k, v) for k, v in M.CLARA_EXPR.items() if k != 'neutro']):
        A = Acc(); M.breathe(A, 0.0, False); M.apply_clara_expr(A, dict(e)); A.apply(a)
        sk = A.props.get('spark', 1.0)
        for s in ('L', 'R'):
            o = bpy.data.objects.get(f'clara_v2_eye_{s}_spark')
            if o:
                o.scale = Vector(o.get('base_scale', tuple(o.scale))) * sk
        aim((0.12, -0.42, 0.86), (0.0, 0.22, 0.79), 60, 5.6)
        shot(os.path.join(out, f'expr_{i + 1:02d}_{name}.png'))


def pets_sheet(out):
    place_default()
    for n in CAST[1:]:
        only([n]); a = bpy.data.objects[f'{n}_v2']; x, y, h = TC.POS[n]
        hz = (a.matrix_world @ a.data.bones['head'].head_local).z
        for i, name in enumerate(('feliz', 'curioso', 'carinho', 'sono')):
            A = Acc(); M.apply_pet_expr(A, M.PET_EXPR[name]); A.apply(a)
            aim((x + 0.08, y - 0.55, hz + 0.02), (x, y, hz - 0.02), 55, 5.6)
            shot(os.path.join(out, f'pet_{n}_{i + 1}_{name}.png'), (600, 600))


def poses_sheet(out):
    """Biblioteca de movimentos: um quadro-chave de cada pose/acao (Clara e Ayra)."""
    place_default(); only(['clara', 'ayra'])
    c = bpy.data.objects['clara_v2']; d = bpy.data.objects['ayra_v2']
    c.location = (-0.18, 0.1, 0); c.rotation_euler = (0, 0, math.radians(15))
    d.location = (0.3, -0.05, 0); d.rotation_euler = (0, 0, math.radians(-25))
    poses = [
        ('palmas', lambda A: M.clara_arms_clap(A, 1, 0.05), lambda A: M.dog_stamp(A, 0.15, 0.3, 'L')),
        ('pular', lambda A: (A.loc('root', 0, 0, 0.05), M.clara_tada(A, 1)), lambda A: M.dog_hop(A, 0.2, 0.36, h=0.08)),
        ('acenar', lambda A: M.clara_wave(A, 0.1, 'R'), lambda A: M.play_bow(A, 1)),
        ('andar', lambda A: M.clara_walk(A, 0.25), lambda A: M.dog_walk(A, 0.15)),
        ('abracar', lambda A: M.clara_hug(A, 1), lambda A: M.dog_sit(A, 1)),
        ('espreguicar', lambda A: (M.clara_stretch(A, 1), A.prop('yawn', 1.0)), lambda A: M.dog_lie(A, 1)),
        ('esconder', lambda A: M.clara_hide(A, 1), lambda A: (M.dog_lie(A, 1), M.apply_pet_expr(A, M.PET_EXPR['sono']))),
        ('sentar', lambda A: M.clara_sit(A, 1), lambda A: M.dog_sit(A, 1)),
    ]
    for i, (name, fc, fd) in enumerate(poses):
        A = Acc(); M.apply_clara_expr(A, M.CLARA_EXPR['alegria' if name != 'espreguicar' else 'sonolencia']); fc(A); A.apply(c)
        B = Acc(); M.apply_pet_expr(B, M.PET_EXPR['feliz']); fd(B); B.apply(d)
        aim((0.25, -1.45, 0.55), (0.05, 0.05, 0.42), 40, 5.6)
        shot(os.path.join(out, f'pose_{i + 1:02d}_{name}.png'), (800, 600))


def night_still(out):
    """Night comparison still (vs. Nana Patinhas): Clara sitting sleepy, pets lying, fairy lights, moon."""
    only(list(CAST)); place_default()
    c = bpy.data.objects['clara_v2']; A = Acc(); M.clara_sit(A, 1); M.apply_clara_expr(A, M.CLARA_EXPR['sonolencia'])
    for s_, x in (('L', 1), ('R', -1)):
        A.rot(f'upperarm_{s_}', -25, 0, -8 * x); A.rot(f'forearm_{s_}', -40, 0, -20 * x)
    A.apply(c)
    for n, pose in (('ayra', 'lie'), ('pandora', 'lie'), ('tifa', 'sit'), ('milo', 'lie')):
        a = bpy.data.objects[f'{n}_v2']; B = Acc(); (M.dog_lie if pose == 'lie' else M.dog_sit)(B, 1)
        M.apply_pet_expr(B, M.PET_EXPR['sono' if n != 'tifa' else 'carinho']); M.tail_wag(B, 0.3, TC.NTAIL[n], amp=8, lift=-10); B.apply(a)
    aim((0.35, -1.55, 0.52), (0.0, -0.05, 0.3), 35, 3.2)
    shot(os.path.join(out, 'night_v2.png'), (1920, 1080))


def lineup(out):
    only(list(CAST)); place_default(); neutral_all()
    aim((0.0, -2.0, 0.55), (0, 0.0, 0.36), 32, 5.6); shot(os.path.join(out, 'lineup_front.png'), (1600, 900))
    aim((1.5, -1.5, 0.6), (0, 0.0, 0.33), 35, 5.6); shot(os.path.join(out, 'lineup_34.png'), (1600, 900))


if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]
    out = a[0]; what = a[1] if len(a) > 1 else 'all'; os.makedirs(out, exist_ok=True)
    if os.environ.get('V2_GPU'):
        TC.use_gpu()
    TC.setup(); bpy.app.handlers.frame_change_pre.clear()
    sc = bpy.context.scene
    if os.environ.get('V2_SPP'):
        sc.cycles.samples = int(os.environ['V2_SPP'])
    if os.environ.get('V2_NODENOISE'):
        sc.cycles.use_denoising = False
    for s in ('L', 'R'):
        o = bpy.data.objects.get(f'clara_v2_eye_{s}_spark')
        if o and 'base_scale' not in o:
            o['base_scale'] = tuple(o.scale)
    if what in ('expr', 'all'):
        expr_sheet(out)
    if what in ('pets', 'all'):
        pets_sheet(out)
    if what in ('poses', 'all'):
        poses_sheet(out)
    if what == 'night':
        night_still(out)
    if what in ('lineup', 'all'):
        lineup(out)
