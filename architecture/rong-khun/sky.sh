set -eu
for sky in kloofendal_48d_partly_cloudy_puresky; do
 if ! test -s "$sky.hdr"; then
    curl -fLsS --max-time 120 --retry 3 -A "WhiteTemple-Blender/1.0" "https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/2k/${sky}_2k.hdr" -o "$sky.hdr"
 fi
done
sha256sum -c <<'HASHES'
5244534e9cf5b606f2ff513aa00ddb161b0a4826ffd88a0d3bd03ac29247d198  kloofendal_48d_partly_cloudy_puresky.hdr
HASHES
