set -eu
for sky in belfast_sunset_puresky kloppenheim_06_puresky kloofendal_48d_partly_cloudy_puresky evening_road_01_puresky; do
 if ! test -s "$sky.hdr"; then
    curl -fLsS --max-time 120 --retry 3 -A "WhiteTemple-Blender/1.0" "https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/2k/${sky}_2k.hdr" -o "$sky.hdr"
 fi
done
sha256sum -c <<'HASHES'
273003109ca1cfb798ce6b96e09ac8440f763d0ef0c376bbe77492613540b4a3  belfast_sunset_puresky.hdr
c120097c261e61264363f9c85daa07fd362ca35e007a2fc121ff293fa2316552  evening_road_01_puresky.hdr
5244534e9cf5b606f2ff513aa00ddb161b0a4826ffd88a0d3bd03ac29247d198  kloofendal_48d_partly_cloudy_puresky.hdr
99451201586489ef3288c97bfac2a2ac232a5491c51a1faf0ec8ea39f3ccd533  kloppenheim_06_puresky.hdr
HASHES
