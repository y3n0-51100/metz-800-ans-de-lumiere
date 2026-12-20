import bpy,sys
from pathlib import Path
out=Path(__file__).resolve().parents[1]/'outputs/v06'
bpy.ops.wm.open_mainfile(filepath=str(out/'Metz_800_ans_v06.blend'))
s=bpy.context.scene
s.render.use_persistent_data=True
preview=sys.argv[-1]=='preview'
for n,name in enumerate(['place','tours','arcs','chapitre'],10):
    s.camera=next(c for c in s.objects if c.type=='CAMERA' and c.name.startswith(str(n)+' |'))
    s.render.resolution_percentage=33 if preview else 100
    s.cycles.samples=3 if preview else 36
    s.render.filepath=str(out/(('test_' if preview else '')+name+'.png'))
    bpy.ops.render.render(write_still=True)
