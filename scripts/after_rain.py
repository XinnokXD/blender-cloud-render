"""After Rain | Blender 5.0.1. Run from repository root with bpy."""
import bpy as b, os, random, math
from math import sin,cos,pi,sqrt,exp,radians as rad
from mathutils import Vector as V
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
R=s.render
R.engine='CYCLES'; R.fps=24; R.resolution_x=1280; R.resolution_y=720; R.resolution_percentage=100
R.filepath='//frames/rain_'; R.use_persistent_data=True
s.cycles.samples=10;s.cycles.use_denoising=True
s.frame_end=720
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.world=b.data.worlds.new('Blue hour');s.world.color=(.032,.06,.136)
rng=random.Random(328)
U=rng.uniform
tau=2*pi
def group(name):
 global C
 C=b.data.collections.new(name);s.collection.children.link(C)
def obj(n,d=None,p=None,l=(0,0,0)):
 o=b.data.objects.new(n,d);C.objects.link(o);o.parent=p;o.location=l;return o
def mat(n,h,rough=.55,metal=0,glow=0):
 m=b.data.materials.new(n);m.use_nodes=True
 color=tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
 m.diffuse_color=color
 node=m.node_tree.nodes.get('Principled BSDF')
 for k,v in [('Base Color',color),('Roughness',rough),('Metallic',metal),('Emission Color',color),('Emission Strength',glow),('Specular IOR Level',.26 if not metal else .5)]:node.inputs[k].default_value=v
 m.cycles.emission_sampling='NONE'
 return m
def mesh(n,vs,fs,m,p=None,smooth=True):
 d=b.data.meshes.new(n);d.from_pydata(vs,[],fs);d.update();d.materials.append(m)
 if smooth:d.polygons.foreach_set('use_smooth',[True]*len(d.polygons))
 return obj(n,d,p)
def skinmesh(n,sections,m,p=None,close=True):
 w=len(sections[0]);f=[]
 for j in range(len(sections)-1):
  for i in range(w if close else w-1):
   a=j*w+i;d=j*w+(i+1)%w;f.append((a,d,d+w,a+w))
 if close:f.extend([tuple(range(w-1,-1,-1)),tuple(range(w*(len(sections)-1),w*len(sections)))])
 return mesh(n,sum(sections,[]),f,m,p)
def oval(n,rows,m,p=None,N=40):
 return skinmesh(n,[[(a*cos(i*tau/N),y+d*sin(i*tau/N),z) for i in range(N)] for z,a,d,y in rows],m,p)
def ball(n,l,scale,m,p=None,N=20):
 o=oval(n,[(sin(t)*scale[2],cos(t)*scale[0],cos(t)*scale[1],0) for t in [pi*(i/N-.5) for i in range(N+1)]],m,p,N*2);o.location=l;return o
def box(n,l,d,m,p=None,bevel=0):
 a,h,k=[x/2 for x in d];o=skinmesh(n,[[(-a,-h,z),(a,-h,z),(a,h,z),(-a,h,z)] for z in [-k,k]],m,p)
 o.location=l
 for f in o.data.polygons:f.use_smooth=False
 if bevel:
  mod=o.modifiers.new('Soft edge','BEVEL');mod.width=bevel;mod.segments=3
 return o
def line(n,pts,r,m,p=None,weights=None,loop=False):
 d=b.data.curves.new(n,'CURVE');d.dimensions='3D';d.bevel_depth=r;d.bevel_resolution=2;d.resolution_u=6;d.use_fill_caps=True
 a=d.splines.new('BEZIER');a.bezier_points.add(len(pts)-1);a.use_cyclic_u=loop
 for i,(v,pt) in enumerate(zip(a.bezier_points,pts)):
  v.co=pt;v.handle_left_type=v.handle_right_type='AUTO';v.radius=weights[i] if weights else 1
 d.materials.append(m);return obj(n,d,p)
def ring(n,l,r,w,m,p=None):
 o=line(n,[(r*cos(i*pi/6),0,r*sin(i*pi/6)) for i in range(12)],w,m,p,None,True);o.location=l;return o
def key(o,f,**kw):
 for k,v in kw.items():
  setattr(o,k,v);o.keyframe_insert(k,frame=f)
def rot(o,deg):o.rotation_euler=[rad(a) for a in deg];return o
def xyz(x):return (x,)*3
def lerp(a,b,t):return a+(b-a)*t
def sample(rows,t):
 if t<=rows[0][0]:return rows[0][1:]
 for a,d in zip(rows,rows[1:]):
  if t<=d[0]:
   q=(t-a[0])/(d[0]-a[0]);q=q*q*(3-2*q)
   return [lerp(i,j,q) for i,j in zip(a[1:],d[1:])]
 return rows[-1][1:]
skin=mat('Apricot porcelain','ffceb8',.74,0,.24);blush=mat('Rouge','f38f81',.7,0,.26)
ink=mat('Black cherry','260f25');lip=mat('Carmine','983e55')
hair=mat('Midnight violet','302044',.36);hair2=mat('Aubergine','41265b',.39);streak=mat('Iris silk','765396',.35,.13,.16)
cream=mat('Ivory cotton','fff1d5',.68,0,.12);white=mat('Pearl','fff9ee',.56,0,.34)
black=mat('Tailored charcoal','191829');trim=mat('Moire','33314a',.38);silver=mat('Sterling','e9eeff',.19,.85,.13);gold=mat('Brass','ffb95f',.27,.73,.08)
group('01 | Reze - tailored uniform')
root=obj('Balance')
body=obj('Breath',None,root,(0,0,.94))
oval('Shirt',[(0,.117,.081,0),(.045,.114,.075,0),(.13,.127,.082,-.002),(.216,.151,.105,-.011),(.254,.157,.105,-.008),(.32,.163,.082,0),(.348,.16,.069,0),(.368,.106,.056,0),(.38,.052,.05,0)],cream,body)
oval('Neck',[(.349,.057,.05,0),(.414,.049,.046,0),(.49,.053,.05,0)],skin,body)
oval('Velvet choker',[(.399,.051,.048,0),(.432,.051,.048,0)],black,body)
pin=obj('Clasp',None,body,(-.033,-.041,.414))
box('Catch',(0,0,0),(.029,.018,.02),silver,pin,.004)
pull=obj('Pull',None,pin)
ring('Pin',(0,-.014,-.018),.022,.0034,silver,pull)
ball('Stud',(.006,-.011,0),xyz(.006),gold,pin,10)
for side in (-1,1):
 x=side
 pts=[(0,-.085,.338),(x*.056,-.097,.265),(x*.112,-.061,.359),(x*.052,-.029,.384)]
 o=mesh('Collar',pts,[(0,1,2,3)],white,body,False);o.modifiers.new('Hem','SOLIDIFY').thickness=.003
 line('Piping',pts[:3],.0018,trim,body)
 line('Suspender',[(x*.09,-.081,0),(x*.105,-.087,.15),(x*.115,-.093,.234),(x*.131,-.063,.318),(x*.129,.006,.362),(x*.126,.06,.319),(x*.083,.083,.04)],.012,black,body)
 box('Keeper',(x*.11,-.096,.2),(.028,.009,.017),gold,body,.003)
box('Tie knot',(0,-.091,.318),(.039,.025,.04),black,body,.009)
tie=oval('Silk tie',[(-.26,.001,.003,.006),(-.23,.034,.006,0),(-.124,.026,.008,-.029),(-.068,.021,.008,-.03),(0,.014,.006,0)],black,body);tie.location=(0,-.095,.306)
oval('High waist',[(.805,.157,.102,0),(.88,.158,.108,0),(.964,.121,.086,0)],black,root)
oval('Belt',[(.923,.145,.101,0),(.96,.13,.092,0)],trim,root)
box('Buckle',(0,-.102,.943),(.058,.012,.036),gold,root,.004);box('Inlay',(0,-.111,.943),(.045,.009,.025),black,root)
for x in [-1,1]:
 leg=obj('Leg',None,root,(x*.081,0,.855));rot(leg,(0,-x*2,x*7))
 oval('Leg', [(-.77,.032,.034,0),(-.6,.047,.053,.005),(-.45,.05,.052,0),(-.405,.055,.058,-.005),(-.32,.059,.069,0),(-.13,.077,.083,0),(0,.074,.076,0)],skin,leg)
 oval('Shorts',[(-.12,.088,.099,0),(-.096,.086,.098,0),(-.03,.084,.102,0),(.031,.075,.094,0)],black,leg)
 oval('Cuff',[(-.12,.089,.101,0),(-.105,.089,.101,0)],trim,leg)
 oval('Socks',[(-.79,.038,.041,0),(-.61,.049,.055,.006),(-.504,.054,.056,0)],black,leg)
 ball('Loafer',(0,-.038,-.8),(.055,.11,.048),trim,leg)
 box('Sole',(0,-.04,-.838),(.107,.206,.029),black,leg,.014)
 box('Horsebit',(0,-.085,-.76),(.053,.009,.009),gold,leg,.003)
group('02 | Portrait - expression controls')
head=obj('Gaze',None,body,(0,-.008,.473))
# Cross sections, chin to crown, with a broad cheek plane
profile=[(-.041,.012,.019,-.063),(-.035,.033,.041,-.045),(-.018,.06,.068,-.026),(.011,.087,.09,-.01),(.044,.106,.107,-.001),(.076,.115,.114,.005),(.104,.117,.117,.008),(.146,.114,.111,.009),(.18,.098,.098,.008),(.207,.067,.071,.009),(.224,.025,.032,.008),(.226,.001,.001,.008)]
def faceY(x,z):
 for a,d in zip(profile,profile[1:]):
  if z<=d[0]:
   w,r,y=[lerp(i,j,(z-a[0])/(d[0]-a[0])) for i,j in zip(a[1:],d[1:])]
   return y-r*max(.001,1-(x/w)**2)**.36
 return 0
sections=[]
for z,w,r,y in profile:
 sections.append([(w*cos(t),y+r*(sin(t) if sin(t)>0 else -abs(sin(t))**.72),z) for t in [i*tau/96 for i in range(96)]])
face=skinmesh('Face',sections,skin,head)
face.modifiers.new('Silhouette','SUBSURF').render_levels=2
for x in [-1,1]:
 ball('Ear',(x*.109,.001,.048),(.017,.014,.03),skin,head)
 ball('Ear shell',(x*.118,-.012,.049),(.007,.003,.013),blush,head)
 ball('Pearl stud',(x*.116,-.012,.028),xyz(.005),gold,head,10)
ball('Nose',(0,-.108,.038),(.004,.0055,.008),skin,head)
shine=mat('Glint','ffffff',.4,0,1.4);jade=mat('Jade','16775b',.44,0,.36);mint=mat('Mint','55d598',.39,0,.4)
eyes=[]
for x in [-1,1]:
 # Curved almond patch and iris on the same cheek plane
 z0=.075
 eye=obj('Blink',None,head,(0,0,z0));eyes.append(eye)
 def ep(u,v,offset=.003):
  X=x*(.051+u);return (X,faceY(X,z0+v)-offset,v)
 strips=[]
 for i in range(33):
  t=i/32;u=(t-.5)*.064;h=sin(pi*t)**.76
  strips.append([ep(u,(t-.5)*.006+h*v) for v in (-.011,0,.016)])
 skinmesh('Sclera',strips,white,eye,False)
 def disc(n,u,v,w,h,off,m):
  vs=[ep(u,v,off)]+[ep(u+w*cos(t),v+h*sin(t),off) for t in [i*tau/40 for i in range(40)]]
  mesh(n,vs,[(0,i+1,(i+1)%40+1) for i in range(40)],m,eye)
 disc('Limbal ring',-.003,.001,.0125,.012,.005,ink)
 disc('Green iris',-.003,.001,.011,.0108,.006,jade)
 disc('Caustic',-.003,-.003,.009,.006,.0068,mint)
 disc('Pupil',-.003,.002,.0067,.008,.0079,ink)
 disc('Catchlight',-.003-x*.005,.006,.0032,.0032,.009,shine)
 disc('Reflection',-.003+x*.005,-.003,.0016,.0016,.009,shine)
 line('Liner',[ep(u,v,.010) for u,v in [(-.032,-.003),(-.02,.009),(-.004,.015),(.015,.015),(.03,.007),(.04,.014)]],.0034,ink,eye,[.06,.6,.85,1.03,.95,.02])
 line('Lower lashes',[ep(u,v,.005) for u,v in [(-.028,-.006),(.001,-.011),(.024,-.005),(.033,.004)]],.001,ink,eye,[.04,.61,.91,.1])
 for j in range(2):line('Lash',[ep(.023+j*.005,.011-j*.002,.01),ep(.032+j*.006,.018-j*.002,.01)],.0015,ink,eye,[1,.01])
 def fl(n,pts,w,m,weights):
  return line(n,[(x*u,faceY(u,v)-.002,v) for u,v in pts],w,m,head,weights)
 fl('Brow',[(.019,.105),(.041,.114),(.071,.116),(.091,.107)],.0027,ink,[.35,1,.7,.04])
 for j in range(7):
  u=.05+.0046*j;v=.046+.002*cos(j)
  fl('Blush',[(u,v-.006),(u+.003,v+.002)],.001,blush,[.25,1])
mouth=line('Smile',[(x,faceY(x,z)-.002,z) for x,z in [(-.021,.007),(-.009,.004),(0,.003),(.012,.004),(.022,.008)]],.00165,lip,head,[.1,.88,1,.8,.05])
line('Lower lip',[(-.005,-.098,-.003),(.003,-.098,-.003)],.001,white,head,[.2,1])
group('03 | Indigo hair')
cap=[]
for j in range(30):
 row=[]
 for i in range(80):
  a=i*tau/80
  t=lerp(2.68-1.51*min(1,max(0,-sin(a))*1.32)**2,.001,j/29)
  row.append((.134*sin(t)*cos(a),.011+.136*sin(t)*sin(a),.095+.148*cos(t)))
 cap.append(row)
skinmesh('Crown',cap,hair,head)
ball('Knotted bun',(0,.135,.059),(.086,.083,.08),hair2,head)
for i in range(7):
 a=(i-3)*.022
 line('Twist',[(a,.096,.125),(a+.009,.18,.113),(a,.211,.06),(a-.006,.164,-.004)],.012,hair,head,[.25,1,.8,.1])
def lock(n,pts,w,d,m,p,axis=(1,0,0),highlight=True):
 sections=[];shinepath=[]
 a,d1,e,h=map(V,pts)
 for j in range(23):
  t=j/22;u=1-t
  v=a*u**3+3*d1*u*u*t+3*e*t*t*u+h*t**3
  tan=((d1-a)*u*u+2*(e-d1)*u*t+(h-e)*t*t).normalized()
  B=tan.cross(V(axis)).normalized();A=B.cross(tan).normalized()
  k=(.25*u+sin(pi*t)**.68)*(.99-.33*t)+.009
  sections.append([v+k*(w*cos(q)*A+d*sin(q)*B) for q in [i*tau/14 for i in range(14)]])
  shinepath.append(v+k*(A*w*.34+B*d*.97))
 skinmesh(n,sections,m,p)
 if highlight:line('Silk',shinepath[4:16:2],.0011,streak,p,[.01,.51,.92,.65,.23,.01])
fringe=obj('Fringe',None,head,(0,0,.216))
for j,(u,v,z,w) in enumerate([(.045,.084,.102,.027),(-.031,-.084,.098,.034),(-.006,-.052,.108,.026),(.036,.058,.112,.02),(.012,-.003,.05,.026)]):
 lock('Fringe',[(.016,-.033,.024),(u,-.115,.013),(v*.66,-.148,z-.216+.035),(v,-.123+abs(v)*.29,z-.216)],w,.012,hair2 if j in [1,4] else hair,fringe)
tails=[]
for x in [-1,1]:
 pivot=obj('Temple',None,head,(x*.106,-.035,.154));tails.append(pivot)
 for j in range(3):
  lock('Temple curl',[(x*(-.062+j*.012),.008,.071),(x*.018,-.075+j*.028,.023),(x*.038,-.066+j*.021,-.062),(x*(-.023+j*.016),-.061+j*.03,-.18+j*.028)],.024,.014,hair if j!=1 else hair2,pivot,(1,x*.72,0))
 for j in range(6):
  q=j*.4-.36
  lock('Sweep',[(.012,-.023,.23),(x*.15*cos(q),.17*sin(q),.215),(x*.158*cos(q),.025+.155*sin(q),.07),(x*.066,.144,.025)],.03,.018,hair2 if j%3==0 else hair,head,(sin(q),-x*cos(q),0),False)
 lock('Nape',[(0,.116,.058),(x*.068,.146,.012),(x*.059,.138,-.032),(x*.087,.117,-.056)],.024,.014,hair2,head)
group('04 | Arms and articulated hands')
def bone(n,length,r1,r2):
 o=obj(n,None,body)
 oval(n+' contour',[(z*length,w,w,0) for z,w in [(0,r1),(.16,r1*1.04),(.62,r1*.83),(.95,r2),(1,r2)]],skin,o,24)
 return o
arms=[]
for side in [-1,1]:
 top=bone('Upper arm',.263,.044,.03);low=bone('Forearm',.235,.03,.018)
 ball('Shoulder',(0,0,0),xyz(.044),skin,top)
 ball('Elbow',(0,0,0),xyz(.03),skin,low)
 wrist=obj('Wrist',None,body)
 ball('Palm',(0,0,.035),(.033,.019,.049),skin,wrist)
 fingers=[]
 for j in range(4):
  x=side*(j-1.5)*.0145
  joint=obj('Knuckle',None,wrist,(x,0,.061-abs(j-1)*.004))
  length=[.072,.075,.069,.057][j]
  line('Finger',[(0,0,0),(x*.09,.002,length*.46),(x*.1,.013,length*.83),(x*.04,.021,length)],.008,skin,joint,[1.04,.97,.87,.7])
  ball('Tip',(x*.04,.021,length),xyz(.0056),skin,joint,10)
  fingers.append(joint)
 line('Thumb',[(-side*.022,0,.021),(-side*.038,.009,.045),(-side*.029,.027,.07),(-side*.018,.031,.077)],.011,skin,wrist,[1.27,1,.85,.52])
 arms.append((top,low,wrist,fingers))
flower=obj('Daisy',None,arms[1][2],(-.012,.026,.004))
stem=mat('Stem','588051')
line('Stem',[(.012,0,-.078),(0,0,.05),(.003,0,.155),(-.018,0,.231)],.0038,stem,flower)
lock('Leaf',[(0,0,.128),(.024,0,.136),(.032,0,.17),(.064,.005,.182)],.013,.002,stem,flower,highlight=False)
bloom=obj('Sun disc',None,flower,(-.018,0,.231))
for i in range(21):
 a=i*tau/21
 o=ball('Petal',(.026*sin(a),U(-.002,.004),.026*cos(a)),(.007,.003,U(.017,.024)),white,bloom,10)
 o.rotation_euler=(U(-.3,.3),a,0)
sun=mat('Pollen','ffa724',.48,0,.3)
ball('Disc',(0,-.005,0),(.014,.008,.014),sun,bloom)
for j in range(38):
 a=2.4*j;v=.012*sqrt(j/38)
 ball('Pollen',(v*cos(a),-.013+.004*j/38,v*sin(a)),xyz(.00145),gold,bloom,5)
def pose(frame,idx,goal,angles,curl):
 x=idx*2-1
 A,B,H,F=arms[idx]
 base=V((x*.15,0,.328));goal=V(goal)
 D=goal-base;L=min(.497,D.length);d=D.normalized();goal=base+d*L
 a=(.263**2-.235**2+L**2)/(2*L)
 pole=V((x*.52,.16,-1));pole=(pole-d*pole.dot(d)).normalized()
 elbow=base+d*a+pole*sqrt(max(0,.263**2-a*a))
 for o,pt,to in [(A,base,elbow),(B,elbow,goal)]:
  o.rotation_mode='QUATERNION'
  q=(to-pt).to_track_quat('Z','Y')
  if q.dot(o.rotation_quaternion)<0:q.negate()
  key(o,frame,location=pt,rotation_quaternion=q)
 key(H,frame,location=goal,rotation_euler=list(map(rad,angles)))
 for j,finger in enumerate(F):
  key(finger,frame,rotation_euler=(rad(-curl*(.25 if j==0 and not idx else 1)-j*2),rad((j-1)*x*4),0))
# timeline in frames. Cartesian wrist guides solved to upper arm and forearm.
left=[(1,.145,-.226,.075,16,13,6,54),(90,.157,-.228,.105,11,9,0,54),(138,.166,-.242,.142,8,7,0,50),(194,.174,-.25,.283,0,-6,-6,48),(240,.181,-.246,.308,7,-6,0,50),(311,.189,-.256,.235,4,6,8,50),(400,.155,-.278,.16,0,12,7,51),(512,.12,-.235,.084,14,5,0,55),(624,.18,-.239,.059,0,24,5,44),(668,.293,-.193,-.015,-5,40,0,38),(720,.45,-.09,-.045,20,78,0,25)]
right=[(1,-.207,-.053,-.155,165,-24,-10,16),(155,-.218,-.045,-.156,168,-20,0,14),(305,-.206,-.076,-.152,163,-23,0,15),(362,-.268,-.202,.015,72,-27,0,18),(391,-.251,-.226,.308,9,-17,5,0),(409,-.231,-.216,.343,3,7,5,0),(427,-.242,-.224,.327,6,-16,5,0),(462,-.157,-.208,.275,-8,24,0,12),(496,-.139,-.151,.285,-14,38,0,30),(537,-.140,-.105,.318,-7,47,0,36),(563,-.140,-.105,.318,-7,47,0,45),(582,-.157,-.135,.340,-6,52,0,46),(615,-.159,-.135,.340,-6,52,0,48),(634,-.149,-.152,.318,-1,42,0,25),(669,-.34,-.185,.091,3,-54,0,8),(720,-.49,-.07,.015,0,-87,0,0)]
for f in [1]+list(range(4,721,4)):
 for i,steps in enumerate((right,left)):
  q=sample(steps,f);pose(f,i,q[:3],q[3:6],q[6])
 t=f/24
 h=sample([(1,9,3,36),(112,4,-3,27),(192,10,5,29),(234,4,1,27),(257,2,-4,12),(310,1,-6,7),(369,3,-6,-2),(425,1,6,-5),(493,12,6,-6),(568,9,3,-8),(611,-2,-6,-10),(653,-6,-11,-12),(691,-19,4,12),(720,-20,4,18)],f)
 key(head,f,rotation_euler=[rad(h[0]+sin(t*2)*.9),rad(h[1]+sin(t*1.3)),rad(h[2])])
 key(body,f,location=(0,0,.94+.004*sin(2.55*t)),rotation_euler=(.014*sin(2*t),.012*sin(t),rad(sample([(1,14),(210,9),(333,-4),(460,3),(625,-4),(720,14)],f)[0])))
 wind=.05*sin(4*t)+.032*cos(6*t)+.32*exp(-((f-675)/26)**2)
 key(fringe,f,rotation_euler=(wind*.15,wind*.43,wind*.23))
 for i,o in enumerate(tails):key(o,f,rotation_euler=(-.05+wind*.65,wind*(1+i*.14),wind*.3))
 key(tie,f,rotation_euler=(-abs(wind)*.65,wind*.39,0))
 key(bloom,f,rotation_euler=(.21*sin(t),.19*sin(t*2),-.33+wind))
for f in (38,125,220,262,349,415,501,598,663):
 for o in eyes:
  for df,v in [(-4,1),(0,.055),(1,.055),(5,1)]:key(o,f+df,scale=(1,1,v))
for f,v in [(1,.58),(205,.63),(280,.84),(373,1.07),(438,.92),(530,.59),(618,1.03),(695,.61)]:key(mouth,f,scale=(v,1,v))
for f,l in [(1,(0,0,0)),(563,(0,0,0)),(582,(-.014,-.032,.012)),(631,(-.014,-.032,.012)),(654,(0,0,0))]:key(pull,f,location=l)
group('05 | Cafe - lantern alley')
asphalt=mat('Rain slate','192236',.16,.49)
wood=mat('Rosewood','452539');brass=mat('Bronze','a66a42',.34,.65);blue=mat('Patina','134155',.33,.22)
tea=mat('Hearth','ff9941',.6,0,3.1);honey=mat('Lantern paper','ffba63',.6,0,5)
aqua=mat('Turquoise','56edff',.4,0,5);neon=mat('Peach','ff5544',.4,0,6)
n=asphalt.node_tree
noise=n.nodes.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=6
coord=n.nodes.new('ShaderNodeTexCoord');bump=n.nodes.new('ShaderNodeBump')
bump.inputs['Strength'].default_value=.25;bump.inputs['Distance'].default_value=.009
n.links.new(coord.outputs['Object'],noise.inputs['Vector']);n.links.new(noise.outputs[0],bump.inputs['Height']);n.links.new(bump.outputs[0],n.nodes['Principled BSDF'].inputs['Normal'])
box('Wet street',(0,3,-.033),(22,42,.06),asphalt)
for x in [-1,1]:
 for i in range(9):
  y=i*2.7-3.6;wall=x*(2.5 if x<0 else 3.1)
  box('Cafe wall',(wall,y,2.8),(.23,2.72,6),wood if x<0 else blue)
  box('Glow',(wall-x*.14,y,1.44),(.05,2.4,1.79),tea if x<0 else aqua if i%3==1 else blue)
  for j in range(7):box('Frame',(wall-x*.19,y-1.2+j*.4,1.44),(.08,.043,1.85),black)
  for z in [.56,.94,1.96,2.32]:box('Sill',(wall-x*.211,y,z),(.1,2.5,.047),black)
  for j in range(11):
   h=U(.07,.29)
   box('Bottle',(wall-x*.235,y+U(-1.1,1.1),.96+h/2),(.07,.083,h),wood)
  box('Canopy',(wall-x*.49,y,2.51),(.93,2.7,.15),blue if x<0 else wood).rotation_euler.y=-x*.23
  box('Valance',(wall-x*.94,y,2.38),(.04,2.69,.162),trim)
  box('Stripe',(wall-x*.965,y,2.327),(.01,2.68,.014),gold)
  pos=wall-x*.82
  line('Flex',[(pos,y,2.4),(pos,y,2.03)],.011,black)
  ball('Paper lamp',(pos,y,2.01),(.126,.126,.201),honey if x<0 else neon,None,10)
  for j in range(-3,4):
   w=.125*sqrt(1-(.27*j)**2)
   rot(ring('Rib',(pos,y,2.01+.054*j),w,.004,wood),(90,0,0))
  if x<0:
   a=(wall+.68,y,.725)
   oval('Table top',[(-.02,.31,.31,0),(.02,.31,.31,0)],wood).location=a
   box('Column',(a[0],y,.355),(.07,.07,.71),brass)
   for j in [-1,1]:
    box('Seat',(a[0],y+j*.485,.45),(.38,.38,.041),wood)
    for k in [-1,1]:
     line('Chair',[(a[0]+k*.15,y+j*.34,0),(a[0]+k*.15,y+j*.35,.45),(a[0]+k*.15,y+j*.66,.45),(a[0]+k*.15,y+j*.68,.01)],.018,brass)
    line('Hoop',[(a[0]+u,y+j*.67,z) for u,z in [(-.175,.45),(-.17,.774),(0,.88),(.17,.774),(.175,.45)]],.018,brass)
for i in range(17):
 x=U(-4,4);z=U(3.2,10);y=U(13,19)
 box('Tower',(x,y,z/2),(.91,.91,z),black)
 for j in range(14):box('Window',(x+U(-.32,.32),y-.48,U(.42,z)),(.16,.02,.115),rng.choice([aqua,tea,trim]))
for i in range(7):
 y=2.4+i*1.7
 line('Festoon',[(x,y,2.4+.1*x*x) for x in (-2,-1,0,1,2)],.009,black)
 for j in range(13):
  x=j*.32-1.85
  ball('Festoon lamp',(x,y,2.35+.1*x*x),xyz(.042),rng.choice([aqua,honey,tea]),None,6)
# luminous rain, eight layered banks
rain=mat('Rain','96c8e9',.4,.1,1.16)
for j in range(8):
 vs=[];fs=[]
 for k in range(168):
  x=U(-2.6,2.6);y=U(-2.8,8);z=U(-1,5)
  if abs(x)<.32 and y<.44:continue
  a=len(vs);w=U(.00084,.00167);h=U(.03,.13)
  vs.extend([(x-w,y,z),(x+w,y,z),(x+.017,y,z+h)]);fs.append((a,a+1,a+2))
 o=mesh('Downpour',vs,fs,rain)
 key(o,1,location=(0,0,0));key(o,11+j,location=(-.23,0,-1.65))
 for fc in o.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
  for k in fc.keyframe_points:k.interpolation='LINEAR'
  fc.modifiers.new('CYCLES')
for i in range(60):
 o=ball('Windblown petals',(0,0,0),(.014,.004,.025),white,None,7)
 f=U(-160,697);x=U(-2.9,-.15);y=U(-.68,1.3)
 for j in range(6):
  key(o,f+j*34,location=(x+.62*j,y+.26*sin(j),2.64-.58*j+.15*cos(j)),rotation_euler=(j*1.51,j*.83+x,j*1.4))
def light(n,l,c,pow,size,to=(0,0,1.28),point=False):
 d=b.data.lights.new(n,'POINT' if point else 'AREA');d.energy=pow;d.color=c
 if point:d.shadow_soft_size=size
 else:d.shape='DISK';d.size=size
 o=obj(n,d,None,l);o.rotation_euler=(V(to)-V(l)).to_track_quat('-Z','Y').to_euler();return o
light('Key',(-1.7,-2.5,2.62),(1,.66,.45),105,2)
light('Cool fill',(1.6,-1.93,1.79),(.43,.64,1),57,1.7)
light('Blue edge',(1.1,.85,2.29),(.13,.57,1),154,.97)
light('Sunset edge',(-1.27,.46,1.93),(1,.32,.099),97,.8)
for x in [-1,1]:light('Lantern pool',(x*1.6,2,1.7),(1,.35,.09) if x<0 else (.05,.56,1),135,.65,(x*1.4,2,0))
group('06 | Spark and shockwave')
spark=mat('Flare','ff9225',.5,0,19);hot=mat('Core','fff4c1',.4,0,48)
flare=obj('Embers',None,pull,(0,-.02,-.014))
for i in range(89):
 a=U(0,tau);v=V((sin(a),U(-.6,.45),cos(a)));speed=U(.08,.34)
 o=ball('Ember',(0,0,0),(.0013,.0013,U(.006,.024)),rng.choice([spark,hot]),flare,5)
 o.rotation_euler=v.to_track_quat('Z','Y').to_euler()
 f=rng.randint(565,671)
 for dt,sz in [(0,.0001),(3,1),(13,.0001)]:key(o,f+dt,location=v*(.01+speed*dt/13),scale=xyz(sz))
lamp=light('Ignition',(0,-.21,1.33),(1,.34,.042),0,.08,point=True)
for f,v in [(1,0),(562,0),(570,1),(582,4),(590,.8),(607,2),(625,1),(647,10),(665,1),(677,16),(697,89),(712,1350),(720,5500)]:key(lamp.data,f,energy=v)
blast=obj('Bloom',None,None,(0,.55,1.28))
for j in range(84):
 a=U(0,tau);v=V((sin(a),U(-.3,.4),cos(a)));length=U(1,4.9)
 o=oval('Ray',[(0,.015,.01,0),(.33,.035,.04,0),(length,.0002,.0002,0)],spark if j%3 else hot,blast,5)
 o.rotation_euler=v.to_track_quat('Z','Y').to_euler()
for i in range(3):
 o=ring('Pressure wave',(0,0,0),.6+i*.23,.008+i*.006,hot,blast);o.rotation_euler.x=U(-.6,.6)
for f,v in [(1,.00001),(655,.00001),(672,.35),(690,.79),(707,2.42),(720,5)]:key(blast,f,scale=xyz(v))
for i in range(22):
 o=ball('Incandescence',(U(-.62,.62),U(-.16,.16),U(-.44,.44)),xyz(U(.26,.54)),hot if i%3 else spark,blast,10)
for f,v in [(1,0),(690,0),(701,1.4),(709,5),(716,10),(720,10)]:key(s.view_settings,f,exposure=v)
group('07 | Camera')
cam=obj('After rain',b.data.cameras.new('Cinema'))
s.camera=cam;cam.data.clip_start=.012;cam.data.dof.use_dof=True
shots=[
(1,'The street',(-1.05,-3.37,.245),(.13,0,.49),32,(-.75,-2.64,1.16),(-.19,0,1.16),42,2.1),
(121,'A little sun',(-.40,-.88,1.16),(.15,-.21,1.31),53,(-.28,-.80,1.57),(.12,-.19,1.505),54,2.9),
(241,'Blue hour',(.095,-1.065,1.53),(.06,-.07,1.49),58,(-.03,-.685,1.5),(-.012,-.086,1.474),54,3.7),
(361,'Hello',(-.23,-1.32,1.415),(-.051,-.06,1.398),46,(.17,-1.105,1.49),(-.072,-.04,1.41),45,3.2),
(505,'Pin',(-.37,-.55,1.34),(-.046,-.054,1.357),66,(-.18,-.486,1.4),(-.054,-.073,1.369),63,5.6),
(601,'A secret',(-.24,-.73,1.408),(-.03,-.079,1.457),59,(-.083,-.76,1.527),(-.025,-.078,1.464),58,3.8),
(649,'Ignition',(.14,-1.49,1.39),(0,0,1.35),51,(.46,-4.2,.58),(0,0,.93),33,2.3)]
for j,(start,name,fr,a,l,to,d,h,stop) in enumerate(shots):
 end=shots[j+1][0]-1 if j+1<len(shots) else 720
 s.timeline_markers.new(name,frame=start)
 for f in list(range(start,end,3))+[end]:
  t=(f-start)/(end-start);t=.43*t+.57*t*t*(3-2*t)
  eye=V(fr).lerp(V(to),t);aim=V(a).lerp(V(d),t)
  if j==1:
   s.frame_set(f)
   aim=aim.lerp(bloom.matrix_world.translation,.44)
  if j==6 and f>670:aim+=V((.027*sin(f*3),0,.024*cos(f*2)))*exp(-.055*(f-670))
  key(cam,f,location=eye,rotation_euler=(aim-eye).to_track_quat('-Z','Y').to_euler())
  key(cam.data,f,lens=lerp(l,h,t))
  key(cam.data.dof,f,focus_distance=(eye-aim).length,aperture_fstop=stop)
for o in [cam,cam.data]:
 for fc in o.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
  for k in fc.keyframe_points:k.interpolation='LINEAR'
s.frame_set(1)
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('scenes/after_rain.blend'),compress=True)
