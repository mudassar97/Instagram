n=$1; out=$2; cd /home/claude/reel3; rm -rf build/$n/fr
python3 film.py $n all 0 2 >/tmp/r0_$n 2>&1 & p=$!; sleep 2; python3 film.py $n all 1 2 >/tmp/r1_$n 2>&1; wait $p
grep -h frames /tmp/r0_$n /tmp/r1_$n; I=$(ffmpeg -i build/$n/mix.wav -af highpass=f=45,ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}'); G=$(python3 -c "print(-13.6-($I))")
ffmpeg -y -loglevel error -framerate 30 -i build/$n/fr/%05d.jpg -i build/$n/mix.wav -af "highpass=f=45,volume=${G}dB,alimiter=limit=0.84:attack=3:release=60:level=false" -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart -shortest "$out"
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$out"
