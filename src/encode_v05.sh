#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
for i in $(seq -w 0001 0096); do test -s "outputs/v05/frames/$i.png"; done
ffmpeg -v error -y -framerate 24 -start_number 1 -i outputs/v05/frames/%04d.png -frames:v 96 -vf "hqdn3d=3:2:3:2" -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -movflags +faststart outputs/v05/Metz_V05_Ascension.mp4
ffprobe -v error -select_streams v -count_frames -show_entries stream=codec_name,width,height,nb_read_frames,duration outputs/v05/Metz_V05_Ascension.mp4
