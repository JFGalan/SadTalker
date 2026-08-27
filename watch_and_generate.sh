#!/bin/bash
set -e

AVATAR="/c/duix_avatar_data/avatar_source.png"
AUDIO="/c/duix_avatar_data/script_audio.mp3"
CKPT="/c/Users/ferre/Projects/SadTalker/checkpoints/SadTalker_V0.0.2_256.safetensors"

echo "Esperando avatar + checkpoints..."

until [ -f "$AVATAR" ] && [ -f "$CKPT" ]; do
  sleep 10
done

echo "Ambos listos. Lanzando SadTalker..."
python "C:/Users/ferre/run_sadtalker.py" 2>&1

echo "SadTalker completado."
