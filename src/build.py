"""Original procedural architectural study. Run in Blender, no external assets."""
import bpy, math, random, os, sys
from mathutils import Vector
from collections import defaultdict
from math import sin, cos, pi, sqrt
from pathlib import Path
random.seed(1220)
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
for d in bpy.data.materials: bpy.data.materials.remove(d)
S=bpy.context.scene
S.unit_settings.system='METRIC'
def material(name, color, rough=.78, metallic=0, noise=False):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    nd=m.node_tree.nodes; bs=nd.get("Principled BSDF")
    bs.inputs["Base Color"].default_value=(*color,1); bs.inputs["Roughness"].default_value=rough; bs.inputs["Metallic"].default_value=metallic
    if noise:
        n=nd.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=5; n.inputs['Detail'].default_value=3
        ramp=nd.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].position=.15; ramp.color_ramp.elements[0].color=(*(c*.69 for c in color),1)
        ramp.color_ramp.elements[1].position=.85; ramp.color_ramp.elements[1].color=(*(min(1,c*1.22) for c in color),1)
        link=m.node_tree.links; link.new(n.outputs['Fac'],ramp.inputs[0]); link.new(ramp.outputs[0],bs.inputs['Base Color'])
        b=nd.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.21; b.inputs['Distance'].default_value=.11; link.new(n.outputs['Fac'],b.inputs['Height']); link.new(b.outputs[0],bs.inputs['Normal'])
    return m
stone=[material('Jaumont %02d'%i,(.58+k,.40+k*.9,.20+k*.65),noise=True) for i,k in enumerate([0,.045,-.045,.085,-.075])]
trim=material('Pierre sculptée claire',(.73,.55,.31),noise=True)
dark=material('Joints et ombres',(.21,.16,.095),noise=True)
roof=material('Ardoise patinée',(.095,.12,.14),.7,noise=True)
roofline=material('Ardoise nervures',(.16,.18,.19))
glass=[material('Vitrail '+n,c,.29,.15) for n,c in [('bleu',(.055,.10,.19)),('ambre',(.35,.15,.035)),('rouge',(.19,.035,.038)),('vert',(.045,.15,.12)),('nuit',(.018,.035,.047))]]
for m in glass[:-1]:
    bs=m.node_tree.nodes.get('Principled BSDF'); bs.inputs['Emission Color'].default_value=m.diffuse_color; bs.inputs['Emission Strength'].default_value=.2
ground=material('Sol place minéral',(.24,.23,.20),noise=True)
pave=[material('Pavé '+str(i),(.30+i*.022,.28+i*.02,.25+i*.02),noise=True) for i in range(4)]
timber=material('Chêne',(.27,.12,.047),noise=True); metal=material('Ferronnerie',(.12,.10,.08),.5,.4)
houses=[material('Enduit '+str(i),c,noise=True) for i,c in enumerate([(.53,.43,.32),(.69,.61,.48),(.47,.37,.28),(.61,.51,.36)])]
trees=material('Feuillage',(.16,.22,.11),noise=True)
# Mesh batching: each phase / material becomes one editable object.
batches=defaultdict(lambda:[[],[]])
phase_names=['Place et fondations','Nef - étude médiévale','Tours latérales','Transept et chevet','Toiture et finitions','Ville - évocation contemporaine']
def mesh(v,f,mat,phase):
    vv,ff=batches[(phase,mat.name)]; n=len(vv); vv.extend(v); ff.extend(tuple(x+n for x in p) for p in f)
def box(x,y,z,dx,dy,dz,mat=trim,phase=1):
    v=[(x+a*dx/2,y+b*dy/2,z+c*dz/2) for c in (-1,1) for b in (-1,1) for a in (-1,1)]
    mesh(v,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],mat,phase)
def beam(a,b,r,mat=trim,phase=1,n=8,r2=None):
    a,b=Vector(a),Vector(b); axis=(b-a).normalized()
    u=axis.cross(Vector((0,0,1)))
    if u.length<.01: u=axis.cross(Vector((0,1,0)))
    u.normalize(); v=axis.cross(u); r2=r if r2 is None else r2
    pts=[tuple(o + rr*(cos(i*2*pi/n)*u+sin(i*2*pi/n)*v)) for o,rr in ((a,r),(b,r2)) for i in range(n)]
    mesh(pts,[tuple(range(n-1,-1,-1)),tuple(range(n,n*2))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],mat,phase)
def polyline(points,r,mat,phase,n=6):
    for a,b in zip(points,points[1:]): beam(a,b,r,mat,phase,n)
def wall(x,y,z,dx,dy,dz,phase):
    box(x,y,z,dx,dy,dz,stone[0],phase)
def gable(x,y,z,width,length,rise,mat,phase):
    a=x-width/2;b=x+width/2;c=y-length/2;d=y+length/2
    mesh([(a,c,z),(b,c,z),(x,c,z+rise),(a,d,z),(b,d,z),(x,d,z+rise)],[(0,1,2),(3,5,4),(0,3,4,1),(0,2,5,3),(1,4,5,2)],mat,phase)
def cross_gable(x,y,z,width,length,rise,mat,phase):
    a=x-length/2;b=x+length/2;c=y-width/2;d=y+width/2
    mesh([(a,c,z),(a,d,z),(a,y,z+rise),(b,c,z),(b,d,z),(b,y,z+rise)],[(0,2,1),(3,4,5),(0,1,4,3),(0,3,5,2),(1,2,5,4)],mat,phase)
def pinn(x,y,z,w,h,phase):
    box(x,y,z+.25,w*1.25,w*1.25,.5,trim,phase)
    box(x,y,z+h*.25,w,w,h*.48,stone[1],phase)
    beam((x,y,z+h*.48),(x,y,z+h),w*.69,trim,phase,4,.02)
    beam((x,y,z+h),(x,y,z+h+.75),.10,trim,phase,6,.02)
# Pointed lancet. Flat glass polygon with layered mullions/tracery. u axis in facade direction.
def lancet(center,u,w,h,phase,detail=True):
    o=Vector(center); u=Vector((*u,0)) if len(u)==2 else Vector(u); v=Vector((0,0,1))
    # outward direction is encoded in the prepositioned facade.
    left=-w/2; right=w/2; spring=h*.70; rise=h-spring
    pts=[(left,0),(right,0),(right,spring)]
    pts += [(right*(1-t),spring+rise*(2*t-t*t)) for t in [i/10 for i in range(1,11)]]
    pts += [(left*t,spring+rise*(1-t*t)) for t in [i/10 for i in range(1,11)]]
    pts.append((left,0))
    def p(a,b): return tuple(o+u*a+v*b)
    sill=[p(*q) for q in pts]
    mesh(sill,[tuple(range(len(sill)-1))],glass[4],phase)
    polyline(sill,.16 if detail else .11,trim,phase)
    for k in range(3 if detail else 1):
        a=(-.32+k*.32)*w if detail else 0
        half=w*.13 if detail else w*.33
        for j in range(7):
            zz=.18+j*(spring-.24)/7; zz2=zz+(spring-.24)/7-.045
            mesh([p(a-half,zz),p(a+half,zz),p(a+half,zz2),p(a-half,zz2)],[(0,1,2,3)],glass[(j+k)%4],phase)
        if detail: beam(p(a-half-.025,.05),p(a-half-.025,spring),.06,trim,phase,5)
    beam(p(0,0),p(0,h*.84),.09,trim,phase,6)
    if detail:
        r=w*.16; pts2=[p(r*cos(t*2*pi/20),spring+rise*.37+r*sin(t*2*pi/20)) for t in range(21)]
        polyline(pts2,.055,trim,phase)
def rose(center,u,r,phase):
    o=Vector(center); u=Vector((*u,0)) if len(u)==2 else Vector(u); z=Vector((0,0,1))
    def p(a,b): return tuple(o+u*a+z*b)
    ring=[p(r*cos(i*2*pi/48),r*sin(i*2*pi/48)) for i in range(49)]
    mesh(ring[:-1],[tuple(range(48))],glass[4],phase); polyline(ring,.22,trim,phase)
    for i in range(16):
        t=i*2*pi/16; t2=t+pi/8; r0=r*.24
        wedge=[p(r0*cos(t),r0*sin(t)),p(r*.9*cos(t+.05),r*.9*sin(t+.05)),p(r*.9*cos(t2-.05),r*.9*sin(t2-.05)),p(r0*cos(t2),r0*sin(t2))]
        mesh(wedge,[(0,1,2,3)],glass[i%4],phase)
        beam(p(r0*cos(t),r0*sin(t)),p(r*cos(t),r*sin(t)),.095,trim,phase)
    polyline([p(r*.24*cos(i*2*pi/32),r*.24*sin(i*2*pi/32)) for i in range(33)],.12,trim,phase)
# Broad square and base
box(0,0,-1.5,340,330,2,ground,0)
box(0,-5,-.35,47,137,.7,stone[2],0)
for i in range(-31,32):
  for j in range(-34,35):
    x=i*3.4+(j%2)*1.7;y=j*3.4
    if abs(x)<25 and -64<y<62: continue
    box(x,y,-.44,3.32,3.32,.19,random.choice(pave),0)
for i in range(3):
    box(0,-61-i*.6,.13-i*.10,43+i*1.2,2.4+i*1.2,.35,trim,0)
# nave central, lower aisle, 9 repetitive bays
wall(0,-20,22,18.6,80,44,1)
for side in [-1,1]:
    wall(side*13.4,-20,10.5,9,80,21,1)
    for i in range(9):
        y=-55+i*8.6
        lancet((side*9.34,y,24.5),(0,1,0),6.5,17.2,1)
        lancet((side*17.94,y,4.0),(0,1,0),5.6,14.4,1)
        for z in [3.2,20.8,23.2,43.6]:
            box(side*(9.6 if z>22 else 18.1),y,z,.7,8.6,.45,trim,1)
        # buttresses and finely scaled masonry
        yy=y-4.3
        box(side*20.2,yy,10.0,2.9,2.7,20,stone[2],1)
        for h in [4.5,10,16.8,20.4]:
            box(side*20.2,yy,h,3.15,3,.48,trim,1)
        pinn(side*20.2,yy,20.6,1.45,7,1)
        box(side*9.7,yy,34,1.5,1.2,21,stone[1],1)
        pinn(side*9.7,yy,44,1.05,4,1)
        # flying buttress with sloped rail, under curved stone supports
        for k in range(12):
            t=k/12;t2=(k+1)/12
            x=side*(10+t*10);xx=side*(10+t2*10)
            top=41-t*15;top2=41-t2*15
            bottom=top-(1.4+3.1*sin(pi*t));bottom2=top2-(1.4+3.1*sin(pi*t2))
            mesh([(x,yy-.42,top),(x,yy+.42,top),(x,yy-.42,bottom),(x,yy+.42,bottom),(xx,yy-.42,top2),(xx,yy+.42,top2),(xx,yy-.42,bottom2),(xx,yy+.42,bottom2)],[(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3),(0,1,3,2),(4,6,7,5)],stone[1],1)
        for n in range(11):
            z=1.5+n*1.65
            box(side*17.91,y,z,.025,8.25,.045,dark,1)
    # lean-to roofs aisle
    x0=side*9;y0=-60;y1=20;x1=side*18
    mesh([(x0,y0,26),(x1,y0,22),(x1,y1,22),(x0,y1,26)],[(0,1,2,3)],roof,4)
# front facade; rose, pointed portal
wall(0,-60,23,20,2.2,46,1)
for side in [-1,1]:
    box(side*10,-61,24,2.1,2.6,48,stone[1],1)
    pinn(side*10,-61,48,1.8,9,1)
    lancet((side*6.6,-61.15,10),(1,0,0),4,15,1)
rose((0,-61.18,34),(1,0,0),7.2,1)
lancet((0,-61.2,0),(1,0,0),8.7,19,1)
for i in range(4):
    # portal nesting via beam arches
    w=5+i*.62; h=13+i*1.5; y=-61.45-i*.29
    points=[(-w,y,0),(-w,y,h*.62)]+[(-w*(1-t),y,h*.62+h*.38*(2*t-t*t)) for t in [j/12 for j in range(1,13)]]+[(w*t,y,h-h*.38*t*t) for t in [j/12 for j in range(1,13)]]+[(w,y,0)]
    polyline(points,.25,trim,1)
for z in [21,25,43,46]: box(0,-61.25,z,21,.9,.72,trim,1)
gable(0,-59.6,46,20,2.4,11,stone[1],1)
# lateral towers, unlike two west facade towers
for side,height in [(1,88),(-1,69)]:
    x=side*17.3;y=-31;w=12.4
    wall(x,y,28,w,w,56,2)
    for z in [5,20,35,48,55.8]: box(x,y,z,w+1,w+1,.75,trim,2)
    for sx in [-1,1]:
      for sy in [-1,1]:
        xx=x+sx*(w/2-.45);yy=y+sy*(w/2-.45)
        box(xx,yy,29,1.35,1.35,58,stone[1],2);pinn(xx,yy,56,1.25,8,2)
    for z,h in [(6,12),(23,11),(37,15)]:
      for s in [-1,1]:
        lancet((x+s*(w/2+.03),y,z),(0,1,0),5.9,h,2)
        lancet((x,y+s*(w/2+.03),z),(1,0,0),5.9,h,2)
    top=67 if side==1 else 60
    beam((x,y,56),(x,y,top),5.5,stone[1],2,8,4.1)
    for j in range(8):
        t=j*pi/4; pinn(x+4.4*cos(t),y+4.4*sin(t),top-2,.66,4.5,2)
    beam((x,y,top),(x,y,height-2),4.3,stone[1],2,8,.13)
    for j in range(8):
        t=j*pi/4; a=(x+4.32*cos(t),y+4.32*sin(t),top);b=(x+.1*cos(t),y+.1*sin(t),height-2)
        beam(a,b,.12,trim,2,5)
    beam((x,y,height-2),(x,y,height),.13,metal,2)
    beam((x-.9,y,height-1),(x+.9,y,height-1),.1,metal,2)
# transept across nave and choir
wall(0,22,22,58,21,44,3)
for side in [-1,1]:
    xx=side*29.04
    for yy in [17.5,26.5]: lancet((xx,yy,4),(0,1,0),7,16,3); lancet((xx,yy,24),(0,1,0),7,17,3)
    rose((xx+side*.12,22,34),(0,1,0),5.2,3)
    for yy in [11.5,32.5]:
        box(side*29,yy,23,2,2.5,46,stone[1],3);pinn(side*29,yy,46,1.3,8,3)
    for yy in [11.3,32.7]:
        for x in [side*14,side*23]: lancet((x,yy,6),(1,0,0),6,14,3);lancet((x,yy,25),(1,0,0),6,15,3)
cross_gable(0,22,44.2,22,60,13,roof,4)
# choir from y32 to y46 and polygonal apse
wall(0,40,22,18.6,16,44,3)
for side in [-1,1]:
    wall(side*13,40,10,9,16,20,3)
    for y in [36.8,44.1]:
        lancet((side*9.34,y,24),(0,1,0),6.2,17.8,3);lancet((side*17.54,y,4),(0,1,0),6.2,14,3)
# half-round polygonal apse, walls plane tangents
for radius,h in [(9.3,44),(17.4,21)]:
    cy=47.8; ts=[i*pi/8 for i in range(9)]
    verts=[(radius*cos(t),cy+radius*sin(t),z) for z in [0,h] for t in ts]
    mesh(verts,[(i,i+1,i+10,i+9) for i in range(8)],stone[0],3)
    for i in range(8):
        t=(ts[i]+ts[i+1])/2; r=radius*cos(pi/16)+.07
        lancet((r*cos(t),cy+r*sin(t),h*.53 if h>30 else 3),(-sin(t),cos(t),0),radius*.32,h*.39 if h>30 else 15,3)
        pinn(radius*cos(ts[i]),cy+radius*sin(ts[i]),h-.3,1.0,4,3)
        box(radius*cos(ts[i]),cy+radius*sin(ts[i]),h/2,1.3,1.3,h,trim,3)
    rv=[(radius*cos(t),cy+radius*sin(t),h) for t in ts]+[(0,cy,h+(13 if h>30 else 4))]
    mesh(rv,[(i,i+1,9) for i in range(8)],roof,4)
gable(0,-6,44.1,19.8,108,13,roof,4)
for y in range(-59,48,3):
    for side in [-1,1]:
        beam((0,y,57.1),(side*9.95,y,44.2),.045,roofline,4,4)
beam((0,-60,57.2),(0,48,57.2),.15,roofline,4)
# restrained urban context, a surrounding block, no claim of historical survey.
for side in [-1,1]:
  for i in range(10):
    x=side*(54+random.uniform(-3,4)); y=-91+i*17
    h=random.uniform(10,18);w=random.uniform(12,17);d=random.uniform(13,16)
    box(x,y,h/2,w,d,h,random.choice(houses),5)
    gable(x,y,h,w+1,d+.8,4,roof,5)
    for k in range(3):
      for l in range(3):
        box(x-side*(w/2+.025),y+(l-1)*d*.26,3.2+k*(h-5)/3,.06,1.45,2,glass[4],5)
for i in range(8):
    x=-73+i*20;y=85;h=random.uniform(10,18)
    box(x,y,h/2,16,17,h,random.choice(houses),5);gable(x,y,h,17,18,4,roof,5)
# tasteful lamps and low bollards around plaza
for x in [-30,30]:
    for y in range(-58,61,15):
        beam((x,y,0),(x,y,3.7),.12,metal,5); box(x,y,3.9,.51,.51,.6,glass[1],5); beam((x,y,4.2),(x,y,4.55),.45,metal,5,4,.01)
# create collections
cols={}
for i,name in enumerate(phase_names):
    col=bpy.data.collections.new('%02d | %s'%(i,name));S.collection.children.link(col);cols[i]=col
for (phase,mname),(verts,faces) in batches.items():
    me=bpy.data.meshes.new(mname+'_'+str(phase));me.from_pydata(verts,[],faces);me.update()
    ob=bpy.data.objects.new(mname+'_'+str(phase),me); cols[phase].objects.link(ob);ob.data.materials.append(bpy.data.materials[mname]);ob['phase']=phase
# Add a gentle beveled edge via geometry where possible; preserve batching for CPU.
# cinematic lighting and camera
world=bpy.data.worlds.new('Ciel bleu de Lorraine'); S.world=world;world.use_nodes=True
bg=world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.48,.63,.87,1);bg.inputs[1].default_value=.62
def sun(name,rot,energy,color):
    d=bpy.data.lights.new(name,'SUN');d.energy=energy;d.color=color;d.angle=.10
    ob=bpy.data.objects.new(name,d);S.collection.objects.link(ob);ob.rotation_euler=rot
sun('Soleil - fin de journée',(math.radians(42),math.radians(-38),math.radians(-35)),3.2,(1,.79,.55))
sun('Lumière du ciel',(math.radians(-38),math.radians(20),math.radians(25)),.65,(.58,.72,1))
camd=bpy.data.cameras.new('Caméra aérienne');cam=bpy.data.objects.new('Caméra aérienne',camd);S.collection.objects.link(cam); S.camera=cam
camd.lens=39;camd.clip_end=1200
def aim(loc,target):
    cam.location=loc;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler()
aim((138,-170,108),(0,-5,33))
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=16;S.cycles.use_denoising=False;S.cycles.samples=64
S.render.resolution_x=1280;S.render.resolution_y=720;S.render.resolution_percentage=100
S.render.image_settings.file_format='PNG';S.render.fps=24
S.view_settings.view_transform='AgX'
S.render.threads_mode='FIXED';S.render.threads=8
S['note']='Concept architectural procédural, non mesuré. Les phases sont des repères visuels et non une restitution historique vérifiée.'
S['project']='Metz, 800 ans de lumière'
S.frame_start=1;S.frame_end=240
# Static beauty plus camera orbit timeline. Construction phases will be studied separately.
for frame,loc in [(1,(138,-170,108)),(240,(180,-108,102))]:
    aim(loc,(0,-5,33));cam.keyframe_insert(data_path='location',frame=frame);cam.keyframe_insert(data_path='rotation_euler',frame=frame)
for fc in cam.animation_data.action.fcurves:
    for kp in fc.keyframe_points:kp.interpolation='LINEAR'
S.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'Metz_800_ans.blend'))
S.render.filepath=str(OUT/'Metz_800_ans_apercu.png')
bpy.ops.render.render(write_still=True)
print('COMPLETE',len(bpy.data.objects),sum(len(me.vertices) for me in bpy.data.meshes))
