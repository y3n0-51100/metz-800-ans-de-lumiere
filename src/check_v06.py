"""Headless sanity checks for the native Blender deliverable."""
from pathlib import Path
import bpy, json, math
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'outputs'/'v06'
bpy.ops.wm.open_mainfile(filepath=str(OUT/'Metz_800_ans_v06.blend'))
s=bpy.context.scene
cams=[o for o in s.objects if o.type=='CAMERA']
assert len(cams)==13, 'Camera set incomplete'
assert s.camera and s.camera.name.startswith('10')
assert s.render.engine=='CYCLES' and s.cycles.device=='CPU'
assert all(bpy.data.collections.get(n) for n in ['01 Maçonnerie / nef','02 Charpente / cuivre','03 Tours et flèches','04 Chœur et transept','05 Verrières et plomb','06 Mobilier et pavement','07 Contexte urbain','08 Portail | appareil et sculpture'])
assert all(not i.filepath or i.source!='FILE' for i in bpy.data.images), 'Unexpected external dependency'
mesh=[o for o in s.objects if o.type=='MESH']
v=sum(len(o.data.vertices) for o in mesh)
f=sum(len(o.data.polygons) for o in mesh)
assert v>1066297, 'V0.6 mesh incomplete'
assert all(math.isfinite(x) for o in mesh for corner in o.bound_box for x in corner)
assert len(bpy.data.collections['09 Statuaire et gargouilles'].objects)>=3
assert f>774766
glazing=[m for m in bpy.data.materials if m.name.startswith("Verre |")]
print([m.name for m in glazing])
assert len(glazing)>=6 and all(any(n.type=="BSDF_TRANSPARENT" for n in m.node_tree.nodes) for m in glazing)
assert s.view_settings.look=='AgX - Medium High Contrast'
assert s['rose_diametre_m']==11 and s.frame_start==1 and s.frame_end==96 and s.render.fps==24
prev=None
for i in range(1,97):
    s.frame_set(i)
    p=next(c for c in cams if c.name.startswith("09 |")).matrix_world.translation.copy()
    assert p.y < -76 and p.z>=15
    if prev is not None:
        assert 0<(p-prev).length<.4 and p.z>prev.z
    prev=p
for name,z in [('11 Mutte',88),('12 Chapitre',69),('10 Arcs-boutants',39.4)]:
    group=bpy.data.collections[name]
    top=max(pt[2] for ob in group.objects for pt in ob.bound_box)
    print(name,top)
    assert abs(top-z)<.25
assert s.camera.location.z<1.8
print(json.dumps({'status':'PASS','cameras':[o.name for o in cams],'meshes':len(mesh),'vertices':v,'faces':f,'blender':bpy.app.version_string},ensure_ascii=False))
