col('11  /  Bridge • waterline plaster, medallions and edging')
# carved arches connecting bridge piers, white apron above the water
for d in [-1,1]:
 for i in range(5):
  a=-25.6+i*3.45;b=a+3.45
  def archpt(t):
   y=a+3.45*t;z=deck(y)-.48
   return V((d*1.072,y,z-(.186+.646*min(1,z)*(1-(sin(pi*t))**.57))))
  for k in range(30):
   l=archpt(k/30);m=archpt((k+1)/30)
   quad(l,m,V((m.x,m.y,deck(m.y)-.411)),V((l.x,l.y,deck(l.y)-.411)),0)
  for delta,ma,r in [(.0,0,.094),(.113,2,.038)]:
   pipe([archpt(j/30)+X*d*.031+Z*delta for j in range(31)],r,ma,8)
 for i in range(6):
  y=-25.6+i*3.45;z=deck(y)
  lathe(.92*d,y,-.06,[(0,.591),(.128,.588),(.161,.495),(.299,.481),(.347,.407),(.491,.396)],0,12)
  for q in [.159,.389]:tor(d*.92,y,q,.431,.03,2,16)
 for j in range(42):
  y=-26.788+j*.474;z=deck(y);u=bw(y)
  linked(rosette,(d*(u+.253),y,z+.544),d*pi/2,.705)
  linked(rosette,(d*(u-.229),y,z+.544),-d*pi/2,.641)
  # Raised silver-and-ceramic rolled toe molding under the frieze.
  p=V((d*(u+.152),y,z-.282))
  for k in [-1,1]:
   u1=V((0,k*.237,0));h=(deck(y+k*.237)-z)
   ps=bez([p,p+u1*.291+Z*(h*.291-.156),p+u1*.816+Z*(h*.816-.174),p+u1+Z*h],9)
   pipe(ps,.049,0,7)
   tess([a+X*(d*.048) for a in ps],[.014]*10,X*d)
 for i in range(2):
  y=-26.5 if i==0 else -7.25
  for j in range(4):
   linked(facepanel,(d*1.78,y-.456,.357+j*.463),0,.991)
 for j in range(21):
  x=(1.148+5.211*sin(pi*j/20))*d;y=-31.468-5.018*cos(pi*j/20)
  linked(rosette,(x,y,.654),d*(pi*j/20),1.071)
put('Arched piers and rolled plaster edge')
# Hairline ceramic strips, sills, transoms and roof shingles
for d in [-1,1]:
 for y in [-4.88,-2.25,.16,3.35,6.55,9.75,12.95,16.15]:
  x=d*(3.34 if y<0 else 4.25)
  for j in range(16):
   a=j*pi/8;u=V((cos(a),sin(a),0));v=V((-sin(a),cos(a),0))
   for k in range(2):
    p=V((x,y,2.854 if k==0 else 6.93))+u*(.309 if k==0 else .301)
    petal(p,v,Z*(1-2*k),.561,.058,.76)
   for k in range(9):
    z=3.392+k*.386
    p=V((x,y,z))+u*(.307-k*.00335)
    lozenge(p,v*.041,Z*.113,2 if k%3 else 3)
 for j in range(5):
  y=1.77+j*3.2
  x=4.634*d
  for q in [-1,1]:
   band((x,y+q*.644,3.774),(x,y+q*.644,5.877),.04,2,6)
  for q in range(5):
   v=V((d*4.562,y+(q-2)*.197,3.292))
   pipe([v,v-Z*.132,v-Z*.32],[.081,.073,.001],0,6)
put('Columns • double lotus cuffs and inlaid shafts')
# Frame the smaller forecourt with concentric beds, lanterns and paired paths
col('11B  /  Forecourt • processional gardens')
for d in [-1,1]:
 for j in range(3):
  x=GX+d*(8.241+j*4.177);y=-31.679+j*2.584
  disk(x,y,.427,2.39,.054,28,36)
  tor(x,y,.504,2.311,.097,6,48)
  for k in range(18):
   a=k*pi/9;egg((x+1.923*cos(a),y+1.923*sin(a),.583),(.4,.41,.254),28,8,5)
  linked(wish,(x,y,.461),j,.66)
 for x1,y in [(14.748,-32.4),(15.119,-23.565),(14.221,17.467)]:
  x=d*x1
  lathe(x,y,-.307,[(0,3.31),(.534,3.308),(.607,3.174),(.733,2.876)],7,56)
  tor(x,y,.22,3.296,.105,6,64)
  disk(x,y,.43,1.438,.128,6,20)
  for k in range(24):
   t=k*2*pi/24;r=2.463
   egg((x+cos(t)*r,y+sin(t)*r,.513),(.367,.362,.264),28,9,6)
  lathe(x,y,.474,[(0,.622),(.142,.622),(.231,.461),(.586,.399),(.74,.591),(.991,.359)],0,16)
  for j in range(6):
   a=j*pi/3
   flame(x+cos(a)*.319,y+sin(a)*.319,1.124,1,1.212,.16,1,a)
  lotus(x,y,1.401,.301,1.416,1)
 for k in range(19):
  x=d*3.362
  y=-41.6-1.07*k
  box(x,y,.623,.348,.991,.264,28)
put('Circular water parterres and low shrubs')
# Paved entries leading to the wish courtyard and the white hall.
for i in range(3):box(0,22.116+i*.368,1.752-i*.452,3.325,.393,.687,6)
for j in range(7):
 y=23.51+j*1.289;box(0,y,.296,3.204,1.289,.382,6)
 for d in [-1,1]:
  box(d*1.482,y,.48,.259,1.288,.101,0)
  lotus(d*1.479,y-.451,.481,.173,.852,1)
for d in [-1,1]:banister(d*1.451,23.107,.475,d*1.451,31.54,24,0,2,.77)
# rim lighting in the narrow recesses comes from the daylight environment
put('The rear footbridge')
s.unit_settings.system='METRIC'
s['Study']='Wat Rong Khun, Chiang Rai | sculptural interpretation / not a measured survey'
s['Focus']='Naga, kranok, layered mirror tesserae, exterior architecture and water gardens'
s['Frame']='Still photography only, ten numbered cameras'
s['Environment']='Poly Haven • Kloofendal 48d Partly Cloudy (Pure Sky) / CC0'
s['Unique faces']=sum(len(m.polygons) for m in set(o.data for o in s.objects if o.type=='MESH'))
s['Faces including instances']=sum(len(o.data.polygons) for o in s.objects if o.type=='MESH')
print('Including linked meshes',s['Faces including instances'],flush=True)
