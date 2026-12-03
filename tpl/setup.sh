#!/bin/bash
# Run from a fresh work dir: bash setup.sh /path/to/workdir
set -e
W=${1:-/home/claude/work}; mkdir -p $W; cd $W
npm init -y >/dev/null 2>&1; npm i three@0.170.0 >/dev/null 2>&1
pip install -q --break-system-packages kokoro-onnx soundfile playwright scipy numpy >/dev/null 2>&1 || true
python3 -m playwright install chromium >/dev/null 2>&1 || true
mkdir -p tts; cd tts
[ -f kokoro.onnx ] || curl -sSL -o kokoro.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
[ -f voices.bin ] || curl -sSL -o voices.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
echo READY
