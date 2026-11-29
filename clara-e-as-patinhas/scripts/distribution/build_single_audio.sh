#!/usr/bin/env bash
# Pacote de áudio do single "Naná Patinhas" (streaming).
# PT/EN/ES: masters aprovados copiados SEM alteração (mesmo áudio do vídeo publicado).
# Instrumental: remaster v2 a partir do stem PT (ganho linear + limitador sobreamostrado leve), alvo ~-17 LUFS / <= -1.5 dBTP.
# Derivados 44,1 kHz / 16 bits com dither triangular (soxr). MP3 320 kbps a partir do master 48k/24.
set -euo pipefail
cd "$(dirname "$0")/../.."
M=music/masters/lote1/nana-patinhas; ST=music/stems/lote1/nana-patinhas/pt_v1/no_vocals.wav
O=distribution/streaming/nana-patinhas/audio; mkdir -p $O/master_48k24 $O/dist_44k16 $O/mp3
for lg in pt en es; do cp $M/nana-patinhas_${lg}_final.wav $O/master_48k24/nana-patinhas_${lg}_48k24.wav; done
# Instrumental v2
TARGET=-17
I=$(ffmpeg -nostats -i $ST -af ebur128=framelog=quiet -f null - 2>&1 | grep -A3 "Integrated" | grep " I:" | awk '{print $2}')
G=$(python3 -c "print(round($TARGET-($I),2))")
# limitador: oversampling 4x (192 kHz), teto -1.8 dBFS amostral -> TP final verificado abaixo
ffmpeg -v error -y -i $ST -af "volume=${G}dB,aresample=192000:resampler=soxr,alimiter=limit=$(python3 -c 'print(round(10**(-1.8/20),4))'):attack=3:release=80:level=disabled:asc=1,aresample=48000:resampler=soxr:precision=28,afade=t=in:d=0.005" -c:a pcm_s24le $O/master_48k24/nana-patinhas_instrumental_48k24.wav
for f in $O/master_48k24/*.wav; do b=$(basename $f _48k24.wav)
  ffmpeg -v error -y -i $f -af "aresample=44100:resampler=soxr:precision=28:dither_method=triangular" -c:a pcm_s16le $O/dist_44k16/${b}_44k16.wav
  ffmpeg -v error -y -i $f -c:a libmp3lame -b:a 320k -ar 48000 $O/mp3/${b}_320k.mp3
done
for f in $O/master_48k24/*.wav $O/dist_44k16/*.wav $O/mp3/*.mp3; do printf "%-55s " $(basename $f); ffmpeg -nostats -i $f -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -A20 Summary | grep -E " I:|LRA:|Peak:" | tr -s ' ' | tr '\n' ' '; echo; done
