# Plaster relief in the XZ plane. Positive and negative Y carry independent
# glass faces. The small space between individual tesserae is intentional.
Z=V((0,0,1));X=V((1,0,0));Y=V((0,1,0))
def spline(ps,k=4):
 a=list(map(V,ps));a=[a[0]]+a+[a[-1]];out1=[]
 for u,v,w,x in zip(a,a[1:],a[2:],a[3:]):
  for j in range(k):
   t=j/k;out1.append(v+.5*t*(w-u+t*(2*u-5*v+4*w-x+t*(3*v-u-3*w+x))))
 return out1+[a[-2]]
def bezierstrip(points,widths,y=0,K=4):
 a=spline([(x,z,w) for (x,z),w in zip(points,widths)],K)
 return [V((p.x,y,p.y)) for p in a],[max(.00035,p.z) for p in a]
def tess(P,W,axis=Y,glass=2):
 # Individual beveled mirror tesserae, clipped at the two ends
 L=[]
 for j,u in enumerate(P):
  v=(P[min(j+1,len(P)-1)]-P[max(0,j-1)]).normalized()
  L.append(axis.cross(v).normalized()*W[j])
 for j in range(len(P)-1):
  a,b=P[j:j+2];u,v=L[j:j+2]
  if (b-a).length<.0001:continue
  a,b=a.lerp(b,.034),a.lerp(b,.966)
  m=glass if rng.random()>.115 else (3 if glass==2 else glass)
  tilt=axis*U(-.067,.067)*min(u.length,v.length)
  quad(a-u-tilt,b-v-tilt,b+v+tilt,a+u+tilt,m)
def ribbon(P,W,vis=(-1,1),depth=.53,gem=.25,mat=0,n=10,reed=False,axis=Y,glass=2):
 pipe(P,W,mat,n,axis,depth)
 across=[axis.cross(P[min(i+1,len(P)-1)]-P[max(0,i-1)]).normalized() for i in range(len(P))]
 for d in vis:
  if gem:
   A=[p+axis*(d*(w*depth+.0007)) for p,w in zip(P,W)]
   tess(A,[w*gem for w in W],axis*d,glass)
  if reed:
   for side in [-1,1]:
    A=[p+axis*(d*w*depth*.765)+v*(side*.626*w) for p,w,v in zip(P,W,across)]
    pipe(A,[w*.114 for w in W],mat,6)
def flameleaf(x,y,z,h,d=1,w=.117,vis=(-1,1),detail=1,tilt=0,mat=0,glass=2):
 # Kranok with notched recurving tip
 def P(a,b):return (x+d*h*(a+b*tilt),z+h*b)
 q=[(0,0),(.035,.102),(.016,.21),(-.057,.316),(-.07,.413),(-.018,.52),(.098,.62),(.137,.712),(.116,.797),(.128,.892),(.213,1)]
 W=[.32,.86,1,1.04,.91,.69,.5,.33,.225,.105,.005]
 p,r=bezierstrip([P(a,b) for a,b in q],[w*h*t for t in W],y,3 if detail else 1)
 ribbon(p,r,vis,.63,.23,mat,10 if detail else 7,detail>1,glass=glass)
 if detail:
  for pts,width in [([(.03,.08),(.15,.168),(.172,.27),(.131,.345),(.149,.392)],[.024,.057,.043,.023,.001]),([(-.061,.238),(-.175,.35),(-.186,.47),(-.115,.591),(-.11,.663)],[.025,.051,.04,.016,.0001]),([(.037,.492),(.029,.604),(.046,.677),(.021,.752)],[.032,.035,.021,.0001])]:
   l,r=bezierstrip([P(a,b) for a,b in pts],[h*a for a in width],y,3);ribbon(l,r,vis,.65,.175,mat,7,glass=glass)
def curl(x,y,z,r,sign=1,angle=0,vis=(-1,1),thick=.245,detail=0,mat=0,glass=2):
 P=[];W=[]
 for i in range(35):
  f=i/34;t=angle+f*2.82*pi;v=r*(1-.917*f)
  P.append(V((x+sign*v*cos(t),y,z+v*sin(t))));W.append(r*thick*(1-.68*f))
 ribbon(P,W,vis,.66,.18,mat,9,detail>0,glass=glass)
 egg(P[-1],(r*.12,r*.093,r*.12),mat,10,5)
def petal(p,u,v,h,w,depth=.45,m=0,gm=2,N=8):
 # diamond-tipped convex lotus, grooved profile
 n=u.cross(v).normalized()
 if n.y>0:n=-n
 a=[(0,.035),(.12,.59),(.34,1),(.55,.89),(.76,.54),(.92,.19),(1,.014)]
 rows=[];pt=[]
 for i,(q,r) in enumerate(a):
  x=p+v*(q*h)+n*(w*.37*sin(q*pi));pt.append(x+n*(r*w*depth+.001))
  rows.append([x+u*(cos(j*2*pi/N)*r*w)+n*(sin(j*2*pi/N)*w*r*depth) for j in range(N)])
 rings(rows,m)
 tess(pt,[r*w*.23 for q,r in a],n,gm)
def rose(x,y,z,r,count=12,m=0,g=2):
 p=V((x,y,z))
 for j in range(count):
  a=j*pi*2/count;t=sin(a)*X+cos(a)*Z;u=cos(a)*X-sin(a)*Z
  petal(p+.1*r*t,u,t,r*.91,r*2.2/count,.68,m,g)
 for a,w,d,mat in [(.39,.093,.099,m),(.295,.044,.141,g),(.226,.05,.172,m)]:
  pipe([p-Y*d*r+(cos(t*pi/20)*X+sin(t*pi/20)*Z)*a*r for t in range(41)],w*r,mat,8)
 egg(p-Y*r*.163,(r*.23,r*.15,r*.23),g,12,8)
def linked(proto,pos,angle=0,scale=1):
 if proto.get('is_set',False):return duplicate(proto,pos,angle,(scale,)*3)
 proto['is_set']=True;proto.location=pos;proto.rotation_euler.z=angle;proto.scale=(scale,)*3;return proto
def panel(x,y,z,r):
 # chiseled stem, inward facing volutes, a second order of leaves
 for d in (-1,1):
  curl(x+d*r*.448,y,z+r*.19,r*.355,d,-1.721,(-1,),.27)
  curl(x+d*r*.245,y-r*.011,z+r*.613,r*.197,-d,-1.46,(-1,),.26)
  flameleaf(x+d*.62*r,y,z+.298*r,.79*r,d,.111,(-1,),0,.135)
  P,W=bezierstrip([(x+d*r*a,z+r*b) for a,b in [(0,0),(.42,-.151),(.788,-.065),(.94,.25),(.905,.524),(.981,.806)]],[r*t for t in [.039,.058,.056,.05,.028,.001]],y,3)
  ribbon(P,W,(-1,),.61,.32,0,8)
 flameleaf(x,y-.032*r,z+.084*r,1.205*r,1,.132,(-1,),1,-.16)
 rose(x,y-.094*r,z+.066*r,.278*r,8)
