col('04A  /  Naga • split crest, silver scales and curled jaw')
# A hooked, flame-crowned guardian. X is the bridge direction, Z vertical.
def stalk(points,r,y=0,depth=.76,gem=.19,reed=True,res=5,ms=(-1,1)):
 P,W=bezierstrip(points,r,y,res)
 ribbon(P,W,ms,depth,gem,0,14,reed)
def circle(x,y,z,r,w,mat=0,stretch=1):
 pipe([(x+r*cos(i*pi/32),y,z+stretch*r*sin(i*pi/32)) for i in range(65)],w,mat,10)
def cranium():
 # loft the cranium continuously through a raised nose and down into the neck
 cs=spline([(-1.095,1.89,.014,.012),(-1.086,1.967,.107,.093),(-1.015,2.056,.18,.145),(-.872,2.079,.238,.172),(-.754,2.079,.269,.147),(-.592,2.145,.337,.233),(-.403,2.154,.362,.315),(-.251,2.155,.338,.327),(-.076,2.118,.31,.292),(.104,2.083,.269,.265),(.279,1.98,.232,.237),(.39,1.869,.159,.176),(.408,1.84,.018,.02)],5)
 rows=[]
 for x,z,w,h in cs:
  rows.append([(x,w*cos(j*2*pi/48),z+h*sin(j*2*pi/48)) for j in range(48)])
 rings(rows,0)
 # crest swept forward. Deep S curve ends in a two-step flick.
 stalk([(-.51,2.159),(-.76,2.357),(-.982,2.608),(-1.071,2.93),(-1.19,3.188),(-1.381,3.25),(-1.468,3.388),(-1.617,3.505),(-1.742,3.68)],[.176,.224,.177,.127,.098,.07,.044,.026,.0006],0,.99,.24,True,7)
 stalk([(-.586,2.179),(-.852,2.231),(-1.047,2.32),(-1.282,2.548)],[.115,.106,.06,.0006])
 stalk([(-.639,2.324),(-.81,2.585),(-.83,2.856),(-.749,3.036)],[.128,.082,.042,.0001])
 stalk([(-.95,2.78),(-1.188,2.995),(-1.296,3.241),(-1.36,3.29)],[.051,.081,.027,.002])
 # lower jaw: two free curls with negative space between the lips
 stalk([(-.048,2.128),(-.134,1.867),(-.382,1.741),(-.612,1.786),(-.684,1.892),(-.607,1.966),(-.534,1.93)],[.143,.133,.11,.094,.061,.038,.002],0,1.43)
 stalk([(-.715,2.132),(-.961,2.064),(-1.073,1.948),(-1.056,1.813),(-.943,1.683),(-.96,1.557),(-1.043,1.436)],[.106,.181,.15,.125,.087,.044,.001],0,1.12)
 stalk([(-.43,1.793),(-.236,1.714),(-.181,1.594),(-.228,1.495)],[.036,.07,.041,.0005])
 # upswept crown and spine tongues, elaborate inlaid folds
 for x,z,h,d,lean in [(-.56,2.363,.76,-1,-.05),(-.33,2.405,.98,-1,.008),(-.066,2.288,.729,1,.109),(.182,2.138,.57,1,.14),(.34,1.973,.614,1,.315),(.542,1.774,.557,1,.34)]:
  flameleaf(x,0,z,h,d,.133,(-1,1),2,lean)
 for d in [-1,1]:
  # concentric orbit and sloping socket
  def fil(a,w,q,g=.19):stalk(a,w,q*d,.62,g,False,4,(d,))
  fil([(-1.084,1.908),(-1.044,2.067),(-.906,2.176),(-.749,2.164),(-.578,2.236)],[.02,.07,.077,.072,.03],.211)
  fil([(-1.014,1.703),(-.982,1.857),(-.873,1.958),(-.715,1.995),(-.644,2.098)],[.001,.05,.069,.049,.009],.16)
  curl(-.923,.218*d,2.042,.096,1,-.55,(d,),.3,1)
  egg((-.93,.254*d,2.042),(.036,.022,.028),24,24,9)
  fil([(-.548,1.961),(-.408,1.871),(-.213,1.869),(-.093,1.998),(.005,2.2),(.172,2.244),(.315,2.224)],[.009,.073,.088,.087,.084,.049,.0005],.241)
  curl(-.259,.28*d,2.028,.125,1,-1.419,(d,),.268,1)
  fil([(-.482,2.251),(-.524,2.422),(-.712,2.587),(-.716,2.758)],[.085,.088,.051,.0007],.247)
  fil([(-.942,2.47),(-.838,2.416),(-.766,2.463),(-.792,2.525)],[.004,.043,.028,.001],.204)
  fil([(-.711,2.229),(-.742,2.398),(-.635,2.486),(-.47,2.495),(-.25,2.375),(-.08,2.39),(.097,2.559)],[.011,.057,.085,.083,.068,.063,.0008],.282)
  fil([(-.475,2.035),(-.331,2.031),(-.171,2.158),(-.111,2.299),(.01,2.317)],[.006,.044,.059,.042,.0007],.331)
  cx=-.487;cz=2.222
  egg((cx,d*.329,cz),(.215,.075,.203),29,28,15)
  for offset,r,w,ma in [(.354,.207,.032,0),(.38,.177,.016,3),(.399,.161,.015,0),(.406,.136,.013,2),(.408,.113,.013,0),(.421,.097,.009,24)]:
   circle(cx,d*offset,cz,r,w,ma,.982)
  for i in range(32):
   a=2*pi*i/32
   egg((cx+.205*cos(a),d*.385,cz+.2*sin(a)),(.009,.01,.009),2,6,4)
  egg((cx,d*.42,cz),(.098,.054,.098),20,40,18)
  egg((cx-.008,d*.464,cz+.004),(.06,.019,.062),3,36,16)
  for j in range(3):
   curl(-.041+.138*j,d*(.306-.011*j),2.159-.046*j,.082,1,.55,(d,),.268)
  # arched throat moulding
  fil([(.238,1.574),(.212,1.796),(.12,1.906),(.078,2.063),(.162,2.135)],[.001,.05,.064,.038,.001],.213)
cranium();head=put('01 | Naga • brow, eyes in six rings, hooked muzzle and horn')
# section axis and width as functions of arc distance
path=spline([(-.019,2.096,.273),(.302,1.974,.325),(.52,1.683,.381),(.527,1.373,.371),(.373,1.043,.323),(.378,.786,.316),(.63,.559,.33),(1.077,.474,.339),(1.527,.675,.328),(2.04,.996,.304),(2.53,1.059,.278),(3.06,.813,.245),(3.49,.459,.207),(4.04,.232,.185),(4.613,.372,.114),(4.945,.611,.066),(5.14,.985,.004)],10)
P=[V((p.x,0,p.y)) for p in path];S=[p.z for p in path]
arc=[0.]
for a,b in zip(P,P[1:]):arc.append(arc[-1]+(b-a).length)
from bisect import bisect_right
def sections(f):
 j=max(0,min(len(P)-2,bisect_right(arc,f)-1));a=(f-arc[j])/(arc[j+1]-arc[j]);p=P[j].lerp(P[j+1],a)
 T=(P[j+1]-P[j]).normalized();A=T.cross(Y)
 return p,T,A,S[j]*(1-a)+a*S[j+1]
def skin(f,t,ex=0):
 p,T,A,r=sections(f);return p+(A*cos(t)+Y*sin(t))*(r+ex)
rings([[skin(f,2*pi*j/40) for j in range(40)] for f in arc],29)
for d in [-1,1]:
 for q,rad,ma in [(.39,.024,0),(.49,.013,2),(.548,.025,0),(2.46,.027,0),(2.566,.017,2),(2.665,.022,0)]:
  pipe([skin(f,d*q,.004) for f in arc[:-7]], [rad*min(1,t/.21) for t in S[:-7]],ma,7)
for i in range(45):
 f=.25+i*.139
 pts=[skin(f+.028*sin(t*pi/12),2.63+t*1.025/12,.005) for t in range(13)]
 pipe(pts,[.025*sin(.16+t*2.82/12) for t in range(13)],0,7)
for j in range(2,14):
 f=arc[10*j-1];q,T,A,r=sections(f)
 a=q+A*(r*.89)
 flameleaf(a.x,0,a.z,[.56,.68,.74,.8,.66,.59,.79,.69,.78,.65,.512,.45][j-2],1,.116,(-1,1),1,.27)
for x,z,h,d in [(1.27,.568,1.48,1),(1.79,.937,1.72,1),(2.4,1.118,1.45,1),(3.15,.827,1.21,1),(3.63,.51,1.08,1),(4.67,.404,1.022,1)]:
 flameleaf(x,0,z,h,d,.113,(-1,1),2,.12)
 curl(x+d*h*.146,.002,z+.277*h,.177*h,d,-1.558,(-1,1),.258,1)
for x,z,r,d in [(1.039,1.024,.285,1),(1.363,1.269,.208,-1),(2.246,.366,.396,1),(2.754,.411,.225,-1),(2.076,1.607,.29,-1),(3.88,.774,.229,1)]:
 curl(x,0,z,r,d,-1.6,(-1,1),.262,1)
body=put('02 | S-neck • chased spine and swept finials')
# 14 staggered courses of three-dimensional scallop scales. Each one
# actually wraps the neck's local cylindrical section.
for d in [-1,1]:
 f=.438;i=0
 while f<arc[-1]-.524:
  _,T,A,r=sections(f);pitch=r*.373
  for j in range(7):
   t=d*(.70+j*.264);u=f+(j%2)*pitch*.48
   sca=[];gl=[];mw=[];ridge=[]
   for k in range(9):
    a=(k-4)/4;h=1-a*a;phi=t+.158*a
    def vtx(off,e):return skin(u+off*pitch,phi,r*e)
    sca.append([vtx(-.822,-.044),vtx(-.35,.033*h),vtx(.42*h,.048*h+.013),vtx(.76*h,.04*h+.016),vtx(.884*h,-.018)])
    ridge.append(vtx(.767*h,.052*h+.018))
    gl.append(vtx(.462*h,.051*h+.018));mw.append(r*.052*(1-abs(a)*.91))
   geo([v for col1 in sca for v in col1],[(w,w+1,w+6,w+5) for w in range(40) if w%5!=4],0,True)
   pipe(ridge,.026*r,0,6)
   for a,b,h1,h2 in zip(gl,gl[1:],mw,mw[1:]):
    b=a.lerp(b,.92);quad(a-T*h1,a+T*h1,b+T*h2,b-T*h2,pick([2,2,2,3]))
   p=skin(u-.16*pitch,t,.056*r)
   egg(p,(.024*r,.022*r,.023*r),2,5,3)
  f+=pitch;i+=1
scale=put('03 | Staggered scales • lifted scallops with individual tesserae')
for part in [head,body,scale]:
 for d in [-1,1]:
  for y,sz in [(-26,1.04),(-20.34,.982),(-14.77,.93),(-9.62,.544)]:
   linked(part,(d*bw(y),y,deck(y)+1.067),pi/2,sz)

col('04B  /  Carved bridge • reflected vines and silver inlay')
panel(0,0,0,.381);facepanel=put('Kanok • field of the bridge')
for d in [-1,1]:
 for i in range(25):
  y=-26.59+i*.797
  o=linked(facepanel,(d*(bw(y)+.258),y,deck(y)+.328),d*pi/2)
  o.rotation_euler[1]=-d*math.atan((deck(y+.38)-deck(y-.38))/.76)
  b=linked(facepanel,(d*(bw(y)-.216),y,deck(y)+.339),-d*pi/2);b.rotation_euler[1]=-o.rotation_euler[1]
 # continuously rounded solid base carrying the water scroll
 for dx,dz,r,ma in [(.137,.367,.205,0),(.121,.64,.218,0),(.172,.511,.061,2),(.161,-.139,.102,0),(.139,-.284,.089,0)]:
  pipe([(d*(bw(y)+dx*.19),y,deck(y)+dz) for y in [-27+j*.125 for j in range(161)]],r,ma,10)
 for j in range(131):
  y=-26.94+.152*j;u=bw(y);z=deck(y)
  for h in [.145,.916]:
   egg(((u+.123)*d,y,z+h),(.057,.066,.066),0,8,5)
   lozenge(((u+.18)*d,y,z+h),(.0,.043,.0),(0,0,.039),2)
  if j%2==0:
   for n in [-1,1]:
    a=d*u+n*.201
    pipe([(a,y,z-.04),(a+.01*n,y,z-.13),(a+.013*n,y+.014,z-.29)],[.081,.066,.003],0,7)
put('Moulded seat and pearl cornice')
# tall open-work fans project out sideways to frame the walkway
for d in [-1,1]:
 stalk([(.021,-.32),(.25,-.096),(.696,.113),(.858,.486),(.891,1.03),(.734,1.497),(.834,1.922)],[.169,.182,.155,.124,.088,.056,.002],0,.76,.23)
 curl(.42,0,.461,.362,-1,-1.591,(-1,1),.267,1)
 curl(.601,0,1.016,.222,1,0,(-1,1),.257,1)
 for x,z,h,j,tilt in [(.263,.685,1.11,-1,.02),(.53,1.107,1.187,1,-.07),(.833,.376,1.26,1,.29),(.933,.367,.82,1,.65),(.174,.19,1.071,-1,-.13)]:
  flameleaf(x,0,z,h,j,.11,(-1,1),2,tilt)
 wing=put('Crest • outward-facing openwork')
 for y,q in [(-24.89,1.03),(-19.03,1.193),(-13.51,1.18),(-8.83,.89)]:
  linked(wing,(d*bw(y),y,deck(y)+.777),0 if d==1 else pi,q)

