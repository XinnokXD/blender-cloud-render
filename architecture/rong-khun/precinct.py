# The larger precinct is a pictorial arrangement. Coordinates in metres.
col('07  /  Ganesh court • second pool and ornamental bridge')
GX,GY=45,5.5
def disk(x,y,z,r,h,m,n=80):
 lathe(x,y,z,[(0,r),(h,r)],m,n,1,False)
def circ(x,y,z,r,n=80):
 return [V((x+r*cos(a*2*pi/n),y+r*sin(a*2*pi/n),z)) for a in range(n+1)]
def ringwalk(x,y,z,r,w,m=25):
 a=circ(x,y,z,r);b=circ(x,y,z,r+w)
 for i in range(len(a)-1):quad(a[i],b[i],b[i+1],a[i+1],m)
def edged(x,y,z,w,h,mat=25):
 box(x,y,z-.055,w,h,.11,mat)
 if w>h:
  for d in [-1,1]:box(x,y+d*h*.497,z,w,.134,.087,6)
 else:
  for d in [-1,1]:box(x+d*w*.497,y,z,.13,h,.088,6)
def tor(x,y,z,r,w,m,n=64):
 pipe(circ(x,y,z,r,n),w,m,7)
def gold(pro):
 subst={0:21,1:27,2:22,3:23,14:27,15:23,29:27}
 for i,ma in subst.items():pro.data.materials[i]=materials[ma]
 return pro
# A square parcel with a curved lake edge cut right through it
for j in range(4):
 a,b,c,d=[(25,-40,87,-40),(87,-40,87,34),(87,34,25,34),(25,34,25,-40)][j]
 u=V((a,b,.449));v=V((c,d,.449));g=V((GX,GY,.449))
 pts=[u.lerp(v,i/96) for i in range(97)]
 edge=[g+(p-g).normalized()*18.9 for p in pts]
 for i,(p,q) in enumerate(zip(edge,edge[1:])):
  quad(p,pts[i],pts[i+1],q,7)
  quad(p,q,q-Z*.66,p-Z*.66,15)
 pipe(edge,.079,6,6)
lathe(GX,GY,-.13,[(0,12.76),(.23,12.64),(.39,12.3),(.7,11.017),(.79,10.77)],7,96)
tor(GX,GY,.081,12.673,.09,6,104)
ringwalk(GX,GY,.666,9.6,1.18);ringwalk(GX,GY,.463,19.61,2.19)
for r in [19.6,21.82]:tor(GX,GY,.478,r,.074,6)
edged(GX,-28,.491,3.53,23)
edged(7,-40,.499,103,3.409)
edged(-26.4,-1.6,.50,2.63,77.45)
edged(-.6,34,.494,58.1,3.8)
edged(24.87,-1,.49,2.26,76.3)
edged(0,28,.52,3.39,14.28)
for d in [-1,1]:
 for i in range(4):
  x=d*(12.15+i*2.73);y=-37.17
  disk(x,y,.238,1.87,.246,7,32)
  tor(x,y,.459,1.774,.105,28,32)
  for j in range(18):
   a=j*pi/9;egg((x+1.48*cos(a),y+1.48*sin(a),.627),(.338,.322,.263),28,7,5)
put('Two water courts • tapered island and raised walks')
def banister(x,y,z,X1,Y1,count,m=21,gm=22,h=1):
 for v in [.08,.186,.874,1.011]:
  band((x,y,z+h*v),(X1,Y1,z+h*v),h*(.071 if v!=1.011 else .049),m if v!=.874 else gm,8)
 for j in range(count+1):
  f=j/count
  lathe(x+(X1-x)*f,y+(Y1-y)*f,z,[(h*a,h*b) for a,b in [(.1,.098),(.277,.084),(.321,.062),(.414,.093),(.703,.053),(.76,.095),(.899,.124)]],m,8)
def gildedcap(x,y,z,r,h,n=24,m=21,gl=22):
 # concave neck and stepped lotus finial
 lathe(x,y,z,[(a*h,b*r) for a,b in [(0,.998),(.043,1.019),(.084,.952),(.137,.94),(.176,.73),(.222,.71),(.276,.52),(.33,.32),(.396,.28),(.441,.32),(.473,.214),(.64,.17),(.836,.064),(1,.008)]],m,n)
 for i in range(10):
  a=.441+.039*i;w=.313*r*(1-.088*i)
  lathe(x,y,z+a*h,[(0,w*.926),(.009*h,w),(.019*h,w),(.023*h,w*.71)],gl if i%3==0 else m,n)
 for i in range(12):
  a=pi*i/6
  pipe([(x+r*c*cos(a),y+r*c*sin(a),z+h*b) for b,c in [(.054,.926),(.145,.963),(.214,.738),(.32,.483),(.389,.372)]],[r*.044,r*.098,r*.076,r*.038,.001],m,6)
def goldcolumn(x,y,z,r,h):
 lathe(x,y,z,[(a*h,b*r) for a,b in [(0,1.55),(.077,1.55),(.101,1.24),(.169,1.16),(.197,.926),(.817,.89),(.911,1.403),(.955,1.34),(.976,1.67),(1,1.726)]],21,12,1,False,pi/12)
 for a,b in [(.093,1.38),(.179,1.213),(.836,1.023),(.926,1.496),(.967,1.573)]:tor(x,y,z+h*a,r*b,r*.083,22,16)
 for j in range(8):
  t=j*pi/4;v=V((cos(t),sin(t),0));p=V((x,y,z))
  band(p+v*r*.91+Z*h*.183,p+v*r*.89+Z*h*.831,.041*r,22,5)
def cupola(x,y,z,r,h,open_h,fin,n=8,m=21,gl=22):
 ang=pi/n
 for i in range(n):
  a=2*pi*i/n+ang
  u=x+.749*r*cos(a);v=y+.749*r*sin(a)
  if m==21:goldcolumn(u,v,z,r*.094,open_h)
  else:column(u,v,z,open_h,r*.107)
 for a,b,dh,ma in [(.812,.854,-.116,m),(.988,.995,-.029,gl),(1.038,1.03,.025,m)]:
  lathe(x,y,z+open_h,[(dh*h,a*r),((dh+.071)*h,b*r)],ma,n,1,False,ang)
 def f(q):return 1.058-.972*(1-(1-q)**2.335)
 lathe(x,y,z+open_h,[(h*j/15,r*f(j/15)) for j in range(16)],m,n,1,False,ang)
 for j in range(n):
  a=j*2*pi/n+ang
  P=[V((x+r*f(q/16)*cos(a),y+r*f(q/16)*sin(a),z+open_h+h*q/16)) for q in range(17)]
  pipe(P,r*.025,gl,7)
  for k in range(1,5):
   v=P[k];pipe([v,v+V((cos(a),sin(a),.9))*r*.113,v+V((cos(a),sin(a),1.89))*r*.201],[.045*r,.073*r,.001],m,6)
 gildedcap(x,y,z+open_h+h*.802,r*.28,fin,20,m,gl)
# Embossed square plinth, recessed colonnade and nested balustrades
def ganesh():
 x,y=GX,GY
 for z,w,h,ma in [(.681,15.7,.224,23),(.944,15.51,.32,21),(1.182,15.168,.176,22),(1.289,14.96,.115,21),(3.73,15.598,.26,21),(3.932,15.874,.163,22),(4.102,16,.19,21),(4.198,15.876,.042,27)]:
  box(x,y,z,w,w,h,ma)
 box(x,y,2.356,10.34,10.34,2.739,27)
 for d in [-1,1]:
  for j in range(9):
   a=(j-4)*1.818
   goldcolumn(x+a,y+d*7.294,1.241,.187,2.396)
   if j not in [0,8]:goldcolumn(x+d*7.294,y+a,1.241,.187,2.396)
   if j%2!=0:
    box(x+d*5.192,y+a,2.386,.121,1.19,1.825,4)
    box(x+a,y+d*5.192,2.386,1.19,.121,1.825,4)
  for e in [-1,1]:
   banister(x+2.229*e,y+7.53*d,4.211,x+5.968*e,y+7.53*d,13)
   banister(x+7.53*d,y+1.985*e,4.211,x+7.53*d,y+5.968*e,13)
 for i in range(15):
  top=4.223-i*.23
  box(x,y-7.338-i*.242,(top+.64)*.5,3.6,.265,top-.64,21)
  box(x,y-7.34-i*.242,top,3.727,.268,.045,22)
 for d in [-1,1]:
  for z,r in [(4.45,.189),(5.245,.097)]:
   band((x+d*1.915,y-7.203,z),(x+d*1.915,y-10.98,z-3.409),r,22,9)
  for i in range(15):
   a=i/14;goldcolumn(x+d*1.915,y-7.203-a*3.769,4.422-3.409*a,.097,.838)
ganesh();put('Golden plinth • fourteen bays and processional stairs')
for j,xy in enumerate([(5.981,5.981),(5.981,-5.981),(-5.981,-5.981),(-5.981,5.981),(0,6.42),(6.42,0),(-6.42,0)]):
 if j==0:
  cupola(0,0,0,2.065,1.917,2.564,3.594)
  turret=put('Small corner chatra')
 linked(turret,(GX+xy[0],GY+xy[1],4.212),0,1 if j<4 else .785)
# three progressively narrower octagonal roofs and an open central shrine
x=GX;y=GY
for r,h,z,dh,ma in [(5.4,.38,4.196,.497,21),(5.052,.158,4.793,.181,22),(4.914,.41,4.934,.48,21)]:
 lathe(x,y,z,[(0,r),(h,r*.981),(dh,r)],ma,8,1,False,pi/8)
for j in range(8):
 a=j*pi/4+pi/8;b=a+pi/4
 u=V((cos(a),sin(a),0));v=V((cos(b),sin(b),0))
 goldcolumn(x+u.x*4.438,y+u.y*4.438,5.41,.417,5.419)
 p=V((x,y,9.926));P=bez([p+u*4.456-Z*.79,p+u*4.387+Z*.697,p+v*4.387+Z*.697,p+v*4.456-Z*.79],18)
 for q in [0,.146,.293]:pipe([a+Z*q for a in P],.13 if q!=.146 else .064,21 if q!=.146 else 22,8)
for j in range(3):
 r=5.917-j*1.331;z=10.794+1.731*j;h=2.479-j*.324
 for k in range(3):
  lathe(x,y,z-.356+k*.121,[(0,r*(.93+.032*k)),(.139,r*(.944+.036*k))],21 if k!=1 else 22,8,1,False,pi/8)
 lathe(x,y,z,[(0,r),(.159*h,r*.836),(.66*h,r*.552),(h,r*.477)],27,8,1,False,pi/8)
 for i in range(8):
  a=i*pi/4+pi/8;b=a+pi/4;u=V((cos(a),sin(a),0));v=V((cos(b),sin(b),0));p=V((x,y,z))
  pipe([p+u*r,p+u*r*.86+Z*h*.16,p+u*r*.574+Z*h*.66,p+u*r*.475+Z*h],.118,22,8)
  for g in range(9):
   w=u.lerp(v,(g+.5)/9)
   pipe([p+w*r+Z*.036,p+w*r*.84+Z*h*.158,p+w*r*.553+Z*h*.661,p+w*r*.473+Z*h],[.077,.066,.059,.044],21,7)
   p1=p+w*r
   egg(p1-Z*.37,(.081,.081,.15),22,8,5)
  for k in range(3):
   point=p+u*(r-.221*k)+Z*(k*.261)
   pipe([point,point+u*.54+Z*.488,point+u*.748+Z*1.33,point+u*.724+Z*1.967],[.229,.173,.091,.001],21,9)
gildedcap(x,y,15.722,1.749,7.435)
put('Central mandapa • triple-tier canopy with chased ribs')
# A small seated elephant-headed image inside the open pavilion.
disk(x,y,5.432,1.896,.376,23,16);disk(x,y,5.828,1.696,.249,22,16)
egg((x,y,7.111),(1.077,.797,1.125),23,22,15);egg((x,y-.305,8.452),(.723,.654,.696),23,24,15)
for d in [-1,1]:
 egg((x+d*.728,y-.129,8.441),(.51,.237,.604),21,20,12)
 egg((x+d*.741,y-.328,6.452),(.798,.699,.477),23,16,9)
 egg((x+d*.324,y-.894,8.562),(.088,.055,.086),20,12,8)
 pipe(bez([(x+d*.823,y,7.741),(x+d*1.608,y-.127,7.536),(x+d*1.012,y-.847,6.985),(x+d*.632,y-.878,6.784)],16),.207,23,11)
 pipe([(x+d*.327,y-.831,8.27),(x+d*.409,y-1.171,7.941),(x+d*.487,y-1.283,8.084)],[.093,.057,.002],22,9)
pipe(spline([(x,y-.759,8.526),(x-.047,y-1.097,8.107),(x+.047,y-1.149,7.646),(x+.412,y-1.147,7.568),(x+.568,y-1.178,7.815)],5),[.239-i*.008 for i in range(21)],23,16)
gildedcap(x,y-.246,8.822,.731,1.528);put('Small votive sculpture • sheltered image')
# Ornamental golden footbridge on the south axis
box(GX,-10.238,.693,3.67,9.976,.329,27)
for d in [-1,1]:
 x=GX+d*1.824
 banister(x,-15.199,.868,x,-5.284,32,21,22)
 for j in range(5):
  y=-15.188+j*2.426;goldcolumn(x,y,-.02,.162,2.036);gildedcap(x,y,2.02,.301,1.196)
 for j in range(2):
  y=-15.234+j*9.89;goldcolumn(x,y,.798,.235,3.27);gildedcap(x,y,4.088,.476,2.089)
 for off in (0,.244,.325):
  P=bez([(x,-15.111,4.264+off),(x,-11.62,2.49+off),(x,-8.92,2.49+off),(x,-5.387,4.264+off)],28);pipe(P,.056,21,8)
  for b in P:
   if off==0:band((x,b.y,1.787),b,.016,22,6)
put('Golden bridge • scalloped cables and finials')

col('08  /  The gold house • triple gables and central balcony')
# Golden two-storey utility house west of the lake. Build as a reusable module.
def annexe():
 base(0,0,0,9.82,15.2,.747)
 box(0,.67,3.97,8.271,10.912,6.523,27)
 for a,h,w in [(1.014,.142,9.1),(3.658,.217,9.267),(3.957,.134,9.41),(6.812,.168,9.33),(7.15,.237,9.476)]:
  box(0,0,a,w,14.289,h,0)
 for d in [-1,1]:
  for j in range(7):
   y=-6.621+j*2.217
   column(4.388*d,y,.598,6.594,.229)
   if j in [1,6]:continue
   for h in [2.113,5.478]:
    box(4.149*d,y+1.06,h,.028,1.123,1.934,5)
    box(4.166*d,y+1.06,h,.052,.986,1.782,4)
    for q in [-1,1]:box(4.241*d,y+1.06+q*.543,h,.189,.113,2.054,2)
    for q in range(5):box(4.211*d,y+1.06+.164*(q-2),h,.047,.026,1.74,1)
  for h in [.719,4.091]:column(d*2.47,-6.669,h,3.072,.241)
  for j in range(2):
   box(2.382*d,-4.866,2.048+j*3.287,1.494,.146,2.147,5)
   for k in range(7):box(2.382*d+(k-3)*.181,-4.966,2.048+j*3.287,.027,.05,2.037,1)
 box(0,-4.882,2.074,2.473,.17,2.759,4)
 box(0,-4.89,5.544,2.633,.162,2.286,4)
 for i in range(3):box(0,-7.843-i*.432,.617-.201*i,4.667,.541,.231,0)
 for d in [-1,1]:
  banister(d*2.412,-6.731,.741,d*4.279,-6.731,9,0,2)
  banister(0,-6.786,3.985,d*4.287,-6.786,17,0,2)
 put('Gold house • main block')
 roof('Gold house • lower gables',0,-7.95,7.422,5.406,11.432,4.589,True)
 roof('Gold house • inner roof',0,-5.736,6.687,4.627,12.995,4.851,True)
 for d in [-1,1]:
  a=d*5.324
  base(a,-4.86,.02,3.71,6.201,.553);box(a,-4.82,2.826,3.414,5.832,4.624,27)
  arch(a,-7.753,1.098,.619,2.134)
  for k in [-1,1]:
   column(a+k*1.593,-7.814,.607,4.634,.168)
   for i in range(2):flameleaf(a+k*(1.302+i*.246),-7.932,3.528,1.796+i*.142,k,.103,(-1,),1)
  put('Golden lobby • mirrored aureole')
  roof('Gold house • wing',a,-8.651,-.815,2.298,8.024,2.836)
for x,y in [(-37,5)]:
 startObjects=set(s.objects);annexe()
 for o in set(s.objects)-startObjects:
  gold(o);o.location=(x,y,.46)
goldenPanel=facepanel.copy();goldenPanel.data=facepanel.data.copy();C.objects.link(goldenPanel);goldenPanel.name='Gilded volutes • cornice';goldenPanel['is_set']=False;goldenPanel.rotation_euler=(0,0,0);gold(goldenPanel)
for d in [-1,1]:
 for j in range(13):
  linked(goldenPanel,(-37+4.689*d,-1.219+j*1.021,4.159),d*pi/2,1.22)
 for j in range(10):
  linked(goldenPanel,(GX+d*7.936,GY-6.633+j*1.473,3.682),d*pi/2,1.817)
  linked(goldenPanel,(GX-6.633+j*1.473,GY+d*7.936,3.682),pi if d>0 else 0,1.817)
col('09  /  Votive leaves • wishing well, silver trees and alleys')
# Wishing well with a scalloped two-level shade canopy
hx,hy=-36,-17.5
disk(hx,hy,.422,9.298,.046,25,72)
for i in range(3):disk(hx,hy,.456+i*.142,5.653-.263*i,.158,0,8)
for r in [6,6.283,8.93]:tor(hx,hy,.472,r,.029,24,88)
lathe(hx,hy,.82,[(0,1.73),(.094,1.795),(.242,1.449),(.693,1.594),(.874,1.931),(.938,1.891),(.905,1.573),(.303,1.205)],0,56,1,True)
disk(hx,hy,1.201,1.359,.156,13,48)
cupola(hx,hy,.896,5.294,3.002,3.896,5.426,8,0,2)
for i in range(8):
 a=i*pi/4+pi/8;b=a+pi/4
 A=V((hx+4.96*cos(a),hy+4.96*sin(a),4.747));B=V((hx+4.96*cos(b),hy+4.96*sin(b),4.747))
 for j in range(11):
  p=A.lerp(B,j/11)
  pipe([p,p-Z*.28,p-Z*(.544+.18*sin(j*.54))],[.177,.092,.003],0,7)
 for q in range(2):
  P=bez([A-Z*(1.095+.154*q),A+Z*(.104-.173*q),B+Z*(.104-.173*q),B-Z*(1.095+.154*q)],16)
  pipe(P,.096 if q==0 else .063,0 if q==0 else 2,7)
put('Octagonal wishing well • stepped pavilion and basin')
def pendant(x,y,z,l,w,a):
 u=V((cos(a),sin(a),0));v=V((-sin(a),cos(a),0));p=V((x,y,z))
 band(p,p-Z*.073,.005,24,4)
 p=p-Z*.063
 t=[p+u*(w*b)-Z*(q*l) for b,q in [(0,.113),(-.34,.001),(-.78,.051),(-1,.211),(-.91,.411),(-.29,.758),(0,1),(.29,.758),(.91,.411),(1,.211),(.78,.051),(.34,.001)]]
 vtx=[p-Z*l*.389+v*.016]+t;geo(vtx,[(0,j+1,((j+1)%12)+1) for j in range(12)],pick([2,2,3,24,29]))
lathe(0,0,0,[(0,.774),(.093,.827),(.157,.682),(.294,.443),(.73,.274),(1.176,.329),(1.573,.402),(1.807,.269),(2.235,.154),(5.5,.087)],0,22)
for j in range(7):flame(.363*cos(j*pi*2/7),.363*sin(j*pi*2/7),.442,1,1.422,.129,1,j*pi*2/7)
for j in range(11):
 r=1.639-j*.123;z=1.946+j*.326
 tor(0,0,z,r,.036,24,48);lathe(0,0,z,[(0,r),(.183,r-.041),(.323,r-.124)],24,32)
 for k in range(2):
  n=round(2*pi*r/.101)
  for i in range(n):
   a=(i+k*.5)*2*pi/n
   pendant((r+.07)*cos(a),(r+.07)*sin(a),z+k*.179,U(.201,.303),.067,a+pi/2+U(-.57,.57))
lotus(0,0,5.342,.302,1.249,1)
wish=put('Wish tree • eleven tiers of hanging silver hearts')
for x in [-42.8,-29.2]:
 for y in [-24.182,-10.811]:
  disk(x,y,.449,2.33,.104,6,32);linked(wish,(x,y,.552))
for j in range(5):
 for d in [-1,1]:
  x=d*4.75;y=-44.7-j*5.03;disk(x,y,.432,1.916,.089,6,32);linked(wish,(x,y,.52),j*.31,.79)
put('Circular stone aprons')
# gallery modules and smaller white satellite halls closing the northern vista
col('10  /  North galleries and satellite sanctuaries')
def satellite():
 base(0,0,0,8.59,15.336,.937)
 box(0,.772,3.133,6.906,10.947,4.492,29)
 for d in [-1,1]:
  for j in range(6):
   column(d*3.655,-6.652+j*2.711,.937,4.616,.239)
   if 0<j<5:arch(d*3.486,-5.193+j*2.711,1.638,.481,2.184,d)
 arch(0,-4.767,.934,.936,2.817,0,True)
 for j in range(6):box(0,-7.932-j*.287,.878-.147*j,3.778,.319,.147,6)
 put('White cloister • columned nave')
 roof('White cloister • canopy',0,-7.483,7.17,4.762,9.923,4.649)
 roof('White cloister • lantern',0,-4.786,6.685,4.349,11.432,5.126)
baseSet=set(s.objects);satellite()
for o in set(s.objects)-baseSet:
 linked(o,(-4,46,.459),pi/2,.941)
 linked(o,(-21,44,.459),0,.813)
 linked(o,(17.5,45,.459),0,.884)
 linked(o,(33.8,44.4,.459),0,.77)
# Covered gallery and arcade with silver hanging leaves
base(0,0,0,3.56,4.428,.261)
for d in [-1,1]:
 for j in [-1,0]:column(d*1.47,2.21*j,.22,3.047,.139)
 for i in range(11):
  a=i/11;b=(i+1)/11
  def point(u,y):return (d*u*2.252,y,4.796-u*1.468+.164*u*u)
  quad(point(a,-2.214),point(b,-2.214),point(b,2.214),point(a,2.214),14)
  band(point(a,-2.212),point(a,2.212),.032,0,5)
 for j in range(20):
  y=-2.168+j*.221;band((0,y,4.808),(d*2.264,y,3.479),.037,0,5)
  for n in range(4):pendant((1.282+n*.177)*d,y+U(-.072,.072),3.151+U(0,.14),U(.242,.389),.086,pi*.5+U(-.367,.367))
 band((d*1.477,-2.223,3.24),(d*1.477,2.223,3.24),.147)
 band((d*2.22,-2.223,3.435),(d*2.22,2.223,3.435),.099)
gallery=put('Silver walk • one bay')
for j in range(9):linked(gallery,(-48.262,-23.6+4.428*j,.458))
for j in range(8):linked(gallery,(-39.974+4.428*j,25.464,.461),pi/2)
for j in range(7):linked(gallery,(27.25+j*4.428,30.263,.46),pi/2)
# northern avenue and dark clipped parterres
edged(-37,-8.948,.494,3.816,8.16);edged(-37,-30.684,.499,3.812,9.437)
edged(-35,-33.86,.485,26.1,3.733);edged(-37,19.722,.491,20.439,2.682)
for x in [-21,17.5,33.8]:edged(x,35.55,.497,3.538,5.576)
edged(41.54,34.072,.49,35.777,3.2)
for x,y,dx,dy in [(-30.6,7.5,0,1),(-44.719,7.5,0,1),(-19.964,37.36,1,0),(10.262,37.36,1,0),(32.684,-21.76,0,1),(58.24,-21.76,0,1),(-10.304,-42.6,1,0),(7.596,-42.45,1,0)]:
 for j in range(24):
  p=V((x+dx*(j-12)*.62,y+dy*(j-12)*.62,.816))
  egg(p,(.581,.568,.467+U(-.058,.058)),28,11,7)
put('Processional paving and clipped hedges')

