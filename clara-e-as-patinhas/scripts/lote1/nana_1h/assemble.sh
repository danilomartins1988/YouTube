#!/bin/bash
# Concatenate (stream copy, mp4 concat demuxer) PLAYS-1 x unit_U + unit_LAST and mux the 1h PT audio.
# Usage: assemble.sh WORKDIR OUT.mp4 [PLAYS]
set -e
W=$1; OUT=$2; N=${3:-22}
: > "$W/list.txt"; for i in $(seq 1 $((N-1))); do echo "file '$W/unit_U.mp4'" >> "$W/list.txt"; done; echo "file '$W/unit_LAST.mp4'" >> "$W/list.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$W/list.txt" -i "$W/audio_pt.m4a" -map 0:v -map 1:a -c copy -video_track_timescale 30000 \
  -metadata title="Naná Patinhas - 1 hora" -metadata:s:a:0 language=por -movflags +faststart "$OUT"
