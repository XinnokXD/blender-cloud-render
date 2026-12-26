col('07  /  Camera')
cam=obj('The shape of light',bpy.data.cameras.new('VistaVision'));s.camera=cam;cam.data.clip_end=750
# start seconds, title, positions and look vectors, lens, light
dawn=(1,89,14,5.3,(1,.61,.33),(.236,.334,.485),(1.22,.78,.57),2.15)
day=(2,-43,32,5.7,(1,.91,.758),(.324,.425,.647),(.87,1,1.23),1.8)
gold=(3,-155,13,7.4,(1,.53,.228),(.245,.32,.52),(1.06,.69,.54),3.7)
blue=(0,119,5,3.14,(1,.498,.268),(.138,.194,.338),(.487,.296,.494),5.15)
cuts=[
(0,'Waterline',(-26,-32,.62),(-22,-31,2.34),(0,3,-6.7),(0,2,8.1),24,dawn),
(10,'Pearl in the pond',(-29,-27,4.26),(-21,-34,6.7),(0,1,8.67),(0,1,8.79),25,dawn),
(20,'The threshold',(-.34,-44,2.14),(.01,-36,1.69),(0,-7,6.55),(0,-6,6.82),23,day),
(29,'Desire',(-.37,-34.7,1.72),(-.6,-30.68,2.39),(-2.79,-30.84,1.34),(-2.45,-28.4,1.71),40,day),
(36,'Ascent',(0,-29,2.32),(0,-19.15,4.74),(0,-2,6.77),(0,-3,7.45),23,day),
(47,'Sheltered by nagas',(7.32,-25.74,4.24),(6.32,-19.38,5.32),(.525,-19.7,4.97),(.16,-14.1,5.32),39,day),
(55,'Beyond the arch',(-.6,-17.68,5.46),(0,-10.76,4.58),(0,-3.41,7.33),(0,-2.32,6.17),26,day),
(64,'Silver leaf',(9.88,-10.14,8.66),(8.59,-7.78,11.93),(5.04,-5.56,8.22),(3.45,-5.52,10.11),41,day),
(71,'Porcelain scales',(18,-13.1,12.11),(22,-3.3,15.11),(0,3.8,13.4),(0,6,13.84),28,gold),
(80,'The court from the air',(31,-37,21),(15,-47,25.16),(0,-2.5,7.68),(0,-3,7.48),22,gold),
(91,'Last light',(-24.3,1.5,4.64),(-23,-13.2,6.26),(0,4.35,8.1),(0,2.15,8.3),17,gold),
(100,'Spire',(-13,-17,15.54),(-7,-19.1,16.39),(0,4.3,16.77),(0,5.85,16.68),43,blue),
(108,'The first star',(-21,-35,6.1),(-28,-42,2.5),(0,1.71,8.56),(0,-.43,7.19),24,blue)]
for i,(t,n,p,q,a,b,f,lgt) in enumerate(cuts):
 first=t*24+1;last=cuts[i+1][0]*24 if i<len(cuts)-1 else 2880
 s.timeline_markers.new('%02d  •  %s'%(i+1,n),frame=first)
 for j in range(17):
  f1=first+round((last-first)*j/16);u=(f1-first)/(last-first);w=u-.38*sin(2*pi*u)/(2*pi)
  pos=V(p).lerp(V(q),w);at=V(a).lerp(V(b),w)
  k(cam,'location',pos,f1);k(cam,'rotation_euler',(at-pos).to_track_quat('-Z','Y').to_euler(),f1)
  if j in [0,16]:
   k(cam.data,'lens',f,f1);light(f1,*lgt)
 cam.data.dof.use_dof=False
for action in bpy.data.actions:
 curves=action.fcurves if hasattr(action,'fcurves') else [fc for ly in action.layers for st in ly.strips for cb in st.channelbags for fc in cb.fcurves]
 for fc in curves:
  for pt in fc.keyframe_points:pt.interpolation='LINEAR'
json.dump(cuts,open('camera.json','w'))
