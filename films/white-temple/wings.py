# Shallow arc over the pond. Flapping wings are separate hinged airfoils.
col('08  /  Swifts over the pond')
for j in range(7):
 egg((0,0,0),(.071,.209,.063),4,10,6)
 egg((0,.153,.034),(.059,.078,.056),4,8,5)
 for d in [-1,1]:
  geo([(0,-.118,.009),(.115*d,-.37,.075),(.071*d,-.129,0),(0,-.237,.056)],[(0,2,1,3)],4)
 body=put('Swift %02d'%j)
 for d in [-1,1]:
  rings([[(d*x,y+a*w,z+b*w) for a,b in [(-1,0),(0,.135),(1,0),(0,-.115)]] for x,y,z,w in [(0,0,0,.105),(.155,.079,.048,.123),(.27,.065,.049,.103),(.39,-.04,.055,.06),(.54,-.21,.03,.003)]],4)
  part=put('Curved primary feathers');part.parent=body
  for a in range(0,2882,3):
   bias=sin(a*.109+j*11.1);amp=.48+.39*sin(a*.033+j)
   k(part,'rotation_euler',(0,-d*(.13+amp*sin(a*.51+j*1.8))+.19*bias,0),a+1)
 for f1,f2,x0,x1,y,z in [(268,502,-18,23,-3,15.3),(1504,1758,18,-24,-4,14),(2128,2380,-19,14,-1,13.13)]:
  h=z+U(-2.13,1.89);delay=U(-4.82,5.33);q=y+U(-5.41,4.88)
  for f in [f1-1,f1,f2,f2+1]:k(body,'scale',(1,)*3 if f1<=f<=f2 else (.00001,)*3,f)
  for a in range(11):
   t=a/10;pt=(x0+(x1-x0)*t+delay,q+4*t,h+1.38*sin(t*pi)+t*2.2)
   k(body,'location',pt,round(f1+(f2-f1)*t));k(body,'rotation_euler',(.05,.22*cos(t*pi),-atan2(x1-x0,4)),round(f1+(f2-f1)*t))
