import os,bpy,json,time
s=bpy.context.scene
s.render.resolution_x=int(os.getenv('W','608'));s.render.resolution_y=round(s.render.resolution_x*648/1536)
s.cycles.samples=int(os.getenv('S','3'));s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=95
os.makedirs('test',exist_ok=True)
for e in os.getenv('FR','355 541 910 1780 2100 2750').split():
 t=time.time();s.frame_set(int(e));s.render.filepath=os.path.abspath('test/a%04d.jpg'%int(e));bpy.ops.render.render(write_still=True);print('STILL',e,round(time.time()-t,2),flush=True)
