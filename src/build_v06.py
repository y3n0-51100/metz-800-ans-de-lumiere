"""Metz 800 ans — architectural and light study v0.6.
Standalone, original procedural Blender scene; no third party models.
The local y axis runs from principal portal to choir. Dimensions are indicative.
"""
from pathlib import Path
from collections import defaultdict
import bpy, math, random, json, time
from math import sin, cos, pi, sqrt
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'outputs'/'v06';OUT.mkdir(parents=True,exist_ok=True)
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
            random.randrange(3)
            c=glass[[0,3,0,1][(j+min(i,columns-i-1))%4]]


            prism([(a+.018,z1+.018),(b-.018,z1+.018),(b-.018,z2-.018),(a+.018,z2-.018)],o,u,.043,c,q)
            jewel=glass[[2,1,5,0][(j+2*min(i,columns-i-1))%4]]
            prism([(mid,z1),(b,(z1+z2)/2),(mid,z2),(a,(z1+z2)/2)],o,u,.055,jewel,q)
            # diamond came
            line([coord(o,u,mid,z1),coord(o,u,b,(z1+z2)/2),coord(o,u,mid,z2),coord(o,u,a,(z1+z2)/2),coord(o,u,mid,z1)],.039,lead,q,6)
        if i:rod(coord(o,u,a-.062,0),coord(o,u,a-.062,arch_height(a-.062,w,h,spring)),.115,trim,q)
    arch_ring(o,u,w,h,spring,.19,.38,trim,q)
    # upper tracery: paired smaller pointed arches under the principal arch
    for i in range(columns):
        x=-w/2+(i+.5)*step; ht=min(h-.4,spring+1.6)
        o2=coord(o,u,x,max(0,spring-2.0))
        arch_ring(o2,u,step*.76,ht-(spring-2.0),1.25,.085,.22,trim,q)
    quatre(coord(o,u,0,spring+(h-spring)*.45),u,min(w*.17,(h-spring)*.28),q)
def rose(o,u,r,q=4):
    def xy(x,z):return coord(o,u,x,z,-.11)
    def ring(x,z,rad,width,mat=trim,lobes=0,rot=0):
        pts=[]
        for j in range(65):
            t=j*pi/32
            rr=rad*(.84+.16*cos(lobes*(t-rot)))
            pts.append(xy(x+rr*cos(t),z+rr*sin(t)))
        line(pts,width,mat,q,8)
    def polar(rad,t):return (rad*cos(t),rad*sin(t))
    # Single layer of individual mosaic pieces, with open joints covered by lead
    for i in range(16):
        a=i*pi/8;b=a+pi/8;t=(a+b)/2
        for k in range(10):
            for j in range(4):
                t0=a+j*pi/32;t1=t0+pi/32
                lo=r*(.13+.086*k);hi=lo+r*.086
                color=[0,3,0,1,0,6,3,1,0,2][k]
                if j in (1,2) and k in [2,3,6,7,8]:color=[2,1,5,0,3][(k+i//2)%5]
                prism([polar(lo,t0),polar(hi,t0),polar(hi,t1),polar(lo,t1)],o,u,.025,glass[color],q)
                rod(xy(*polar(lo,t0)),xy(*polar(hi,t0)),.016,lead,q,5)
        rod(xy(*polar(r*.13,a)),xy(*polar(r*.976,a)),.076,trim,q,10)
        ring(*polar(r*.388,t),.39,.049,trim,3,t)
        ring(*polar(r*.72,t),.72,.075,trim,3+i%2,t)
        ring(*polar(r*.916,t),.265,.042)
        ring(*polar(r*.72,t),.21,.038)
    for k in range(1,10):ring(0,0,r*(.13+.086*k),.018,lead)
    for rad,w in [(.13,.11),(.51,.095),(.97,.083),(1,.135),(1.048,.052)]:ring(0,0,r*rad,w)
    prism([polar(.72,i*pi/32) for i in range(64)],o,u,.026,glass[1],q)
    for i in range(-2,3):
        a=i*.225;b=sqrt(.72**2-a*a)
        rod(xy(a,-b),xy(a,b),.024,lead,q)
        rod(xy(-b,a),xy(b,a),.024,lead,q)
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

    box(side*9.17,y,32.8,1.35,1.10,20.4,stone[1],0)
    pinnacle(side*9.2,y,43,1.1,5,0)
    # Two flights per pier. Stepped abutment and individual tapering stones.
    if j in (3,):continue
    box(side*18.2,y,22.35,2.4,1.7,5.8,stone[1],9)
    for z in [20,22.4,24.9]:box(side*18.2,y,z,2.76,2,.22,trim,9)
    pinnacle(side*18.2,y,25.15,1.55,7.1,9)
    for zz,fall in [(39.4,14.4),(33.8,12.25)]:
        def curve6(t,top):
            z=zz-fall*t+(1.45*sin(pi*t) if top else 2.22*sin(pi*t)-1.75)
            return (side*(9.32+8.23*t),z)
        for k in range(24):
            a=(k+.009)/24;b=(k+.991)/24
            prism([curve6(a,0),curve6(b,0),curve6(b,1),curve6(a,1)],(0,y,0),(1,0,0),1.02,stone[(k+2*j)%5],9)
        for dy in [-.49,.49]:
            for top in [0,1]:
                path=[(x,y+dy,z) for x,z in (curve6(i/24,top) for i in range(25))]
                line(path,.122 if top else .093,trim,9)
        for k in range(1,10):
            x,z=curve6(k/10,1)
            rod((x,y,z),(x+side*.21,y,z+.44),.17,trim,9,6,.05)
    for dy in [-.78,.78]:
        rod((side*19.33,y+dy,.5),(side*19.33,y+dy,24.95),.19,trim,9)
        pinnacle(side*19.33,y+dy,24.95,.49,3.8,9)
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
# Recessed west portal. Independent stones, radial joints and turned mouldings.
COL.append('08 Portail | appareil et sculpture')
q=7
rng=random.Random(1903)
def block(x,y,z,w,d,h):
    box(x,y,z,w,d,h,rng.choice(stone),q)
def leaf(x,y,z,r):
    for k in range(5):
        a=k*2*pi/5
        rod((x,y,z),(x+r*cos(a),y-r*.45,z+r*sin(a)),r*.38,trim,q,6,.018)
    rod((x,y,z),(x,y-r*.8,z),r*.47,stone[1],q,8,.03)
for side in [-1,1]:
    for j in range(37):
        z=.25+j*.5
        inside=3.15 if z<8.5 else (max(0,3.15**2+25-((z-8.5)**2))**.5 if z<13.5 else 0)
        if z>=8.5:inside=max(0,sqrt(max(0,((25+3.15**2)/6.3)**2-(z-8.5)**2))-(25-3.15**2)/6.3)
        if z<13.5:inside+=.1
        left=inside
        while left<9.5:
            w=min(9.6-left,rng.uniform(.72,1.56))
            block(side*(left+w/2),oy-.83,z,w-.016,.22+rng.uniform(-.02,.02),.486)
            left+=w
# Carved timber doors, recessed panels and ironwork.
box(0,oy-.2,3.28,6.32,.42,6.56,wood,q)
for side in [-1,1]:
    for k in range(10):
        x=side*(.21+k*.303)
        box(x,oy-.43,3.3,.292,.11,6.5,wood,q)
    for k in range(4):
        z=.65+k*1.72
        box(side*1.63,oy-.52,z,2.77,.09,.13,lead,q)
        for j in range(9):
            x=side*(.36+j*.31)
            rod((x,oy-.57,z),(x,oy-.61,z),.045,lead,q,8,.023)
        for sg in (-1,1):
            line([(side*(1.3-.76*t),oy-.55,z+sg*.35*t*t) for t in [i/10 for i in range(11)]],.044,lead,q)
    for j in range(3):
        x=side*(.68+j*.91)
        arch_ring((x,oy-.49,3.1),u,.69,2.52,1.81,.062,.1,wood,q)
    line([(side*.63+.17*cos(i*pi/16),oy-.67,2.57+.20*sin(i*pi/16)) for i in range(33)],.042,lead,q)
box(0,oy-.63,3.3,.45,.75,6.6,trim,q)
for z in [.3,.64,5.86,6.35,6.6]:box(0,oy-.78,z,.72,.86,.21,trim,q)
# Tympanum and relief bands. Figures are geometrical studies.
prism([(-3.2,6.45),(3.2,6.45)]+list(reversed(arch_path(6.4,13.55,8.5))), (0,oy-.30,0),u,.54,stone[2],q)
for z,w in [(6.6,6.65),(8.48,6.4),(10.35,5.58)]:
    box(0,oy-.77,z,w,.68,.24,trim,q)
    box(0,oy-.85,z+.16,w,.65,.085,stone[1],q)
COL.append('09 Statuaire et gargouilles')
def oval(x,y,z,a,b,c,m=trim):
    v=[];f=[];n=16
    for j in range(11):
        t=pi*((j+.02)/10.04-.5)
        for i in range(n):
            u=i*2*pi/n
            v.append((x+a*cos(t)*cos(u),y+b*cos(t)*sin(u),z+c*sin(t)))
            if j:
                k=(j-1)*n+i;l=(j-1)*n+(i+1)%n
                f.append((k,l,l+n,k+n))
    f.extend([tuple(reversed(range(n))),tuple(range(n*10,n*11))])
    mesh(v,f,m,8)
def figure(x,y,z,h):
    sign=1 if x<0 else -1
    def p(a,b,c):return (x+a*h,y+b*h,z+c*h)
    def ball(a,b,c,d,e,f,m=trim):oval(*p(a,b,c),d*h,e*h,f*h,m)
    v=[];f=[];n=72
    for j,(t,w,d) in enumerate([(0,.13,.107),(.035,.138,.11),(.19,.12,.099),(.42,.10,.079),(.58,.095,.073),(.63,.108,.089),(.739,.136,.092),(.78,.117,.081),(.82,.049,.048),(.86,.042,.04)]):
        for i in range(n):
            a=2*pi*i/n; r=1+.09*sin(12*a+sign*5*t)+.036*cos(19*a-t*6)
            v.append(p(w*r*cos(a)+.012*sign*sin(5*t),d*r*sin(a),t+.009*cos(a*6)))
            if j:
                k=(j-1)*n+i;l=(j-1)*n+(i+1)%n
                f.append((k,l,l+n,k+n))
    mesh(v,f,trim,8)
    ball(0,0,.92,.069,.069,.079,stone[1])
    ball(0,-.026,.897,.052,.054,.074)
    ball(0,-.079,.894,.009,.013,.017)
    ball(0,-.077,.87,.018,.005,.004,stone[2])
    for sg in (-1,1):
        for k in range(8):
            ball(sg*(.049+.006*sin(k)), -.044-.004*cos(k),.964-.016*k,.012,.014,.017,stone[1])
        for k in range(4):
            ball(sg*(.019+k*.004),-.138,.643+.054*sg*sign+k*.006,.014,.005,.004,stone[1])
        ball(sg*.022,-.079,.911,.006,.003,.004,mortar)
        for k in range(3):
            pts=[p(sg*(.039+.025*k+.018*sin(j*.26)), -.101+.009*k,.03+j*.021) for j in range(24)]
            line(pts,.005*h,stone[1],8)
    if int(abs(x)*10)%2:ball(0,-.048,.842,.042,.035,.044,stone[1])
    for sg in (-1,1):
        ball(.022*sg,-.076,.923,.022,.008,.006)
        ball(.021*sg,-.075,.909,.013,.005,.005,stone[2])
        for i in range(5):ball(sg*(.052+.005*sin(i)), -.034,.954-.032*i,.015,.022,.031,stone[1])
        elbow=p(sg*.128,-.045,.56)
        hand=p(sg*.024,-.122,.65+.054*sg*sign)
        rod(p(sg*.1,0,.74),elbow,h*.045,trim,8,14,h*.052)
        oval(*elbow,.051*h,.051*h,.052*h)
        rod(elbow,hand,h*.054,trim,8,14,h*.024)
        oval(*hand,h*.025,h*.019,h*.036)
        for i in range(4):
            line([p(sg*(.11-.016*i)*cos(t),-.074-.035*sin(t),.775-.018*i-(.08+.012*i)*sin(t)) for t in [k*pi/16 for k in range(9)]],h*.006,stone[1],8)
    rod(p(0,0,-.025),p(0,0,.005),h*.146,stone[1],8,12)
def gargoyle(side):
    def p(a,b,c):return (side*(10.15+a),oy-2-b,10.22+c)
    def ball(a,b,c,d,e,f,m=stone[2]):oval(*p(a,b,c),d,e,f,m)
    box(*p(0,.15,-.14),1.1,.94,.46,trim,8)
    rod(p(0,0,.23),p(0,1.58,.44),.43,stone[2],8,14,.245)
    ball(0,1.58,.5,.36,.41,.38)
    ball(0,1.91,.43,.302,.39,.19)
    ball(0,1.92,.17,.266,.35,.085)
    ball(0,1.96,.28,.238,.313,.08,shade)
    for sg in (-1,1):
        rod(p(.21*sg,1.57,.72),p(.44*sg,1.33,1.17),.143,trim,8,9,.012)
        ball(sg*.238,1.82,.64,.087,.085,.085,shade)
        ball(sg*.238,1.855,.64,.055,.062,.059,trim)
        rod(p(.1*sg,1.975,.74),p(.32*sg,1.76,.77),.065,trim,8)
        ball(.127*sg,2.246,.476,.048,.045,.04,shade)
        rod(p(.177*sg,2.13,.37),p(.175*sg,2.15,.198),.045,trim,8,8,.005)
        line([p(.19*sg,1,.43),p(.38*sg,.65,.1),p(.36*sg,.81,-.18)],.102,stone[2],8)
        for i in range(3):ball(sg*(.29+i*.072),.83,-.2,.045,.084,.11)
        for i in range(4):
            rod(p(sg*.2,1.19,.46),p(sg*(.65-.08*i),.2+.22*i,1.37-.17*i),.163,stone[1],8,9,.015)
for side in [-1,1]:gargoyle(side)
for z,num,h in [(6.87,11,1.44),(8.75,9,1.43),(10.60,1,2.15)]:
    for j in range(num):figure((j-(num-1)/2)*.55,oy-.74,z,h)
for i in range(6):
    w=6.30+i*.98; h=13.50+i*.78; spring=8.50+i*.12; y=oy-.95-i*.35
    for side in (-1,1):
        x=side*(w/2+.24)
        for j in range(17):
            block(x,y,(j+.5)*spring/17,.49,.79,spring/17-.014)
        for r,dx in [(.15,0),(.067,.17),(.055,-.17)]:
            rod((x+dx,y-.42,.38),(x+dx,y-.42,spring),r,trim,q,10)
        for z in [.22,.5,1.2,spring-.38,spring-.12]:
            box(x,y-.15,z,.55,1.14,.18,trim,q)
    def curve(t,offset):
        x=(w/2+offset)*t
        return (x,arch_height(x,w+2*offset,h+offset,spring))
    for j in range(52):
        a=-1+2*j/52+.0008;b=-1+2*(j+1)/52-.0008
        prism([curve(a,0),curve(b,0),curve(b,.486),curve(a,.486)],(0,y,0),u,.78,rng.choice(stone),q)
        if i in (1,3,5):
            x,z=curve((a+b)/2,.245);leaf(x,y-.40,z,.168)
    for off in [.025,.46]:
        line([(x,y-.39,z) for x,z in [curve(-1+k/60,off) for k in range(121)]],.072,trim,q)
    if i%2==0:
        line([(x,y-.41,z) for x,z in [curve(-1+k/60,.24) for k in range(121)]],.135,trim,q,10)
for side in [-1,1]:
    for j in range(3):
        x=side*(6.25+j*1.12)
        for k in range(18):block(x,oy-1.42,.25+k*.5,1.10,1.0,.485)
        box(x,oy-2.25,1.27,1.08,1.07,2.54,stone[2],q)
        for z in [.35,2.36,2.66,6.85,7.05]:box(x,oy-2.27,z,1.18,1.26,.17,trim,q)
        figure(x,oy-2.44,2.77,3.66)
        pinnacle(x,oy-2.36,7.1,.88,4.1,q)
        arch_ring((x,oy-2.78,5.95),u,.86,1.05,.42,.09,.19,trim,q)
    for j in range(4):
        x=side*(5.72+j*1.12)
        rod((x,oy-2.81,.36),(x,oy-2.81,7.24),.135,trim,q,10)
    for j in (range(3) if side==1 else []):
        box(0,oy-2.3-j*.45,.09-j*.04,18+j*.65,3.8+j*.9,.14,stone[2],q)
    # lateral structural piers
    box(side*10.15,oy,24.8,2.5,3.8,49.6,stone[1],0)
    pinnacle(side*10.15,oy,49.3,1.65,9.4,0)
    for z in range(5,48,5):box(side*10.15,oy,z,2.9,4.1,.22,trim,0)
    # outer aisle frontage
    o=(side*13.9,oy,2.5);opening_wall(o,u,7.0,15,4.5,11,7.3,1.1,stone[0],0);pane(o,u,4.5,11,7.3,4,3)
# high west facade, pointed large window: rose laid within, below vertical tracery
box(0,oy,19.1,19.2,1.5,1.2,stone[1],0)
# Two registers of eight lancets. Join the four panels to the rose.
o=(0,oy,20);opening_wall(o,u,19.2,24,13.2,22.5,15.2,1.4,stone[0],0)
arch_ring((0,oy-.55,20),u,13.2,22.5,15.2,.32,.54,trim,0)
# Join the tracery to the archivolt with radial stone webs around the circular opening.
for side in [-1,1]:
    for j in range(64):
        def edge(k):
            a=pi*(k/64-.5)
            x=side*5.65*cos(a);z=35.52+5.65*sin(a)
            lo=5.65;hi=13
            for _ in range(20):
                mid=(lo+hi)/2
                if mid*cos(a)>6.6 or 35.52+mid*sin(a)<28.0 or 35.52+mid*sin(a)>20+arch_height(mid*cos(a),13.2,22.5,15.2): hi=mid
                else: lo=mid
            return (x,z),(side*lo*cos(a),35.52+lo*sin(a))
        a,b=edge(j);c,d=edge(j+1)
        prism([a,b,d,c],(0,oy+.29,0),u,.39,stone[(j//5)%3],0)
for i in range(8):
    x=(i-3.5)*1.65
    for z,h in [(20,3.54),(23.62,4.48)]:
        pane((x,oy,z),u,1.43,h,h-.95,4,1)
        if z>23:
            pts=[]
            for j in range(49):
                a=j*pi/24;rad=.39+.082*cos(3*(a-pi/2))
                pts.append((x+rad*cos(a),oy-.15,z+h-.81+rad*sin(a)))
            line(pts,.057,trim,4)
for i in range(4):
    x=(i-1.5)*3.3
    quatre((x,oy-.17,29.03),u,1.08)
    line([(x+1.09*cos(j*pi/24),oy-.06,29.03+1.09*sin(j*pi/24)) for j in range(49)],.085,trim,4)
    for j in range(12):
        def p(k):return (x+.96*cos(k*pi/6),.96*sin(k*pi/6))
        prism([(x,0),p(j),p(j+1)],(0,oy,29.03),u,.03,glass[[0,1,3][j%3]],4)
for side in (-1,1):
    for x,z,d in [(5.33,30.96,.97),(6.02,32.74,.47),(5.67,37.52,.62),(4.68,39.12,.6),(3.4,40.44,.52)]:
        quatre((side*x,oy-.1,z),u,d)
        prism([(side*x+.81*d*cos(j*pi/12),z+.81*d*sin(j*pi/12)) for j in range(24)],(0,oy,0),u,.032,glass[0],4)
    line([(side*6.49,oy-.09,28),(side*6.49,oy-.09,35.22)],.145,trim,4)
rose((0,oy-.08,35.52),u,5.5,4)
for z in [18.5,19.86,23.57,43.0]:box(0,oy,z,20.1,1.85,.29,trim,0)
prism([(-9.6,43),(9.6,43),(0,58.8)],(0,oy,0),u,1.25,stone[1],0)
for k in range(5):
    x=(k-2)*2.65;h=7.6-abs(k-2)*2.2
    arch_ring((x,oy-.67,44.0),u,1.55,h,h*.6,.13,.25,trim,0)
for side in [-1,1]:
    line([(side*9.7,oy-.8,43),(0,oy-.8,59.0)],.21,trim,0)
pinnacle(0,oy,58.4,.85,2.6,0)
# The two towers have separate crowns and independent collections.
bronze=mat('Bronze sombre des cloches',(.18,.086,.036),.42,.66)
def cloche(x,y,z,r,q):
    for (a,b),(c,d) in zip([(0,1),(.12,1.04),(.24,.84),(.7,.61),(1.1,.51)],[(.12,1.04),(.24,.84),(.7,.61),(1.1,.51),(1.26,.22)]):
        rod((x,y,z+a*r),(x,y,z+c*r),r*b,bronze,q,32,r*d)
    rod((x,y,z-.16*r),(x,y,z+1.6*r),.095*r,bronze,q)
    box(x,y,z+1.59*r,2.4*r,.3*r,.23*r,wood,q)
def gallery(x,y,z,r,q):
    for dz,dr in [(-.37,.16),(-.11,.38),(.07,.24)]:
        box(x,y,z+dz,2*(r+dr),2*(r+dr),.19,trim,q)
    for sign in (-1,1):
        for o,u in [((x+sign*r,y,z),(0,1,0)),((x,y+sign*r,z),(1,0,0))]:
            rod(coord(o,u,-r,1.36),coord(o,u,r,1.36),.128,trim,q)
            for k in range(12):
                a=-r+k*r/6
                rod(coord(o,u,a,0),coord(o,u,a,1.36),.088,trim,q)
                line([coord(o,u,a+r/12+.418*cos(pi*i/8),.74+.46*sin(pi*i/8)) for i in range(17)],.073,trim,q)
for side,height in [(1,88.),(-1,69.)]:
    q=10 if side==1 else 11
    x=side*17.4;y=-33.;w=11.6;top=61.4 if side==1 else 60.2
    box(x,y,24,w,w,48,stone[0],q)
    for z in [3.4,16.3,23.5,36.4,46.6,48]:
        box(x,y,z,w+.85,w+.85,.4,trim,q)
    for a in [-1,1]:
        for b in [-1,1]:
            xx=x+a*5.45;yy=y+b*5.45
            box(xx,yy,24,1.82,1.82,48,stone[1],q)
            for z in [8,18,29,39,45]:box(xx,yy,z,2.15,2.15,.28,trim,q)
            for dx,dy in [(a*.83,0),(0,b*.83)]:
                rod((xx+dx,yy+dy,.4),(xx+dx,yy+dy,48),.25,trim,q,10)
            rod((xx,yy,48),(xx,yy,top+.5),1.03,stone[1],q,8,.78)
            for z in [49.8,55.4,top]:rod((xx,yy,z),(xx,yy,z+.24),1.08,trim,q)
            pinnacle(xx,yy,top+.25,1.34,8 if side<0 else 9.2,q)
            for d in (-1,1):pinnacle(xx+d*.81,yy,top+.21,.47,4,q)
    gallery(x,y,48,6.17,q)
    gallery(x,y,top,5.65,q)
    for sg in (-1,1):
        for o,u in [((x+sg*5.86,y,0),(0,1,0)),((x,y+sg*5.86,0),(1,0,0))]:
            for base,h,n in [(1,13.7,1),(18,15,2),(36.8,9,3)]:
                for k in range(n):
                    span=7.6/n;ww=span-.65
                    oo=coord(o,u,(k-(n-1)/2)*span,base)
                    prism([(-ww/2,0),(ww/2,0)]+arch_path(ww,h,h*.69)[::-1],oo,u,.08,shade,q)
                    arch_ring(oo,u,ww,h,h*.69,.28,.62,trim,q)
                    if base==1:
                        for off in [.36,.73,1.1]:arch_ring(oo,u,ww+off*2,h+off,h*.69,.18,.51+off,stone[1],q)
                    for i in range(1,4):
                        t=ww*(i/4-.5)
                        rod(coord(oo,u,t,0),coord(oo,u,t,h*.72),.078,trim,q)
                    quatre(coord(oo,u,0,h*.815),u,ww*.199,q)
            # Pairs of open pointed arches enclose the bell chamber.
            for k in [-1,1]:
                oo=coord(o,u,k*2.52,48)
                h=top-48
                opening_wall(oo,u,5.04,h,3.98,h-1,h-4.25,.84,stone[0],q)
                arch_ring(oo,u,3.98,h-1,h-4.25,.23,1.04,trim,q)
                for i in range(13):
                    rod(coord(oo,u,-1.96,1.5+.485*i),coord(oo,u,1.96,1.5+.485*i),.145,wood,q,4)
                quatre(coord(oo,u,0,h-2.85),u,1.02,q)
    if side<0:
        for i in [-1,0,1]:cloche(x,y+i*2.75,52,1.05,q)
        for sg in [-1,1]:
            for xx,yy in [(x+sg*5.7,y),(x,y+sg*5.7)]:pinnacle(xx,yy,top+.22,.95,5.8,q)
        continue
    cloche(x,y,51.3,1.23,q)
    cloche(x-.88,y,64.5,.57,q);cloche(x+.88,y,64.5,.49,q)
    # Openwork stone spire, with tapered ribs and lobed openings
    def sp(i,t):
        a=(i+.5)*pi/4;r=4.97*(1-t)+.13
        return (x+r*cos(a),y+r*sin(a),top+t*(86.45-top))
    for i in range(8):
        rod(sp(i,0),sp(i,1),.35,trim,q,10,.087)
        for k in range(9):
            a=k/9;b=(k+1)/9
            p=Vector(sp(i,a));v=Vector(sp(i+1,a))
            tip=(Vector(sp(i,b))+Vector(sp(i+1,b)))*.5
            width=.135*(1-a)+.058
            rod(p,v,width,trim,q)
            line([p,p.lerp(tip,.43)+.13*(p-v),tip,v.lerp(tip,.43)+.13*(v-p),v],width*.76,stone[1],q)
            for f in [a,(a+b)*.5]:
                xx,yy,zz=sp(i,f)
                rod((xx,yy,zz),(xx+(xx-x)*.093,yy+(yy-y)*.093,zz+.39),.144,trim,q,6,.023)
    rod((x,y,86.2),(x,y,88),.104,bronze,q);rod((x-.59,y,87.36),(x+.59,y,87.36),.084,bronze,q)
# transept: cross arms with high stained window facing outward and real open space
for side in [-1,1]:
    x=side*25.8
    for yy in [18.0,36.0]:
        o=(side*17.0,yy,0);opening_wall(o,(1,0,0),17.5,43,12.2,37.5,25.5,1.25,stone[0],3);pane(o,(1,0,0),12.2,37.5,25.5,4,5)
    o=(x,27,0);opening_wall(o,(0,1,0),18.6,43,15.4,37.5,25.0,1.5,stone[0],3)
    pane(o,(0,1,0),15.4,37.5,25.0,4,6)
    for yy in [17.6,36.4]:
        box(x,yy,21.8,2.15,2.1,43.6,stone[1],3);pinnacle(x,yy,43.6,1.3,7.5,3)
    for z in [2.5,15.2,39.7,42.7]:
        box(x+side*.8,27,z,.64,18.55,.38,trim,3)
    for k in range(-4,5):
        h=11.6-abs(k)*2.21
        oo=(x+side*.72,27+k*1.72,43.32)
        arch_ring(oo,(0,1,0),1.23,h,h-1.24,.146,.4,trim,3)
        prism([(-.61,0),(.61,0)]+arch_path(1.22,h,h-1.24)[::-1],oo,(0,1,0),.09,shade,3)
        rod(oo,(oo[0],oo[1],43.32+h-1.2),.08,trim,3)
    for sg in (-1,1):
        a=(x+side*.78,27+sg*9.36,42.98);b=(x+side*.78,27,59.7)
        rod(a,b,.22,trim,3)
        for i in range(16):
            v=Vector(a).lerp(Vector(b),i/16)
            rod(v,v+Vector((0,.24*sg,.46)),.16,trim,3,6,.035)
    pinnacle(x,27,59.42,.73,3.8,3)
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
    x=side*(122 if side==1 else 40)+random.uniform(-2,2);w=random.uniform(10,14);d=random.uniform(11,14);h=random.uniform(9,17)
    box(x,y,h/2,w,d,h,random.choice(plaster),6)
    # slate or clay roofs
    m=random.choice([slate,slate,tile]);a=x-w/2;b=x+w/2;c=y-d/2;e=y+d/2
    mesh([(a,c,h),(b,c,h),(x,c,h+3.3),(a,e,h),(b,e,h),(x,e,h+3.3)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],m,6)
    for z in [3.4,6.1,8.8,11.5,14.2]:
        if z>h-1:continue
        for yy in [y-d*.30,y,y+d*.30]:
            box(x-side*(w/2+.02),yy,z,.07,1.42,1.65,shade,6);box(x-side*(w/2+.06),yy,z-.86,.17,1.65,.13,trim,6)
# place paving and stone kerbs; muted background extension
for i in range(-24,43):
 for j in range(-28,29):
    x=i*2.7+(j%2)*1.35;y=j*2.7
    if abs(x)<28 and -68<y<70:continue
    box(x,y,.015,2.63,2.63,.045,random.choice(pavers),6)
for x in [32,38]:
 for y in range(-50,66,19):
    rod((x,y,0),(x,y,3.55),.10,lead,6);box(x,y,3.65,.45,.45,.52,glass[2],6);rod((x,y,3.95),(x,y,4.24),.32,lead,6,4,.025)
# Slender finials along the ridge and stone guardrails.
for k in range(109):
    yy=Y0+k
    rod((0,yy,59.62),(0,yy,60.54),.069,seam,1)
    rod((0,yy,60.21),(0,yy+1,60.21),.074,seam,1)
    for side in (-1,1):
        xx=side*9.62
        rod((xx,yy,42.8),(xx,yy,44.1),.115,trim,0)
        rod((xx,yy,44.1),(xx,yy+1,44.1),.128,trim,0)
        line([(xx,yy+.5+.48*cos(i*pi/8),43.34+.48*sin(i*pi/8)) for i in range(9)],.072,trim,0)
# Distant massing, with aerial perspective to soften the horizon.
far=mat('Silhouette urbaine',(.39,.39,.39))
rng6=random.Random(606)
for i in range(168):
    a=2*pi*i/168;d=rng6.uniform(152,206)
    xx=d*cos(a);yy=d*sin(a);h=rng6.uniform(13,25)
    box(xx,yy,h*.5,17,18,h,far,6)
    rod((xx,yy,h),(xx,yy,h+5),11.7,far,6,4,3.8)
for m in [far,soil]:
    nt=m.node_tree;nd=nt.nodes;lk=nt.links
    ramp=nd.new('ShaderNodeMapRange');ramp.inputs[1].default_value=65;ramp.inputs[2].default_value=320
    lk.new(nd.new('ShaderNodeCameraData').outputs['View Distance'],ramp.inputs[0])
    bs=nd.get('Principled BSDF')
    bs.inputs['Emission Color'].default_value=(.94,.89,.76,1)
    lk.new(ramp.outputs[0],bs.inputs['Emission Strength'])
# Directional streaking and damp mineral deposits
for m in stone+[trim]:
    nd=m.node_tree.nodes;lk=m.node_tree.links;bs=nd.get('Principled BSDF')
    vec=nd.new('ShaderNodeVectorMath');vec.operation='MULTIPLY';vec.inputs[1].default_value=(2.6,2.6,.37)
    lk.new(next(a for a in nd if a.type=='TEX_COORD').outputs['Object'],vec.inputs[0])
    noise=nd.new('ShaderNodeTexNoise');noise.inputs['Detail'].default_value=6;noise.inputs['Roughness'].default_value=.69
    lk.new(vec.outputs[0],noise.inputs[0])
    r=nd.new('ShaderNodeValToRGB');e=r.color_ramp.elements
    e[0].position=.31;e[0].color=(.12,.148,.115,1);e[1].position=.59
    e.new(.445).color=(.61,.62,.56,1)
    lk.new(noise.outputs[0],r.inputs[0])
    mul=nd.new('ShaderNodeMixRGB');mul.blend_type='MULTIPLY';mul.inputs[0].default_value=.93
    lk.new(bs.inputs[0].links[0].from_socket,mul.inputs[1]);lk.new(r.outputs[0],mul.inputs[2]);lk.new(mul.outputs[0],bs.inputs[0])
for m in glass:
    bs=m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Roughness'].default_value=.19
    bs.inputs['Coat Weight'].default_value=.4
    bs.inputs['Emission Strength'].default_value=.42
    nt=m.node_tree
    trans=nt.nodes.new('ShaderNodeBsdfTransparent')
    trans.inputs[0].default_value=tuple(min(1,v*3+.18) for v in m.diffuse_color[:3])+(1,)
    mix=nt.nodes.new('ShaderNodeMixShader')
    mix.inputs[0].default_value=.42
    nt.links.new(bs.outputs[0],mix.inputs[1]);nt.links.new(trans.outputs[0],mix.inputs[2])
    nt.links.new(mix.outputs[0],nt.nodes.get('Material Output').inputs[0])

# Fine branching hairline fractures along the frontal blocks
fracture=random.Random(1620)
for side in [-1,1]:
    for j in range(24):
        x=side*fracture.uniform(7.23,8.86)
        z=fracture.uniform(20.8,42.6)
        pts=[(x,oy-.702,z)]
        for k in range(fracture.randint(4,11)):
            x+=fracture.uniform(-.041,.052)
            z-=fracture.uniform(.022,.08)
            pts.append((x,oy-.702,z))
            if k==3:rod(pts[-1],(x-.094,oy-.702,z-.054),.006,mortar,0,5,.001)
        line(pts,.008,mortar,0,5)
COL.extend(['10 Arcs-boutants','11 Mutte','12 Chapitre'])
# materialize collections
cols={}
for i,name in enumerate(COL):
    c=bpy.data.collections.new(name);s.collection.children.link(c);cols[i]=c
for (q,name),(v,f) in B.items():
    me=bpy.data.meshes.new(name+'_'+str(q));me.from_pydata(v,[],f);me.update()
    ob=bpy.data.objects.new(name+'_'+str(q),me);cols[q].objects.link(ob);ob.data.materials.append(bpy.data.materials[name]);ob['layer']=COL[q]
    if q==8:
        for poly in me.polygons:poly.use_smooth=len(poly.vertices)==4
    if q==7 and name.startswith(('Jaumont','Chêne')):
        mod=ob.modifiers.new('Arêtes adoucies','BEVEL');mod.width=.012;mod.segments=2;mod.use_clamp_overlap=False
# world and physical-ish lighting
world=bpy.data.worlds.new('Atmosphère de Lorraine');s.world=world;world.use_nodes=True
nd=world.node_tree.nodes;bg=nd.get('Background');sky=nd.new('ShaderNodeTexSky');sky.sky_type='NISHITA';sky.sun_elevation=math.radians(24);sky.sun_rotation=math.radians(128);sky.sun_disc=False;sky.altitude=.2;sky.air_density=1.05;sky.dust_density=2.3
bg.inputs[0].default_value=(.37,.59,1,1);bg.inputs[1].default_value=.37
# Sky visible to the camera, diffuse fill kept separate.
links=world.node_tree.links
sky.sun_elevation=.25;sky.sun_rotation=2.2
visible=nd.new('ShaderNodeBackground');visible.inputs[1].default_value=.28
links.new(sky.outputs[0],visible.inputs[0])
mx=nd.new('ShaderNodeMixShader');ray=nd.new('ShaderNodeLightPath')
links.new(ray.outputs['Is Camera Ray'],mx.inputs[0]);links.new(bg.outputs[0],mx.inputs[1]);links.new(visible.outputs[0],mx.inputs[2])
links.new(mx.outputs[0],nd.get('World Output').inputs[0])
def light(name,typ,loc,energy,color,target=None,size=1):
    d=bpy.data.lights.new(name,typ);d.energy=energy;d.color=color
    if typ=='AREA':d.shape='DISK';d.size=size
    if typ=='SUN':d.angle=math.radians(4)
    ob=bpy.data.objects.new(name,d);s.collection.objects.link(ob);ob.location=loc
    if target is not None:ob.rotation_euler=(Vector(target)-ob.location).to_track_quat('-Z','Y').to_euler()
    return ob
sun=light('Soleil lorrain','SUN',(127,-107,92),4.8,(1,.82,.59),(0,0,0))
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
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.use_denoising=False;s.cycles.samples=24;s.cycles.adaptive_threshold=.035;s.cycles.max_bounces=6;s.cycles.diffuse_bounces=3
s.render.resolution_x=1080;s.render.resolution_y=900;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.fps=24;s.render.threads_mode='FIXED';s.render.threads=8;s.view_settings.view_transform='AgX'
s['project']='Metz, 800 ans de lumière | V0.6';s['scope']='Étude architecturale originale approximative, pas un relevé laser. Source des dimensions : documentation et ratios, pas de plans cotés enregistrés.'
s['dimensions']='Nef intérieure 15,5 m (entre piédroits), voûte 41,5 m, tours 88/69 m. Enveloppe indicative ~136 m.'
cams['detail']=camera('05 | Voussures et Jaumont',(8.8,-84,8.7),(0,-65,8.7),29)
cams['pierre']=camera('06 | Taille et relief',(7.1,-74,9.3),(3.45,-65,9.7),58)
s.view_settings.look='AgX - Medium High Contrast'
cams['sculpture']=camera('07 | Sentinelle',(13.9,-72.6,7.8),(9.45,-65.86,9.95),44)
cams['vitrail']=camera('08 | Losanges',(-17,-73,6),(-13.9,-63,8),32)
s.camera=cams['detail'];s.frame_set(1)
for obj in interior:obj.hide_render=True
cam=camera('09 | Ascension',(-7,-88,15),(0,-63.3,25),35)
s.frame_start=1;s.frame_end=96;s.camera=cam
for frame in range(1,97):
    t=(frame-1)/95
    f=t*t*(3-2*t)
    cam.location=(-8+12*f,-87+8*f,15+18*f)
    target=Vector((0,-63.3,22.4+12.6*f))
    cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
    for path in ('location','rotation_euler'):cam.keyframe_insert(data_path=path,frame=frame)
s.frame_set(1)
s['rose_diametre_m']=11.0
s.render.resolution_x=960;s.render.resolution_y=800
s.cycles.samples=16;s.cycles.max_bounces=4
s.render.filepath='//frames/'
place=camera('10 | Place d’Armes au sol',(108,-6,1.7),(0,-5,37),22.5)
camera('11 | Les deux tours',(72,-151,50),(1,-33,56),48)
camera('12 | Arcs-boutants',(49,12,30),(14,-4,29),40)
camera('13 | Terrasse du Chapitre',(-76,-76,53),(-12,-33,59),34)
s.camera=place
s.render.resolution_x=1280;s.render.resolution_y=960
world.cycles.sampling_method='NONE'
s.cycles.samples=36
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'Metz_800_ans_v06.blend'),compress=True)
