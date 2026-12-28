#!/bin/bash
# Richtet alles ein, was der Reel-Baukasten braucht. Mehrfach aufrufbar.
set -e
W=${REELWERK:-/home/claude/reelwerk}; mkdir -p $W/modelle $W/build; cd $W/modelle
pip install -q sherpa-onnx soundfile numpy playwright praat-parselmouth pillow num2words --break-system-packages 2>&1 | grep -v -i "warning\|notice" || true
hol(){ [ -d "$1" ] && return; for i in 1 2 3; do curl -fsSL --retry 3 -o $1.tar.bz2 "$2" && break; sleep 5; done; tar xjf $1.tar.bz2 && rm $1.tar.bz2; }
hol sherpa-onnx-supertonic-3-tts-int8-2026-05-11 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2
hol sherpa-onnx-whisper-small https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2
rm -f sherpa-onnx-whisper-small/small-{en,de}coder.onnx
which ffmpeg >/dev/null || { apt-get update -qq && apt-get install -y -qq ffmpeg; }
python3 - <<'P'
import shutil,os,sys
if not any(shutil.which(c) for c in ('google-chrome','google-chrome-stable','chromium','chromium-browser')):
    os.system('playwright install --with-deps chromium')
P
echo "BEREIT $W"
