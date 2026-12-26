set -euo pipefail
first="$1"
out="$2"
here="$(cd "$(dirname "$0")";pwd)"
# Linear sequence numbers on entry. The global timeline controls type and fades.
filter="setpts=PTS+($first-1),format=gbrp,curves=all='0/0.024 0.18/0.143 0.5/0.497 0.78/0.805 1/0.992',format=yuv444p,eq=saturation=1.065,vignette=PI/6:eval=init,unsharp=5:5:0.37,ass=$here/Dawn.ass:fontsdir=$here/type,fade=t=in:st=0:d=1.4,fade=t=out:st=117.2:d=2.75,setpts=PTS-STARTPTS"
ffmpeg -v error -xerror -y -framerate 24 -start_number "$first" -i 'frames/cel_%04d.png' -frames:v 160 -vf "$filter" -r 24 -fps_mode cfr -c:v libx264 -crf 15 -pix_fmt yuv420p -preset medium -g 48 -bf 2 "$out.mp4"
