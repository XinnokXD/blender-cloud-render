col('02  /  Lotus boundary and the rear spire')
def rails(length):
 box(length/2,0,.12,length,.45,.24);box(length/2,0,.29,length,.37,.085,1)
 box(length/2,0,1.06,length,.41,.11);box(length/2,0,1.16,length,.46,.117);box(length/2,0,1.255,length,.34,.08,2)
 n=round(length/.52)
 for i in range(n):
  x=(i+.5)*length/n
  lathe(x,0,.32,[(0,.178),(.09,.165),(.17,.116),(.25,.143),(.37,.13),(.5,.072),(.61,.13),(.7,.186)],0,8)
  if i%2==0:flame(x,0,1.26,1,.52,.117,0)
 for j in range(3):lotus(length*j/2,0,1.27,.179,.88,1)
rail0=len(s.objects);rails(4.5);R0=put('Lotus • balusters');R0.location=(-7.52,-6.48,2.075)
duplicate(R0,(3.02,-6.48,2.075))
for i in range(6):
 for d in [-1,1]:duplicate(R0,(d*7.53,-6.48+i*4.5,2.075),pi/2)
for j in range(3):duplicate(R0,(-6.75+4.5*j,20.55,2.075))
def chedi(x,y,z,r,h,N):
 base(x,y,z,r*1.45,r*1.45,.16*h)
 for i in range(N):
  w=r*(1-.76*i/N);zz=z+(.14+.52*i/N)*h
  lathe(x,y,zz,[(0,w*.92),(.039*h,w*.65),(.094*h,w*.43),(.13*h,w*.38)],0,4,1,False,pi/4)
  lathe(x,y,zz,[(0,w*.94),(.007*h,w*.94),(.018*h,w*.865)],2,4,1,False,pi/4)
  for j in range(4):
   a=j*pi*.5+pi/4
   flame(x+cos(a)*w*.874,y+sin(a)*w*.874,zz,1,w*.86,.093*w,1,a)
   for g in range(1,7):
    a1=(j+1)*pi*.5+pi/4;q=g/7
    flame(x+(cos(a)*(1-q)+cos(a1)*q)*w*.916,y+(sin(a)*(1-q)+sin(a1)*q)*w*.916,zz,1,w*.29,w*.042,0,a+.785)
 lathe(x,y,z+h*.63,[(0,r*.25),(.055*h,r*.25),(.084*h,r*.17),(.105*h,r*.19),(.135*h,r*.11),(.36*h,.025)],0,12)
 for j in range(14):
  a=.765+j*.0133;rr=r*(.139-.008*j)
  lathe(x,y,z+h*a,[(0,rr),(.006*h,rr),(.013*h,rr*.72)],0 if j%3 else 2,12)
 lotus(x,y,z+h*.96,.161,.88)
chedi(0,19.2,2.08,4.42,20.1,5)
put('Rear stacked spire')
def marker():
 base(0,0,0,1.15,1.15,1.25)
 lathe(0,0,1.25,[(0,.54),(.43,.38),(.65,.43),(1.37,.22),(2,.47),(2.7,.32),(3.85,.16),(5.32,.002)],0)
 for i in range(5):
  a=i*pi*.4
  for j in range(3):
   r=.26+.04*j
   flame(r*cos(a),r*sin(a),1.36+j*.97,1,2.06-j*.15,.22,1,a)
  scroll((.47*cos(a),.47*sin(a),2.28),.48,1,0,a)
 lotus(0,0,5.21,.27,1.65,1)
marker();st=put('Flame stele');st.location=(-7.42,-6.4,2.09)
for d in [-1,1]:
 for y in [-6.4,2.5,11.6,20.4]:
  if y==-6.4 and d==-1:continue
  duplicate(st,(d*7.42,y,2.09),y,(.85,.85,.95))
col('03  /  Bridge of the cycle')
def deck(y):
 q=min(1,max(0,(y+27)/20))
 return .91+1.2*q+1.54*sin(pi*q)**1.26
def bw(y):return 1.48+.25*cos((y+7)*pi/10)+.18*exp(-((y+27)*.4)**2)
for i in range(80):
 a=-27+i*.25;b=a+.25
 u,v=deck(a),deck(b);l,m=bw(a),bw(b)
 quad((-l,a,u),(l,a,u),(m,b,v),(-m,b,v),6)
 quad((-l,a,u-.48),(l,a,u-.48),(m,b,v-.48),(-m,b,v-.48),0)
 for d in [-1,1]:
  quad((d*l,a,u),(d*m,b,v),(d*m,b,v-.48),(d*l,a,u-.48))
  quad((d*(l-.29),a,u+.008),(d*l,a,u+.008),(d*m,b,v+.008),(d*(m-.29),b,v+.008),0)
 if i%3==0:band((-l,a,u),(l,a,u),.009,1,4)
for i in range(6):
 y=-25.6+i*3.45
 for d in [-1,1]:
  z=deck(y)
  lathe(.92*d,y,-.11,[(0,.415),(.44,.389),(.5,.295),(max(.54,z-.95),.26),(z-.27,.565)],0,10)
  for j in [-1,1]:
   P=bez([(.92*d,y,z*.24),(.92*d,y,z-.87),(.92*d,y+j*.83,z-.65),(.92*d,y+j*1.81,deck(y+j*1.81)-.45)],10)
   pipe(P,.16,0,6)
for d in [-1,1]:
 for dx,z,r,m in [(.045,-.41,.115,0),(.073,-.24,.071,2),(.07,-.09,.158,0),(0,.115,.117,0),(0,.23,.054,2),(0,.89,.129,0),(0,1.02,.08,2),(0,1.11,.078,0)]:
  pipe([((bw(y)+dx)*d,y,deck(y)+z) for y in [-27+i*.25 for i in range(81)]],r,m,8)
 for i in range(50):
  y=-26.91+i*.399;x=bw(y)*d;z=deck(y)
  lathe(x,y,z+.19,[(0,.14),(.11,.155),(.29,.083),(.39,.113),(.49,.101),(.6,.155),(.72,.178)],0,8)
  if i%2==0:flame(x,y,z+1.12,-1,.72,.142,1,pi/2)
  for h in [0,.068]:lozenge((x+d*.177,y,z-.083+h),(.0,.095,0),(0,0,.045))
put('Arched white bridge • longitudinal ribbons')
def naga():
 # naga in local XZ facing left
 path=bez([(1.36,0,.03),(-.33,0,.07),(1.35,0,1.44),(-.32,0,1.99)],20)
 pipe(path,[.24+.085*sin(i*.3) for i in range(21)],0,12)
 for d in [-1,1]:
  for j in range(19):
   p=path[j]+V((0,d*(.231+.082*sin(j*.3)),0))
   lozenge(p,(.102,0,.03),(0,0,.12),2)
   egg(p+V((.105,-d*.02,.01)),(.039,.045,.055),0,6,4)
  for j in [3,8,13]:scroll(path[j]+V((.28,d*.18,.13)),.255,1)
  egg((-.36,d*.232,2.113),(.127,.057,.085),3,10,5)
  egg((-.39,d*.287,2.116),(.045,.02,.047),19,8,5)
  pipe([(-.65,d*.201,2.12),(-.395,d*.284,2.22),(-.198,d*.21,2.26),(.24,d*.166,2.53)],[.04,.081,.073,.003])
  for j in range(7):
   x=-.952+j*.105
   pipe([(x,d*.117,2.025),(x+.022,d*.113,1.927+.05*(j%2))],[.035,.002],0,6)
 egg((-.32,0,2.01),(.427,.259,.31));egg((-.704,0,2.082),(.379,.18,.116))
 egg((-.94,0,2.145),(.133,.194,.1));egg((-.705,0,1.927),(.328,.11,.051),4)
 pipe([(-.36,0,1.91),(-.63,0,1.829),(-.973,0,1.857),(-1.155,0,1.96)],[.146,.088,.059,.003],0,9)
 for i in range(6):flame(-.38+i*.16,0,2.259-i*.037,1,1.35-i*.12,.138,1)
 for i in range(4,20,2):
  pt=path[i];flame(pt.x+.17,0,pt.z,1,.91+.3*cos(i*.75),.139,1)
 scroll((.93,0,.66),.596,1)
 for i in range(4):flame(1.06+.237*i,0,.15,1,1.57-i*.317,.173,1)
naga();na=put('Naga • silver crest');na.location=(-1.68,-26,2.12);na.rotation_euler.z=pi/2
duplicate(na,(1.68,-26,2.12),pi/2)
for d in [-1,1]:
 for y,sz in [(-20,.75),(-15,.86),(-10,.84)]:
  duplicate(na,(d*bw(y),y,deck(y)+1.023),pi/2,(sz,sz,sz))
 for y in [-26.5,-7.25]:
  base(1.78*d,y,0,.82,.88,deck(y)+1.05)
put('Bridgeheads')
col('04  /  Desire • hands and tusks')
for d in [-1,1]:
 p=bez([(d*2.79,-30.65,.73),(d*3.86,-30.65,2.24),(d*2.78,-30.65,5.24),(d*1.17,-30.65,5.79)],30)
 pipe(p,[.457*(1-(i/30)**1.34)+.003 for i in range(31)],0,20)
 for i in range(6):
  a=i*pi/3
  flame(2.94*d+.41*cos(a),-30.65+.4*sin(a),.63,1,1.42,.153,1,a)
 for j in range(4):
  t=j*pi*.5
  pipe([v+V((cos(t),sin(t),0))*.454*(1-(i/30)**1.34) for i,v in enumerate(p)],[.024*(1-i/31) for i in range(31)],2,5)
box(0,-32.42,.43,2.04,10.94,.89,6)
for d in [-1,1]:
 box(.996*d,-32.41,.9,.14,10.89,.13)
 for q in range(6):box((1.22+q*.87)*d,-31.35,.24,.88,8.65,.4,15)
 for j in range(24):
  a=j*pi/23;flame(d*(1.17+4.8*sin(a)),-31.5-4.33*cos(a),.53,d,U(.55,1.73),.156,1)
put('Twin tusks • threshold')
for j in range(7):
 tip=U(.86,1.12)
 pipe([(0,0,-.25),(.015,0,.13),(-.047,0,.47),(0,.01,tip-.28),(0,.02,tip-.1)],[.137,.114,.095,.074,.079],15,8)
 egg((0,0,tip),(.132,.075,.178),15,8,6)
 for i in range(4):
  x=(i-1.5)*.057;f=U(.5,1.56);a=[.205,.236,.212,.166][i];t=U(.006,.09)
  pipe([(x,0,tip+.088),(x*1.2,.002,tip+.138+a*.36),(x*(1.2+f*.37),t*.44,tip+.125+a*.77),(x*(1.2+f*.46),t,tip+.12+a),(x*(1.2+f*.46),t+.011,tip+.125+a)],[.035,.03,.024,.019,.009],15,6)
 pipe([(-.075,.01,tip-.041),(-.136,.053,tip+.021),(-.188,.083,tip+.135),(-.207,.106,tip+.177)],[.058,.044,.028,.014],15,7)
 o=put('Outstretched hand %02d'%j);o.location=(1.4+j*.32,-31.46,.36)
 for d in [-1,1]:
  for i in range(33):
   a=U(-pi/2,pi/2);r=sqrt(U(.02,1));x=d*(1.16+4.63*r*cos(a));y=-31.46+4.08*r*sin(a);sc=U(.54,1.08)
   b=duplicate(o,(x,y,.32),U(0,6.28),(sc,sc,sc*U(.76,1.43)))
   b.rotation_euler.x=U(-.5,.5);b.rotation_euler.y=U(-.48,.48)
# Carved flame epaulets at the bridge piers
for d in [-1,1]:
 for y in [-26,-20,-15,-10]:
  h=deck(y)+1.03
  for j in range(3):
   x=d*(bw(y)+.17+.236*j)
   flame(x,y,h-.49,d,1.88-.18*j,.169,1)
   scroll((x,y-.15,h+.05),.23,d,0)
put('Naga wings')
