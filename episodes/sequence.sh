#!/bin/bash
set -eu
cd social-output/emh-agents
args=()
filters=""
n=0
for item in chapter-04:3 rules:7 whiteboard:8 assets/python.mp4 chapter-05:3 charts/D5.mp4 charts/D1.mp4 charts/D2.mp4 charts/D3.mp4 assets/board.mp4 charts/D4.mp4; do
 if [[ $item == *:* ]]; then
    args+=(-framerate 30 -loop 1 -t "${item#*:}" -i "assets/cards/${item%:*}.png")
 else args+=(-i "$item"); fi
 filters+="[${n}:v]format=yuv420p,setsar=1[v$n];"
 n=$((n+1))
done
for ((j=0;j<n;j++)); do filters+="[v$j]"; done
ffmpeg -v error -y "${args[@]}" -i assets/cards/badge.png -filter_complex_threads 3 -filter_complex "${filters}concat=n=$n:v=1:a=0[c];[c][$n:v]overlay=0:0:format=yuv420" -threads 3 -preset veryfast -crf 15 -movflags faststart assets/chapters-04-05.mp4
