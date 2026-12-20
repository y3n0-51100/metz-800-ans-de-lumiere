"""Metz 800 ans — architectural and light study v0.2.
Standalone, original procedural Blender scene; no third party models.
The local y axis runs from principal portal to choir. Dimensions are indicative.
"""
from pathlib import Path
from collections import defaultdict
import bpy, math, random, json, time
from math import sin, cos, pi, sqrt
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'outputs'/'v02';OUT.mkdir(parents=True,exist_ok=True)
random.seed(1220)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
for d in list(bpy.data.materials):bpy.data.materials.remove(d)
s=bpy.context.scene
s.unit_settings.system='METRIC'
def mat(name,c,rough=.75,metal=0,texture=False,emission=0):
    m=bpy.data.materials.new(name);m.diffuse_color=(*c,1);m.use_nodes=True
    nd=m.node_tree.nodes;lk=m.node_tree.links;bs=nd.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=(*c,1);bs.inputs['Roughness'].default_value=rough;bs.inputs['Metallic'].default_value=metal
    if emission:
        bs.inputs['Emission Color'].default_value=(*c,1);bs.inputs['Emission Strength'].default_value=emission
    if texture:
        tex=nd.new('ShaderNodeTexCoord');noise=nd.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=1.8;noise.inputs['Detail'].default_value=4.2
        lk.new(tex.outputs['Object'],noise.inputs['Vector'])
        ramp=nd.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].position=.16;ramp.color_ramp.elements[0].color=(*(x*.50 for x in c),1);ramp.color_ramp.elements[1].position=.83;ramp.color_ramp.elements[1].color=(*(min(1,x*1.25) for x in c),1)
        lk.new(noise.outputs['Fac'],ramp.inputs[0]);lk.new(ramp.outputs[0],bs.inputs['Base Color'])
        fine=nd.new('ShaderNodeTexNoise');fine.inputs['Scale'].default_value=15;fine.inputs['Detail'].default_value=3;lk.new(tex.outputs['Object'],fine.inputs['Vector'])
        bump=nd.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.23;bump.inputs['Distance'].default_value=.035;lk.new(fine.outputs['Fac'],bump.inputs['Height']);lk.new(bump.outputs['Normal'],bs.inputs['Normal'])
    return m
stone=[mat('Jaumont | nuance '+str(i),(.48+k,.31+k*.82,.145+k*.52),texture=True) for i,k in enumerate([0,.045,-.045,.075,-.075])]
trim=mat('Jaumont | moulures',(.57,.40,.19),texture=True)
pale=mat('Voûtes | calcaire clair',(.57,.48,.35),texture=True)
mortar=mat('Mortier',(.25,.21,.15),texture=True)
copper=mat('Cuivre vert | patine',(.045,.15,.115),.78,.18,True)
seam=mat('Cuivre | joints debout',(.07,.20,.16),.72,.25,True)
lead=mat('Plomb des verrières',(.035,.035,.038),.6,.6)
glass=[mat('Verre | '+n,c,.31,.06,False,.04) for n,c in [('lapis',(.015,.045,.18)),('rubis',(.19,.012,.015)),('or',(.31,.14,.012)),('bleu ciel',(.032,.15,.23)),('émeraude',(.023,.16,.065)),('ivoire',(.34,.29,.16)),('violet',(.09,.025,.13))]]
shade=mat('Ouvertures | ombre',(.018,.012,.008))
wood=mat('Chêne sombre',(.14,.062,.025),texture=True)
slate=mat('Ardoise urbaine',(.065,.085,.099),texture=True)
tile=mat('Tuile ancienne',(.28,.11,.06),texture=True)
soil=mat('Place minérale',(.33,.31,.27),texture=True)
pavers=[mat('Pavé '+str(i),(.24+i*.024,.23+i*.02,.20+i*.018),texture=True) for i in range(5)]
plaster=[mat('Enduit '+str(i),c,texture=True) for i,c in enumerate([(.53,.42,.29),(.64,.55,.42),(.45,.32,.19),(.70,.61,.47)])]
B=defaultdict(lambda:[[],[]])
COL=['01 Maçonnerie / nef','02 Charpente / cuivre','03 Tours et flèches','04 Chœur et transept','05 Verrières et plomb','06 Mobilier et pavement','07 Contexte urbain']
def mesh(v,f,m,q):
    vv,ff=B[(q,m.name)];i=len(vv);vv.extend(v);ff.extend(tuple(i+j for j in p) for p in f)
def box(x,y,z,dx,dy,dz,m=trim,q=0):
    if min(dx,dy,dz)<=0:return
    v=[(x+a*dx/2,y+b*dy/2,z+c*dz/2) for c in (-1,1) for b in (-1,1) for a in (-1,1)]
    mesh(v,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],m,q)
def rod(a,b,r,m=trim,q=0,n=8,r2=None):
    a,b=Vector(a),Vector(b)
    if (b-a).length<1e-6:return
    d=(b-a).normalized();u=d.cross(Vector((0,0,1)))
    if u.length<.01:u=d.cross(Vector((0,1,0)))
    u.normalize();v=d.cross(u);r2=r if r2 is None else r2
    pts=[tuple(o+rr*(cos(i*2*pi/n)*u+sin(i*2*pi/n)*v)) for o,rr in ((a,r),(b,r2)) for i in range(n)]
    mesh(pts,[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],m,q)
def line(pts,r,m=trim,q=0,n=6):
    for a,b in zip(pts,pts[1:]):rod(a,b,r,m,q,n)
def prism(poly,o,u,depth,m,q):
    o=Vector(o);u=Vector(u);n=Vector((-u.y,u.x,0));z=Vector((0,0,1));L=len(poly)
    v=[tuple(o+u*a+z*b+n*t) for t in (-depth/2,depth/2) for a,b in poly]
    mesh(v,[tuple(range(L-1,-1,-1)),tuple(range(L,L*2))]+[(i,(i+1)%L,(i+1)%L+L,i+L) for i in range(L)],m,q)
def coord(o,u,a,b,offset=0):
    return tuple(Vector(o)+Vector(u)*a+Vector((0,0,b))+Vector((-u[1],u[0],0))*offset)
def arch_height(x,w,h,spring):
    # pointed arch made of two circular branches meeting at the apex.
    a=w/2;rise=h-spring;c=(rise*rise-a*a)/(2*a)
    r=a+c
    return spring+sqrt(max(0,r*r-(abs(x)+c)**2))
def arch_path(w,h,spring,steps=24):
    return [(-w/2+i*w/steps,arch_height(-w/2+i*w/steps,w,h,spring)) for i in range(steps+1)]
def arch_ring(o,u,w,h,spring,thick,depth,m,q):
    inner=arch_path(w,h,spring)
    outer=arch_path(w+2*thick,h+thick,spring)
    for i in range(len(inner)-1):
        prism([inner[i],inner[i+1],outer[i+1],outer[i]],o,u,depth,m,q)
    for sign in (-1,1):
        a=sign*w/2;b=sign*(w/2+thick);prism([(a,0),(b,0),(b,spring),(a,spring)],o,u,depth,m,q)
def opening_wall(o,u,span,top,w,h,spring,depth,m,q,base=0):
    # leaves a real empty pointed opening below arch; no opaque backing.
    left=-span/2;right=span/2; a=w/2
    for p in [[(left,base),(-a,base),(-a,top),(left,top)],[(a,base),(right,base),(right,top),(a,top)]]:
        prism(p,o,u,depth,m,q)
    path=arch_path(w,h,spring)
    for a,b in zip(path,path[1:]):
        prism([a,b,(b[0],top),(a[0],top)],o,u,depth,m,q)
def quatre(o,u,r,q=4,off=0):
    pts=[]
    for i in range(49):
        a=2*pi*i/48; rr=r*(.78+.22*cos(4*a));pts.append(coord(o,u,rr*cos(a),rr*sin(a),off))
    line(pts,.075,trim,q,6)
def pane(o,u,w,h,spring,q=4,columns=4):
    # individual coloured glass polygons in an actual opening; random but repeatable;
    # small lead cames and carved tracery are original geometric patterns.
    step=w/columns
    for i in range(columns):
        a=-w/2+i*step+.062;b=a+step-.124
        zmax=min(arch_height(a,w,h,spring),arch_height(b,w,h,spring))-.055
        rows=max(2,int(zmax/.62))
        for j in range(rows):
            z1=j*zmax/rows+.035;z2=(j+1)*zmax/rows-.035
            mid=(a+b)/2
            c=glass[(i*3+j+random.randrange(3))%len(glass)]
            prism([(a,z1),(mid,(z1+z2)/2),(a,z2)],o,u,.035,c,q)
            prism([(a,z1),(b,z1),(b,z2),(a,z2)],o,u,.024,lead,q)
            prism([(a+.018,z1+.018),(b-.018,z1+.018),(b-.018,z2-.018),(a+.018,z2-.018)],o,u,.043,c,q)
            # diamond came
            line([coord(o,u,mid,z1),coord(o,u,b,(z1+z2)/2),coord(o,u,mid,z2),coord(o,u,a,(z1+z2)/2),coord(o,u,mid,z1)],.014,lead,q,4)
        if i:rod(coord(o,u,a-.062,0),coord(o,u,a-.062,arch_height(a-.062,w,h,spring)),.115,trim,q)
    arch_ring(o,u,w,h,spring,.19,.38,trim,q)
    # upper tracery: paired smaller pointed arches under the principal arch
    for i in range(columns):
        x=-w/2+(i+.5)*step; ht=min(h-.4,spring+1.6)
        o2=coord(o,u,x,max(0,spring-2.0))
        arch_ring(o2,u,step*.76,ht-(spring-2.0),1.25,.085,.22,trim,q)
    quatre(coord(o,u,0,spring+(h-spring)*.45),u,min(w*.17,(h-spring)*.28),q)
def rose(o,u,r,q=4):
    ring=[(r*cos(t*2*pi/72),r*sin(t*2*pi/72)) for t in range(72)]
    prism(ring,o,u,.05,lead,q)
    for i in range(24):
        a=i*pi/12;b=(i+1)*pi/12
        for low,high in [(r*.16,r*.50),(r*.52,r*.91)]:
            p=[(low*cos(a+.016),low*sin(a+.016)),(high*cos(a+.016),high*sin(a+.016)),(high*cos(b-.016),high*sin(b-.016)),(low*cos(b-.016),low*sin(b-.016))]
            prism(p,o,u,.10,glass[(i+int(low*10))%len(glass)],q)
        rod(coord(o,u,r*.13*cos(a),r*.13*sin(a)),coord(o,u,r*.98*cos(a),r*.98*sin(a)),.11,trim,q)
        t=(a+b)/2;quatre(coord(o,u,r*.72*cos(t),r*.72*sin(t)),u,r*.09,q)
    for rr in [r,r*.53,r*.15]:
        line([coord(o,u,rr*cos(t*2*pi/72),rr*sin(t*2*pi/72)) for t in range(73)],.17,trim,q)
def pinnacle(x,y,z,w,h,q):
    box(x,y,z+.25,w*1.3,w*1.3,.5,trim,q);box(x,y,z+h*.22,w,w,h*.4,stone[1],q)
    rod((x,y,z+h*.42),(x,y,z+h),w*.73,trim,q,4,.025)
    for i in range(4):
        t=i*pi/2
        for k in range(4):
            zz=z+h*(.48+k*.115);rr=w*(.60-k*.115)
            rod((x+rr*cos(t),y+rr*sin(t),zz),(x+(rr+.20)*cos(t),y+(rr+.20)*sin(t),zz+.23),.11,trim,q,5,.03)
    rod((x,y,z+h),(x,y,z+h+.55),.11,trim,q,6,.02)
def pillar(x,y,h,q=0,r=.86):
    rod((x,y,0),(x,y,.45),r*1.45,trim,q,12)
    rod((x,y,.45),(x,y,1.05),r*1.25,stone[1],q,12,r)
    rod((x,y,1.05),(x,y,h-.5),r,stone[0],q,12)
    for i in range(8):
        t=i*pi/4;xx=x+r*.78*cos(t);yy=y+r*.78*sin(t);rod((xx,yy,.8),(xx,yy,h),r*.24,trim,q,8)
    rod((x,y,h-.5),(x,y,h+.18),r*1.2,trim,q,12,r*1.45)
def vault(x,y,wx,wy,spring,peak,q=0):
    # groin-like surfaces and diagonal ribs. 4 true ceiling panels, original geometry.
    n=16;v=[]
    def f(u,v):return spring+(peak-spring)*sqrt(max(0,1-min(abs(u),abs(v))**2))
    for j in range(n+1):
        v0=-1+2*j/n
        for i in range(n+1):
            u0=-1+2*i/n;v.append((x+u0*wx/2,y+v0*wy/2,f(u0,v0)))
    fs=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]
    mesh(v,fs,pale,q)
    for sign in [-1,1]:
        pts=[(x+t*wx/2,y+sign*t*wy/2,f(t,t)-.12) for t in [-1+2*j/32 for j in range(33)]]
        line(pts,.23,trim,q,8)
    for sign in [-1,1]:
        pts=[(x+t*wx/2,y+sign*wy/2,spring+(peak-spring)*sqrt(max(0,1-t*t))-.10) for t in [-1+2*j/32 for j in range(33)]]
        line(pts,.19,trim,q,8)
        pts=[(x+sign*wx/2,y+t*wy/2,spring+(peak-spring)*sqrt(max(0,1-t*t))-.10) for t in [-1+2*j/32 for j in range(33)]]
        line(pts,.16,trim,q,8)
    rod((x,y,peak-.48),(x,y,peak+.05),.47,trim,q,12,.28)
def roof_gable(y0,y1,half,z,rise,q=1,x0=0):
    for sg in (-1,1):
        mesh([(x0,y0,z+rise),(x0+sg*half,y0,z),(x0+sg*half,y1,z),(x0,y1,z+rise)],[(0,1,2,3)],copper,q)
        for j in range(int((y1-y0)/.9)+1):
            y=y0+j*.9
            rod((x0,y,z+rise+.025),(x0+sg*half,y,z+.025),.055,seam,q,4)
    rod((x0,y0,z+rise),(x0,y1,z+rise),.19,seam,q)
# footprint: principal portal -65, apse east up to +69. Eight nave bays
Y0=-63; Y1=17; STEP=(Y1-Y0)/8
NX=8.50; AX=16.50; TOP=43.0
box(0,0,-.45,1800,1800,.90,soil,6)
box(0,0,-.09,33.5,134,.20,mortar,5)
# floor, alternating pale and dark tiles, 1m procedural slab joints
for i in range(-16,17):
 for j in range(-62,66):
    if j>45 and abs(i)>13:continue
    box(i+.5,j+.5,.04,.97,.97,.09,pavers[(i+j)%5],5)
# main nave lower arcades, triforium, upper windows, exterior aisles
for side in [-1,1]:
 for j in range(9):
    y=Y0+j*STEP
    pillar(side*NX,y,12.0,0,.92)
    pillar(side*AX,y,13.4,0,.54)
    # clustered shafts to ribs of the high vault
    for d in [-.48,0,.48]:rod((side*(NX-.63),y+d,12.0),(side*(NX-.63),y+d,29.3),.20,trim,0)
    # external buttress with stepped courses and pinnacles
    box(side*18.4,y,6.6,3.8,2.1,13.2,stone[2],0)
    box(side*18.2,y,16.3,3.15,1.85,6.5,stone[1],0)
    for z in [1.0,5.1,11.9,13.4,19.5]:box(side*18.3,y,z,4.0 if z<13 else 3.45,2.35,.35,trim,0)
    pinnacle(side*18.2,y,19.65,1.55,7.1,0)
    box(side*9.17,y,32.8,1.35,1.10,20.4,stone[1],0)
    pinnacle(side*9.2,y,43,1.1,5,0)
    # double-curved flying buttresses, stone voussoirs
    for zz,fall in [(39.8,15.1),(34.5,12.2)]:
        path=[(side*(9.6+8.9*t), y, zz-fall*t+2.2*sin(pi*t)) for t in [i/20 for i in range(21)]]
        line(path,.48,stone[1],0,6);line([(x,y,z+.48) for x,y,z in path],.16,trim,0)
        for a,b in zip(path,path[1:]):
            rod((a[0],a[1],a[2]-.55),(a[0],a[1],a[2]+.3),.12,trim,0,4)
 for j in range(8):
    y=Y0+(j+.5)*STEP
    opening_wall((side*NX,y,0),(0,1,0),STEP,20,7.9,17.4,11.7,1.2,stone[0],0)
    arch_ring((side*NX,y,0),(0,1,0),7.9,17.4,11.7,.50,1.7,trim,0)
    # continuous triforium, blind recesses and fine arcade
    box(side*NX,y,20.5,1.10,STEP,1.0,stone[2],0)
    for k in range(5):
        yy=y+(k-2)*1.72
        for sg in [-1,1]:
            o=(side*NX+sg*.60,yy,21.0)
            prism([(-.69,0),(.69,0),(.69,1.85),(0,2.57),(-.69,1.85)],o,(0,1,0),.04,shade,0)
            arch_ring(o,(0,1,0),1.38,2.6,1.85,.13,.21,trim,0)
        box(side*NX,yy,22.35,.9,.20,2.7,trim,0)
    box(side*NX,y,24.0,1.32,STEP,.47,trim,0)
    # clerestory aperture 7m wide / 15.8m high
    o=(side*NX,y,24.25);opening_wall(o,(0,1,0),STEP,18.75,7.35,16.55,11.1,1.05,stone[0],0);pane(o,(0,1,0),7.35,16.55,11.1,4,4)
    # side aisle outer walls and windows
    box(side*AX,y,1.35,1.1,STEP,2.7,stone[0],0)
    o=(side*AX,y,2.7);opening_wall(o,(0,1,0),STEP,14.3,7.5,10.8,7.2,1.0,stone[0],0);pane(o,(0,1,0),7.5,10.8,7.2,4,4)
    for z in [2.4,14.1,16.85,24.2,42.7]:box(side*(AX if z<20 else NX),y,z,1.3,STEP,.28,trim,0)
    # aisle roof copper
    mesh([(side*9.0,y-STEP/2,22.2),(side*17.2,y-STEP/2,17.1),(side*17.2,y+STEP/2,17.1),(side*9.0,y+STEP/2,22.2)],[(0,1,2,3)],copper,1)
    for yy in [y-4.5+i for i in range(10)]:rod((side*9,yy,22.2),(side*17.2,yy,17.1),.05,seam,1,4)
    vault(side*12.5,y,8,STEP,9.3,14.1,0)
    # low continuous masonry plinth and varied block courses
    for k in range(8):box(side*17.08,y,k*.32+.35,.035,STEP-.18,.045,mortar,0)
for j in range(8):vault(0,Y0+(j+.5)*STEP,17,STEP,29.3,41.5,0)
roof_gable(Y0,48,9.55,43.0,16.7)
# west facade: real axial portal arch, lancet group beneath dominant rose, carved gable.
oy=Y0-.3;u=(1,0,0)
opening_wall((0,oy,0),u,19.2,18.5,6.3,13.5,8.5,1.5,stone[0],0)
for i in range(5):
    arch_ring((0,oy-.2-i*.23,0),u,6.4+i*.92,13.5+i*.80,8.5+i*.23,.26,.45,trim,0)
box(0,oy+.30,3.8,6.25,.25,7.6,wood,0)
for j in range(14):box(-2.95+j*.46,oy+.10,3.8,.06,.12,7.55,trim,0)
# sculptural niches and slender figures suggested by geometric drapery
for side in [-1,1]:
    for j in range(3):
        x=side*(4.1+j*.85);pinnacle(x,oy-.7,8.6,.55,2.4,0)
        rod((x,oy-1.0,2.1),(x,oy-1.0,4.25),.22,trim,0,8,.35);rod((x,oy-1.0,4.2),(x,oy-1.0,4.8),.24,trim,0,8,.16)
    box(side*10.15,oy,24.8,2.5,3.8,49.6,stone[1],0)
    pinnacle(side*10.15,oy,49.3,1.65,9.4,0)
    for z in range(5,48,5):box(side*10.15,oy,z,2.9,4.1,.22,trim,0)
    # outer aisle frontage
    o=(side*13.9,oy,2.5);opening_wall(o,u,7.0,15,4.5,11,7.3,1.1,stone[0],0);pane(o,u,4.5,11,7.3,4,3)
# high west facade, pointed large window: rose laid within, below vertical tracery
box(0,oy,19.1,19.2,1.5,1.2,stone[1],0)
o=(0,oy,20);opening_wall(o,u,19.2,24,14.8,22.5,17.0,1.4,stone[0],0)
# fill upper aperture with separate lancet row and rose backing
for i in range(6):
    x=(i-2.5)*2.36;pane((x,oy,20.15),u,2.18,7.2,4.9,4,2)
rose((0,oy-.08,34.8),u,7.0,4)
for z in [18.5,27.7,43.0]:box(0,oy,z,20.1,1.85,.31,trim,0)
prism([(-9.6,43),(9.6,43),(0,58.8)],(0,oy,0),u,1.25,stone[1],0)
for k in range(5):
    x=(k-2)*2.65;h=7.6-abs(k-2)*2.2
    arch_ring((x,oy-.67,44.0),u,1.55,h,h*.6,.13,.25,trim,0)
for side in [-1,1]:
    line([(side*9.7,oy-.8,43),(0,oy-.8,59.0)],.21,trim,0)
pinnacle(0,oy,58.4,.85,2.6,0)
# two unequal towers flanking the middle of nave; source height 88/69 m.
for side,height in [(1,88.0),(-1,69.0)]:
    x=side*17.4;y=-32.7;w=11.6;top=63 if side==1 else 58
    box(x,y,25,w,w,50,stone[0],2)
    for zz in [3.4,16.3,23.5,36.4,45.0,50.0]:
        box(x,y,zz,w+.85,w+.85,.44,trim,2)
    for a in [-1,1]:
      for b in [-1,1]:
        xx=x+a*(w/2-.4);yy=y+b*(w/2-.4)
        box(xx,yy,25,1.8,1.8,50,stone[1],2);pinnacle(xx,yy,50,1.35,9.8,2)
        for zz in [8,18,29,39]:box(xx,yy,zz,2.05,2.05,.25,trim,2)
    for sg in [-1,1]:
      for o0,u0 in [((x+sg*(w/2+.03),y,0),(0,1,0)),((x,y+sg*(w/2+.03),0),(1,0,0))]:
        for z,h in [(5.0,10.7),(19.0,13.5),(37.0,11.6)]:
            o=coord(o0,u0,0,z);prism([(-2.8,0),(2.8,0),(2.8,h*.68),(0,h),(-2.8,h*.68)],o,u0,.05,shade,2)
            arch_ring(o,u0,5.6,h,h*.68,.28,.52,trim,2)
            # louvered panels in upper bell chambers
            for k in range(int(h/.48)):
                zz=k*.48+.2
                if zz<h*.70:rod(coord(o,u0,-2.62,zz),coord(o,u0,2.62,zz),.11,wood,2,4)
            for k in [-1,0,1]:
                rod(coord(o,u0,k*1.4,.1),coord(o,u0,k*1.4,h*.73),.10,trim,2)
    # eight-sided stone lantern, gallery and carved spire
    rod((x,y,50),(x,y,52),5.95,trim,2,8,5.1)
    for i in range(8):
        t=(i+.5)*pi/4;tt=(i+1.5)*pi/4
        a=(x+4.4*cos(t),y+4.4*sin(t),52);b=(x+4.4*cos(tt),y+4.4*sin(tt),52)
        rod(a,(a[0],a[1],top),.52,stone[1],2,8,.37);rod(a,b,.30,trim,2)
        mid=((a[0]+b[0])/2,(a[1]+b[1])/2);tang=Vector((b[0]-a[0],b[1]-a[1],0)).normalized()
        opening_wall((*mid,52),tuple(tang),(Vector(b)-Vector(a)).length,top-52,2.50,top-52-.7,(top-52)*.61,.64,stone[1],2)
        arch_ring((*mid,52),tuple(tang),2.50,top-52-.7,(top-52)*.61,.18,.36,trim,2)
        pinnacle(a[0],a[1],top-1,.60,4.7,2)
    for z in [52,top]:
      line([(x+4.75*cos(i*pi/4),y+4.75*sin(i*pi/4),z) for i in range(9)],.31,trim,2)
    rod((x,y,top),(x,y,height-1.10),3.68,stone[2],2,8,.08)
    for i in range(8):
        t=i*pi/4
        a=(x+4.75*cos(t),y+4.75*sin(t),top)
        b=(x+.12*cos(t),y+.12*sin(t),height-1.1);rod(a,b,.18,trim,2,8,.075)
        for k in range(1,8):
            f=k/8;rr=4.75*(1-f);zz=top+(height-1.1-top)*f
            p1=(x+rr*cos(t),y+rr*sin(t),zz);p2=(x+rr*cos(t+pi/4),y+rr*sin(t+pi/4),zz)
            rod(p1,p2,.11,trim,2,6)
            rod(p1,(x+(rr+.28)*cos(t),y+(rr+.28)*sin(t),zz+.35),.11,trim,2,5,.03)
    rod((x,y,height-1.2),(x,y,height),.12,lead,2);rod((x-.82,y,height-.55),(x+.82,y,height-.55),.085,lead,2)
# transept: cross arms with high stained window facing outward and real open space
for side in [-1,1]:
    x=side*25.8
    for yy in [18.0,36.0]:
        o=(side*17.0,yy,0);opening_wall(o,(1,0,0),17.5,43,12.2,37.5,25.5,1.25,stone[0],3);pane(o,(1,0,0),12.2,37.5,25.5,4,5)
    o=(x,27,0);opening_wall(o,(0,1,0),18.6,43,15.4,37.5,25.0,1.5,stone[0],3)
    pane(o,(0,1,0),15.4,37.5,25.0,4,6)
    for yy in [17.6,36.4]:
        box(x,yy,21.8,2.15,2.1,43.6,stone[1],3);pinnacle(x,yy,43.6,1.3,7.5,3)
    vault(side*17.0,27,17,18,29.3,41.5,3)
    # roof triangular end & copper
    prism([(-9.3,43),(9.3,43),(0,59.7)],o,(0,1,0),1.2,stone[1],3)
    for sg in [-1,1]:
        mesh([(side*8.6,27,59.7),(side*25.8,27,59.7),(side*25.8,27+sg*9.4,43),(side*8.6,27+sg*9.4,43)],[(0,1,2,3)],copper,1)
        for j in range(20):
            xx=side*(8.6+j*.90);rod((xx,27,59.7),(xx,27+sg*9.4,43),.055,seam,1,4)
vault(0,27,17,18,29.3,41.5,3)
# choir extends into polygonal chevet, high windows/small chapels.
for side in [-1,1]:
 for y in [40,48]:
    o=(side*NX,y,24.1);opening_wall(o,(0,1,0),8,18.9,6.5,16.9,11.8,1.1,stone[0],3);pane(o,(0,1,0),6.5,16.9,11.8,4,4)
    o=(side*NX,y,0);opening_wall(o,(0,1,0),8,24.1,6.5,17.2,11.8,1.15,stone[0],3);arch_ring(o,(0,1,0),6.5,17.2,11.8,.42,1.35,trim,3)
    o=(side*AX,y,2);opening_wall(o,(0,1,0),8,15,6,12,8.0,1.0,stone[0],3);pane(o,(0,1,0),6,12,8,4,3)
    pillar(side*NX,y-4,12,3,.8);vault(side*12.5,y,8,8,9.3,14.1,3)
for y in [40,48]:vault(0,y,17,8,29.3,41.5,3)
cy=52
for radius,upper in [(8.5,True),(16.5,False)]:
    for i in range(7):
        a=i*pi/7;b=(i+1)*pi/7;t=(a+b)/2
        p1=Vector((radius*cos(a),cy+radius*sin(a),0));p2=Vector((radius*cos(b),cy+radius*sin(b),0));p=(p1+p2)/2;u=tuple((p2-p1).normalized());span=(p2-p1).length
        z=24 if upper else 2;ht=19 if upper else 15;w=span*.78;h=ht*.88
        if upper:
            opening_wall(tuple(p),u,span,24,w,17,11.5,1.0,stone[0],3);arch_ring(tuple(p),u,w,17,11.5,.3,1.1,trim,3)
        else:prism([(-span/2,0),(span/2,0),(span/2,2),(-span/2,2)],tuple(p),u,1,stone[0],3)
        o=(p.x,p.y,z);opening_wall(o,u,span,ht,w,h,h*.66,1.0,stone[0],3);pane(o,u,w,h,h*.66,4,3)
        pillar(p1.x,p1.y,24 if upper else 17,3,.54)
        pinnacle(p1.x,p1.y,43 if upper else 17,.8,4.8,3)
        if upper:
            mesh([(p1.x,p1.y,43),(p2.x,p2.y,43),(0,cy,59.7)],[(0,1,2)],copper,1)
        else:
            mesh([(p1.x,p1.y,17),(p2.x,p2.y,17),(8.5*cos(b),cy+8.5*sin(b),24),(8.5*cos(a),cy+8.5*sin(a),24)],[(0,1,2,3)],copper,1)
        if upper:
            arc=[(p1.x*(1-t0),cy+(p1.y-cy)*(1-t0),29.3+12.2*sin(t0*pi/2)) for t0 in [k/18 for k in range(19)]]
            line(arc,.18,trim,3,8)
            mesh([(p1.x,p1.y,29.3),(p2.x,p2.y,29.3),(0,cy,41.5)],[(0,1,2)],pale,3)
# Nave furnishing and altar, no reproduction of existing artwork.
for side in [-1,1]:
 for y in range(-48,10,3):
    x=side*4.5;box(x,y,.56,4.55,.65,.16,wood,5); box(x,y+.34,1.05,4.55,.14,.95,wood,5)
    for xx in [x-2.0,x+2.0]:box(xx,y,.33,.15,.57,.60,wood,5)
box(0,37,.22,13,9,.35,trim,5);box(0,40,.72,8,3,.85,trim,5);box(0,40,1.25,8.4,3.2,.30,trim,5)
# urban massing only: keep the Place d'Armes flank open as a plaza.
for side in [-1,1]:
 for k in range(13):
    y=-95+k*15
    x=side*(56 if side==1 else 40)+random.uniform(-2,2);w=random.uniform(10,14);d=random.uniform(11,14);h=random.uniform(9,17)
    box(x,y,h/2,w,d,h,random.choice(plaster),6)
    # slate or clay roofs
    m=random.choice([slate,slate,tile]);a=x-w/2;b=x+w/2;c=y-d/2;e=y+d/2
    mesh([(a,c,h),(b,c,h),(x,c,h+3.3),(a,e,h),(b,e,h),(x,e,h+3.3)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],m,6)
    for z in [3.4,6.1,8.8,11.5,14.2]:
        if z>h-1:continue
        for yy in [y-d*.30,y,y+d*.30]:
            box(x-side*(w/2+.02),yy,z,.07,1.42,1.65,shade,6);box(x-side*(w/2+.06),yy,z-.86,.17,1.65,.13,trim,6)
# place paving and stone kerbs; muted background extension
for i in range(-24,25):
 for j in range(-28,29):
    x=i*2.7+(j%2)*1.35;y=j*2.7
    if abs(x)<28 and -68<y<70:continue
    box(x,y,.015,2.63,2.63,.045,random.choice(pavers),6)
for x in [32,38]:
 for y in range(-50,66,19):
    rod((x,y,0),(x,y,3.55),.10,lead,6);box(x,y,3.65,.45,.45,.52,glass[2],6);rod((x,y,3.95),(x,y,4.24),.32,lead,6,4,.025)
# materialize collections
cols={}
for i,name in enumerate(COL):
    c=bpy.data.collections.new(name);s.collection.children.link(c);cols[i]=c
for (q,name),(v,f) in B.items():
    me=bpy.data.meshes.new(name+'_'+str(q));me.from_pydata(v,[],f);me.update()
    ob=bpy.data.objects.new(name+'_'+str(q),me);cols[q].objects.link(ob);ob.data.materials.append(bpy.data.materials[name]);ob['layer']=COL[q]
# world and physical-ish lighting
world=bpy.data.worlds.new('Atmosphère de Lorraine');s.world=world;world.use_nodes=True
nd=world.node_tree.nodes;bg=nd.get('Background');sky=nd.new('ShaderNodeTexSky');sky.sky_type='NISHITA';sky.sun_elevation=math.radians(24);sky.sun_rotation=math.radians(128);sky.sun_disc=False;sky.altitude=.2;sky.air_density=1.05;sky.dust_density=2.3
bg.inputs[0].default_value=(.48,.63,.82,1);bg.inputs[1].default_value=.45
def light(name,typ,loc,energy,color,target=None,size=1):
    d=bpy.data.lights.new(name,typ);d.energy=energy;d.color=color
    if typ=='AREA':d.shape='DISK';d.size=size
    if typ=='SUN':d.angle=math.radians(4)
    ob=bpy.data.objects.new(name,d);s.collection.objects.link(ob);ob.location=loc
    if target is not None:ob.rotation_euler=(Vector(target)-ob.location).to_track_quat('-Z','Y').to_euler()
    return ob
sun=light('Soleil lorrain','SUN',(100,-115,130),3.6,(1,.80,.57),(0,0,0))
# interior window illumination: subtle motivated fill and colored patches rather than fake photo
interior=[]
for j,y in enumerate(range(-48,50,16)):
    for side in [-1,1]:
        color=[(.30,.48,1),(1,.49,.18),(.74,.32,.22),(.40,.63,1)][j%4]
        interior.append(light('Lumière filtrée '+str(side)+' '+str(y),'AREA',(side*7.7,y,31),1700,color,(side*1.0,y+6,3),4.8))
        interior.append(light('Réflexion collatéral '+str(side)+' '+str(y),'AREA',(side*12.4,y,10.5),780,(1,.79,.55),(side*10,y,3),5))
    interior.append(light('Réflexion de nef '+str(y),'AREA',(0,y,26),1450,(1,.81,.54),(0,y,5),7.0))
    interior.append(light('Réflexion haute '+str(y),'AREA',(0,y,19),1250,(1,.86,.66),(0,y,39),7.5))
def camera(name,loc,target,lens):
    d=bpy.data.cameras.new(name);d.lens=lens;d.clip_end=1600
    ob=bpy.data.objects.new(name,d);s.collection.objects.link(ob);ob.location=loc;ob.rotation_euler=(Vector(target)-ob.location).to_track_quat('-Z','Y').to_euler()
    return ob
cams={
 'exterieur':camera('01 | Vue Place d’Armes',(165,-173,102),(0,-2,32),42),
 'nef':camera('02 | La lanterne de Dieu',(0,-54,2.65),(0,25,22),19),
 'portail':camera('03 | Façade occidentale',(30,-144,28),(0,-62,31),30),
 'chevet':camera('04 | Chevet',(135,150,86),(0,12,33),44)}
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.use_denoising=False;s.cycles.samples=48;s.cycles.adaptive_threshold=.035;s.cycles.max_bounces=6;s.cycles.diffuse_bounces=3
s.render.resolution_x=1280;s.render.resolution_y=800;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.fps=24;s.render.threads_mode='FIXED';s.render.threads=8;s.view_settings.view_transform='AgX'
s['project']='Metz, 800 ans de lumière | V0.2';s['scope']='Étude architecturale originale approximative, pas un relevé laser. Source des dimensions : documentation et ratios, pas de plans cotés enregistrés.'
s['dimensions']='Nef intérieure 15,5 m (entre piédroits), voûte 41,5 m, tours 88/69 m. Enveloppe indicative ~136 m.'
s.camera=cams['exterieur'];s.frame_set(1)
for obj in interior:obj.hide_render=True
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'Metz_800_ans_v02.blend'),compress=True)
metrics={'objects':len(bpy.data.objects),'vertices':sum(len(o.data.vertices) for o in s.objects if o.type=="MESH"),'faces':sum(len(o.data.polygons) for o in s.objects if o.type=="MESH"),'blender':bpy.app.version_string,'camera_renders':{}}
for key in ['exterieur','nef','portail','chevet']:
    ts=time.monotonic();s.camera=cams[key];s.render.filepath=str(OUT/f'{key}.png')
    inside=key=='nef'
    for m in glass:m.node_tree.nodes.get('Principled BSDF').inputs['Emission Strength'].default_value=1.4 if inside else .04
    for obj in interior:obj.hide_render=not inside
    # The interior shot deliberately raises the exposure of the translucent glass approximation.
    # exterior and nave are hero renders; two complementary camera studies at 1100 px
    if key=='nef':s.render.resolution_x=1152;s.render.resolution_y=720;s.cycles.samples=48
    if key in ['portail','chevet']:s.render.resolution_x=1000;s.render.resolution_y=625;s.cycles.samples=32
    bpy.ops.render.render(write_still=True);metrics['camera_renders'][key]={'seconds':round(time.monotonic()-ts,2),'width':s.render.resolution_x,'height':s.render.resolution_y,'samples':s.cycles.samples}
    print('RENDER_COMPLETE',key,metrics['camera_renders'][key],flush=True)
(OUT/'metrics.json').write_text(json.dumps(metrics,ensure_ascii=False,indent=2))
print('COMPLETE',metrics,flush=True)
