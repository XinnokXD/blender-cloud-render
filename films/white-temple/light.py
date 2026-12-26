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
s.world=bpy.data.worlds.new('The day in four skies');s.world.use_nodes=True
s.world.cycles.sampling_method='NONE';start(s.world.node_tree)
skyfiles=['belfast_sunset_puresky','kloppenheim_06_puresky','kloofendal_48d_partly_cloudy_puresky','evening_road_01_puresky']
sky=node('TexCoord').outputs['Generated']
rotate=node('VectorRotate',rotation_type='Z_AXIS');feed(sky,rotate.inputs[0]);az=rotate.inputs['Angle']
choices=[];allsky=[]
for f in skyfiles:
 t=node('TexEnvironment');t.image=bpy.data.images.load(D+'/'+f+'.hdr');feed(rotate.outputs[0],t.inputs[0]);allsky.append(t.outputs[0])
env=allsky[0]
for i in range(1,4):
 v=named('Value','Cloud layer '+str(i)).outputs[0];choices.append(v);env=mix(v,env,allsky[i])
tint=named('RGB','Film grade').outputs[0];skyout=node('Background')
feed(mix(1,env,tint,'MULTIPLY'),skyout.inputs[0])
out=node('OutputWorld');feed(skyout.outputs[0],out.inputs[0]);layout(out)
sun=obj('Sun • key',bpy.data.lights.new('Amber','SUN'));sun.data.angle=radians(.68)
materials=[];ambients=[];flow=[]
def material(n):
 m=bpy.data.materials.new(n);m.use_nodes=True;materials.append(m);start(m.node_tree);return node('OutputMaterial')
def finish(n,v):feed(v,n.inputs[0]);layout(n)
def matte(name,c,ao=False,shine=0,variation=False):
 out=material(name);materials[-1].diffuse_color=rgb(c)
 geo1=node('NewGeometry');fac=node('SeparateXYZ');feed(geo1.outputs['Normal'],fac.inputs[0])
 top=mathn('ADD',mathn('MULTIPLY',fac.outputs[2],.34),.74)
 colr=rgb(c)
 if variation:
  u=noise(geo1.outputs['Position'],3,4)
  colr=mix(mathn('MULTIPLY',u,1.3),rgb(tuple(i*.35 for i in c)),rgb(tuple(i*1.25 for i in c)))
 d=node('BsdfDiffuse');feed(colr,d.inputs[0])
 amb=named('RGB','Skylight').outputs[0];ambients.append(amb)
 if ao:
  occ=node('AmbientOcclusion',samples=2);occ.inputs['Distance'].default_value=.86
  top=mathn('MULTIPLY',top,mathn('ADD',.29,mathn('MULTIPLY',occ.outputs['AO'],.71)))
 a=add(d.outputs[0],emission(mix(1,colr,amb,'MULTIPLY'),top))
 if shine:a=add(a,gloss((shine,shine,shine,1),.25))
 finish(out,a)
matte('01  •  Lime stucco',(.81,.828,.835),True)
matte('02  •  Soft recess',(.49,.54,.59),True)
for name,c,r in [('03  •  Cut mirrors',(.76,.84,.87),.045),('04  •  Mercury',(.37,.46,.53),.115)]:
 out=material(name);materials[-1].diffuse_color=rgb(c)
 finish(out,add(gloss(rgb(c),r),emission((.032,.047,.061,1))))
matte('05  •  Deep arch',(.023,.022,.028))
matte('06  •  Honey teak',(.26,.083,.024),True,0,True)
matte('07  •  Paving',(.56,.49,.39),True,0,True)
matte('08  •  Lawn',(.125,.222,.037),False,0,True)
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
matte('15  •  Roof porcelain',(.64,.694,.75),True)
matte('16  •  Old plaster',(.43,.45,.45),False)
matte('17  •  White dove',(.66,.66,.69))
matte('18  •  Mist mountain',(.095,.147,.17))
matte('19  •  Near foothills',(.041,.094,.104))
out=material('20  •  Copper leaf');finish(out,gloss((.96,.49,.12,1),.24))
def light(f,which,azim,elev,energy,key,fill,grade,lamp):
 for i,v in enumerate(choices):sk(v,float(which==i+1),f)
 sk(tint,rgb(grade),f)
 sk(glow,lamp,f)
 for v in ambients:sk(v,rgb(fill),f)
 theta=radians(azim);phi=radians(elev);dir=V((cos(theta)*cos(phi),sin(theta)*cos(phi),sin(phi)))
 k(sun,'rotation_euler',tuple((-dir).to_track_quat('-Z','Y').to_euler()),f)
 k(sun.data,'energy',energy,f);k(sun.data,'color',key,f)
 sk(az,radians([-38,-41,-34,-34][which]-azim),f)
for f in [1,2880]:sk(flow[0],(.00087*f,.00067*f,0),f)
for mt in materials:mt.cycles.emission_sampling='NONE'
s.cycles.use_light_tree=True
