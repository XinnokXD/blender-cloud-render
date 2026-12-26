col('05  /  Reflection pool • links & prayer court')
box(0,0,-.137,186,186,.26,13);box(0,0,-.72,380,380,.54,7)
put('Cloud mirror • animating normal')
# low coping following the lawns
def bank(path,outer,top=.45,depth=-.14):
 for a,b in zip(path,path[1:]):
  x,y=a;u,v=b
  quad((x,y,top),(u,v,top),(*outer(b),top),(*outer(a),top),7)
  quad((x,y,top),(x,y,depth),(u,v,depth),(u,v,top),15)
 pipe([(*p,top-.011) for p in path],.083,6,6)
for d in [-1,1]:
 bank([(d*(30+2.36*sin(j*.077)+.62*cos(.17*j)),j*.5-48) for j in range(210)],lambda p:(d*87,p[1]))
 bank([(d*(9.39+.65*sin(.066*j)+.37*cos(.33*j)),j*.3-8.68) for j in range(110)],lambda p:(0,p[1]),.452)
bank([(j*.48-44,-37.41+.72*sin(j*.14)) for j in range(185)],lambda p:(p[0],-87))
bank([(j*.5-44,31.25+1.47*sin(j*.254)) for j in range(180)],lambda p:(p[0],87))
for d in [-1,1]:
 bank([(d*(1.01+5.22*cos(q)),-31.47+5.075*sin(q)) for q in [-pi/2+j*pi/60 for j in range(61)]],lambda p:(0,p[1]),.372)
 for j in range(2):
  for i in range(50):
   a=-pi/2+i*.06283;x=d*(1.05+(5.19-j*.28)*cos(a));y=-31.42+(4.96-j*.22)*sin(a)
   egg((x,y,.495),(.18,.19,U(.185,.30)),1,7,4)
 for i in range(3):box(0,-37.91-i*.39,.646-i*.081,2.15,.4,.424-i*.091)
box(0,-53.2,.44,2.91,30,.139,6)
for d in [-1,1]:
 for i in range(6):
  y=i*4.49-4.06
  egg((d*8.57,y,.662),(.507,2.206,.494),9,18,7)
  for j in range(10):
   egg((d*8.7+U(-.16,.16),y+U(-2,2),.89),(.328,.423,U(.27,.4)),pick([8,9,10]),7,5)
put('Winding water gardens')
# layered foothills around the site
for j in range(4):
 def ridge(a):
  return 2.5+j*4.16+2.38*sin(a*7+3*j)+1.76*sin(a*13+j*3)+.67*cos(31*a+j)+.42*cos(66*a+a*2)+U(-.23,.23)
 r=88+j*19
 pts=[(r*cos(i*pi/360),r*sin(i*pi/360),ridge(i*pi/360)) for i in range(720)]
 for p,q in zip(pts,pts[1:]+pts[:1]):quad((*p[:2],-.4),(*q[:2],-.4),q,p,17 if j>=2 else 18)
put('Layered horizon')
col('06  /  Trees • orchard, topiary and wild canopy')
def bush(p,w,m):
 a,b,c=p
 for j in range(10):
  t=2*pi*j/10
  x=a+w*.72*cos(t);y=b+w*.72*sin(t);z=c+w*U(-.25,.45);r=w*U(.54,.881)
  egg((x,y,z),(r*.94,r,r*.97),pick([m,m,9,8]),7,4)
  for g in range(37):
   u=t+U(-1.4,1.4);v=U(-.84,1.54);pos=V((x+r*cos(u)*cos(v),y+r*sin(u)*cos(v),z+r*sin(v)));sc=U(.068,.217)*w
   lozenge(pos,(sc*cos(u),sc*sin(u),sc*U(-.5,.85)),(-sc*.52*sin(u),sc*.52*cos(u),sc*.31),pick([8,9,9,10,m]))
 egg((a,b,c+w*.5),(1.05*w,1.09*w,.875*w),m,9,5)
for j in range(5):
 hh=U(5.7,8.6)
 pipe([(0,0,0),(.06,.11,1.6),(-.09,-.05,3.31),(.18,0,hh)],[.31,.225,.148,.06],11,8)
 for b1 in range(9):
  t=2*pi*b1/9;w=U(1.04,2.32);x=w*cos(t);y=w*sin(t);z=hh-w*.97+U(-.95,.75)
  pipe([(0,0,1.92),(x*.38,y*.38,2.6),(x*.91,y*.91,z-.82),(x,y,z)],[.142,.097,.067,.025],11,6)
  bush((x,y,z),U(.83,1.45),pick([8,9,9,10]))
 bush((.07,0,hh),1.268,9)
 tree=put('Canopy • %d'%j);tree.location=(-35,j*7,.35)
 for a in range(30):
  q=U(0,pi*2);r=U(39,72);x=r*cos(q);y=r*sin(q);v=U(.67,1.53)
  if abs(x)<32 and -41<y<32:continue
  duplicate(tree,(x,y,.17),U(0,6.28),(v,v,v*U(.88,1.39)))
for i in range(2):
 lathe(0,0,0,[(0,.14),(1.25,.11),(2.04,.056)],11,7)
 bush((0,0,1.73),.74,9);bush((0,0,2.44),.455,10)
 tree=put('Clipped ornamental %d'%i);tree.location=(-32,-4+i*6,.41)
 for d in [-1,1]:
  for j in range(5):
   duplicate(tree,(d*(33+U(-.8,1)),j*11+i*5-27,.44),U(0,6.2))
  for j in range(2):duplicate(tree,(d*(6+i*7),-39.8-j*6.19,.44),U(0,6.2))
# Curled flame pedestals emerging from the reflection pond
for d in [-1,1]:
 for i in range(3):
  x=d*[13.86,20,12.64][i];y=[-16.86,9.4,23.42][i]
  lathe(x,y,-.31,[(0,.81),(.43,.791),(.59,.62),(.83,.43)],0,12)
  for a in range(6):
   t=a*2*pi/6
   flame(x+.515*cos(t),y+.515*sin(t),.24,1,1.257,.212,1,t)
  flame(x,y,.58,1,2.72,.37,1,pi/4)
put('Offerings on the water')
# Sculptural accents backlit along the central walkway
for d in [-1,1]:
 for y in [-26.7,-7.17,4.8,14.25]:
  if y==-26.7:x=d*2.42;z=.66
  elif y==-7.17:x=d*3.33;z=1.37
  else:x=d*6.44;z=2.12
  base(x,y,z,1,1,1.51)
  for a in range(3):
   ang=a*2*pi/3
   flame(x+.465*cos(ang),y+.465*sin(ang),z+1.4,1,1.635,.24,1,ang)
  lotus(x,y,z+1.49,.41,2.13,1)
put('Votive pylons')
# restrained, animated warm pools at twilight
for d in [-1,1]:
 for x,y,z,power in [(2.6,-4,2.75,490),(5.25,2,2.76,470),(5.25,8,2.76,525),(5.25,14,2.76,470),(1.67,-16,3.93,254),(1.91,-26,1.39,238)]:
  l=obj('Recessed warm light',bpy.data.lights.new('Dusk','POINT'));l.location=(d*x,y,z);l.data.shadow_soft_size=1.21;l.data.color=(1,.454,.145)
  for f,power1 in [(1,0),(481,0),(2112,0),(2400,0),(2593,.81),(2880,1)]:k(l.data,'energy',power1*power,f)
run('wings')
