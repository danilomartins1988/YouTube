#!/bin/bash
# 5 fps preview of the lullaby at 50 % (motion metric). prev_job.sh NINST
cd /workspace/job/p; export __EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/10_nvidia.json
N=${1:-4}; P=/workspace/job/prev; rm -rf $P; mkdir -p $P
for i in $(seq 0 $((N-1))); do
  F=$(python3 -c "print(' '.join(str(f) for f in range(1+6*$i,4853,6*$N)))")
  SONG=nana-patinhas PILOT_PCT=50 blender -b rendering/pilot_fast.blend -P scripts/blender/lote1_video.py -- stills $P/p $F > $P/log$i.txt 2>&1 &
  sleep 8; done; wait
ls $P/*.png | wc -l
cd $P && ffmpeg -v error -y -framerate 5 -pattern_type glob -i 'p_*.png' -c:v libx264 -crf 18 -pix_fmt yuv420p prev5.mp4 && ls -la prev5.mp4
