#!/bin/bash
# Naná Patinhas 1h: encode the two video units reused by the concat (no new rendering).
#  U    = one play whose last 45 frames (1.5 s, silent audio) dissolve into frame 0 of the next play (smoothstep).
#  LAST = final play with a 6 s fade to black at the end.
# Usage: encode_units.sh SRC.mp4 OUTDIR [CRF]
set -e
SRC=$1; OUT=$2; CRF=${3:-27}
X264="-c:v libx264 -preset slow -tune animation -crf $CRF -g 90 -keyint_min 30 -pix_fmt yuv420p -profile:v high -level 4.1 -x264-params open-gop=0"
ffmpeg -v error -stats -y -i "$SRC" -filter_complex "
[0:v]split=3[a][b][c];
[a]trim=end_frame=4807,setpts=PTS-STARTPTS[head];
[b]trim=start_frame=4807,setpts=N/30/TB[tail];
[c]trim=end_frame=1,setpts=PTS-STARTPTS,loop=loop=44:size=1:start=0,setpts=N/30/TB[f0];
[tail][f0]blend=all_expr='A+(B-A)*(N/44)*(N/44)*(3-2*N/44)'[x];
[head][x]concat=n=2:v=1:a=0,setpts=N/30/TB[v]" -map "[v]" -an $X264 "$OUT/unit_U.mp4"
ffmpeg -v error -stats -y -i "$SRC" -vf "fps=30,fade=t=out:st=155.733:d=6" -an $X264 "$OUT/unit_LAST.mp4"
