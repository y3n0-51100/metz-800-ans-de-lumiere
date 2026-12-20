#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
FONT=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf
SERIF=/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf
ffmpeg -hide_banner -loglevel error -y -framerate 6 -i outputs/frames/%04d.png \
 -vf "hqdn3d=3:2:4:3,fps=24,drawbox=x=0:y=ih-67:w=iw:h=67:color=0x141b20@0.9:t=fill,drawtext=fontfile=$SERIF:text='METZ, 800 ANS DE LUMIÈRE':fontcolor=0xEEE3CF:fontsize=20:x=18:y=h-57,drawtext=fontfile=$FONT:text='ÉTUDE VOLUMÉTRIQUE  /  PROTOTYPE 01':fontcolor=0xC8B89E:fontsize=10:x=19:y=h-30,drawtext=fontfile=$FONT:text='01  FONDATIONS ET NEF':fontcolor=white:fontsize=10:x=w-tw-17:y=h-30:enable='lt(t,2.7)',drawtext=fontfile=$FONT:text='02  TOURS':fontcolor=white:fontsize=10:x=w-tw-17:y=h-30:enable='between(t,2.7,4.2)',drawtext=fontfile=$FONT:text='03  TRANSEPT ET CHEVET':fontcolor=white:fontsize=10:x=w-tw-17:y=h-30:enable='between(t,4.2,6.1)',drawtext=fontfile=$FONT:text='04  TOITURE':fontcolor=white:fontsize=10:x=w-tw-17:y=h-30:enable='between(t,6.1,7.4)',drawtext=fontfile=$FONT:text='05  CONTEXTE URBAIN':fontcolor=white:fontsize=10:x=w-tw-17:y=h-30:enable='gte(t,7.4)',format=yuv420p" \
 -c:v libx264 -crf 18 -movflags +faststart -an outputs/Metz_800_ans_teaser.mp4
