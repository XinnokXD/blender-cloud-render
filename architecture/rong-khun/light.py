col('00  /  Chiang Rai • light and atmosphere')
# HDR sky, direct light and a cavity-sensitive ambient lobe
def start(tree):
 global nodes,L
 nodes=tree.nodes;nodes.clear();L=tree.links.new
def node(t,**kv):
 a=nodes.new('ShaderNode'+t)
 for prop,val in kv.items():setattr(a,prop,val)
 return a
def feed(v,p):
 if hasattr(v,'node'):L(v,p)
 else:p.default_value=v
def mathn(op,x,y):
 a=node('Math',operation=op);feed(x,a.inputs[0]);feed(y,a.inputs[1]);return a.outputs[0]
def mix(t,x,y,blend='MIX'):
 a=node('MixRGB',blend_type=blend);feed(t,a.inputs[0]);feed(x,a.inputs[1]);feed(y,a.inputs[2]);return a.outputs[0]
def rgb(c):return (*c,1)
def named(t,n):a=node(t);a.label=n;a.name=n;return a
def layout(end):
 lookup={}
 def walk(e,k):
  if e in lookup and lookup[e]>=k:return
  lookup[e]=k
  for i in e.inputs:
   for a in i.links:walk(a.from_node,k+1)
 walk(end,0);rows={}
 for n,k1 in lookup.items():n.location=(580-242*k1,-rows.get(k1,0)*355);rows[k1]=rows.get(k1,0)+1
def noise(co,f,det=2):
 a=node('TexNoise');feed(co,a.inputs[0]);a.inputs['Scale'].default_value=f;a.inputs['Detail'].default_value=det;return a.outputs[0]
def emission(c,strength=1):
 a=node('Emission');feed(c,a.inputs[0]);feed(strength,a.inputs[1]);return a.outputs[0]
def add(a,b):
 k=node('AddShader');feed(a,k.inputs[0]);feed(b,k.inputs[1]);return k.outputs[0]
def gloss(c,r,normal=None):
 a=node('BsdfAnisotropic');feed(c,a.inputs['Color']);feed(r,a.inputs['Roughness'])
 if normal is not None:feed(normal,a.inputs['Normal'])
 return a.outputs[0]
s.world=bpy.data.worlds.new('Kloofendal • cloud light');s.world.use_nodes=True
s.world.cycles.sampling_method='MANUAL';s.world.cycles.sample_map_resolution=1024;start(s.world.node_tree)
sky=node('TexCoord').outputs['Generated']
rotate=node('VectorRotate',rotation_type='Z_AXIS');feed(sky,rotate.inputs[0]);rotate.inputs['Angle'].default_value=radians(17)
t=node('TexEnvironment');t.image=bpy.data.images.load(D+'/kloofendal_48d_partly_cloudy_puresky.hdr');feed(rotate.outputs[0],t.inputs[0])
skyout=node('Background');feed(t.outputs[0],skyout.inputs[0]);skyview=node('LightPath');feed(mathn('ADD',.48,mathn('MULTIPLY',1.08,skyview.outputs['Is Camera Ray'])),skyout.inputs[1])
out=node('OutputWorld');feed(skyout.outputs[0],out.inputs[0]);layout(out)
sun=obj('Sun • warm raking light',bpy.data.lights.new('Morning','SUN'));sun.data.angle=radians(1.8)
sun.data.energy=3.5;sun.data.color=(1,.877,.714);sun.rotation_euler=(-V((.87,-.60,.72))).to_track_quat('-Z','Y').to_euler()
materials=[];ambients=[];flow=[]
def material(n):
 m=bpy.data.materials.new(n);m.use_nodes=True;materials.append(m);start(m.node_tree);return node('OutputMaterial')
def finish(n,v):feed(v,n.inputs[0]);layout(n)
def matte(name,c,ao=False,shine=0,variation=False):
 out=material(name);materials[-1].diffuse_color=rgb(c)
 co=node('NewGeometry').outputs['Position'];d=node('BsdfPrincipled');d.inputs['Roughness'].default_value=.55
 if variation or ao:
  n1=noise(co,2.5,4);n2=noise(co,86 if ao else 41,3.5)
  v=.36 if variation else .078
  feed(mix(n1,rgb(tuple(t*(1-v) for t in c)),rgb(tuple(t*(1+v) for t in c))),d.inputs['Base Color'])
  bump=node('Bump');bump.inputs['Strength'].default_value=.23 if ao else .51;bump.inputs['Distance'].default_value=.00145 if ao else .017
  feed(n2,bump.inputs['Height']);feed(bump.outputs[0],d.inputs['Normal'])
 else:feed(rgb(c),d.inputs['Base Color'])
 finish(out,d.outputs[0])
matte('01  •  Lime stucco',(.792,.799,.784),True)
matte('02  •  Soft recess',(.48,.50,.50),True)
for name,c,r in [('03  •  Cut mirrors',(.76,.84,.87),.045),('04  •  Mercury',(.37,.46,.53),.115)]:
 out=material(name);materials[-1].diffuse_color=rgb(c)
 finish(out,add(gloss(rgb(c),r),emission((.032,.047,.061,1))))
matte('05  •  Deep arch',(.023,.022,.028))
matte('06  •  Honey teak',(.26,.083,.024),True,0,True)
matte('07  •  Paving',(.56,.49,.39),True,0,True)
matte('08  •  Lawn',(.097,.202,.036),False,0,True)
matte('09  •  Foliage in shade',(.025,.088,.04),False,0,True)
matte('10  •  Leaf',(.076,.19,.055),False,0,True)
matte('11  •  New growth',(.175,.28,.046),False,0,True)
matte('12  •  Bark',(.08,.046,.022))
out=material('13  •  Sanctuary lanterns');glow=named('Value','Votive light').outputs[0];finish(out,emission((1,.42,.095,1),glow))
out=material('14  •  Pond | wind ripples')
p=node('NewGeometry').outputs['Position'];motion=node('VectorMath',operation='ADD');feed(p,motion.inputs[0]);flow.append(motion.inputs[1])
w=node('VectorMath',operation='MULTIPLY');feed(motion.outputs[0],w.inputs[0]);feed((.78,1.98,1),w.inputs[1])
N=noise(w.outputs[0],2.18,2.1);bump=node('Bump');bump.inputs['Strength'].default_value=.27;bump.inputs['Distance'].default_value=.017;feed(N,bump.inputs['Height'])
f=node('LayerWeight');f.inputs[0].default_value=.4;feed(bump.outputs[0],f.inputs['Normal'])
waterc=mix(f.outputs['Fresnel'],(.19,.28,.31,1),(.87,.95,.98,1))
finish(out,add(gloss(waterc,.024,bump.outputs[0]),emission((.009,.043,.046,1))))
matte('15  •  Roof porcelain',(.65,.681,.69),True)
matte('16  •  Old plaster',(.43,.45,.45),False)
matte('17  •  White dove',(.66,.66,.69))
matte('18  •  Mist mountain',(.095,.147,.17))
matte('19  •  Near foothills',(.041,.094,.104))
out=material('20  •  Copper leaf');finish(out,gloss((.96,.49,.12,1),.24))
glow.default_value=2
def metal(n,c,r,amt):
 out=material(n);materials[-1].diffuse_color=rgb(c)
 b=node('BsdfPrincipled');feed(rgb(c),b.inputs[0]);b.inputs['Metallic'].default_value=amt;b.inputs['Roughness'].default_value=r;finish(out,b.outputs[0])
metal('21  •  Black spinel',(.025,.041,.049),.103,.72)
metal('22  •  Champagne brass',(.88,.435,.078),.34,.72)
metal('23  •  Gold mosaic',(.97,.636,.153),.21,.91)
metal('24  •  Burnished bronze',(.328,.117,.026),.4,.59)
metal('25  •  Oxidised silver',(.25,.307,.339),.32,.79)
matte('26  •  Limestone walk',(.391,.35,.287),True,0,True)
matte('27  •  Vermilion',(.365,.039,.014))
matte('28  •  Painted ochre',(.718,.336,.073),True)
matte('29  •  Moss and clipping',(.065,.146,.021),False,0,True)
matte('30  •  Whitewashed reveal',(.616,.634,.631),True)
for mt in materials:mt.cycles.emission_sampling='NONE'
s.cycles.use_light_tree=True
