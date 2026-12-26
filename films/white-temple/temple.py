"""Wat Rong Khun | The Shape of Light. Run Blender in background with -P temple.py."""
import bpy,os,math,random,json,sys
from math import sin,cos,pi,exp,sqrt,atan2,radians
from mathutils import Vector as V
D=os.path.dirname(os.path.abspath(__file__));os.chdir(D)
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;s.render.engine='CYCLES';s.render.resolution_x=1536;s.render.resolution_y=648;s.render.resolution_percentage=100;s.render.fps=24;s.frame_start=1;s.frame_end=2880
s.cycles.samples=6;s.cycles.use_denoising=bpy.app.version[0]>=5;s.cycles.use_adaptive_sampling=False
s.cycles.max_bounces=2;s.cycles.diffuse_bounces=0;s.cycles.glossy_bounces=2;s.cycles.transmission_bounces=0
s.cycles.sample_clamp_indirect=6;s.render.use_persistent_data=True
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.02
s.render.image_settings.file_format='PNG';s.render.image_settings.compression=10;s.render.image_settings.color_mode='RGB';s.render.filepath='//shots/frame_'
s.render.film_transparent=False
rng=random.Random(525);U=rng.uniform;pick=rng.choice
def k(o,prop,v,f):
 setattr(o,prop,v);o.keyframe_insert(data_path=prop,frame=f)
def sk(sock,v,f):k(sock,'default_value',v,f)
def col(n):
 global C
 C=bpy.data.collections.new(n);s.collection.children.link(C)
def obj(n,m):
 o=bpy.data.objects.new(n,m);C.objects.link(o);return o
def run(n):exec(compile(open(n+'.py',encoding='utf8').read(),n+'.py','exec'),globals())
run('light')
col('01  /  Ubosot • layered sanctuary')
# Build one editable mesh per architectural assembly
verts=[];faces=[];mi=[];soft=[];total=0
def put(n):
 global verts,faces,mi,soft,total
 if not verts:return
 m=bpy.data.meshes.new(n);m.from_pydata(verts,[],faces)
 for mt in materials:m.materials.append(mt)
 m.polygons.foreach_set('material_index',mi);m.polygons.foreach_set('use_smooth',soft);m.update()
 o=obj(n,m);total+=len(faces);verts=[];faces=[];mi=[];soft=[];return o
def duplicate(o,p,rot=0,scale=(1,1,1)):
 a=obj(o.name.split('.')[0],o.data);a.location=p;a.rotation_euler[2]=rot;a.scale=scale;return a
def geo(v,f,m=0,sm=False):
 l=len(verts);verts.extend(v);faces.extend([tuple(i+l for i in face) for face in f]);mi.extend([m]*len(f));soft.extend([sm]*len(f))
def quad(a,b,c,d,m=0):geo([a,b,c,d],[(0,1,2,3)],m)
def box(x,y,z,a,b,h,m=0):
 geo([(x+i*a*.5,y+j*b*.5,z+l*h*.5) for l in [-1,1] for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
def rings(rows,m=0,sm=True,cap=True):
 n=len(rows[0]);h=len(rows);fa=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(h-1) for i in range(n)]
 if cap:fa.extend([tuple(reversed(range(n))),tuple(range((h-1)*n,h*n))])
 geo([p for row in rows for p in row],fa,m,sm)
def lathe(x,y,z,profile,m=0,n=12,sy=1,sm=True,angle=0):
 rings([[(x+r*cos(i*2*pi/n+angle),y+sy*r*sin(i*2*pi/n+angle),z+h) for i in range(n)] for h,r in profile],m,sm)
def egg(p,siz,m=0,n=10,b=6):
 x,y,z=p;a,d,h=siz
 lathe(x,y,z,[(h*sin(t),a*max(.01,cos(t))) for t in [-pi/2+pi*j/b for j in range(b+1)]],m,n,d/a)
def pipe(pts,r,m=0,n=7,axis=None,squash=1):
 pts=list(map(V,pts));rows=[];last=V(axis) if axis else None
 for i,p in enumerate(pts):
  T=(pts[min(i+1,len(pts)-1)]-pts[max(0,i-1)]).normalized()
  if last is None or abs(T.dot(last))>.98:last=V((0,1,0)) if abs(T.y)<.9 else V((1,0,0))
  side=T.cross(last).normalized();last=side.cross(T).normalized()
  w=r[i] if isinstance(r,(list,tuple)) else r
  rows.append([tuple(p+last*(squash*w*cos(a*2*pi/n))+side*(w*sin(a*2*pi/n))) for a in range(n)])
 rings(rows,m,True)
def bez(ps,N):
 a,b,c,d=map(V,ps)
 return [a*(1-t)**3+b*(3*t*(1-t)**2)+c*(3*t*t*(1-t))+d*t**3 for t in [i/N for i in range(N+1)]]
def band(a,b,r,m=0,n=6):pipe([a,b],r,m,n)
def beadchain(pts,r,step):
 for a,b in zip(pts[:-1],pts[1:]):
  a,b=V(a),V(b);n=max(1,round((b-a).length/step))
  for i in range(n):band(a.lerp(b,(i+.05)/n),a.lerp(b,(i+.94)/n),r,pick([2,2,2,3]),4)
def lozenge(p,u,v,m=2):
 p,u,v=map(V,(p,u,v));quad(p-u,p-v,p+u,p+v,m)
def flame(x,y,z,d,h,w,detail=1,rot=0):
 # The tips roll away from the stem, echoed by a slender strip of glass
 def pt(a,b,c=0):return V((x+cos(rot)*d*h*a-sin(rot)*c,y+sin(rot)*d*h*a+cos(rot)*c,z+h*b))
 path=bez([pt(0,0),pt(-.19,.41),pt(.39,.45),pt(.28,1)],10)
 wid=[w*f for f in [.49,.85,1,1,.81,.64,.46,.32,.21,.105,.008]]
 normal=(-sin(rot),cos(rot),0)
 pipe(path,wid,0,8,normal,.74)
 if detail:
  for sign in (-1,1):
   P=[p+V(normal)*(sign*a*.7) for p,a in zip(path,wid)]
   pipe(P,[v*.32 for v in wid],2,4,normal,.33)
  for a,b,q,si in [(.035,.21,.48,-1),(.084,.35,.43,1),(.17,.52,.36,-1)]:
   p=pt(a,b);flame(*p,d*si,h*q,w*.42,0,rot)
def scroll(p,rad,d=1,m=0,rot=0,t=0):
 p=V(p);ax=V((cos(rot),sin(rot),0));up=V((0,0,1));P=[]
 for i in range(22):
  q=i/21;u=t+q*2.65*pi;P.append(p+(ax*(d*cos(u))+up*sin(u))*rad*(1-.92*q))
 pipe(P,[rad*(.14-.08*i/21) for i in range(22)],m,6)
 egg(P[-1],(rad*.134,rad*.134,rad*.134),2,6,4)
def lotus(x,y,z,r,h,detail=0):
 lathe(x,y,z,[(0,r),(.07*h,r),(.10*h,.78*r),(.19*h,.72*r),(.28*h,.91*r),(.52*h,.66*r),(.73*h,.32*r),(h,.006)],0,10)
 for a in range(6):
  t=a*pi/3;u=cos(t)*r;v=sin(t)*r
  pipe([(x+u*.46,y+v*.46,z+.12*h),(x+u*.95,y+v*.95,z+.3*h),(x+u*1.06,y+v*1.06,z+.45*h),(x+u*.84,y+v*.84,z+.62*h)],[r*.16,r*.26,r*.18,.002],0,5)
 if detail:lathe(x,y,z,[(h*.27,r*.97),(h*.31,r*.97)],2,12)
run('hall')
run('crossing')
run('garden')
run('lenses')
s.frame_set(1)
print("Scene faces",total,len(s.objects),flush=True)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=D+'/WhiteTemple.blend',compress=True)
