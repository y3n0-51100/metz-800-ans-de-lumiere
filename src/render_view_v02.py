"""Re-render a single V0.2 view without rebuilding. Usage:
blender -b -t 8 --python src/render_view_v02.py -- nef
"""
import bpy,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'outputs'/'v02'
valid={'exterieur':('01 |',1280,800,48),'nef':('02 |',1152,720,48),'portail':('03 |',1000,625,32),'chevet':('04 |',1000,625,32)}
view=sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else 'exterieur'
if view not in valid:raise SystemExit('Choose: '+', '.join(valid))
bpy.ops.wm.open_mainfile(filepath=str(OUT/'Metz_800_ans_v02.blend'))
s=bpy.context.scene
prefix,w,h,samples=valid[view]
s.camera=next(c for c in s.objects if c.type=='CAMERA' and c.name.startswith(prefix))
inside=view=='nef'
for m in bpy.data.materials:
    if m.name.startswith('Verre |'):
        m.node_tree.nodes.get('Principled BSDF').inputs['Emission Strength'].default_value=1.4 if inside else .04
for obj in s.objects:
    if obj.type=='LIGHT' and obj.name.startswith(('Lumière filtrée','Réflexion')):
        obj.hide_render=not inside
s.cycles.samples=samples;s.render.resolution_x=w;s.render.resolution_y=h;s.render.filepath=str(OUT/f'{view}.png')
bpy.ops.render.render(write_still=True)
print('COMPLETE',view)
