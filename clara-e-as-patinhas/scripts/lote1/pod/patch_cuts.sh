#!/bin/bash
# Re-render camera-cut frames without motion blur (4 at a time) and splice them into an encoded song.
# patch_cuts.sh SONG "CUTS"
set -x
export __EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/10_nvidia.json
SONG=$1; CUTS="$2"; J=/workspace/job; C=$J/cut_$SONG; D=$J/dec_$SONG; mkdir -p $C $D; cd $J/p
n=0; for c in $CUTS; do SONG=$SONG PILOT_NOMB=1 blender -b rendering/pilot_fast.blend -P scripts/blender/lote1_video.py -- render $c $c $C > $C/log_$c.txt 2>&1 & n=$((n+1)); [ $((n%4)) -eq 0 ] && wait; done; wait
cd $J; echo "cut frames $(ls $C/f*.png | wc -l) / $(echo $CUTS | wc -w)"
ffmpeg -v error -y -i ${SONG}_pt_1080p.mp4 -map 0:v -start_number 1 $D/f%05d.png
echo "decoded $(ls $D | wc -l)"; cp $C/f*.png $D/
ffmpeg -v error -y -framerate 30 -i $D/f%05d.png -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -movflags +faststart ${SONG}_noaudio.mp4
for lg in pt en es; do
  ffmpeg -v error -y -i ${SONG}_noaudio.mp4 -i audio_${SONG}_${lg}.flac -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -af apad -shortest ${SONG}_${lg}_1080p.mp4
  ffmpeg -v error -y -i ${SONG}_${lg}_1080p.mp4 -vf scale=1280:720 -c:v libx264 -preset slow -crf 28 -tune animation -c:a aac -b:a 128k ${SONG}_${lg}_light.mp4
done
ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets -of csv=p=0 ${SONG}_pt_1080p.mp4
for lg in pt en es; do ffmpeg -nostats -i ${SONG}_${lg}_1080p.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -A12 Summary | grep " I:" | tr -s ' '; done
rm -rf $D ${SONG}_noaudio.mp4; echo PATCHED $SONG
