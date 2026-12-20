"""Build word-highlight captions (.ass) from timeline words.

Usage: python3 tools/make_ass.py <words.json> <style.json> <out.ass> [--w 1080 --h 1920]
words.json: [{"w": "hello", "start": 0.5, "end": 0.8}, ...]  (OUTPUT-timeline times)
style.json: the "captions.style" object from plan/edit_plan.json
"""
import argparse
import json


def hex_to_ass(h):
    h = h.lstrip("#")
    return f"&H00{h[4:6]}{h[2:4]}{h[0:2]}".upper()


def t(x):
    h, rem = divmod(max(x, 0), 3600)
    m, s = divmod(rem, 60)
    return f"{int(h)}:{int(m):02}:{s:05.2f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("words")
    ap.add_argument("style")
    ap.add_argument("out")
    ap.add_argument("--w", type=int, default=1080)
    ap.add_argument("--h", type=int, default=1920)
    a = ap.parse_args()

    words = json.load(open(a.words, encoding="utf-8"))
    st = json.load(open(a.style, encoding="utf-8"))
    font = st.get("font", "DejaVu Sans")
    size = st.get("size", 72)
    color = hex_to_ass(st.get("color", "#FFFFFF"))
    hi = hex_to_ass(st.get("highlight", "#FFD400"))
    outline = st.get("outline", 6)
    margin_v = int(a.h * (1 - st.get("position_y", 0.68)))
    max_words = st.get("max_words", 4)

    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {a.w}
PlayResY: {a.h}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Alignment, MarginL, MarginR, MarginV, Outline, Shadow, BorderStyle
Style: Cap,{font},{size},{color},&H00000000,&H64000000,-1,2,80,80,{margin_v},{outline},2,1

[Events]
Format: Layer, Start, End, Style, Text
"""
    lines = []
    chunks = [words[i:i + max_words] for i in range(0, len(words), max_words)]
    for ch in chunks:
        for j, w in enumerate(ch):
            end = ch[j + 1]["start"] if j + 1 < len(ch) else w["end"]
            txt = " ".join(
                (f"{{\\c{hi}}}{x['w']}{{\\c{color}}}" if k == j else x["w"]) for k, x in enumerate(ch)
            )
            lines.append(f"Dialogue: 0,{t(w['start'])},{t(end)},Cap,{txt.upper() if st.get('uppercase') else txt}")

    with open(a.out, "w", encoding="utf-8") as f:
        f.write(head + "\n".join(lines) + "\n")
    print(f"{len(lines)} caption events -> {a.out}")


if __name__ == "__main__":
    main()
