import bpy,os,json
s=bpy.context.scene
images=[i.name for i in bpy.data.images if i.packed_file]
cams=sorted([o.name for o in s.objects if o.type=='CAMERA'])
meshes=[o.data for o in s.objects if o.type=='MESH']
total=sum(len(m.polygons) for m in meshes);unique=sum(len(m.polygons) for m in set(meshes))
print("inspection",len(cams),images,len(bpy.data.actions),s.frame_end,total,unique,s.get("Unique faces"),s.get("Faces including instances"),len(bpy.data.libraries))
timeline=s.sequence_editor
strips=[] if timeline is None else (timeline.strips if hasattr(timeline,"strips") else timeline.sequences)
print("VSE strips",len(strips))
assert len(cams)==10 and len(images)==1 and len(bpy.data.actions)==0 and len(strips)==0 and s.frame_end==1
assert total==s['Faces including instances'] and unique==s['Unique faces'] and len(bpy.data.libraries)==0
assert all(len(m.polygons)>0 for m in meshes)
d=dict(blender=bpy.app.version_string,renderer=s.render.engine,objects=len(s.objects),unique_faces=unique,faces_with_instances=total,unique_meshes=len(set(meshes)),packed=images,cameras=cams,collections=[c.name for c in bpy.data.collections],resolution=[s.render.resolution_x,s.render.resolution_y])
print(d);json.dump(d,open(os.path.join(os.path.dirname(bpy.data.filepath),'Inventory.json'),'w',encoding='utf8'),indent=2,ensure_ascii=False)
