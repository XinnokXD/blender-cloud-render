"""Embed audio and label the animation for editing on desktop."""
import bpy,os
D=os.path.dirname(os.path.abspath(__file__))
s=bpy.context.scene
s.name="Wat Rong Khun | The Shape of Light"
s.sync_mode='AUDIO_SYNC';s.render.use_sequencer=True
s.render.filepath='//frames/cel_'
ed=s.sequence_editor_create();seq=ed.sequences if hasattr(ed,'sequences') else ed.strips
clip=seq.new_sound('เสียงบรรยากาศและดนตรี  •  48 kHz',D+'/Light.wav',1,1)
clip.show_waveform=True
bpy.ops.file.pack_all()
assert clip.sound.packed_file and clip.frame_final_duration==2880
clip.sound.filepath='//Light.wav'
s.frame_set(355)
s['Notes']='A poetic interpretation of Wat Rong Khun in Chiang Rai. Shot markers on the timeline. For final typography and grade see Dawn.ass and grade.sh.'
s['Sky HDRIs']='Poly Haven | CC0'
for im in bpy.data.images:
 if im.packed_file:im.filepath='//'+os.path.basename(im.filepath)
for sc in bpy.data.screens:
 for ar in sc.areas:
  if ar.type=='VIEW_3D':
   sp=ar.spaces.active;sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=10
   sp.overlay.show_overlays=False;sp.clip_end=820;sp.shading.color_type='MATERIAL';sp.shading.show_cavity=True
   sp.shading.cavity_type='WORLD'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=D+'/Wat_Rong_Khun.blend',compress=True,relative_remap=False)
