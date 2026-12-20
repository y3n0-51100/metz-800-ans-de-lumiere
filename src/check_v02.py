"""Headless sanity checks for the native Blender deliverable."""
from pathlib import Path
import bpy, json, math
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'outputs'/'v02'
bpy.ops.wm.open_mainfile(filepath=str(OUT/'Metz_800_ans_v02.blend'))
s=bpy.context.scene
cams=[o for o in s.objects if o.type=='CAMERA']
assert len(cams)==4, 'Camera set incomplete'
assert s.camera and s.camera.name.startswith('01')
assert s.render.engine=='CYCLES' and s.cycles.device=='CPU'
assert all(bpy.data.collections.get(n) for n in ['01 Maçonnerie / nef','02 Charpente / cuivre','03 Tours et flèches','04 Chœur et transept','05 Verrières et plomb','06 Mobilier et pavement','07 Contexte urbain'])
assert all(not i.filepath or i.source!='FILE' for i in bpy.data.images), 'Unexpected external dependency'
mesh=[o for o in s.objects if o.type=='MESH']
v=sum(len(o.data.vertices) for o in mesh)
f=sum(len(o.data.polygons) for o in mesh)
assert v>121128, 'V0.2 should be richer than prototype'
assert all(math.isfinite(x) for o in mesh for corner in o.bound_box for x in corner)
print(json.dumps({'status':'PASS','cameras':[o.name for o in cams],'meshes':len(mesh),'vertices':v,'faces':f,'blender':bpy.app.version_string},ensure_ascii=False))
