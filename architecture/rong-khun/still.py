import bpy,os
D=os.path.dirname(os.path.abspath(__file__))
s=bpy.context.scene
width=int(os.getenv('WIDTH','2560'));s.render.resolution_x=width;s.render.resolution_y=round(width*5/8)
s.cycles.samples=int(os.getenv('SAMPLES','40'));s.cycles.use_denoising=bpy.app.version[0]>=5
if s.cycles.samples<16:s.cycles.use_adaptive_sampling=False
s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='8';s.render.image_settings.compression=30
for idx in os.getenv('SHOT','1').split(','):
 index=int(idx)
 s.camera=next(o for o in s.objects if o.type=='CAMERA' and o.get('print')==index)
 file=['','White_Hall','Naga','Bridge','Gable','Precinct','Golden_Hall','Naga_Frieze','Lotus','Scale_Detail','Golden_Court'][index]
 s.render.filepath=D+'/prints/%02d_%s.png'%(index,file)
 bpy.ops.render.render(write_still=True)
