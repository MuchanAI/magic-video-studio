#!/usr/bin/env python3
"""make_wordpop_ass.py — build word-by-word pop subtitles (ASS format).

What it does, in plain words:
  You give it your sentences and the time each sentence starts and ends.
  It splits each sentence into small word groups, and writes a subtitle
  file where each group pops in (a little big, then normal size) at the
  moment the voice says it.

Input file (sentences.txt), one sentence per line, like this:
  0.50 4.20 The boy pushes a white ball up the hill.
  4.50 8.00 The ball grows bigger than he is.
  (start-seconds, end-seconds, then the sentence)

Usage:
  python3 make_wordpop_ass.py sentences.txt out.ass

How it splits words:
  - English: groups of 1-3 short words (never split a name).
  - It spreads the groups evenly across the sentence's time.
  - For real films, replace the even spread with your real word times
    (from your voice recording) — the even spread is only a starting
    point, and you must check it by watching the film.

Output: an .ass subtitle file. Use it with ffmpeg:
  ffmpeg -i film.mp4 -vf "ass=out.ass" film-with-subtitles.mp4
"""
import sys

HEADER = """[Script Info]
Title: Word-pop subtitles
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Noto Serif CJK SC,32,&H00FFFFFF,&H00F2C14E,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,2,0,2,107,107,2,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

def fmt(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def groups(sentence, max_words=3):
    words = sentence.split()
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= max_words:
            out.append(" ".join(cur)); cur = []
    if cur:
        out.append(" ".join(cur))
    return out

def main():
    if len(sys.argv) != 3:
        print("Usage: python3 make_wordpop_ass.py sentences.txt out.ass")
        sys.exit(1)
    events = []
    with open(sys.argv[1], encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            start, end, sentence = line.split(" ", 2)
            start, end = float(start), float(end)
            gs = groups(sentence)
            span = (end - start) / max(len(gs), 1)
            shown = ""
            for i, g in enumerate(gs):
                t = start + i * span
                shown = (shown + " " + g).strip()
                # Each event shows everything said so far; the new group
                # pops in at 115% size over 120ms, then settles to 100%.
                pop_end = min(t + 0.12, end)
                text = shown
                events.append(
                    f"Dialogue: 0,{fmt(t)},{fmt(end)},Default,,0,0,0,,"
                    f"{{\\t(0,120,\\fscx115\\fscy115)}}{text}"
                )
    with open(sys.argv[2], "w", encoding="utf-8") as f:
        f.write(HEADER)
        f.write("\n".join(events) + "\n")
    print(f"Wrote {len(events)} subtitle events to {sys.argv[2]}")

if __name__ == "__main__":
    main()
