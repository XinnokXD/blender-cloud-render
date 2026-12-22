# blender-cloud-render

Parallel cloud renderer for **Blender 5.0.1** using **GitHub Actions** matrix runners.
Upload a `.blend` file to `scenes/`, trigger the workflow from mobile or desktop, close your screen, and download the finished `.mp4` from **Artifacts**.

## How to run (วิธีใช้งาน)
1. Open the **Actions** tab → select **Blender Parallel Cloud Render**.
2. Tap **Run workflow** and choose:
   - `blend_file` (default: `scenes/forest_animated_v2.blend`)
   - `engine`: `CYCLES` (OpenImageDenoise, best lighting) or `BLENDER_EEVEE` (fastest)
   - `resolution`: `1280x720`, `1920x1080`, or `960x540`
   - `samples`: `16` (fast), `32` (balanced), `48`–`64` (ultra)
   - `shards`: `6`, `12`, or `18` parallel machines
3. Close the browser/phone and check back later → tap the **direct `.mp4` download button** at the top of the Actions run summary (or in the **Releases** tab — no `.zip` unzipping needed, and never expires!). The `.mp4` is also saved as an **Artifact** (`<output_name>-mp4`) for 14 days.

## Included scenes
- `scenes/forest_animated_v2.blend` — Stylized low-poly animated forest (144 frames @ 24 fps, golden-to-azure sky, campfire, tent, pond, fireflies, gliding birds, gentle ±8° camera arc).
