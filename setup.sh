#!/usr/bin/env bash
# Ehtiyat alətlər: FFmpeg, faster-whisper, scenedetect, yt-dlp. Təkrar işlətmək təhlükəsizdir.
set -e
cd "$(dirname "$0")"
mkdir -p input references research plan work output review assets/music assets/fonts tools

if ! command -v ffmpeg >/dev/null 2>&1; then
  case "$(uname -s)" in
    Darwin) command -v brew >/dev/null && brew install ffmpeg || echo "FFmpeg yoxdur: https://brew.sh quraşdırın və ya style-copy bootstrap-ı işlədin" ;;
    Linux)  (sudo apt-get update && sudo apt-get install -y ffmpeg fonts-dejavu) || apt-get install -y ffmpeg fonts-dejavu ;;
  esac
fi

PY=$(command -v python3 || command -v python || true)
if [ -n "$PY" ]; then
  [ -d .venv ] || "$PY" -m venv .venv
  .venv/bin/pip install --quiet --upgrade pip
  .venv/bin/pip install --quiet faster-whisper "scenedetect[opencv]" yt-dlp
  echo "Python alətləri: .venv/ (istifadə: .venv/bin/python tools/transcribe.py <fayl>)"
else
  echo "Python yoxdur — style-copy bootstrap şəxsi Python quraşdıracaq."
fi

touch plan/decisions.md
command -v ffmpeg >/dev/null && echo "Setup hazırdır: ffmpeg $(ffmpeg -version | head -1 | cut -d' ' -f3)" || true
