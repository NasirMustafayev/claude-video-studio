"""Transcribe a video/audio file with word timestamps.

Usage: python3 tools/transcribe.py <file> [--model small] [--lang az]
Writes work/<name>.transcript.json and work/<name>.srt
"""
import argparse
import json
import os

from faster_whisper import WhisperModel


def ts(t):
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02}:{int(m):02}:{int(s):02},{int((s % 1) * 1000):03}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--model", default="small")
    ap.add_argument("--lang", default=None)
    ap.add_argument("--out", default="work")
    a = ap.parse_args()

    name = os.path.splitext(os.path.basename(a.file))[0]
    os.makedirs(a.out, exist_ok=True)
    model = WhisperModel(a.model, device="auto", compute_type="int8")
    segs, info = model.transcribe(a.file, language=a.lang, word_timestamps=True, vad_filter=True)

    data = {"language": info.language, "duration": info.duration, "segments": []}
    srt = []
    for i, s in enumerate(segs, 1):
        words = [{"w": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)} for w in (s.words or [])]
        data["segments"].append({"start": round(s.start, 3), "end": round(s.end, 3), "text": s.text.strip(), "words": words})
        srt.append(f"{i}\n{ts(s.start)} --> {ts(s.end)}\n{s.text.strip()}\n")

    with open(f"{a.out}/{name}.transcript.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    with open(f"{a.out}/{name}.srt", "w", encoding="utf-8") as f:
        f.write("\n".join(srt))
    print(f"{info.language} | {info.duration:.1f}s | {len(data['segments'])} segments -> {a.out}/{name}.transcript.json")


if __name__ == "__main__":
    main()
