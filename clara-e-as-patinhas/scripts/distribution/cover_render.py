"""Capa do single (quadrada) a partir da cena do episódio Naná Patinhas, SEM alterar scripts/blender/lote1_video.py.
Carrega o script do episódio como módulo (runpy), monta a cena de ninar, fixa uma câmera (THUMB_CAM) e renderiza um still quadrado.
  SONG=nana-patinhas THUMB_CAM="x,y,z,tx,ty,tz,lens" blender -b rendering/pilot.blend -P scripts/distribution/cover_render.py -- OUT.png FRAME RES [SAMPLES]"""
import bpy, os, sys, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
args = sys.argv[sys.argv.index('--') + 1:]
out, frame, res = args[0], int(args[1]), int(args[2]); samples = int(args[3]) if len(args) > 3 else 64
g = runpy.run_path(os.path.join(ROOT, 'scripts', 'blender', 'lote1_video.py'), run_name='cover')
g['setup'](100)
sc = bpy.context.scene
sc.render.resolution_x = res; sc.render.resolution_y = res; sc.render.resolution_percentage = 100
sc.render.pixel_aspect_x = sc.render.pixel_aspect_y = 1
sc.camera.data.sensor_fit = 'HORIZONTAL'
if sc.render.engine == 'BLENDER_EEVEE':
    sc.eevee.taa_render_samples = samples
for k in ('DOF_F', ):
    if os.environ.get(k): sc.camera.data.dof.aperture_fstop = float(os.environ[k])
if os.environ.get('EXPOSURE_ADD'):
    pass
sc.frame_set(frame)
bpy.app.handlers.frame_change_pre.clear()   # congela a pose deste quadro; ajustes abaixo valem só para a capa
if os.environ.get('SKY'):  # "r,g,b,r,g,b": céu noturno azul (horizonte, topo) só na capa
    v = [float(x) for x in os.environ['SKY'].split(',')]
    cr = sc.world.node_tree.nodes['Color Ramp'].color_ramp.elements
    cr[0].color = (*v[:3], 1); cr[-1].color = (*v[3:6], 1)
if os.environ.get('MOON'):  # "ndc_x,ndc_y,dist,radius": lua maior, posicionada no céu da capa (0,0 = canto superior esquerdo)
    from mathutils import Vector
    import math
    nx, ny, dist, rad = [float(v) for v in os.environ['MOON'].split(',')]
    cam = sc.camera; th = math.tan(cam.data.angle / 2)
    d = cam.matrix_world.to_3x3() @ Vector(((nx * 2 - 1) * th, (1 - ny * 2) * th, -1.0))
    m = bpy.data.objects['lull_moon']; m.location = cam.matrix_world.translation + d.normalized() * dist; m.scale = (rad,) * 3
if os.environ.get('EXPOSURE_ADD'):
    sc.view_settings.exposure += float(os.environ['EXPOSURE_ADD'])
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_depth = '16' if os.environ.get('PNG16') else '8'
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
print('COVER', out, sc.render.engine, res)
