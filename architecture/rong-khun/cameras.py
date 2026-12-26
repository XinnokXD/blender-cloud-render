col('12  /  Photographs • fixed cameras')
def view(number,name,where,target,mm,stop=10,focus=None):
 cam=obj('%02d • %s'%(number,name),bpy.data.cameras.new(name));cam.data.lens=mm;cam.location=where
 cam.rotation_euler=(V(target)-V(where)).to_track_quat('-Z','Y').to_euler();cam.data.clip_end=730;cam.data.clip_start=.033
 cam.data.dof.use_dof=stop!=0;cam.data.dof.focus_distance=(V(focus or target)-V(where)).length;cam.data.dof.aperture_fstop=stop or 12;cam.data.dof.aperture_blades=9
 cam['print']=number;cam.data.passepartout_alpha=1
 return cam
s.camera=view(1,'Silver sanctuary',(23.5,-36.8,4.78),(0,1.7,8.33),36)
view(2,'Eye of the naga',(10.134,-26.946,2.69),(1.38,-20.775,6.028),78,1.45,(1.82,-20.818,5.843))
view(3,'Silver causeway',(.007,-24.959,4.235),(0,-6.2,10.156),18.5)
view(4,'Gable • flame and lotus',(2.56,-14.67,10.764),(0,-5.64,9.979),36,7.1)
view(5,'Museum grounds',(54,-120,98),(5,.1,3.1),37)
view(6,'The golden pavilion',(65.4,-20.41,6.18),(44.2,5.5,10.319),28)
view(7,'Carved waterline',(10.73,-24.61,4.98),(1.56,-20.804,5.127),46,4.5)
for screen in bpy.data.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D':
   v=area.spaces.active;v.overlay.show_overlays=False;v.clip_end=900;v.region_3d.view_distance=43;v.region_3d.view_perspective='CAMERA';v.shading.color_type='MATERIAL';v.shading.light='STUDIO';v.shading.show_cavity=True
view(8,'Silver lotus',(2.727,-10.46,9.681),(0,-5.987,9.348),59,5.6)
view(9,'Mirror scales',(4.92,-26.092,4.121),(2.049,-25.408,3.87),56,8.3)
view(10,'West courtyard',(-16.89,-34.21,14.73),(-36,-7.991,5.298),27,10)
