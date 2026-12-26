# Moulded plinth of the sanctuary
def base(x,y,z,w,l,h):
 for a,b,u,m in [(0,.14,.24,1),(.14,.21,.33,0),(.21,.27,.26,0),(.27,.36,.12,1),(.36,.68,.03,0),(.68,.72,.09,3),(.72,.8,.15,0),(.8,.84,.24,1),(.84,.93,.29,0),(.93,1,.37,0)]:
  box(x,y,z+h*(a+b)*.5,w+2*u,l+2*u,h*(b-a),m)
base(0,7,.01,15.6,28,2.05)
base(0,8,2.07,8.9,17,.63)
box(0,8,5.44,8.42,16.32,5.65)
for side in [-1,1]:
 for i in range(24):
  x=i*.64-7.35
  if abs(x)>1.95:lozenge((x,7+side*14.034,1.045),(.22,0,0),(0,0,.26))
 for i in range(42):lozenge((side*7.835,-6.45+i*.65,1.045),(0,.23,0),(0,0,.25))
 for i in range(6):box(0,-.49-i*.25,2.06+(.6-.10*i)/2,4.5,.27,.6-.10*i,6)
put('Foundation and terraces')
def column(x,y,z,h,r):
 lathe(x,y,z,[(0,1.57*r),(.21,1.57*r),(.22,1.39*r),(.5,1.39*r),(.5,1.25*r),(.74,r),(h-.88,.89*r),(h-.5,1.31*r),(h-.23,1.32*r),(h-.22,1.62*r),(h,1.62*r)],0,12,1,False,pi/12)
 for zz,rr in [(.29,1.44),(.63,1.14),(.78,1.024),(h-.82,.99),(h-.52,1.35),(h-.34,1.39)]:
  lathe(x,y,z,[(zz,rr*r),(zz+.057,rr*r)],2,16)
 for j in range(12):
  t=j*pi/6;u,v=cos(t),sin(t)
  for sign,start in [(1,.65),(-1,h-.52)]:
   pts=[(x+u*r*a,y+v*r*a,z+start+sign*j1*r) for j1,a in [(0,1.1),(.7,1.27),(1.4,1.01),(2.4,.96)]]
   pipe(pts,[.08,.105,.055,.002],0,6)
   lozenge(V(pts[1])+V((u,v,0))*.11,(-v*.06,u*.06,0),(0,0,.16))
  band((x+u*r*.965,y+v*r*.965,z+.91),(x+u*r*.87,y+v*r*.87,z+h-.89),.024,2,4)
for side in [-1,1]:
 for y in [-4.88,-2.25,.16,3.35,6.55,9.75,12.95,16.15]:
  column(side*(3.34 if y<0 else 4.25),y,2.065,5.6,.305)
 for y in [-5.08,-2.3]:
  for i in range(5):
   p=(side*(3.55+i*.21),y,6.54+i*.19)
   flame(*p,side,1.33-i*.12,.124,0)
 for z in [3.08,3.25,7.98]:box(side*4.22,8.03,z,.19,16.3,.12)
put('Sixteen lotus columns and braces')
def arch(x,y,z,r,h,side=0,door=False):
 def p(a,b,c=0):return (x+a,y-c,z+b) if not side else (x+side*c,y+a,z+b)
 def slab(a,b,w,l,t,depth,m):
  box(*p(a,b,depth),*((w,t,l) if not side else (t,w,l)),m)
 slab(0,h*.49,2*r+.09,h,.18,.07,4)
 if not door:
  for i in [-1,1]:
   slab(i*r*.46,h*.48,r*.85,h*.92,.08,.185,5)
   for q in [.22,.69]:
    slab(i*r*.46,h*q,r*.62,h*.32,.036,.25,4)
    slab(i*r*.46,h*q,r*.554,h*.29,.028,.272,5)
    lozenge(p(i*r*.46,h*q,.296),V(p(.15*r,0))-V(p(0,0)),(0,0,.27),19)
 else:
  for i in range(7):slab((i-3)*.24,1.57,.026,2.88,.04,.172,5)
  for i in range(7):egg(p(.23*(i-3),.86+.175*(3-abs(i-3)),.23),(.03,.03,.09),12,6,4)
 for d in [-1,1]:
  slab(d*(r+.126),h*.48,.255,h+.16,.36,.179,0)
  slab(d*(r+.13),h*.48,.06,h+.04,.05,.38,2)
  for j in range(7):
   q=(j+.36)*h/7
   flame(*p(d*(r+.27),q,.246),d,.61,.102,0,pi/2 if side else 0)
   lozenge(p(d*(r+.13),q,.414),V(p(.066,0))-V(p(0,0)),(0,0,.12),2)
  tip=1.75*r+.44
  for j in range(3):
   a=r+.24-j*.145;pts=bez([p(a*d,h-.04,.36),p(a*.69*d,h+tip*.32,.4),p(d*a*.18,h+tip*.43,.43),p(.0,h+tip-j*.23,.45)],14)
   pipe(pts,.11 if j==0 else .058,0 if j!=1 else 2,8)
   if j==0:
    for i in range(1,14,2):flame(*pts[i],d,.54,.078,0,pi/2 if side else 0)
  flame(*p((r+.22)*d,h-.09,.37),d,.95,.154,1,pi/2 if side else 0)
  flame(*p(r*.38*d,h+.12,.33),d,.55*r,.105*r,1,pi/2 if side else 0)
 for i,m in enumerate([0,2,0,1,0]):slab(0,-.035-i*.09,r*2+.72-i*.056,.097,.48,.2,m)
 slab(0,h+.026,2*r+.4,.15,.38,.17,0)
 flame(*p(0,h+tip-.18,.42),1,.91,.134,1,pi/2 if side else 0)
 for i in range(6):egg(p(0,h+.17+i*.155,.28),(.126-i*.012,.13-i*.012,.098),[2,0][i%2],8,5)
arch(0,-.14,2.72,1.15,3.26,0,True)
for d in [-1,1]:
 for i in range(5):arch(4.23*d,1.77+i*3.2,3.74,.63,2.17,d)
 arch(d*2.49,-.15,3.73,.49,2.12,0)
put('Eleven lancets • lacquer and mirrored arches')
# multi-ply arched roof faces
def roof(name,x,front,back,w,ridge,drop,frill=True):
 def roofpoint(a,y,dy=0):return V((x+w*a,y,ridge-drop*(1.38*abs(a)-.38*a*a)+dy))
 for d in [-1,1]:
  for i in range(16):
   a=d*i/16;b=d*(i+1)/16
   quad(roofpoint(a,front),roofpoint(b,front),roofpoint(b,back),roofpoint(a,back),14)
   quad(roofpoint(a,front,-.2),roofpoint(b,front,-.2),roofpoint(b,back,-.2),roofpoint(a,back,-.2),1)
  for i in range(1,26):
   a=d*i/26
   band(roofpoint(a,front,.015),roofpoint(a,back,.015),.027,0,5)
  for j in range(1,round((back-front)/.205)):
   y=front+.204*j
   pipe([roofpoint(d*a/9,y,.026) for a in range(10)],.022,0,5)
  for zz,r,m in [(-.34,.058,2),(-.24,.114,0),(-.09,.08,1),(.0,.133,0)]:band(roofpoint(d,front,zz),roofpoint(d,back,zz),r,m,8)
  for j in range(round((back-front)/.39)):
   y=front+.39*j;z=ridge-drop-.33
   pipe([(x+w*d,y,z),(x+w*d,y,z-.21),(x+w*d,y,z-.42)],[.129,.105,.001],0,6)
   lozenge((x+w*d+.116*d,y,z-.16),(0,.068,0),(0,0,.115))
  for y,face in [(front,-1),(back,1)]:
   for i in range(4):
    pts=[roofpoint(d*j/20,y+.08*face,.07+i*.118) for j in range(21)]
    pipe(pts,[.16,.085,.085,.063][i],[0,2,0,0][i],8)
    if i==1:beadchain([v+V((0,.06*face,0)) for v in pts],.061,.15)
   count=round(w*5)
   for j in range(count):
    a=(j+.3)/count;u=roofpoint(d*a,y,.38)
    flame(*u,d,(.51+.31*(1-a))*(1 if j%3 else 1.33),.082,0)
   p=roofpoint(d,y,-.12)
   pts=bez([p,p+V((d*.76,0,-.16)),p+V((d*1.32,0,.69)),p+V((d*1.32,0,1.55))],14)
   pipe(pts,[.235*(1-(i/14)**2)+.009 for i in range(15)],0,9)
   beadchain([q+V((0,face*.197*(1-(i/14)**2),.065)) for i,q in enumerate(pts)],.05,.185)
   for j in [2,5,8,11]:flame(*pts[j],d,.8+j*.036,.133,j in [5,11])
   scroll(p+V((d*.51,.13*face,.38)),.41,d,0,0,-1.14)
   flame(*roofpoint(d*.92,y,.28),d,1.57,.18,1)
 band((x,front,ridge),(x,back,ridge),.18,0,10)
 for y,si in [(front,-1),(back,1)]:
  flame(x,y,ridge+.31,si,2.2,.255,1,pi/2)
  lotus(x,y,ridge,.255,1.29,1)
  for d in [-1,1]:flame(x+d*.215,y,ridge+.17,d,1.12,.163,1)
  for j in range(16):
   a=j/16;b=(j+1)/16
   quad(roofpoint(a,y),roofpoint(b,y),roofpoint(-b,y),roofpoint(-a,y),0)
  if not frill or (front==-5.65 and si==-1):continue
  for j in range(1,9):
   a=j*.106;z=roofpoint(a,y)[2]-.11
   for i in range(-j+1,j):
    xx=x+i*w*.098
    lozenge((xx,y+si*.024,z),(w*.041,0,0),(0,0,.21),pick([1,2,2,3]))
    scroll((xx,y+si*.074,z+.01),.21 if w>4 else .151,1 if i%2 else -1)
  for d in [-1,1]:
   for i in [0,1]:
    pts=bez([(x,y+si*.155,ridge-.66-i*.35),(x+d*w*.13,y+si*.155,ridge-drop*.55-i*.28),(x+d*w*.68,y+si*.17,ridge-drop*.88-i*.28),(x+d*w*.82,y+si*.17,ridge-drop-.28-i*.2)],19)
    pipe(pts,.083 if not i else .052,0 if not i else 2)
   for i in range(11):
    a=i*.078;h=.5+.5*sin(i*.55)**2;xx=x+d*w*a
    pipe([(xx,y,ridge-drop),(xx,y,ridge-drop-.25),(xx+.11*d,y,ridge-drop-h)],[.156,.15,.003],0,6)
   flame(x+.43*d,y+si*.24,ridge-drop+.12,d,drop*.49,.28,1)
   scroll((x+d*.76,y+si*.32,ridge-drop+1.23),.45,d,0)
  egg((x,y+si*.27,ridge-drop+1.04),(.45,.24,.74),2)
  for d in [-1,1]:pipe(bez([(x,y+si*.56,ridge-drop+.13),(x+.87*d,y+si*.54,ridge-drop+.95),(x+.46*d,y+si*.52,ridge-drop+1.39),(x,y+si*.5,ridge-drop+2.31)],14),.097)
 put(name)
for i,(f,b,w,z,h) in enumerate([(-5.65,.5,4.26,13.04,5.34),(-2.24,3.95,4.79,14.15,6.05),(.55,6.65,5.05,15.4,6.82),(3.42,12.3,5.12,16.66,7.72),(10.55,17.08,5,15.28,6.85)]):
 roof('Prasat   /   tier %d'%(i+1),0,f,b,w,z,h,True)
for d in [-1,1]:
 for j in range(2):
  a=3.06+.95*j;b=5.34+.57*j;z=10.69-1.87*j
  quad((a*d,-.71,z),(b*d,-.71,z-1.94),(b*d,16.8,z-1.94),(a*d,16.8,z),14)
  for i in range(88):
   y=-.71+i*.2;band((a*d,y,z),(b*d,y,z-1.94),.03,0,5)
   if i%2==0:
    pipe([(b*d,y,z-1.98),(b*d,y,z-2.11),(b*d,y,z-2.37)],[.13,.11,.001],0,5)
  for off,r,m in [(0,.145,0),(-.145,.06,2),(-.215,.071,0)]:band((b*d,-.71,z-1.94+off),(b*d,16.8,z-1.94+off),r,m)
  for y in [-.71,16.8]:
   band((a*d,y,z),(b*d,y,z-1.94),.17)
   for i in range(10):flame((a+(b-a)*i/9)*d,y,z-i*1.94/9,d,.64,.105,0)
   flame(b*d,y,z-2,d,1.91,.246,1)
put('Cascading side eaves')
# Curved layered eyelids under the porch. Each small relief catches a separate shadow.
for sign in (-1,1):
 for j in range(3):
  P=bez([(sign*3.38,-5.47,5.7-j*.14),(sign*3.39,-5.49,7.81-j*.17),(sign*.81,-5.49,6.9-j*.16),(0,-5.5,8.74-j*.18)],27)
  pipe(P,.086 if j!=1 else .051,0 if j!=1 else 2,8)
  if j==2:
   for a in range(3,23,2):
    p=P[a]
    pipe([p,p+V((0,-.015,-.19)),p+V((-.07*sign,-.068,-.49))],[.128,.106,.002],0,7)
 for i in range(9):
  z=6.35+i*.147
  scroll((sign*(2.97-.048*i),-5.631,z),.162,sign,0,0,-.88)
 for j in range(13):
  p=V((sign*(j+.28)*.235,-5.71,7.67+.072*sin(j*.5)))
  egg(p,(.089,.083,.083),2,7,4)
put('Pearl swags above the porch')

run('pediment')
