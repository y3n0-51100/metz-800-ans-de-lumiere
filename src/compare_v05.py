"""Use the final V0.5 camera for a matching view of the validated V0.4."""
import bpy
from pathlib import Path
out=Path(__file__).resolve().parents[1]/'outputs'
bpy.ops.wm.open_mainfile(filepath=str(out/'v05/Metz_800_ans_v05.blend'))
scene=bpy.context.scene
scene.frame_set(96)
matrix=scene.camera.matrix_world.copy()
lens=scene.camera.data.lens
bpy.ops.wm.open_mainfile(filepath=str(out/'v04/Metz_800_ans_v04.blend'))
s=bpy.context.scene
s.camera.matrix_world=matrix
s.camera.data.lens=lens
s.render.resolution_x=960
s.render.resolution_y=800
s.cycles.samples=16
s.cycles.max_bounces=4
s.render.filepath=str(out/'v05/avant.png')
bpy.ops.render.render(write_still=True)
