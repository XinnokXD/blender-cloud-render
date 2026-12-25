"""Biomass tin-can stove — procedural model + exploded-view animation.
Blender 5.0.1:  blender -b -P build_stove.py -- <out_dir>
Outputs: biomass_stove.blend, biomass_stove.glb
Units: metres. Square 18 L tin can ~24 x 24 x 34 cm.
"""
import bpy, bmesh, math, sys, os
from mathutils import Vector

OUT = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "/tmp"
os.makedirs(OUT, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
FPS, FEND = 24, 240
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, FEND

W, H = 0.24, 0.34          # can width / height
CR, CH = 0.082, 0.24       # chamber radius / height
OPEN_W, OPEN_Z0, OPEN_Z1 = 0.20, 0.025, 0.13  # front opening

# ---------------------------------------------------------------- materials
def mat(name, base, metal=0.0, rough=0.5, emit=None, strength=0.0, rust=False):
    m = bpy.data.materials.new(name)
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*base, 1)
    p.inputs["Metallic"].default_value = metal
    p.inputs["Roughness"].default_value = rough
    if emit:
        p.inputs["Emission Color"].default_value = (*emit, 1)
        p.inputs["Emission Strength"].default_value = strength
    if rust:  # noise-driven grime/rust patches + roughness variation
        tc = nt.nodes.new("ShaderNodeTexCoord")
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = 28.0
        nz.inputs["Detail"].default_value = 12.0
        nz.inputs["Roughness"].default_value = 0.65
        ramp = nt.nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].position = 0.58
        ramp.color_ramp.elements[1].position = 0.78
        mix = nt.nodes.new("ShaderNodeMix")
        mix.data_type = "RGBA"
        mix.inputs["A"].default_value = (*base, 1)
        mix.inputs["B"].default_value = (0.11, 0.055, 0.025, 1)
        nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
        nt.links.new(nz.outputs["Fac"], ramp.inputs["Fac"])
        nt.links.new(ramp.outputs["Color"], mix.inputs["Factor"])
        nt.links.new(mix.outputs["Result"], p.inputs["Base Color"])
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.inputs["To Min"].default_value = rough
        mr.inputs["To Max"].default_value = 0.85
        nt.links.new(ramp.outputs["Color"], mr.inputs["Value"])
        nt.links.new(mr.outputs["Result"], p.inputs["Roughness"])
        mm = nt.nodes.new("ShaderNodeMapRange")
        mm.inputs["To Min"].default_value = metal
        mm.inputs["To Max"].default_value = 0.2
        nt.links.new(ramp.outputs["Color"], mm.inputs["Value"])
        nt.links.new(mm.outputs["Result"], p.inputs["Metallic"])
    return m

M_TIN   = mat("Tin",        (0.72, 0.74, 0.76), 1.0, 0.38, rust=True)
M_STEEL = mat("BurntSteel", (0.32, 0.20, 0.13), 0.85, 0.55, rust=True)
M_IRON  = mat("DarkIron",   (0.08, 0.08, 0.09), 0.9, 0.5)
M_ASH   = mat("Ash",        (0.45, 0.44, 0.42), 0.0, 0.95)
M_WOOD  = mat("Wood",       (0.30, 0.17, 0.08), 0.0, 0.8)
M_EMBER = mat("Ember",      (0.1, 0.02, 0.0), 0.0, 0.6, emit=(1.0, 0.28, 0.03), strength=8)
M_FLAME = mat("Flame",      (1.0, 0.5, 0.1), 0.0, 0.5, emit=(1.0, 0.22, 0.02), strength=4)
M_FLAME.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.85
M_FLOOR = mat("Floor",      (0.02, 0.018, 0.017), 0.0, 0.8)

# ---------------------------------------------------------------- helpers
def obj_from_bm(name, bm, material):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me)
    sc.collection.objects.link(o)
    me.materials.append(material)
    for poly in me.polygons:
        poly.use_smooth = True
    return o

def box(name, sx, sy, sz, loc, material):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    o = obj_from_bm(name, bm, material)
    o.location = loc
    return o

def cyl(name, r, depth, loc, material, segs=32, rot=(0, 0, 0), caps=True):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=caps, segments=segs, radius1=r, radius2=r, depth=depth)
    o = obj_from_bm(name, bm, material)
    o.location, o.rotation_euler = loc, rot
    return o

def torus(name, R, r, loc, material):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=64, minor_segments=12, location=loc)
    o = bpy.context.object; o.name = name
    o.data.materials.append(material)
    bpy.ops.object.shade_smooth()
    return o

def boolean(target, cutter, solver="MANIFOLD"):
    md = target.modifiers.new("Bool", "BOOLEAN")
    md.operation, md.object, md.solver = "DIFFERENCE", cutter, solver
    cutter.hide_render = True; cutter.hide_viewport = True
    cutter.display_type = "WIRE"
    return md

def apply_all(o):
    bpy.context.view_layer.objects.active = o
    for o2 in bpy.context.selected_objects: o2.select_set(False)
    o.select_set(True)
    for md in list(o.modifiers):
        bpy.ops.object.modifier_apply(modifier=md.name)

def join(name, objs):
    for o2 in bpy.context.selected_objects: o2.select_set(False)
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.join()
    objs[0].name = name
    return objs[0]

def group(name, children):
    e = bpy.data.objects.new(name, None)
    sc.collection.objects.link(e)
    e.empty_display_size = 0.05
    for c in children:
        c.parent = e
    return e

# ---------------------------------------------------------------- 5. ash tray
tray_w, tray_h = 0.19, 0.022
bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
bmesh.ops.scale(bm, vec=(tray_w, tray_w, tray_h), verts=bm.verts)
bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal.z > 0.9], context="FACES")
tray = obj_from_bm("AshTray_Pan", bm, M_IRON)
tray.modifiers.new("Solid", "SOLIDIFY").thickness = 0.0015
tray.location = (0, 0, tray_h / 2 + 0.003)
ash = box("AshTray_Ash", tray_w - 0.006, tray_w - 0.006, 0.006, (0, 0, 0.009), M_ASH)
handle = box("AshTray_Handle", 0.07, 0.012, 0.008, (0, -tray_w / 2 - 0.006, 0.016), M_IRON)
G_TRAY = group("05_AshTray", [tray, ash, handle])

# ---------------------------------------------------------------- 4. body (open-top square can)
bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
bmesh.ops.scale(bm, vec=(W, W, H), verts=bm.verts)
bmesh.ops.translate(bm, vec=(0, 0, H / 2), verts=bm.verts)
bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal.z > 0.9], context="FACES")
body = obj_from_bm("Body_Can", bm, M_TIN)
bv = body.modifiers.new("Bevel", "BEVEL"); bv.width = 0.012; bv.segments = 4; bv.limit_method = "ANGLE"
body.modifiers.new("Solid", "SOLIDIFY").thickness = 0.0012
cut = box("Body_Cutter", OPEN_W, 0.05, OPEN_Z1 - OPEN_Z0, (0, -W / 2, (OPEN_Z0 + OPEN_Z1) / 2), M_IRON)
boolean(body, cut)
# rolled rim + embossed ribs like a real tin
rim = box("Body_Rim", W + 0.004, W + 0.004, 0.006, (0, 0, H - 0.003), M_TIN)
rim.modifiers.new("Bevel", "BEVEL").width = 0.002
G_BODY = group("04_Body", [body, cut, rim])

# ---------------------------------------------------------------- 3. grate
ring = torus("Grate_Ring", 0.075, 0.004, (0, 0, 0), M_IRON)
bars = [ring]
for i in range(-3, 4):
    y = i * 0.02
    L = 2 * math.sqrt(max(0, 0.075 ** 2 - y ** 2))
    bars.append(cyl(f"Grate_Bar{i}", 0.003, L, (0, y, 0), M_IRON, 12, rot=(0, math.pi / 2, 0)))
for x in (-0.03, 0.03):  # legs
    for y in (-0.05, 0.05):
        bars.append(cyl("Grate_Leg", 0.003, 0.03, (x, y, -0.015), M_IRON, 8))
grate = join("Grate", bars)
G_GRATE = group("03_Grate", [grate])

# ---------------------------------------------------------------- 2. combustion chamber (perforated full height)
bm = bmesh.new()
bmesh.ops.create_cone(bm, cap_ends=False, segments=96, radius1=CR, radius2=CR, depth=CH)
bmesh.ops.translate(bm, vec=(0, 0, CH / 2), verts=bm.verts)
chamber = obj_from_bm("Chamber_Tube", bm, M_STEEL)
chamber.modifiers.new("Solid", "SOLIDIFY").thickness = 0.0018
# hole cutter: staggered rows over the whole height
cut_bm = bmesh.new()
cols, rows, hr = 26, 11, 0.0045
for rI in range(rows):
    z = 0.025 + rI * (CH - 0.05) / (rows - 1)
    for cI in range(cols):
        a = (cI + (0.5 if rI % 2 else 0)) * 2 * math.pi / cols
        geom = bmesh.ops.create_cone(cut_bm, cap_ends=True, segments=10, radius1=hr, radius2=hr, depth=0.03)
        vs = geom["verts"]
        bmesh.ops.rotate(cut_bm, verts=vs, cent=(0, 0, 0), matrix=__import__("mathutils").Matrix.Rotation(math.pi / 2, 3, "Y"))
        bmesh.ops.rotate(cut_bm, verts=vs, cent=(0, 0, 0), matrix=__import__("mathutils").Matrix.Rotation(a, 3, "Z"))
        bmesh.ops.translate(cut_bm, verts=vs, vec=(CR * math.cos(a), CR * math.sin(a), z))
holes = obj_from_bm("Chamber_HoleCutter", cut_bm, M_IRON)
boolean(chamber, holes)
# top & bottom reinforcing bands
band_t = torus("Chamber_BandTop", CR + 0.001, 0.003, (0, 0, CH - 0.003), M_IRON)
band_b = torus("Chamber_BandBot", CR + 0.001, 0.003, (0, 0, 0.003), M_IRON)
# fire inside: glowing core + wood sticks
core = cyl("Fire_Core", CR - 0.012, CH * 0.75, (0, 0, CH * 0.38), M_EMBER, 32)
woods = []
for k in range(4):
    a = k * math.pi / 2 + 0.4
    w = cyl(f"Wood{k}", 0.012, 0.2, (0.02 * math.cos(a), 0.02 * math.sin(a), CH * 0.55), M_WOOD, 10,
            rot=(0.25 * math.cos(a), 0.25 * math.sin(a), 0))
    woods.append(w)
# flame: twisted emissive tongues
flames = []
for k in range(5):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=0.05 - k * 0.004, radius2=0.0, depth=0.22 - k * 0.02)
    f = obj_from_bm(f"Flame{k}", bm, M_FLAME)
    a = k * 2 * math.pi / 5
    f.location = (0.018 * math.cos(a), 0.018 * math.sin(a), CH + 0.09 - k * 0.006)
    f.rotation_euler = (0.18 * math.sin(a), 0.18 * math.cos(a), a)
    d = f.modifiers.new("Disp", "DISPLACE")
    tex = bpy.data.textures.new(f"FlameNoise{k}", "CLOUDS"); tex.noise_scale = 0.04
    d.texture, d.strength = tex, 0.02
    f.modifiers.new("Sub", "SUBSURF").levels = 2
    flames.append(f)
fire_light = bpy.data.lights.new("FireLight", "POINT")
fire_light.energy, fire_light.color, fire_light.shadow_soft_size = 25, (1.0, 0.5, 0.15), 0.05
fl_obj = bpy.data.objects.new("FireLight", fire_light); sc.collection.objects.link(fl_obj)
fl_obj.location = (0, 0, CH + 0.05)
G_CHAMBER = group("02_Chamber", [chamber, holes, band_t, band_b, core, *woods, *flames, fl_obj])

# ---------------------------------------------------------------- 1. lid with ring + bolts
lid = box("Lid_Plate", W + 0.002, W + 0.002, 0.004, (0, 0, 0), M_TIN)
lid.modifiers.new("Bevel", "BEVEL").width = 0.008
hole = cyl("Lid_HoleCutter", CR + 0.004, 0.05, (0, 0, 0), M_IRON, 64)
boolean(lid, hole)
skirt_bm = bmesh.new(); bmesh.ops.create_cube(skirt_bm, size=1)
bmesh.ops.scale(skirt_bm, vec=(W + 0.006, W + 0.006, 0.012), verts=skirt_bm.verts)
bmesh.ops.delete(skirt_bm, geom=[f for f in skirt_bm.faces if abs(f.normal.z) > 0.9], context="FACES")
skirt = obj_from_bm("Lid_Skirt", skirt_bm, M_TIN)
skirt.location = (0, 0, -0.004)
skirt.modifiers.new("Solid", "SOLIDIFY").thickness = 0.001
lring = torus("Lid_Ring", CR + 0.01, 0.006, (0, 0, 0.004), M_IRON)
bolts = []
for k in range(8):
    a = k * math.pi / 4 + 0.2
    bolts.append(cyl(f"Lid_Bolt{k}", 0.0045, 0.006, ((CR + 0.022) * math.cos(a), (CR + 0.022) * math.sin(a), 0.004), M_IRON, 6))
G_LID = group("01_Lid", [lid, hole, skirt, lring, *bolts])

# ---------------------------------------------------------------- bake modifiers (fast renders, clean GLB)
for o in [body, chamber, lid, tray, rim, skirt]:
    apply_all(o)
for c in [cut, holes, hole]:
    bpy.data.objects.remove(c, do_unlink=True)

# ---------------------------------------------------------------- root + explode animation
ROOT = group("Stove_Root", [G_TRAY, G_BODY, G_GRATE, G_CHAMBER, G_LID])
ASM = {G_TRAY: 0.0, G_BODY: 0.0, G_GRATE: 0.04, G_CHAMBER: 0.07, G_LID: H}
EXP = {G_TRAY: 0.0, G_BODY: 0.10, G_GRATE: 0.50, G_CHAMBER: 0.61, G_LID: 1.06}
# body sits on tray: tray is slid in from the front, body sits around it
KEYS = [(1, 0), (48, 0), (120, 1), (192, 1), (240, 0)]
for g in ASM:
    for f, e in KEYS:
        g.location.z = ASM[g] + (EXP[g] - ASM[g]) * e
        g.keyframe_insert("location", index=2, frame=f)
ROOT.rotation_euler.z = 0
ROOT.keyframe_insert("rotation_euler", index=2, frame=1)
ROOT.rotation_euler.z = math.radians(360)
ROOT.keyframe_insert("rotation_euler", index=2, frame=FEND + 1)

def set_interp(obj, kind):
    ad = obj.animation_data
    if not ad or not ad.action: return
    for layer in getattr(ad.action, "layers", []):
        for strip in layer.strips:
            for cb in strip.channelbags:
                for fc in cb.fcurves:
                    for kp in fc.keyframe_points:
                        kp.interpolation = kind
    for fc in getattr(ad.action, "fcurves", []) or []:
        for kp in fc.keyframe_points:
            kp.interpolation = kind
set_interp(ROOT, "LINEAR")
for g in ASM: set_interp(g, "BEZIER")

# ---------------------------------------------------------------- environment
floor = cyl("Floor", 3.0, 0.01, (0, 0, -0.005), M_FLOOR, 96)
world = bpy.data.worlds.new("World"); sc.world = world
bg = world.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.012, 0.009, 0.008, 1); bg.inputs["Strength"].default_value = 1.0

def area(name, loc, energy, color, size, target=(0, 0, 0.45)):
    l = bpy.data.lights.new(name, "AREA"); l.energy, l.color, l.size = energy, color, size
    o = bpy.data.objects.new(name, l); sc.collection.objects.link(o)
    o.location = loc
    d = Vector(target) - Vector(loc)
    o.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
area("Key",  (1.6, -1.8, 2.6), 160, (1.0, 0.92, 0.85), 1.4)
area("Rim",  (-1.8, 1.6, 1.6), 220, (0.55, 0.7, 1.0), 1.0)
area("Fill", (-1.6, -2.0, 0.9), 50, (1.0, 0.75, 0.55), 2.0)

cam_d = bpy.data.cameras.new("Cam"); cam_d.lens = 35
cam = bpy.data.objects.new("Cam", cam_d); sc.collection.objects.link(cam); sc.camera = cam
tgt = bpy.data.objects.new("CamTarget", None); sc.collection.objects.link(tgt)
tc = cam.constraints.new("TRACK_TO"); tc.target = tgt; tc.track_axis = "TRACK_NEGATIVE_Z"; tc.up_axis = "UP_Y"
DIR = Vector((0.52, -0.76, 0.33)).normalized()
for f, e in KEYS:
    tz = 0.18 + 0.36 * e
    d = 1.15 + 1.0 * e
    tgt.location = (0, 0, tz); tgt.keyframe_insert("location", frame=f)
    cam.location = Vector((0, 0, tz)) + DIR * d; cam.keyframe_insert("location", frame=f)
area("Reflect", (0.6, -2.8, 1.2), 80, (1.0, 1.0, 1.0), 3.0)
cam_d.dof.use_dof = False; cam_d.dof.focus_distance = 3.0; cam_d.dof.aperture_fstop = 5.6

sc.render.engine = "CYCLES"
sc.cycles.samples = 32
sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 1280, 720
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"

sc.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "biomass_stove.blend"))

# ---------------------------------------------------------------- GLB export (modifiers applied, animation included)
for o in bpy.data.objects: o.select_set(False)
for o in bpy.data.objects:
    if o.type in {"MESH", "EMPTY"} and not o.name.endswith("Cutter") and o.name != "Floor":
        o.select_set(True)
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, "biomass_stove.glb"), use_selection=True,
                          export_apply=True, export_animations=True, export_lights=False)
print("DONE", OUT)
