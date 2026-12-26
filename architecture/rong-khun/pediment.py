# Fine castings on the entrance facade. Layout follows the double curvature
# of the bargeboard; the ornament has its own cast shadows even at grazing angles.
col('01B  /  Gable • central lotus and carved infill')
def paste(x,z,points,width,side=1,y=-5.89):
 P,W=bezierstrip([(x+a*side,z+b) for a,b in points],width,y,5)
 ribbon(P,W,(-1,),.762,.23,0,11,True)
def roofline(h):return 13.04-5.34*(1.38*h/4.26-.38*(h/4.26)**2)
# central drop / unfurling lotus with its raised border
rose(0,-6.025,9.031,.656,16)
for d in [-1,1]:
 paste(0,7.815,[(0,0),(.562,.273),(.917,.83),(.899,1.438),(.516,2.023),(.202,2.651),(0,3.318)],[.046,.111,.115,.101,.074,.051,.005],d,-5.987)
 paste(0,7.898,[(.004,0),(.416,.269),(.772,.842),(.746,1.383),(.336,2.021),(.146,2.372),(0,2.971)],[.018,.041,.042,.052,.05,.031,.002],d,-6.055)
 paste(0,7.775,[(.06,.058),(.363,.112),(.669,.368),(.985,.469),(1.317,.447),(1.717,.744),(1.945,1.149)],[.015,.108,.103,.092,.076,.058,.002],d,-5.85)
 for x,z,r,si,a in [(1.27,8.67,.437,d,-1.622),(1.581,8.88,.165,-d,.49),(.973,9.371,.282,-d,-1.516),(.574,10.04,.216,-d,-1.474),(.278,10.674,.141,d,1.143),(2.15,8.167,.302,d,-1.181),(2.532,8.132,.165,-d,1.039)]:
  curl(x*d,-5.839,z,r,si,a,(-1,),.254,1)
 for x,z,h,side,lean in [(1.279,8.807,.989,d,.245),(1.983,8.353,.548,d,.388),(.804,9.568,.822,-d,.12),(.4,10.101,.97,-d,.176),(.126,10.986,.689,d,.054),(.982,8.208,.779,d,.14)]:
  flameleaf(x*d,-5.818,z,h,side,.124,(-1,),2,lean)
 for j in range(5):
  t=.178+j*.291;x=d*(.972*sin(t)+.032);z=9.079+1.803*cos(t)
  egg((x,-5.939,z),(.059,.052,.059),2,10,7)
 # narrow beaded inner border 
 for dy,rad,m in [(.0,.076,0),(.133,.033,2),(.212,.052,0)]:
  pts=[V((d*j*.049,-5.793,roofline(j*.049)-.295-dy)) for j in range(81)]
  pipe(pts,rad,m,10)
 for i in range(36):
  a=i*.105+.037
  egg((d*a,-5.774,roofline(a)-.682),(.049,.055,.063),0,9,5)
 for j in range(3):
  off=j*.139
  pipe([(d*.002,-5.809,7.702+off),(d*4.196,-5.809,7.702+off)],.083 if j!=1 else .052,2 if j==1 else 0,9)
 # Naga curl turning up the distal tip of the gable
 paste(0,7.593,[(3.317,.36),(3.969,.026),(4.704,.068),(5.162,.467),(5.289,1.024),(5.623,1.496),(5.84,1.819)],[.031,.159,.164,.18,.137,.078,.006],d,-5.841)
 for i in range(3):
  flameleaf(d*(4.928+i*.258),-5.773,8.05+i*.241,1.395-i*.081,d,.127,(-1,1),2,.203*i)
 curl(4.695*d,-5.883,8.213,.412,d,-1.216,(-1,),.275,1)
 for x,z,h in [(0,11.786,1.713),(.201,11.254,.687)]:
  flameleaf(x*d,-5.886,z,h,d,.111,(-1,),1,-.113)
flameleaf(0,-6.023,9.397,1.086,1,.17,(-1,),2,-.171)
put('Heart of the gable • silver lotus and counter-rotating tendrils')
# small repeatable high-relief modules fitted in interstices and column returns
panel(0,0,0,.282);tile=put('Lateral vine • pairs of chased volutes')
for d in [-1,1]:
 for j in range(4):
  linked(tile,(d*(1.097+.592*j),-5.754,8.013),0,1-j*.079)
 for j in range(4):
  linked(tile,(d*(.291+j*.544),-5.775,7.383),0,.946)
 for j in range(8):
  linked(tile,(d*3.34,-5.244,3.314+j*.414),0,.795)
 for j in range(5):
  for w in [-1,1]:
   for g in range(5):
    linked(tile,(d*4.64,1.77+j*3.2+w*.761,3.878+g*.409),d*pi/2,.516)
rose(0,0,0,.165,10);rosette=put('Lotus button and foil surround')
for d in [-1,1]:
 for i in range(11):
  h=(i+.5)*.353
  linked(rosette,(d*h,-5.816,roofline(h)-.126),0,.869)
 for i in range(6):linked(rosette,((.312+.571*i)*d,-5.995,7.641),0,1)
 for i in range(5):
  for j in range(2):
   linked(rosette,(d*4.719,1.77+i*3.2,6.066+j*.44),d*pi/2,1.331- .43*j)
 for j in range(16):
  linked(rosette,(d*7.823,j*1.59-5.871,2.796),d*pi/2,1.112)
# lacquered timber cuffs and glass contours on the lotus pendants
for d in [-1,1]:
 for i in range(13):
  a=.161+i*.276;h=.24+.21*(1+cos(a*3.75))
  p=V((a*d,-5.808,7.708))
  petal(p,-X,-Z,h,.131,.81)
  if i%2==0:curl(a*d,-5.904,7.505,.112,d,-1.33,(-1,),.264)
 for n in range(2):
  P=bez([(3.351*d,-5.673,5.27-n*.174),(3.219*d,-5.69,7.384-n*.181),(.658*d,-5.866,6.32-n*.232),(0,-5.997,7.699-n*.145)],32)
  ribbon(P,[.084-.023*n for p in P],(-1,),.81,.35,0,10,True)
  for j in range(3,32,3):
   x,y,z=P[j]
   curl(x,y-.064,z-.136,.148,d,1.626,(-1,),.262)
put('Eyelid fringe • suspended lotus petals')
# layered, upward-flaring silhouette of the front two tiers
flameleaf(0,0,0,.798,1,.102,(-1,1),1,.151);fin=put('Bai raka • silver-edged eave fin')
for d in [-1,1]:
 for j in range(21):
  x=(j+.13)*.203
  linked(fin,(d*x,-5.694,roofline(x)+.372),0 if d>0 else pi,1.067+.224*sin(j*1.47))
 for k in range(43):
  y=-.581+k*.399
  linked(fin,(d*5.904,y,6.966),0 if d>0 else pi,.672+.183*cos(k*1.053))

