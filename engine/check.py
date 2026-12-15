"""Sanity check one story after voices.py: every line used once, every part fits in 8 s, prompts build.

  python check.py <slug>
"""
import sys

import kt
import render


def main(slug):
    S = kt.load(slug)
    problems = []
    names = [w for *_, w in kt.line_files(S)]
    used = []
    for n in sorted(S.PARTS):
        p = S.PARTS[n]
        for c in p.get("who", []):
            if c not in S.DESC or c not in S.BOARDS:
                problems.append(f"part {n}: '{c}' missing from DESC/BOARDS")
        cs = kt.cues(S, n)
        used += [w for _, w, _ in cs]
        if cs and cs[-1][2] > kt.SECONDS - 0.15:
            problems.append(f"part {n}: dialogue ends at {cs[-1][2]:.2f}s (> {kt.SECONDS - 0.15}s)")
        if "{c" in kt.shot_text(S, n):
            problems.append(f"part {n}: shot text has a {{cN}} with no matching cue")
        render.prompt(S, n)
        line = " | ".join(f"{w} {a:.1f}-{e:.1f}" for a, w, e in cs) or "narration/ambient"
        print(f"{n:2d} {','.join(p['who']):22s} {line}")
    for part, who, text, w in kt.line_files(S):
        if who == "N":
            end = kt.narr_at(S, part) + kt.wav_dur(S, w)
            if end > kt.SECONDS:
                problems.append(f"part {part}: narrator ends at {end:.2f}s")
        elif w not in used:
            problems.append(f"{w} is in LINES but no part cues it")
    for w in used:
        if w not in names:
            problems.append(f"{w} is cued but not in LINES")
    for b in set(S.BEDS.values()) | {s for v in S.SPOT.values() for s, _ in v}:
        if b not in S.SFX:
            problems.append(f"sound '{b}' used but not in SFX")
    # each music piece must cover its parts (+ title on the first, + end card on the last) with 3 s to spare
    at = sorted(getattr(S, "MUSIC_AT", {}).items(), key=lambda kv: kv[1])
    for i, (k, first) in enumerate(at):
        end = at[i + 1][1] if i + 1 < len(at) else max(S.PARTS) + 1
        need = (end - first) * kt.SECONDS + (3.5 if i == 0 else 0) + (4.5 if i + 1 == len(at) else 0) + 3
        if k not in S.MUSIC:
            problems.append(f"music '{k}' is in MUSIC_AT but not in MUSIC")
        elif S.MUSIC[k][0] < need:
            problems.append(f"music '{k}' is {S.MUSIC[k][0]} s, needs {need:.0f} s for parts {first}-{end - 1}")
    print("OK" if not problems else "PROBLEMS:\n  " + "\n  ".join(problems))


if __name__ == "__main__":
    main(sys.argv[1])
