import os
import bpy

sc = bpy.context.scene

engine = os.environ.get("RENDER_ENGINE", "CYCLES").strip().upper()
res_str = os.environ.get("RENDER_RESOLUTION", "1280x720").strip().lower()
samples = int(os.environ.get("RENDER_SAMPLES", "32"))
fps = int(os.environ.get("RENDER_FPS", "24"))
out_prefix = os.environ.get("RENDER_OUT_PREFIX", "frames/frame_")

width, height = (int(x) for x in res_str.split("x", 1))

sc.render.resolution_x = width
sc.render.resolution_y = height
sc.render.resolution_percentage = 100
sc.render.fps = fps
sc.render.filepath = out_prefix
sc.render.image_settings.file_format = "PNG"
sc.render.image_settings.color_mode = "RGB"
sc.render.threads_mode = "AUTO"
sc.render.use_overwrite = True

os.makedirs(os.path.dirname(out_prefix) or ".", exist_ok=True)

valid_engines = [e.identifier for e in sc.render.bl_rna.properties["engine"].enum_items]

if engine == "CYCLES":
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = samples
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = 0.02
    sc.cycles.use_denoising = True
    try:
        sc.cycles.denoiser = "OPENIMAGEDENOISE"
    except Exception:
        pass
    try:
        sc.cycles.denoising_input_passes = "RGB_ALBEDO_NORMAL"
    except Exception:
        pass
    # Keep light bounces snappy and clean for stylized scenes
    sc.cycles.max_bounces = 6
    sc.cycles.diffuse_bounces = 3
    sc.cycles.glossy_bounces = 3
    sc.cycles.transparent_max_bounces = 4
else:
    if "BLENDER_EEVEE" in valid_engines:
        sc.render.engine = "BLENDER_EEVEE"
    elif "BLENDER_EEVEE_NEXT" in valid_engines:
        sc.render.engine = "BLENDER_EEVEE_NEXT"
    ee = sc.eevee
    for attr, val in [
        ("taa_render_samples", samples),
        ("use_raytracing", False),
        ("use_motion_blur", False),
        ("use_volumetric_shadows", False),
    ]:
        if hasattr(ee, attr):
            try:
                setattr(ee, attr, val)
            except Exception:
                pass

print(
    f"RENDER_CONFIG engine={sc.render.engine} res={width}x{height} "
    f"samples={samples} fps={fps} out={out_prefix}"
)
