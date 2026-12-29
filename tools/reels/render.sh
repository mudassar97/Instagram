#!/bin/bash
# bash render.sh <folge> <ziel.mp4>
n=$1; out=$2; K=$(cd "$(dirname "$0")"; pwd); B=${REELWERK:-/home/claude/reelwerk}/build/$n; rm -rf $B/fr
python3 $K/film.py $n all 0 2 >$B/r0 2>&1 & p=$!; sleep 3; python3 $K/film.py $n all 1 2 >$B/r1 2>&1; wait $p; grep -h -E "BILDER|FEHLER|Error" $B/r0 $B/r1
I=$(ffmpeg -i $B/mix.wav -af highpass=f=45,ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}'); G=$(python3 -c "print(-13.6-($I))")
ffmpeg -y -loglevel error -framerate 30 -i $B/fr/%05d.jpg -i $B/mix.wav -af "highpass=f=45,volume=${G}dB,alimiter=limit=0.84:attack=3:release=60:level=false" -c:v libx264 -preset medium -crf 21 -maxrate 3800k -bufsize 7600k -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart -shortest "$out"
ffprobe -v error -show_entries stream=codec_name,width,height:format=duration,size -of csv=p=0 "$out"
