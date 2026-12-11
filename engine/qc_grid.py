"""One small QC image for many tela parts: a row per part, 4 frames each (1.0, 3.0, 5.0, 7.3 s), part number burned in.

  python qc_grid.py <slug> <parts: 2,3,4 | 2-7> [--tag t768] [--out name]
Cheap way to look for burned-in subtitles, extra characters and outfit swaps across a whole batch.
"""
import argparse
import os
import subprocess

import kt

TIMES = (1.0, 3.0, 5.0, 7.3)
W, H = 400, 228


def parts_arg(s):
    out = []
    for chunk in s.split(","):
        a, _, b = chunk.partition("-")
        out += list(range(int(a), int(b) + 1)) if b else [int(a)]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("parts")
    ap.add_argument("--tag", default="t768")
    ap.add_argument("--out")
    a = ap.parse_args()
    S = kt.load(a.slug)
    parts = [n for n in parts_arg(a.parts)
             if os.path.exists(os.path.join(S.ROOT, "tela", f"p{n:02d}_{a.tag}.mp4"))]
    ins, fc, rows = [], [], []
    for r, n in enumerate(parts):
        clip = os.path.join(S.ROOT, "tela", f"p{n:02d}_{a.tag}.mp4")
        cells = []
        for c, t in enumerate(TIMES):
            ins += ["-ss", str(t), "-i", clip]
            i = len(ins) // 4 - 1
            label = (f",drawtext=fontfile='C\\:/Windows/Fonts/arialbd.ttf':text='p{n:02d}':x=8:y=6:fontsize=30:"
                     "fontcolor=yellow:box=1:boxcolor=black@0.6"
                     if c == 0 else "")
            fc.append(f"[{i}:v]trim=end_frame=1,scale={W}:{H}{label}[c{r}_{c}]")
            cells.append(f"[c{r}_{c}]")
        fc.append("".join(cells) + f"hstack={len(TIMES)}[r{r}]")
        rows.append(f"[r{r}]")
    fc.append("".join(rows) + (f"vstack={len(rows)}[out]" if len(rows) > 1 else "null[out]"))
    out = os.path.join(S.ROOT, "qc", a.out or f"grid_{parts[0]:02d}-{parts[-1]:02d}_{a.tag}.jpg")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *ins, "-filter_complex", ";".join(fc), "-map", "[out]",
                    "-frames:v", "1", "-q:v", "3", out], check=True)
    print(out, "parts", parts)


if __name__ == "__main__":
    main()
