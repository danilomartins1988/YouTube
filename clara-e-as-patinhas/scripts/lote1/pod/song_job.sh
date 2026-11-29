#!/bin/bash
# Pod: render + encode + QC one song.  song_job.sh SONG N "CUTS" "THUMB_FRAMES"
set -x
export __EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/10_nvidia.json
SONG=$1; N=$2; CUTS="$3"; TH="$4"; J=/workspace/job; F=$J/$SONG; cd $J/p
END=$(python3 -c "import json;print(int((json.load(open('music/compositions/lote1/$SONG/sections.json'))['duration_ms']/1000+1.0)*30))")
TOT=$END; CH=$(( (TOT+N-1)/N ))
mkdir -p $F
for i in $(seq 0 $((N-1))); do a=$((1+i*CH)); b=$((a+CH-1)); [ $b -gt $END ] && b=$END; [ $a -gt $END ] && break
  SONG=$SONG blender -b rendering/pilot_fast.blend -P scripts/blender/lote1_video.py -- render $a $b $F > $F/log_$i.txt 2>&1 & sleep ${STAGGER:-20}; done; wait
for c in $CUTS; do SONG=$SONG PILOT_NOMB=1 blender -b rendering/pilot_fast.blend -P scripts/blender/lote1_video.py -- render $c $c $F > /dev/null 2>&1 & done; wait
cd $J; NF=$(find $F -name 'f*.png' -size +10k | wc -l); echo "frames $NF / $END"
[ "$NF" -lt "$END" ] && { echo "INCOMPLETE: frames kept in $F, nothing encoded"; exit 1; }
ffmpeg -v error -y -framerate 30 -i $F/f%05d.png -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -movflags +faststart ${SONG}_noaudio.mp4
for lg in pt en es; do
  ffmpeg -v error -y -i ${SONG}_noaudio.mp4 -i audio_${SONG}_${lg}.flac -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -af apad -shortest ${SONG}_${lg}_1080p.mp4
  ffmpeg -v error -y -i ${SONG}_${lg}_1080p.mp4 -vf scale=1280:720 -c:v libx264 -preset slow -crf 28 -tune animation -c:a aac -b:a 128k ${SONG}_${lg}_light.mp4
done
echo "== probe"; ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,nb_frames,duration -of csv=p=0 ${SONG}_pt_1080p.mp4
ffmpeg -v error -i ${SONG}_pt_1080p.mp4 -f null - 2>&1 | head -2
echo "== freeze"; ffmpeg -i ${SONG}_noaudio.mp4 -vf "freezedetect=n=-60dB:d=1.0" -map 0:v -f null - 2>&1 | grep -E "freeze_(start|duration)" | head
echo "== black"; ffmpeg -i ${SONG}_noaudio.mp4 -vf "blackdetect=d=0.2" -an -f null - 2>&1 | grep black_start | head
echo "== loud"; for lg in pt en es; do ffmpeg -nostats -i ${SONG}_${lg}_1080p.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -A12 Summary | grep " I:" | tr -s ' '; done
ffmpeg -v error -y -i ${SONG}_noaudio.mp4 -vf "fps=1/8,scale=320:-1,tile=6x3" -frames:v 1 ${SONG}_contact.jpg
for f in $TH; do cp $F/f$(printf %05d $f).png ${SONG}_thumb_f$f.png; done
rm -rf $F ${SONG}_noaudio.mp4
ls -la ${SONG}_*
