"""Blender CLI. Pass -- preview, -- movie or -- stills."""
from pathlib import Path
import bpy,sys
out=Path(__file__).resolve().parents[1]/'outputs'/'v05'
bpy.ops.wm.open_mainfile(filepath=str(out/'Metz_800_ans_v05.blend'))
s=bpy.context.scene
mode=sys.argv[-1]
s.render.use_persistent_data=True
if mode in ('preview','movie'):
    s.render.resolution_x=768;s.render.resolution_y=640
    s.cycles.samples=5;s.cycles.max_bounces=2;s.cycles.diffuse_bounces=1
    s.cycles.use_denoising=False
    s.render.filepath=str(out/'frames')+'/'
    if mode=='movie':
        bpy.ops.render.render(animation=True)
    else:
        for i in (1,48,96):
            s.frame_set(i);s.render.filepath=str(out/f'test{i}.png');bpy.ops.render.render(write_still=True)
elif mode=='stills':
    for frame,key in [(96,'rose'),(26,'facade'),(1,'statues')]:
        s.frame_set(frame)
        if key=='statues':
            s.camera=next(c for c in s.objects if c.name.startswith('07 |'))
            from mathutils import Vector
            s.camera.location=(8.8,-72.6,5.3)
            s.camera.rotation_euler=(Vector((7.35,-65.7,4.9))-s.camera.location).to_track_quat('-Z','Y').to_euler()
        s.render.filepath=str(out/(key+'.png'));bpy.ops.render.render(write_still=True)
else: raise ValueError(mode)
